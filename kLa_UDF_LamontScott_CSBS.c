#include "udf.h"

/* Define constants */
#define D 2.3e-9 /* mass diffusivity (m^2/s) */
#define rho_l 997.8 /* density of liquid (kg/m^3) */
#define mu_l 0.001 /* viscosity of liquid (Pa*s) */
#define d_b 0.002 /*We assume a constant bubble diameter (m)*/
#define beta_star 0.09 /*For calculating epsilon when using k-omega model*/
#define water_phase 2
#define air_phase 3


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
begin_c_loop(c, cthread)
{
real alpha_air = C_VOF(c, secondary_phase_thread); /* Calculates volume fraction of air */
real epsilon = beta_star * C_K(c, primary_phase_thread) * C_O(c, primary_phase_thread); /* Calculates turbulence dissipation rate using epsilon = beta * k * omega */

/* Calculate k_L using the Lamont and Scott model */
real kl = 0.4 * pow(D, 0.5) * pow(epsilon, 0.25) * pow(rho_l / mu_l, 0.25);

/* Calculate 'a' */
real a = 6.0 * alpha_air / d_b;

/* Calculate kla (in h^-1) */
real kla = 3600 * (kl * a);

/* Store kla in a user-defined memory location */
C_UDMI(c, cthread, 0) = kla;
}
end_c_loop(c, cthread)
}
}
}