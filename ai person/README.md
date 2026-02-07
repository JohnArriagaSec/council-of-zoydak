Zodiac AI Council README
Project Overview

The Zodiac AI Council is a simulation where each zodiac sign acts as an independent AI agent. Signs interact, discuss, and vote on questions based on personality traits, derived traits, and social dynamics. The system simulates group decision-making with nuanced behaviors such as leadership, adaptability, and even manipulation.

This project is modular, with separate files handling sign behavior, element discussions, mode aggregation, and derived mechanics.

AI Behavior
1. Base Traits

Each sign has five core traits, represented as numeric vectors (1–10 scale):

Trait	Description
Zeal	Action and passion; higher Zeal = more initiative, likely to lead discussions
Stability	Consistency; higher Stability = resists changing opinions
Flexibility	Adaptability; higher Flexibility = more willing to adjust vote after discussion
Logic	Analytical ability; higher Logic = votes aligned more precisely with question input
Emotion	Emotional drive; higher Emotion = votes influenced by feelings or empathy
2. Derived Traits

Derived traits are combinations of base traits that define more specialized behavior:

Derived Trait	Formula	Meaning
Influenceability	Flexibility + Emotion	Likelihood of being influenced by stronger/more passionate signs
Decisiveness	Zeal + Logic	Confidence in acting on a question
Passionate Leadership	Zeal + Emotion	Ability to sway others emotionally
Open-Mindedness	Flexibility + Logic	Willingness to consider alternative viewpoints
Consistency	Stability + Logic	Likelihood to stay grounded in rational decisions

Derived traits dynamically influence votes and element discussion outcomes.

3. Shadow Traits

Shadow traits represent negative or opportunistic tendencies:

Shadow Trait	Formula	Effect
Manipulativeness	(Emotion + Logic) – Stability	Ability to subtly adjust other signs’ votes for personal advantage
Exploitation	(Zeal + Flexibility) – Stability	Likelihood to act in self-interest during element discussions
Deceptiveness	(Emotion + Flexibility) / Zeal	Ability to mislead or influence votes for strategic gain

Shadow traits can trigger dynamic adjustments during voting, simulating social strategy.

4. Voting Mechanics

Question Input: A question is converted into a numeric input vector representing traits like Action, Stability, Flexibility, Logic, Emotion.

Raw Vote Calculation: Each sign computes an initial vote by comparing their base traits to the input vector.

Adjustments via Derived & Shadow Traits:

Signs with high influenceability may shift their vote toward signs with higher Zeal.

Shadow traits may further adjust votes to exploit others.

Element-Level Aggregation: Votes of signs in the same element are averaged (weighted by influence if desired) to produce an element decision.

Mode-Level Aggregation: Element-level results are aggregated by mode (Cardinal, Fixed, Mutable) to produce the final decision.

5. Reward System

Signs earn rewards based on the outcome of discussions:

Vote Success Reward → aligned with element or mode decision

Influence Reward → vote shifted others’ votes toward outcome

Shadow Exploitation Reward → successful manipulation increased reward

Rewards bias future behavior:

High reward → increases Zeal, Flexibility, or other base traits slightly

This simulates motivation and learning in AI agents

6. File Structure
File	Purpose
representives&ranks.py	Stores all signs, base vectors, and properties
cardinal_logic.py	Handles Cardinal sign behavior and element discussion
fixed_logic.py	Handles Fixed sign behavior and element discussion
mutable_logic.py	Handles Mutable sign behavior and element discussion
vote_elemental.py	Aggregates votes for elements and computes element-level decisions
main.py	Entry point; handles user input, mode aggregation, and output display
7. Key Behavioral Principles

Leadership Emergence: Signs with higher Zeal naturally lead discussions and influence element decisions.

Adaptability: Mutable signs (high Flexibility + Emotion) adjust votes dynamically based on group input.

Social Strategy: Shadow traits allow signs to exploit influenceable signs, creating emergent strategic behavior.

Dynamic Motivation: Reward system encourages signs to act more decisively, passionately, or strategically in future interactions.

8. Future Enhancements

Allow signs to reference historical discussions for learning patterns.

Add external information lookup to simulate research or fact-checking before voting.

Implement cross-element discussions to simulate more complex debates.

Introduce time-based decay of rewards for dynamic evolution of sign behavior over multiple discussions.

This README now fully documents the AI behavior, mechanics, and how all the systems (base traits, derived traits, shadow traits, reward system) interact.