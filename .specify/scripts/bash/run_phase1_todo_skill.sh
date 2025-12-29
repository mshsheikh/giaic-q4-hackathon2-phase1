#!/bin/bash
# Skill: Phase I Todo CLI Generator
# Description: Implements Phase I Todo In-Memory Python CLI using Claude Code + Spec-Kit Plus
# Inputs: Objective, Features (Add, Delete, Update, View, Mark Complete)
# Outputs: Constitution, Specs, Plan, Tasks, /src code, PHR files, CLAUDE.md
# Usage: ./run_phase1_todo_skill.sh

claude code cli run \
--name "phase1_evolution_todo" \
--objective "Build Phase I: In-Memory Python CLI Todo app with 5 basic features (Add, Delete, Update, View, Mark Complete) using Spec-Kit Plus. No manual coding allowed. Maintain clean code and project structure." \
--steps "
1. Constitution:
   - Check if constitution.md exists in .specify/memory/
   - If exists, edit/update to include Phase I objectives
   - Else, create new constitution.md with Phase I goals, features, constraints, reusable intelligence, and output expectations
   - Save a PHR file for Constitution

2. Specs:
   - Create 5 spec files under .specify/memory/specs/phase1/
     1. add_task.md
     2. delete_task.md
     3. update_task.md
     4. view_tasks.md
     5. mark_complete.md
   - Include: Objective, Input/Output, Requirements, Example
   - Maintain spec history
   - Generate PHR files for each spec

3. Plan:
   - Generate a plan for implementing all 5 features
   - Include folder structure, main loop, function breakdown
   - Save plan.md in .specify/memory/plans/
   - Create PHR file

4. Tasks:
   - Break Plan into Tasks
   - Assign Task IDs, dependencies, estimated effort
   - Save
