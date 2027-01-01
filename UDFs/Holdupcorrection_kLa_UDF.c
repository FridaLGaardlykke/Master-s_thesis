#include "udf.h"

/* Define constants */
#define D 2.3e-9 /* Mass diffusivity (m^2/s) */
#define rho_l 997.8 /* Density of liquid (kg/m^3) */
#define mu_l 0.001 /* Viscosity of liquid (Pa*s) */
#define d_b 0.002 /* Constant bubble diameter (m) */
#define beta_star 0.09 /* For calculating epsilon using k-omega */

/* Holdup correction parameters */
#define alpha_G_min 1.0e-7
#define alpha_G_max 0.8

/* Calculate corrected gas holdup and oxygen mass transfer coefficient
   ON_DEMAND: Executed when the multiphase hydrodynamics
   and flow field are established */

DEFINE_ON_DEMAND(calc_kla_corrected)
{
#if !RP_HOST

    Domain *domain = Get_Domain(1);
    Thread *cthread;
    cell_t c;

    /* Loop over all cell zones */
    thread_loop_c(cthread, domain)
    {
        if (FLUID_THREAD_P(cthread))
        {
            /* Get both phases from each cell thread */
            Thread **pt = THREAD_SUB_THREADS(cthread);
            Thread *primary_phase_thread = pt[0]; /* Water */
            Thread *secondary_phase_thread = pt[1]; /* Air */

            /* Loop over all cells in the fluid thread */
            begin_c_loop(c, cthread)
            {
                real alpha_G = C_VOF(c, secondary_phase_thread);
                real alpha_G_corr;
                real epsilon;
                real kl;
                real a;
                real a_corr;
                real kla;
                real kla_corr;

                /* Calculate corrected gas holdup */
                if (alpha_G <= alpha_G_max)
                {
                    alpha_G_corr = MAX(alpha_G, alpha_G_min);
                }
                else
                {
                    alpha_G_corr = MAX(
                        ((1.0 - alpha_G) /
                        (1.0 - alpha_G_max)) * alpha_G_max,
                        alpha_G_min);
                }

                /* Calculate turbulence dissipation rate */
                epsilon = beta_star *
                          C_K(c, primary_phase_thread) *
                          C_O(c, primary_phase_thread);

                /* Prevent negative epsilon */
                epsilon = MAX(epsilon, 0.0);

                /* Calculate k_L using the Lamont and Scott model */
                kl = 0.4 * pow(D, 0.5) *
                     pow(epsilon, 0.25) *
                     pow(rho_l / mu_l, 0.25);

                /* Calculate interfacial area without correction */
                a = 6.0 * alpha_G / d_b;

                /* Calculate interfacial area with correction */
                a_corr = 6.0 * alpha_G_corr / d_b;

                /* Calculate kLa without correction (h^-1) */
                kla = 3600.0 * kl * a;

                /* Calculate kLa with correction (h^-1) */
                kla_corr = 3600.0 * kl * a_corr;

                /* Store results in User-Defined Memory */
                C_UDMI(c, cthread, 0) = kla;
                C_UDMI(c, cthread, 1) = alpha_G_corr;
                C_UDMI(c, cthread, 2) = kla_corr;
            }
            end_c_loop(c, cthread)
        }
    }

#endif
}