#include "udf.h"

/* Define constants */
#define D 2.3e-9 /* mass diffusivity (m^2/s) */
#define rho_l 997.8 /* density of liquid (kg/m^3) */
#define rho_2 1.225 /*density of gas (kg/m^3)*/
#define mu_l 0.001 /* viscosity of liquid (Pa*s) */
#define g 9.81 /*Gravitational acceleration (m/s^2)*/
#define d_b 0.002 /*We assume a constant bubble diameter (m)*/
#define beta_star 0.09 /*For calculating epsilon when using k-omega model*/
#define water_phase 2
#define air_phase 3
#define epsilon_crit 0.04 /* Critical value for dissipation rate (m^2/s^3) */


/* Define UDF to calculate oxygen mass transfer coefficient kla 
- ON_DEMAND: This can done when the multiphase hydrodynamics and flowfield is established */
DEFINE_ON_DEMAND(calc_kla)
{
Domain *domain = Get_Domain(1);
Thread *cthread;
cell_t c;
/*Making sure that we calculating kLa in all cell zones*/

/* Creating loop over all cells threads (cell zones) */
thread_loop_c(cthread, domain)
{
if (FLUID_THREAD_P(cthread)) /* Check if the thread is a fluid thread */
{

/*Getting both both phases from each cell thread*/
Thread **pt = THREAD_SUB_THREADS(cthread);
Thread *primary_phase_thread = pt[0]; /* Water */
Thread *secondary_phase_thread = pt[1]; /* Air */

/* Loop over all cells in the fluid thread */
begin_c_loop_all(c, cthread)
{
real alpha_air = C_VOF(c, secondary_phase_thread); /* Calculates volume fraction of air */
real epsilon = beta_star * C_K(c, primary_phase_thread) * C_O(c, primary_phase_thread); /* Calculates turbulence dissipation rate using epsilon = beta * k * omega */
epsilon = MAX(epsilon, 0.0);

/* Calculate k_L using the Higbie's model: */
real kl_Higbie = 0.42
    * pow(((rho_l - rho_2)*(mu_l/rho_l)*g)/rho_l, 1.0/3.0)
    * pow(D/(mu_l/rho_l), 0.5);

/* Calculate k_L using the Lamont and Scott model: */
real kl_LamontScott = 0.4 * pow(D, 0.5) * pow(epsilon, 0.25) * pow(rho_l / mu_l, 0.25);

real kl_Hybrid;

if (epsilon < epsilon_crit)
{
    kl_Hybrid = kl_Higbie;
    C_UDMI(c, cthread,2) = 0.0;
}
else
{
    kl_Hybrid = kl_LamontScott;
    C_UDMI(c, cthread,2) = 1.0;
}

/* Calculate 'a' */
real a = 6.0 * alpha_air / d_b;

/* Calculate kla (in h^-1) */
real kla_LamontScott = 3600 * (kl_LamontScott * a);
real kla_Hybrid = 3600 * (kl_Hybrid * a);

/* Store kla in a user-defined memory location */
C_UDMI(c, cthread, 0) = kla_LamontScott;
C_UDMI(c, cthread, 1) = kla_Hybrid;

}
end_c_loop_all(c, cthread)
}
}
}