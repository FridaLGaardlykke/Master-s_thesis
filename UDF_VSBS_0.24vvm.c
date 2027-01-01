#include "udf.h"

/* Define constants */
#define rho_l 997.8 /* density of liquid (kg/m^3) */
#define c_1 4.15 /* Will be used for VSBS */
#define c_2 0.5  /* Will be used for VSBS */
#define c_3 9e-4 /* (in m) Will be used for VSBS */
#define sigma 0.072 /*(Nm^-1) air-water surface tension*/
#define beta_star 0.09 /*For calculating epsilon when using k-omega model*/


DEFINE_PROPERTY(vsbs, c, t)
{
    Thread *mixture_thread;
    Thread **pt;
    Thread *water_thread;
    Thread *air_thread;
    
    real alpha_air;
    real epsilon;
    real d_b;

    /* Go from air phase thread to mixture thread */
    mixture_thread = THREAD_SUPER_THREAD(t);

    /* Get phase threads */
    pt = THREAD_SUB_THREADS(mixture_thread);

    /* Primary phase = water, secondary phase = air */
    water_thread = pt[0];
    air_thread   = pt[1];

    /*Get values*/
    alpha_air = C_VOF(c, air_thread); /* Calculates volume fraction of air */
    epsilon = beta_star * C_K(c, water_thread) * C_O(c, water_thread); /* Calculates turbulence dissipation rate using epsilon = beta * k * omega */
    
    /*Avoid division by 0*/
    epsilon = MAX(epsilon, 1.0e-12);

    /*Calculate local bubble diameter*/
    d_b = c_1 * pow(alpha_air,c_2) * (pow(sigma / rho_l, 0.6) / pow(epsilon, 0.4)) + c_3; /*Calculation of varying bubble diameter (in m)*/
    d_b = MIN(MAX(d_b, 0.0009), 0.0035);

    /* Store d_b in a user-defined memory location */
    C_UDMI(c, mixture_thread, 0) = d_b;

    return d_b;

}







