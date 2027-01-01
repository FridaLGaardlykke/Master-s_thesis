#include "udf.h"
/*This first line make sure that Fluents entire UDF library is included. 
It gives access to macroes and functions, and without this header, Fluent wouldnt 
be able to understand certain UDF-specific commands*/
#define TRACER_VOLUME_M3   10e-6     /*10e^-6 m^3 = 10 mL */
#define TRACER_CONC_MOL_M3 4000    /*4000 mol/m^3 = 4 M */
#define MOLAR_MASS_NaCl 0.05844      /*0.05844 kg/mol = 58.44 g/mol*/
/*In the eksperiment, 10 mL tracer solution of 4 M is injected into the reactor*/
#define T_INJ_START 9.00      /* seconds */
#define T_INJ_END 10.00        /* seconds */ 
/*T_START: The simulation time in seconds, where the pulse is to start. T_END is when the pulse is ending*/

DEFINE_SOURCE(tracer_source, c, t, dS, eqn)
{
    real source = 0.0;
    real time = CURRENT_TIME;
    real inj_time = T_INJ_END - T_INJ_START;
    real tracer_mol = TRACER_VOLUME_M3 * TRACER_CONC_MOL_M3;
    real tracer_mass = tracer_mol * MOLAR_MASS_NaCl;
/*Calculating the amount of moles in the tracer*/
    real inj_zone_volume  =  4.189e-6;     /* m3*/
/*Define the volume injection point by using the case file*/
/*defining that when the experiment begins, the source = 0, the time is the current time in the simulation
and the injection time is 19 s - 20 s = 1 s*/
    if (time >= T_INJ_START && time <= T_INJ_END) 
    {
        dS[eqn] = 0.0;
        source = tracer_mass / (inj_time * inj_zone_volume);
    }
    /* in the injection time, the source that is added is the concentration of tracer in the injection volume
    divded by the time*/
    else
    {
    source = 0.0;
    }
    /*When the injection time is not the current time, the source term i 0*/
    return source;
}