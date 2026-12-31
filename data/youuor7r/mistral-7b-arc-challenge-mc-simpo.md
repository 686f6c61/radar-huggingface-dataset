# youuor7r/mistral-7b-arc-challenge-mc-simpo

## Resumen
`youuor7r/mistral-7b-arc-challenge-mc-simpo` es un fine-tune de Mistral-7B-v0.1 orientado a razonamiento cientifico y resolucion de preguntas en formato multiple-choice, publicado por el usuario youuor7r. Parte del modelo base `mistralai/Mistral-7B-v0.1` (7.000 millones de parametros, transformer denso) y aplica una etapa de SFT con LoRA de todas las capas lineales en BF16 seguida de una etapa de preferencia listwise MC-SimPO ("Multiple-Choice SimPO").

El modelo fue entrenado para una prueba de codificacion de Upstage AIRE sobre ARC-Challenge en regimen 25-shot, y reporta un `acc_norm` del 71,93 %, frente a 61,26 % del base Mistral-7B-v0.1. El interes practico esta en que demuestra como una combinacion de LoRA completo en todas las capas lineales mas SimPO listwise mejora la seleccion de opciones en QA cientifico sin anadir parametros al modelo final; el repositorio incluye pesos en safetensors con licencia Apache 2.0.

Con 0 descargas y 1 like en el momento de la consulta, se trata de un modelo experimental de publicacion reciente, no de un modelo ampliamente validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (autoregresivo, derivado de Mistral-7B-v0.1) |
| Parametros totales | 7B (base Mistral-7B-v0.1; dato de la model card no desglosado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (herencia del base: 8.192 tokens, no confirmado en la card) |
| Tipos de cuantizacion | no disponible (no se documentan pesos cuantizados; solo safetensors) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo es un transformador denso de la familia Mistral-7B-v0.1, sin cambios estructurales en la arquitectura. El proceso de ajuste consta de varias etapas documentadas en la model card:

- **Stage 0**: Mistral-7B-v0.1 base, con un `acc_norm` de 61,26 ± 1,42 % en ARC-Challenge 25-shot.
- **Stage 1**: SFT con LoRA "all-linear" en precision BF16, que eleva el resultado a 66,04 ± 1,38 %.
- **Stage 2**: Listwise MC-SimPO (optimizacion de preferencias tipo SimPO aplicada a seleccion de opciones), que sube a 71,93 ± 1,31 %. Es la etapa seleccionada como modelo final.
- **Stage 3**: fusion mediante SLERP, que mantiene 71,93 % en ARC-Challenge y reporta 87,46 % en ARC-Easy.

El corpus de entrenamiento de la etapa de SFT comprende 21.458 ejemplos de QA cientifico externos, declarados como estrictamente decontaminados: `SciQ`, `OpenBookQA`, `ARC-Easy`, `ScienceQA` y `CommonsenseQA`. La model card afirma explicitamente que no hay muestras de ARC-Challenge (train, val o test) en entrenamiento, lo que busca preservar la validez del benchmark. No se documentan detalles sobre numero total de tokens, composicion porcentual del dataset, hiperparametros de SimPO ni si se empleo RLHF adicional.

## Capacidades
- Generacion de texto en ingles y respuesta a preguntas de ciencias en formato multiple-choice (fisica, biologia, quimica, astronomia, ciencias de la Tierra).
- Seleccion de la opcion correcta en cuestionarios con varias alternativas, con puntuacion normalizada por probabilidad de la respuesta.
- Razonamiento cientifico de sentido comun y conocimiento de dominio en el nivel de OpenBookQA, SciQ, ARC-Easy y ScienceQA.
- Formato de prompt de tipo `Question: ... Answer:` con soporte para few-shot (25-shot en evaluacion).
- Integracion con `lm-evaluation-harness` para evaluacion automatica.
- Compatibilidad declarada con text-generation-inference (`text-generation-inference`, `endpoints_compatible`) y la pipeline `multiple-choice` de transformers.
- No se documentan capacidades de tool calling, function calling, uso de agentes, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso
- **Evaluacion academica de seleccion multiple en ciencias**: como benchmark de referencia para comparar metodologias de ajuste (LoRA + SimPO) en `ARC-Challenge` 25-shot con `lm-evaluation-harness`; el modelo reporta 71,93 % de `acc_norm` y permite reproducir la curva Stage 0 a Stage 3.
- **Tutoria educativa en ciencias**: generacion de respuestas de aula para preguntas de nivel escolar en formato multiple-choice, usando prompts `Question: ... Answer:` para obtener la opcion correcta junto a una justificacion breve, gracias al ajuste sobre SciQ, OpenBookQA y ScienceQA.
- **Sistema de respuesta a cuestionarios de ciencias en ingles**: pipeline de clasificacion multiple-choice en una aplicacion educativa o de preparacion de examenes, aprovechando la interfaz `multiple-choice` de transformers para rankear opciones por probabilidad.
- **Investigacion en optimizacion de preferencias**: punto de partida para reproducir experimentos de SimPO listwise sobre modelos de 7B con LoRA all-linear, comparando frente al base Mistral-7B-v0.1 con una mejora documentada de 10,67 puntos en `acc_norm`.
- **Filtrado de contenido cientifico**: clasificacion de preguntas y respuestas cientificas de bancos de datos abiertos (OpenBookQA, ScienceQA) en tareas de anotacion y control de calidad con evaluacion automatica.
- **Base para fine-tunes especificos de dominio**: al estar bajo Apache 2.0 y en formato safetensors compatible con transformers, sirve como modelo inicial para ajustes adicionales en nichos cientificos concretos.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card, evaluados con `lm-evaluation-harness` en regimen 25-shot:

| Modelo / etapa | ARC-Challenge `acc` (%) | ARC-Challenge `acc_norm` (%) | ARC-Easy `acc_norm` (%) |
|---|---:|---:|---:|
| Ejemplo (Alpaca 0.5k) | - | 58,19 | - |
| Stage 0: Mistral-7B base | 57,00 | 61,26 ± 1,42 | - |
| Stage 1: LoRA SFT BF16 | 61,86 | 66,04 ± 1,38 | - |
| Stage 2: Listwise MC-SimPO (modelo final) | 68,60 | 71,93 ± 1,31 | - |
| Stage 3: fusion SLERP | 68,60 | 71,93 ± 1,31 | 87,46 |

No se proporcionan resultados de MMLU, HumanEval, GSM8K ni otros benchmarks fuera de los de la tabla.

## Requisitos de hardware
- **VRAM estimada**: no documentada en la informacion proporcionada. Como referencia conservadora, un modelo de 7B en BF16 (formato con el que se publica el repo) ocupa aproximadamente 14-15 GB de pesos, lo que se ajusta al tamano del repositorio (14,5 GB); en cuantizaciones de 8 y 4 bits el requisito baja aproximadamente a la mitad y a un cuarto, respectivamente, aunque el autor no publica conversiones.
- **GPU recomendadas**: no disponibles en la model card. Las tarjetas de centro de datos tipo A100 o H100 son adecuadas para BF16 en produccion; el ejemplo de uso emplea `device_map="auto"` y `torch.bfloat16`.
- **Consumer GPU**: no hay datos de despliegue en `llama.cpp`, Ollama, vLLM o TGI en la informacion proporcionada, aunque los tags incluyen compatibilidad con TGI y endpoints.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ARC-Challenge `acc_norm` 25-shot | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `youuor7r/mistral-7b-arc-challenge-mc-simpo` | 7B | no disponible | 71,93 ± 1,31 | Apache 2.0 | Hugging Face (repo publico) |
| `mistralai/Mistral-7B-v0.1` (base) | 7B | no disponible en esta informacion | 61,26 ± 1,42 (segun el autor) | Apache 2.0 | Hugging Face |
| Ejemplo Alpaca 0.5k citado por el autor | no disponible | no disponible | 58,19 | no disponible | no disponible |

Otras alternativas de la misma categoria (7B de codigo abierto para QA cientifica) no se documentan en la informacion proporcionada.

## Limitaciones y advertencias
- Modelo experimental con 0 descargas y 1 like en el momento de la consulta: no hay validacion independiente de los resultados reportados.
- Entrenado unicamente en ingles (`language: en`); no se documenta comportamiento multilingue.
- Especializado en multiple-choice cientifico: el rendimiento fuera de esa tarea (generacion abierta, codigo, matematicas complejas, agentes) no esta evaluado.
- El autor declara decontaminacion estricta (sin muestras de ARC-Challenge en entrenamiento), pero la afirmacion no es verificable desde la model card.
- Riesgo de alucinacion no medido; el uso como fuente factual sin evaluacion adicional no esta recomendado.
- Los datos de contexto y cuantizaciones no estan documentados en la ficha; el despliegue en produccion requiere validacion propia.
- Licencia Apache 2.0, permisiva para uso comercial, siempre que se respete la atribucion del modelo base `mistralai/Mistral-7B-v0.1`.
- El modelo fue ajustado para una prueba concreta de codificacion; su generalizacion a otros dominios cientificos es desconocida.

## Enlaces
- Hugging Face: https://huggingface.co/youuor7r/mistral-7b-arc-challenge-mc-simpo
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.1
- Datasets citados: https://huggingface.co/datasets/allenai/sciq , https://huggingface.co/datasets/allenai/openbookqa , https://huggingface.co/datasets/allenai/ai2_arc , https://huggingface.co/datasets/derek-thomas/ScienceQA , https://huggingface.co/datasets/tau/commonsense_qa
