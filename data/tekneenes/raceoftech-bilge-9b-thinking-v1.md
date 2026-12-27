# tekneenes/RaceOfTech-Bilge-9B-Thinking-v1

## Resumen

RaceOfTech-Bilge-9B-Thinking-v1 es un ajuste fino (SFT) del modelo turco BILGEM-AI/Bilge-9B-base, desarrollado por el usuario de Hugging Face tekneenes. Se trata de un modelo de 9.031.693.312 parámetros orientado a generación de texto y razonamiento en turco e inglés, con un modo híbrido de pensamiento (thinking activado o desactivado) al estilo de Qwen3.

El modelo parte de una base de 9B parámetros de arquitectura tipo Qwen3 (según los tags del Hub) y se ajusta sobre Bilge-9B-base y sobre el propio ajuste Instruct-v2.2 del mismo autor. Su principal innovación es la reutilización de filas de vocabulario reservadas para añadir tokens especiales de pensamiento (etiquetas think) sin ampliar el vocabulario, manteniendo `vocab_size=144000`, además de un entrenamiento con tasas de aprendizaje diferenciadas sobre embeddings y LoRA.

Es relevante ahora porque el ecosistema de modelos en turco sigue siendo reducido y este ajuste reporta mejoras sustanciales sobre la base en benchmarks turcos (media macro de 69,42 % frente a 59,29 %), con especial énfasis en matemáticas (GSM8K-TR) y razonamiento de sentido común (ARC-Challenge-TR).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (según tags del Hub: qwen3) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | No es MoE (no disponible dato de MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF disponible en repo separado; cuantizaciones concretas no disponibles |
| Idiomas soportados | tr (turco), en (inglés) |
| Licencia | bilge-community-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors (repo de 18,1 GB); GGUF en repositorio aparte |
| Modelo base | BILGEM-AI/Bilge-9B-base y tekneenes/RaceOfTech-Bilge-9B-Instruct-v2.2 |
| Libreria | transformers |
| Pipeline | text-generation |
| Downloads / likes | 89 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Bilge-9B-base de TÜBİTAK BİLGEM, que según los tags del Hub corresponde a Qwen3. La innovación técnica declarada por el autor consiste en reutilizar filas de vocabulario reservadas del base (ID=10 para la etiqueta de apertura think e ID=11 para la de cierre, con `special=False`) para incorporar tokens de pensamiento de un solo token sin modificar `vocab_size=144000`. El entrenamiento emplea tasas de aprendizaje diferenciadas: las filas `[0, 1, 10, 11]` de `embed_tokens` y `lm_head` con `lr=1.5e-4`, y capas LoRA con `r=64, alpha=128` con `lr=2e-5`, usando `trainable_token_indices`.

El ajuste se realizó mediante SFT (según los tags), sin que la información proporcionada mencione RLHF, DPO ni datos de entrenamiento detallados (número de tokens, composición del dataset). El modelo soporta un modo híbrido de pensamiento con la plantilla de Qwen3, activando o desactivando el bloque de razonamiento mediante `enable_thinking=True/False`. La configuración de generación fija `repetition_penalty=1.0` y recomienda `temperature=0.6`, `top_p=0.8`, `top_k=20`, `max_new_tokens >= 2048` y `add_special_tokens=False`.

## Capacidades

- Generación de texto conversacional en turco e inglés.
- Razonamiento con modo de pensamiento activable y desactivable (híbrido ON/OFF).
- Razonamiento matemático de varios pasos en turco e inglés (GSM8K-TR, GSM8K-EN).
- Razonamiento de sentido común y preguntas de opción múltiple (ARC-Challenge, PIQA, HellaSwag en turco).
- Cierre controlado del bloque de pensamiento mediante la etiqueta think de cierre (ID=11), con tasas de cierre reportadas del 81-89 % según el conjunto.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso fuera del bloque de pensamiento: no disponible.
- Capacidades de visión, audio o multimodalidad: no disponibles.

## Casos de uso

- Razonamiento matemático en turco: el modelo puede resolver problemas aritméticos de varios pasos con el modo de pensamiento activado, alcanzando 73,54 % en GSM8K-TR frente al 51,48 % de la base. Adecuado para asistentes educativos en turco que requieran mostrar el razonamiento paso a paso.
- Asistente conversacional en turco con control de latencia: al soportar el modo de pensamiento desactivable, el operador puede elegir entre respuestas rápidas sin cadena de razonamiento (modo OFF) o respuestas razonadas (modo ON) según el caso de uso y el presupuesto de tokens.
- Evaluación de pregunta de opción múltiple en turco: con 74,57 % en ARC-Challenge-TR, puede utilizarse como clasificador o respondiente en sistemas de evaluación de conocimiento general en turco.
- Generación de explicaciones razonadas en inglés: con 65 % en GSM8K-EN (submuestra de 100) en modo ON, es viable para prototipos de tutores matemáticos en inglés, aunque el foco principal es el turco.
- Investigación en ajuste fino eficiente: el modelo documenta técnicas reutilizables (vocabulario reservado para tokens especiales, `trainable_token_indices`, LR diferenciadas sobre embeddings y LoRA) en una familia base Qwen3 de 9B, útil como referencia para ajustes sobre modelos turcos.
- Integración en pipelines de inferencia estándar: compatible con transformers, text-generation-inference y endpoints del Hub, y existe versión GGUF para despliegue local con llama.cpp, Ollama o LM Studio.

## Benchmarks y rendimiento

Resultados en el conjunto completo de benchmarks turcos oficiales de BILGEM-AI (5.883 preguntas, BF16, vLLM, Thinking ON):

| Test (BILGEM-AI) | Preguntas | RaceOfTech-Bilge-9B-Thinking-v1 (ON) | Bilge-9B-base (carta oficial) | Diferencia |
|---|---:|---:|---:|---:|
| ARC-Challenge-TR | 1.172 | 74,57 % (874/1.172) | 54,35 % | +20,22 |
| GSM8K-TR | 1.319 | 73,54 % (970/1.319; cierre 89,3 %) | 51,48 % | +22,06 |
| PIQA-TR | 1.838 | 73,12 % (1.344/1.838) | 72,91 % | +0,21 |
| HellaSwag-TR | 1.554 | 56,44 % (877/1.554) | 58,40 % | −1,96 |
| Media macro | 5.883 | 69,42 % | 59,29 % | +10,13 |

El autor advierte que sus resultados se midieron con protocolo generativo 0-shot con Thinking ON (`max_tokens=2048` en GSM8K-TR, `max_tokens=1024` en opción múltiple) frente a los de la carta oficial del base, por lo que la comparación debe interpretarse con cautela por diferencias de protocolo.

Evaluaciones adicionales en inglés y comparativa ON/OFF:

| Benchmark | Alcance | Modo | Exactitud | Cierre de etiqueta think | Exactitud con cierre |
|---|---|---|---:|---:|---:|
| ARC-Challenge (EN), lm-eval | Conjunto completo (n=1.172), acc_norm | Base log-likelihood | 48,72 % (±1,46 %) | — | — |
| GSM8K-EN, openai/gsm8k | Submuestra n=100, max_new_tokens=2048 | Thinking ON | 65,0 % | 81,0 % | 79,0 % |
| GSM8K-EN, openai/gsm8k | Submuestra n=100, max_new_tokens=384 | Thinking OFF | 54,0 % | 0 % | — |
| GSM8K-TR, malhajar/gsm8k-tr | Submuestra n=100, max_new_tokens=2048 | Thinking ON | 66,0 % | 82,0 % | 76,8 % |
| GSM8K-TR, malhajar/gsm8k-tr | Submuestra n=100, max_new_tokens=384 | Thinking OFF | 41,0 % | 0 % | — |

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El repo pesa 18,1 GB en safetensors, coherente con pesos BF16 de 9B parámetros (aprox. 18 GB), pero no se detallan requisitos.
- GPU recomendadas: no disponibles.
- Cabeza en GPU de consumo: no disponible dato concreto; la versión GGUF del repositorio aparte facilitaría el despliegue local, pero no se especifican requisitos.
- Opciones de despliegue: transformers, text-generation-inference y endpoints compatibles del Hub (tags: text-generation-inference, endpoints_compatible); versión GGUF para Ollama, LM Studio y llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento turco | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| RaceOfTech-Bilge-9B-Thinking-v1 | 9,03B | No disponible | 69,42 % media macro (5 benchmarks BILGEM-AI) | bilge-community-1.0 | Hugging Face (safetensors y GGUF) |
| Bilge-9B-base (TÜBİTAK BİLGEM) | 9B | No disponible | 59,29 % media macro | Bilge Community License (base) | Hugging Face |
| RaceOfTech-Bilge-9B-Instruct-v2.2 | 9B (misma familia) | No disponible | No disponible | bilge-community-1.0 | Hugging Face |

No se dispone de información sobre otros modelos comparables de 9B orientados al turco en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo es un ajuste fino sobre Bilge-9B-base y hereda sus posibles sesgos y errores; no se documentan análisis de sesgo específicos.
- Riesgo de alucinación inherente a modelos de 9B; la fiabilidad depende del modo de pensamiento y de los tokens máximos configurados (el cierre del bloque de pensamiento no es del 100 %, hasta un 19 % sin cierre en GSM8K-EN con la submuestra evaluada).
- Cobertura lingüística limitada a turco e inglés; el inglés tiene evaluaciones más escasas (submuestras de 100 en GSM8K) que el turco.
- La longitud de contexto no se especifica; no es posible garantizar razonamiento sobre entradas largas sin información adicional del base.
- Licencia "bilge-community-1.0" (etiquetada como "other" en el Hub): debe revisarse `LICENSE`, `NOTICE` y `TRADEMARK.md` antes de uso comercial; no se detallan las restricciones en la información proporcionada.
- El autor recomienda el modo Thinking OFF (Instruct-v2.2) para chat rápido sin razonamiento; usar Thinking-v1 con `max_new_tokens` bajos degrada notablemente la exactitud en matemáticas (54 % frente a 65 % en GSM8K-EN; 41 % frente a 66 % en GSM8K-TR en submuestras de 100).
- Las comparativas frente a Bilge-9B-base usan protocolos de medición distintos, por lo que las diferencias reportadas deben interpretarse con cautela.
- Repositorio con muy baja adopción (89 descargas, 0 likes, creado en diciembre de 2026), lo que implica poco escrutinio comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Thinking-v1
- Versión GGUF: https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Thinking-v1-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Versión Instruct previa: https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Instruct-v2.2
- Licencia Bilge: https://bilge.gov.tr/license
- Discusión del base sobre tokens reservados: https://huggingface.co/BILGEM-AI/Bilge-9B-base/discussions/23 y /24
- Datasets de benchmarks turcos: https://huggingface.co/datasets/BILGEM-AI/ARC-Challenge-TR, https://huggingface.co/datasets/BILGEM-AI/GSM8K-TR, https://huggingface.co/datasets/BILGEM-AI/PIQA-TR, https://huggingface.co/datasets/BILGEM-AI/Hellaswag-TR
