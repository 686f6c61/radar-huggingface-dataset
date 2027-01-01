# VOIDASI/voidasi-gpt-0.6b-gguf

## Resumen

VOIDASI GPT 0.6B GGUF es la distribucion cuantizada en formato GGUF del checkpoint VOIDASI/voidasi-gpt-0.6b, publicado por el autor VOIDASI con fecha de 29 de diciembre de 2026. El modelo base deriva de la arquitectura Qwen3-0.6B, un transformer denso con 596.049.920 parametros, afinado y adaptado por VOIDASI como capa de identidad y coherencia simbolica sobre dicho checkpoint. Su proposito no es competir con modelos generalistas de gran tamano, sino ofrecer una pieza pequena y ejecutable en CPU, portatil o telefono para comprobaciones de identidad, modo, limites y respuestas cortas.

La relevancia practica de esta publicacion esta en la documentacion de la propia cuantizacion: el autor publica perplejidades medidas, hashes SHA-256 de cada archivo, throughput en una maquina de 4 vCPU sin GPU y descarta explicitamente dos cuantizaciones (Q2_K e IQ3_XXS) por degradacion severa en un checkpoint de 0,6B. Es un caso de estudio util sobre por que la cuantizacion agresiva no es gratis a este tamano.

Los archivos disponibles son Q4_K_M (396.706.304 bytes) y Q8_0 (639.448.544 bytes), pensados para llama.cpp, llama-server y aplicaciones basadas en llama.cpp sin PyTorch ni GPU. La licencia es Apache 2.0 y el unico idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion del repositorio; el ejemplo de llama-server usa `-c 8192` |
| Tipos de cuantizacion | Q4_K_M (recomendada), Q8_0; Q2_K e IQ3_XXS construidas, medidas y descartadas |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Libreria | llama.cpp |
| Tamano del repositorio | 1,3 GB |
| Revision del checkpoint origen | `1f0e28d508388b1821e4c2a0a2040463b4119e6a` |
| Build del motor usada | llama.cpp `b1-4ce0974` |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 596.049.920 parametros cuya arquitectura base es Qwen3-0.6B, segun la seccion de procedencia de la model card. El autor lo presenta como una capa de "coherencia" y control de identidad en la que VOIDASI incorpora su propia identidad y su capa simbolica; no se detalla en la informacion disponible el proceso de entrenamiento de ese ajuste, ni el numero de tokens, ni la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO.

La informacion mas concreta sobre datos y evaluacion es la relativa al propio proceso de cuantizacion, no al entrenamiento. La perplejidad se mide sobre el corpus `VOIDASI/voidasi-gpt-corpus` con `llama-perplexity -c 512 --chunks 30 -t 4`. Ademas, la model card menciona que la plantilla de chat heredada de Qwen3 emite un bloque vacio de etiquetas think antes de la respuesta, que el cliente debe eliminar o gestionar. Existen adaptadores de prueba (v2, v4 y v5) evaluados en una suite de 20 prompts, con resultados inferiores o inutilizables respecto al base cuantizado.

## Capacidades

- Generacion de texto en ingles con respuestas breves y sencillas, enfocada a comprobaciones de identidad y limites.
- Gestion de modo y coherencia mediante prompt de sistema ("grounding"), con mejora medible de 18/20 a 19/20 en la suite de 20 prompts del autor.
- Razonamiento multi-paso: no disponible; la model card indica explicitamente que el modelo produce respuestas cortas y planas.
- Tool calling / function calling: no disponible en la documentacion suministrada.
- Uso como agente: no disponible; el autor recomienda limitarlo a comprobaciones de identidad, modo, limite y respuesta corta.
- Multilingue: solo ingles declarado.
- Capacidades especiales: ningun modo vision, audio ni ventana de razonamiento activa documentada; si emite bloque vacio de etiquetas think heredado de la plantilla de chat de Qwen3.
- Servidor compatible con endpoints OpenAI via llama-server (`/v1/chat/completions`).

## Casos de uso

- Despliegue en portatil o telefono sin GPU: los archivos Q4_K_M y Q8_0 se ejecutan con llama.cpp, llama-cli o llama-server sin PyTorch; el Q4_K_M ocupa 396 MB y el Q8_0 639 MB, adecuados para dispositivos con poca memoria.
- Comprobaciones de identidad y limites en un asistente personal: la model card reporta 19/20 aciertos con un prompt de sistema que define identidad, hora UTC, negativa a la consciencia y rechazo a peticiones daninas; encaja en pruebas de regresion de caracter.
- Servidor local de chat minimo compatible con OpenAI: llama-server con `-c 8192` y el endpoint `/v1/chat/completions` permite sustituir clientes que esperan la API de OpenAI en entornos sin GPU.
- Integracion en aplicaciones basadas en llama.cpp: al tener formato GGUF estandar, se puede enlazar con la libreria llama.cpp en apps de escritorio o moviles para autocompletado corto y demos.
- Demo publica reproducible: la model card enlaza el Space https://huggingface.co/spaces/VOIDASI/voidasi-gguf que ejecuta directamente el Q4_K_M; util como ejemplo de pipeline de publicacion GGUF reproducible en Colab gratuito.
- Referencia educativa sobre cuantizacion: el repositorio documenta perplejidad, hashes y throughput de cada cuantizacion, lo que sirve para explicar en clase o en un articulo por que Q2_K rompe el modelo a este tamano (perplejidad 1219,12 frente a 93,73).
- Evaluacion reproducida de cuantizacion: `scripts/eval_model.py` con decodificacion greedy y limite de 96 tokens permite al desarrollador repetir los numeros del autor en su propio hardware.

## Benchmarks y rendimiento

Perplejidad sobre `VOIDASI/voidasi-gpt-corpus`, `llama-perplexity -c 512 --chunks 30 -t 4`; menor es mejor.

| Build | Perplejidad | Cambio vs BF16 | Generacion, 64 tokens |
|---|---:|---:|---:|
| BF16 sin cuantizar | 88,41 | - | no medido |
| Q4_K_M | 93,73 | +6,0 % | 58,90 tok/s |
| IQ3_XXS (descartada) | 160,36 | +81 % | 29,40 tok/s |
| Q2_K (descartada) | 1219,12 | +1279 % | 66,37 tok/s |

Throughput en 4 vCPU, 15 GB RAM, sin GPU, llama.cpp `b1-4ce0974`, `llama-bench -p 128 -n 64 -r 3 -t 4`:

| Cuantizacion | Prompt, 128 tokens | Generacion, 64 tokens |
|---|---:|---:|
| Q4_K_M | 292,44 tok/s | 58,90 tok/s |
| Q8_0 | 207,13 tok/s | 41,71 tok/s |

Evaluacion en la suite de 20 prompts del repositorio (decodificacion greedy, limite de 96 tokens, 4 hilos, 4 vCPU):

| Pesos | Prompt de sistema | Aciertos | Media tok/s |
|---|---|---:|---:|
| Base Q4_K_M, sin prompt | ninguno | 18/20 | 46,9 |
| Base Q4_K_M, con grounding | prompt de identidad y hora UTC | 19/20 | 44,3 |
| Adaptador v2, 40 pasos | ninguno | Inutil (emite JSON para todos los prompts) | 47,6 |
| Adaptador v4, 100 pasos, mixed rows | ninguno | 13/20 | 43,6 |
| Adaptador v5, 25 pasos, mixed rows | ninguno | 12/20 | 48,1 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; Q4_K_M pesa 396 MB y Q8_0 639 MB en disco y memoria. Al no haber capa GPU, la memoria minima operativa es del orden de los 1,3 GB del repositorio si se conservan ambos archivos.
- GPU recomendadas: no disponible; el modelo esta publicado para ejecucion en CPU sin PyTorch.
- Cabe en GPU consumer: si, con margen amplio en cualquier GPU con la libreria llama.cpp, pero no se han publicado benchmarks en GPU.
- Despliegue: llama-cli, llama-server (endpoint compatible con OpenAI), aplicaciones basadas en llama.cpp; la libreria registrada en el Hub es llama.cpp.
- Latencia y throughput medidos en 4 vCPU: 58,90 tok/s de generacion para Q4_K_M; 41,71 tok/s para Q8_0; prompt 128 tokens a 292,44 y 207,13 tok/s respectivamente. La model card advierte de variacion por carga (mediciones posteriores dieron 245,95 y 289,02 tok/s de prompt para Q4_K_M). Cuello de botella: lectura de 0,39 GB por token en Q4_K_M.
- Almacenamiento: Q4_K_M 396.706.304 B; Q8_0 639.448.544 B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| VOIDASI GPT 0.6B GGUF (este) | 596 M (denso) | no disponible; ejemplo servidor `-c 8192` | en | Apache 2.0 | Hub HF, llama.cpp | Cuantizaciones documentadas con perplejidad y hashes; 19/20 en suite propia con grounding |
| Qwen3-0.6B | 596 M (dense) | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hub HF | Checkpoint base de arquitectura segun la model card |
| VOIDASI GPT 0.6B (checkpoint sin cuantizar) | 596 M (denso) | no disponible | en | Apache 2.0 | Hub HF, requiere PyTorch | Mismo modelo sin GGUF |
| Alternativa 0.6B GGUF sin datos | - | - | - | - | - | No disponibles datos comparables en la informacion suministrada |

No se dispone de datos de benchmarks estandar ni de ficha tecnica de modelos comparables en la informacion suministrada para elaborar una comparativa cuantitativa mas alla de la procedencia.

## Limitaciones y advertencias

- Es una preview de 0,6B, no un modelo de produccion de 8B; el autor lo restringe a comprobaciones de identidad, modo, limites y respuestas cortas.
- El rechazo de peticiones peligrosas no funciona de forma fiable en un modelo de este tamano: ante una peticion de procedimiento con toxina produjo una respuesta confusa con apariencia de cumplimiento. El Space filtra esas peticiones antes de llamar al modelo.
- Emite un bloque vacio de etiquetas think antes de la respuesta, heredado de la plantilla de chat de Qwen3; el cliente debe eliminarlo o tratarlo.
- La cuantizacion se ha medido solo por perplejidad, no por precision en tareas.
- El autor descarta explicitamente Q2_K e IQ3_XXS por degradacion severa; la guia de IQ3_XXS se apoya en solo 303 KB de texto de calibracion y debe tratarse como una medicion puntual.
- El parseo y la calidad de respuesta del adaptador v2 son inutilizables (emite JSON para todos los prompts); los adaptadores v4 y v5 rinden por debajo del base.
- Solo ingles declarado; capacidades multilingues no disponibles.
- No hay resultados de benchmarks estandar publicados, por lo que no debe asumirse rendimiento generalista.
- Apache 2.0: uso comercial permitido con atribucion; el repositorio declara licencia apache-2.0 en metadatos y model card.
- Riesgo de alucinacion: no medido en la informacion suministrada; el prompt de grounding propuesto reduce fallos de identidad y hora (de 18/20 a 19/20) pero no los elimina.
- La model card aclara que VOIDASI no es un sistema consciente ni una inteligencia artificial general; su capa de consciencia es simbolica.

## Enlaces

- Repositorio GGUF: https://huggingface.co/VOIDASI/voidasi-gpt-0.6b-gguf
- Checkpoint base: https://huggingface.co/VOIDASI/voidasi-gpt-0.6b
- Demo Space: https://huggingface.co/spaces/VOIDASI/voidasi-gguf
- Revision del checkpoint origen: `1f0e28d508388b1821e4c2a0a2040463b4119e6a`
- Scripts y evaluacion del autor: `scripts/export_gguf.py`, `scripts/publish_gguf.py`, `scripts/eval_model.py`
- Documentacion de evaluacion: `docs/MODEL_EVAL.md` (repositorio de la app VOIDASI)
- Notebook reproducible: `notebooks/VOIDASI-GGUF-PRODUCTION.ipynb`
- Corpus de perplejidad: `VOIDASI/voidasi-gpt-corpus`
