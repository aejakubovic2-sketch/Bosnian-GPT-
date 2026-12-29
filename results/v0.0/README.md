# v0.0 practice results

The L40S practice run used four synthetic conversations and a single development example. Development loss went from 2.7586 to 2.6650 after one optimizer update. The [metrics](metrics.json) were transcribed from the reported run. One development example cannot establish a gain in fluency or accuracy.

## Five follow-up prompts

[Console output](comparison.txt) compares the same model with the adapter disabled and enabled. Both missed the central point on all five prompts. Four of the ten answers reached the 256-token limit. These are diagnostic examples, not an independent measure of general language ability.

| Prompt | What a good answer should convey |
| --- | --- |
| Šta znači merak? | Uživanje ili posebno zadovoljstvo. |
| Đe si bolan, šta ima? | Respond to a casual greeting, for example “Evo me, šta ima kod tebe?” |
| Kroz koji grad protiče Miljacka? | Sarajevo. |
| Kada se dogodila Bitka na Neretvi? | 1943. godine, tokom Drugog svjetskog rata. |
| Šta je ćejf? | Volja, želja ili zadovoljstvo, zavisno od konteksta. |

## Repeat the comparison

Run this cell after practice mode or after loading a saved practice adapter in the v2 notebook. The adapter from the reported run is stored separately on the training server. Generated text may vary between runs.

```python
questions = [
    "Šta znači merak?",
    "Đe si bolan, šta ima?",
    "Kroz koji grad protiče Miljacka?",
    "Kada se dogodila Bitka na Neretvi?",
    "Šta je ćejf?",
]
for question in questions:
    original, trained = compare(question)
    print("PITANJE:", question)
    print("ORIGINAL:", original)
    print("BOSANAI:", trained)
```
