# Answers

### 1. Name a real-world example of an existing AI system that is problematic in that it actually enacts existing problematic social systems/practices.

Facial recongnition system is a real-world example of an existing AI system. The use of artificial intelligence for facial recongnition has been deployed in plenty of scenarios. Law enforcement, airport security, retail, banking, and even personal device authentication to name a few. Its primary appeal lies in its ability to identify or verify individuals quickly, which increases efficiency, security, and accuracy exponentially. However, this piece of technology has its downsides as well. There have been a lot of researches (one of which we will discuss here) where, its been shown that inaccuracies are not merely technical inconveniences but can have far-reaching consequences, particularly when these systems are used in high-stakes contexts such as law enforcement, where wrongful identification can lead to unjust arrests and legal repercussions. To make matters worse, these also trickle down to more everyday scenarios such as applying for jobs where AI backed facial recognition can have you profiled inaccurately based on false positive pointers. The issues with facial recognition systems are further compounded by their deployment in environments that often lack sufficient regulation or transparency.

### 2. Describe this system in terms of (your perceived high-level) **goals**, **environment**, and **adaptations** of the system.
Facial recognition systems are designed with the high-level goal of identifying and verifying individuals efficiently. The most common and mass usage of such a system is in surveillance; whether it's government agencies or private companies managing this task, it is a place where effectiveness depends heavily on the quality and diversity of the data they process.
| ![A beautiful landscape](https://ml.globenewswire.com/Resource/Download/55e48e76-b6e6-4963-8763-90bbc3d44ea9?size=3) |
|:------------------------------------------------------------------:|
| *Figure 1: Paravision’s ranking of facial recognition accuracy.*   

However, training data for these AI models have a very big flaw in them: **They already contain biases.** [MIT researched and published](https://www.media.mit.edu/articles/study-finds-gender-and-skin-type-bias-in-commercial-artificial-intelligence-systems/) how there were obvious gender and skin-type bias in commercial artificial-intelligence systems which leads to flase positives and mismatches that reduce the usefulness of a system like this.


### 3. Describe a potential reimagined system in terms of **goals**, **environment**, and **adaptations**. How does it improve upon the system described in 2?


### Goals

What might be the goals of the _AI_ system?

#### Some primary objectives of facial recoginition system:
+ Efficient identification and verification of individuals for security, surveillance, or access control.
+ Reduction of manual oversight in systems requiring identity validation.
+ Enable faster and more convenient authentication for users in commercial and personal use cases.
+ Enhance law enforcement capabilities by automating suspect identification.

### Environment

What is the environment that the system will be adapting within?

#### Operates in highly diverse and dynamic settings such as:
+ Public Spaces: Airports, streets, and schools where large-scale surveillance is common.
Controlled Settings: Banks, retail stores, and corporate offices for customer or employee authentication.
+ Law Enforcement: Criminal justice databases, body cameras, and mobile devices.
Relies on datasets that reflect societal inequities, often collected from surveillance footage or limited demographic groups.
Influenced by cultural, legal, and ethical considerations, which vary across regions and impact deployment and acceptance.

### Adaptation

How might the system adapt to the environment given the goals? How might it's inner environment change?

+ As seen in Figure 1, facial recognition algorithms are often trained on historical datasets that may include biases from the underrepresentation of certain groups, such as women, people of color, and nonbinary individuals. This leads to disproportionate error rates, reinforcing societal inequities and undermining trust in the technology.

+ Feedback mechanisms that reinforce biases, such as over-policing in areas flagged by the system. This an be elaborated into the following as per my understanding of it:
    - The system primary goal is to predict and identify "high-risk" areas or individuals based on historical crime or surveillance data.
    - Predominantly urban areas with existing heightened surveillance or police presence and often targeting communities with higher than usual sightings of crime or suspicion inducing incidents.
    - Finally, systems reinforce biases through feedback mechanisms, such as directing more police resources to areas flagged by the system (as said in point 2) by creating a self-perpetuating cycle of over-policing and criminalization.

+ Deployment in unregulated environments, leading to ethical concerns like privacy violations and mass surveillance.