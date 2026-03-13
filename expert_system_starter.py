#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Feb 19 15:05:08 2026

THis is a starter code for the lab exercise of building an expert system with Experta
If you don't have "Experta" installed, 
Install Experta with:
pip install experta

In addition, you must include the following patch at the very beggining of your code  

@author: wjw
"""

# CRITICAL: The following patch must be placed in your code BEFORE importing experta
import collections
import collections.abc
for type_name in ['Mapping','MutableMapping','Iterable','MutableSet']:
    if not hasattr(collections, type_name):
        setattr(collections, type_name, getattr(collections.abc, type_name)) 

import experta

#testing experta 
print("Experta ready")


from experta import *
 
#Step 1 — Define diagnostic fact
class Car(Fact):
    """Information about vehicle symptoms"""
    pass
 
#Step 2 — Create expert system
class CarDoctor(KnowledgeEngine):
    pass
 
#Step 3 — Implement basic diagnostic rules
class CarDoctor(KnowledgeEngine):

    @Rule(Car(engine_starts=False, battery_voltage="low"))
    def dead_battery(self):
        print("Diagnosis: The battery likely dead.")

    @Rule(Car(overheating=True, coolant_level="low"))
    def coolant_leak(self):
        print("Diagnosis: Possible coolant leak.")
    
    @Rule(Car(overheating=True, coolant_level="normal"))
    def thermostat_failure(self):
        print("Diagnosis: Thermostat may be faulty.")
        
    @Rule(Car(brake_noise="squealing"))
    def worn_brakes(self):
        print("Diagnosis: The brake pads may be worn.")
        

    # =============================
    # FALLBACK
    # =============================
    @Rule(NOT(Car(problem_identified=True)))
    def unknown_problem(self):
        print("Cannot diagnose the probelem with your car. Further inspection is reuqired.")


# -----------------------------
# USER INPUT
# -----------------------------
def ask_boolean(question):
    return input(question + " (yes/no): ").strip().lower() == "yes"


def ask_choice(question, options):
    value = input(f"{question} {options}: ").strip().lower()
    return value

#Step 4 — Run the expert system
#engine.declare(Car(engine_starts=False, battery_voltage="low"))
#engine.run()

# -----------------------------
# MAIN PROGRAM
# -----------------------------
if __name__ == "__main__":

    print("\n=== CAR FAULT DIAGNOSTIC SYSTEM ===\n")
    print("\nAnswere the following quesitons about your car.\n")

    engine_starts = ask_boolean("Does the engine start?")
    battery_voltage = ask_choice("Battery voltage", ["low", "normal"])
    overheating = ask_boolean("Engine overheating?")
    brake_noise = ask_choice("Brake noise", ["none", "squealing", "grinding"])

    # Run expert system
    engine = CarDoctor()
    engine.reset()
    
    # go through the questions to ask for symptoms
    engine.declare(Car(
        engine_starts = engine_starts,
        battery_voltage = battery_voltage,
        overheating = overheating,
        brake_noise = brake_noise,
    ))

    print("\n--- DIAGNOSIS ---")
    engine.run()
    
