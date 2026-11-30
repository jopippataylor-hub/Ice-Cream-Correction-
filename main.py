import random
import string
from dataclasses import dataclass
from typing import Callable, Iterable


@dataclass(frozen=True)
class Question:
    sentence: str
    answer: str
    hint: str


QUESTIONS = (
    Question("I said them about the problem.", "I told them about the problem.", "Use 'tell' before the person who receives information."),
    Question("Correct the pronunciation: 'clothes' = /kləʊðziz/.", "/kləʊðz/", "The correct pronunciation has the voiced 'th' sound /ð/."),
    Question("She working on her homework now.", "She is working on her homework now.", "The present continuous needs a form of 'be' before the -ing verb."),
    Question("Nobody don't care about the result.", "Nobody cares about the result.", "'Nobody' is negative already, and it takes a singular verb."),
    Question("A lot of peoples like the story.", "A lot of people like the story.", "'People' is already plural; don't add -s."),
    Question("I'm agree with you.", "I agree with you.", "'Agree' is a verb, so it doesn't need 'am'."),
    Question("They are very help people.", "They are very helpful people.", "Use the adjective 'helpful' to describe people."),
    Question("It's hard to don't eat sweets.", "It's hard not to eat sweets.", "After 'hard', use 'not to' + the base verb."),
)


def normalize_answer(text: str) -> str:
    """Ignore capitalization and punctuation when checking a correction."""
    return text.lower().translate(str.maketrans("", "", string.punctuation)).split()


def play_game(
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
    questions: Iterable[Question] | None = None,
) -> int:
    """Play a round and return the number of ice creams earned."""
    round_questions = list(QUESTIONS if questions is None else questions)
    random.shuffle(round_questions)
    score = 0

    output_fn("🍦 SPEAKING SLEUTH 🍦")
    output_fn("Fix each sentence from speaking club. Earn one ice cream for every correct correction!")
    output_fn("Type 'hint' if you need a clue.\n")

    for number, question in enumerate(round_questions, start=1):
        output_fn(f"{number}/{len(round_questions)}  ❌  {question.sentence}")
        answer = input_fn("Your correction: ")
        if answer.strip().lower() == "hint":
            output_fn(f"💡 {question.hint}")
            answer = input_fn("Your correction: ")

        if normalize_answer(answer) == normalize_answer(question.answer):
            score += 1
            output_fn(f"✅ Correct! You earned an ice cream. Scoops: {score}\n")
        else:
            output_fn(f"Not quite! The correction is: {question.answer}\n")

    output_fn(f"Round complete! You earned {score} out of {len(round_questions)} ice creams.")
    output_fn("Your ice creams: " + ("🍦 " * score if score else "none this round — have another go!"))
    return score


if __name__ == "__main__":
    play_game()
