# OpenMed/MiniCPM5-BiomedicalQA-1B-v4-GGUF

## Resumen

OpenMed/MiniCPM5-BiomedicalQA-1B-v4-GGUF es la version cuantizada en formato GGUF del modelo OpenMed/MiniCPM5-BiomedicalQA-1B-v4, un fine-tune de MiniCPM5-1B (OpenBMB) especializado en responder preguntas de investigacion biomedica al estilo PubMedQA: dado un abstract y una pregunta, devuelve una de tres etiquetas (yes, no o maybe). Lo desarrolla OpenMed, una organizacion que publica mas de 2.300 modelos abiertos orientados a texto clinico y biomedico ejecutable en hardware propio.

El modelo tiene 1.080.632.832 parametros y esta licenciado bajo Apache-2.0. Su relevancia inmediata es practica: la version GGUF permite ejecutar la tarea en CPU o GPU de consumo con llama.cpp mediante una API compatible con OpenAI, manteniendo una fidelidad alta respecto al modelo original. El archivo Q8_0 (1,15 GB) coincide con la respuesta del modelo completo en 489 de las 500 preguntas del conjunto de test de PubMedQA y obtiene 0,555 de macro F1, frente a 0,561 del modelo sin cuantizar.

La tarea es deliberadamente acotada: no es un asistente clinico general, sino un clasificador de evidencia sobre literatura biomedica. El autor indica explicitamente que no debe usarse para decisiones clinicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (MiniCPM5-1B, segun modelo base) |
| Parametros totales | 1.080.632.832 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (el ejemplo de servidor usa `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q4_K_M, F16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

Tamano del repositorio: 4,0 GB. Archivos disponibles: `minicpm5-biomedicalqa-1b-v4-q8_0.gguf` (1,15 GB), `minicpm5-biomedicalqa-1b-v4-f16.gguf` (2,17 GB) y `minicpm5-biomedicalqa-1b-v4-q4_k_m.gguf` (0,69 GB).

## Arquitectura y entrenamiento

El modelo base es MiniCPM5-1B de OpenBMB (Apache-2.0), sobre el que OpenMed realiza un fine-tune especifico para question answering biomedico. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion operativa destacable es la interfaz de inferencia: el modelo lee el prompt una sola vez y la respuesta se extrae del primer token generado. La model card propone solicitar un token con sus 20 alternativas mas probables (logprobs), sumar las variantes ortograficas de yes, no y maybe (mayusculas, espacios iniciales) y normalizar para obtener una distribucion de probabilidad sobre las tres etiquetas. El modo de razonamiento (etiquetas think) permanece desactivado, igual que durante el entrenamiento. El dataset de referencia es `qiaojin/PubMedQA`, evaluado sobre las 500 preguntas oficiales de test.

## Capacidades

- Clasificacion de evidencia biomedica: dado un abstract y una pregunta de investigacion, responde yes, no o maybe.
- Salida probabilistica: permite extraer puntuaciones normalizadas por etiqueta usando logprobs del primer token.
- Formato conversacional: plantilla de chat propia, compatible con `--jinja` en llama.cpp.
- Uso en ingles unicamente.
- Ejecucion local y API compatible con OpenAI mediante llama.cpp (`llama-server`).
- No dispone de tool calling, modo agente, vision, audio ni capacidades de razonamiento multi-paso documentadas.

## Casos de uso

- Revision sistematica de literatura: procesar batches de abstracts de PubMed con la pregunta asociada y obtener una etiqueta de evidencia por estudio para triaje previo a revision humana.
- Filtrado de evidencia en bases de datos internas: integrar el modelo en un pipeline ETL que asigne yes/no/maybe a cada registro y priorice los casos confluyentes.
- Investigacion sobre PubMedQA y benchmarks de QA biomedico: alternativa ligera y reproducible al modelo completo para experimentos comparativos.
- Educacion y formacion en lectura critica: mostrar al estudiante la etiqueta del modelo y la distribucion de probabilidad como apoyo, nunca como veredicto.
- Despliegue en entornos sin GPU: gracias a los 0,69-1,15 GB de los archivos cuantizados, corre en un portatil o en un servidor modesto en CPU.
- Evaluacion comparativa de cuantizaciones: los tres archivos permiten medir la perdida de fidelidad entre F16, Q8_0 y Q4_K_M sobre un conjunto de validacion propio.
- Prototipado de herramientas clinicas con datos sensibles: inferencia 100 % local sin envio de abstracts a servicios externos.

## Benchmarks y rendimiento

Evaluacion sobre las 500 preguntas oficiales de test de PubMedQA, cada archivo servido de forma aislada:

| Modelo / archivo | Macro F1 | Observaciones |
|---|---|---|
| Modelo completo (referencia) | 0,561 | — |
| F16 | 0,562 | Coincide con el modelo completo en 489/500 respuestas |
| Q8_0 | 0,555 | Recomendado por el autor |
| Q4_K_M | 0,492 | Nunca responde "maybe" |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ~0,7 GB, Q8_0 ~1,2 GB, F16 ~2,2 GB (ademas de overhead de runtime y contexto).
- Cabe en cualquier GPU de consumo moderna; tambien funciona en CPU (el ejemplo de la model card se ejecuta en CPU).
- GPU recomendadas: cualquiera con 2-4 GB de VRAM libre; no se requiere A100/H100.
- Despliegue: llama.cpp / `llama-server` (API compatible con OpenAI). No hay soporte documentado para vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponible. El coste por consulta es bajo porque solo se genera un token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro F1 PubMedQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenMed/MiniCPM5-BiomedicalQA-1B-v4 (completo) | ~1,08 B | No disponible | 0,561 | Apache-2.0 | Hugging Face |
| Este modelo (Q8_0 GGUF) | ~1,08 B | No disponible | 0,555 | Apache-2.0 | Hugging Face |
| Este modelo (Q4_K_M GGUF) | ~1,08 B | No disponible | 0,492 | Apache-2.0 | Hugging Face |
| MiniCPM5-1B (OpenBMB) | ~1 B | No disponible | No disponible (modelo generalista, no fine-tune de PubMedQA) | Apache-2.0 | Hugging Face |

No se dispone de comparativas con otros modelos biomedical QA de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No apto para decisiones clinicas: el autor lo indica explicitamente; su uso previsto es la investigacion sobre literatura biomedica.
- La cuantizacion Q4_K_M pierde la clase "maybe" por completo y cae a 0,492 de macro F1; no debe usarse si la clase maybe es relevante.
- Solo funciona en ingles.
- Riesgo de alucinacion y de sobreconfianza en abstracts ambiguos; la salida es una clasificacion de tres clases, sin justificacion textual.
- La fidelidad reportada (489/500) se mide frente al modelo completo, no frente a la verdad de referencia; el modelo completo solo acierta parcialmente.
- Requiere gestionar variantes ortograficas de las etiquetas en la extraccion de logprobs para obtener probabilidades fiables.
- Licencia Apache-2.0: permite uso comercial, pero ello no elimina las advertencias sobre uso clinico.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/OpenMed/MiniCPM5-BiomedicalQA-1B-v4-GGUF
- Modelo base completo: https://huggingface.co/OpenMed/MiniCPM5-BiomedicalQA-1B-v4
- MiniCPM5-1B (OpenBMB): https://huggingface.co/openbmb/MiniCPM5-1B
- Dataset PubMedQA: `qiaojin/PubMedQA`
- Organizacion OpenMed en Hugging Face: https://huggingface.co/OpenMed
- OpenMed SDK (GitHub): https://github.com/maziyarpanahi/openmed
- OpenMed en X: https://x.com/OpenMed_AI
