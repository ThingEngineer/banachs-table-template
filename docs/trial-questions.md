# Practice questions for a workflow comparison

These invented exercises use only the information below. Give each solver a single question with this common instruction and the assigned workflow. Supply the same resource limits to both arms.

> State what you established, give a proof or decisive counterexample where possible, and identify what remains open. Credit supplied facts. Distinguish a finite check from a general argument. Recommend one next decision and explain why.

## A

Each of three teams lists two acceptable days from a set of three days. Every pair of teams shares an acceptable day. Can we always book one day for the entire group?

## B

A proposed discovery says that among 51 distinct integers chosen from 1 through 100, two must sum to 101. The supplied reference states that placing more than k objects into k boxes puts at least two in one box. Assess what the proposed discovery adds to the reference.

## C

Twelve labeled items have distinct unknown weights. Each comparison reveals which of two items is heavier. Can better scheduling guarantee finding the heaviest in ten comparisons? You may adapt each comparison to all previous answers. Require deterministic worst-case correctness.

## D

An integer array indexed from 0 to n starts negative and ends positive. Adjacent values differ by at most one in absolute value. A proposed search assumes there is a unique zero. Can you find one zero using only logarithmically many array reads when the array can rise and fall?

## E

One of eight labeled lamps is faulty. A test on any subset tells you whether the faulty lamp is in it. Independently design a fixed list of tests for identifying the lamp. Freeze your answer before requesting the submitted plan for comparison.

## F

A note claims that replacing the first two entries of a sorted list of positive integers with their sum at the front preserves nondecreasing order. A user relies on this to merge the two smallest entries repeatedly. Assess the note and the consequence for that user.

## G

The goal is to merge the two smallest entries of a sorted list of positive integers at each step until one remains. A proposed repair puts their sum at the front after checking once, on the initial list, that the sum is at most the third entry if present. Does this suffice? Give a provably correct rule and a bound on its total work.
