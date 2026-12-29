# SimeronAI/Marlin-9B

## Resumen

Marlin-9B es un modelo de lenguaje de 9.000 millones de parametros desarrollado por Simeron Technologies (Konstantinos Sarantinos y Gregory Sarantinos) mediante ajuste fino sobre `Qwen/Qwen3.5-9B`. Su propuesta central es el "silent reasoning" o razonamiento silencioso: el modelo ejecuta un proceso interno de razonamiento con etiquetas think, pero emite respuestas visibles muy breves, reduciendo drasticamente el numero de tokens generados y, con ello, el coste de decodificacion.

El modelo emplea el metodo Marlin KV-memory descrito en el paper arXiv:2612.39723. Se distribuye como pesos directos `k=1` sin parametros adicionales, por lo que funciona como sustituto directo del modelo base en `vLLM`, `transformers`, `Ollama` y `llama.cpp`. Segun la model card, alcanza 62,1 % en GPQA Diamond, 90,8 % en HumanEval y 93,2 % en GSM8K, con una reduccion de 2,6x en tiempo de decodificacion frente al base (15,5 s frente a 40,8 s a 100 GB/s).

La relevancia actual del modelo reside en la eficiencia: mantiene la arquitectura hibrida de 32 capas de Qwen3.5-9B (4.096 de dimension oculta, 16 cabezas de atencion y 4 KV, vocabulario de 248.320 tokens y contexto de 262.144 tokens) y compite en precision con modelos mucho mayores (Gemma 3 12B, Mistral Small 3.2 24B) generando ordenes de magnitud menos tokens visibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida `Qwen3_5ForCausalLM` (32 capas, hidden size 4.096, 16 cabezas Q / 4 KV) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | BF16 y 4 bits (5,3 GB en 4 bits / 17,0 GB en BF16); formato GGUF disponible en el repositorio |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) y GGUF |
| Vocabulario | 248.320 tokens |
| Modelo base | Qwen/Qwen3.5-9B (finetune) |
| Tamano del repositorio | 31,0 GB |

## Arquitectura y entrenamiento

Marlin-9B conserva integramente la arquitectura hibrida de 32 capas de `Qwen/Qwen3.5-9B`, con 4.096 de dimension oculta, 16 cabezas de atencion y 4 cabezas KV. No anade ningun parametro extra: el modelo se entrega como pesos `k=1` que sustituyen directamente a los del base. El entrenamiento se realiza mediante ajuste fino sobre Qwen3.5-9B aplicando el metodo Marlin KV-memory (arXiv:2612.39723), que induce un regimen de razonamiento silencioso en el que el modelo ejecuta razonamiento interno con etiquetas think pero produce respuestas visibles extremadamente cortas.

Segun la model card, el numero de tokens de entrenamiento, la composicion del dataset y el uso de RLHF o DPO no se detallan. La innovacion tecnica principal es la decodificacion `k=1` frente a `k=8`: la configuracion estandar `k=1` supera a `k=8` en 5 de las 6 pruebas principales (68,3 % frente a 66,4 % de media), lo que convierte a `k=1` en el modo recomendado por defecto. El efecto practico es una reduccion de 7,8x en tokens visibles (98,3 frente a 770,5 en el base) y de 2,6x en tiempo de decodificacion.

## Capacidades

- Generacion de texto conversacional en ingles con respuestas concisas.
- Razonamiento silencioso: proceso interno con etiquetas think y salida visible muy reducida (media de 5,0 tokens en GPQA Diamond).
- Razonamiento cientifico y matematico (GPQA Diamond 62,1 %, MATH-500 73,4 %, GSM8K 93,2 %).
- Generacion de codigo (HumanEval 90,8 %, MBPP 82,5 %, LiveCodeBench v6 26,3 %).
- Seguimiento de instrucciones (IFEval prompt-strict 74,9 %).
- Capacidad de ejecucion directa como sustituto de Qwen3.5-9B en `vLLM`, `transformers`, `Ollama` y `llama.cpp`.
- Contexto largo de hasta 262.144 tokens.
- Soporte de tool calling, function calling y modo agente: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; la variante es solo texto (`Qwen3_5ForCausalLM`).

## Casos de uso

- Razonamiento cientifico con presupuesto de tokens ajustado: en evaluaciones tipo GPQA Diamond, Marlin-9B iguala la puntuacion del base con 2.048 tokens de limite generando 6,6x menos tokens (377,7 frente a 2.488,7) y respuestas visibles de 5,0 tokens, lo que lo hace adecuado para pipelines donde la latencia y el coste por consulta son criticos.
- Generacion de codigo en produccion: con 90,8 % en HumanEval y 82,5 % en MBPP, puede integrarse en asistentes de autocompletado o revision de codigo donde se prioriza la velocidad de respuesta sobre explicaciones extensas.
- Evaluacion automatizada de modelos y benchmarking: la salida breve y determinista (greedy, `temperature=0.0`) facilita la comparacion reproducible y reduce el coste de ejecutar suites de evaluacion completas.
- Atencion al cliente automatizada en ingles: la combinacion de contexto de 262.144 tokens y respuestas concisas permite gestionar conversaciones multi-turno con historial largo sin disparar el coste de decodificacion.
- Sistemas de preguntas y respuestas tecnicas: el rendimiento en MMLU-Redux (86,2 %) y MMLU-Pro (70,4 %) lo hace util para asistentes de documentacion tecnica con respuestas directas.
- Despliegue en entornos con GPU limitada: en cuantizacion de 4 bits ocupa 5,3 GB, lo que permite ejecutarlo en GPUs de consumo y en servidores con VRAM moderada manteniendo el contexto completo.
- Investigacion sobre razonamiento eficiente: el modelo sirve como referencia reproducible para estudiar el equilibrio entre precision y numero de tokens generados en tareas de razonamiento.

## Benchmarks y rendimiento

Evaluacion zero-shot con greedy (`temperature=0.0`, `max_tokens=2048` para los baselines, `B=512` slots acotados para Marlin):

| Benchmark | Metrica | Marlin-9B | Qwen3.5-9B (base) | Marlin-4B | Gemma 3 12B | Mistral Small 3.2 24B |
|---|---|---|---|---|---|---|
| GPQA Diamond (N=198) | Pass@1 | 62,1 | 49,5 | 54,0 | 35,4 | 52,0 |
| MATH-500 (N=500) | Pass@1 | 73,4 | 78,4 | 71,8 | 77,4 | 71,4 |
| HumanEval (N=164) | Pass@1 | 90,8 | 88,4 | 86,6 | 84,2 | 81,1 |
| MBPP (N=257) | Pass@1 | 82,5 | 82,1 | 77,8 | 80,9 | 75,5 |
| IFEval (N=541) | Prompt strict | 74,9 | 81,9 | 78,4 | 80,6 | 72,3 |
| LiveCodeBench v6 (N=175) | Pass@1 | 26,3 | 32,6 | 27,4 | 25,1 | 28,0 |
| Media de 6 examenes | Media (%) | 68,3 | 68,8 | 66,0 | 63,9 | 63,4 |
| Decodificacion estimada (100 GB/s) | Segundos / pregunta | 15,5 | 40,8 | 11,2 | 37,9 | 78,4 |
| Respuesta visible media | Tokens / pregunta | 98,3 | 770,5 | 149,5 | 505,9 | 548,2 |

Benchmarks extendidos con `k=8`: MMLU-Redux 86,2; MMLU-Pro 70,4; GSM8K 93,2; CRUXEval 69,5; HMMT 25 6,7 (media de 10 examenes: 71,8 %).

Nota del autor: con `max_tokens=4096` sin limite en decodificacion libre, el base Qwen3.5-9B iguala a Marlin-9B en GPQA (62,1) usando 2.488,7 tokens visibles (32,8 % alcanzando el limite) frente a 377,7 tokens totales y 5,0 visibles de Marlin-9B. Forzado a concision (6,0 tokens), el base cae a 46,5.

## Requisitos de hardware

- VRAM estimada: 17,0 GB en BF16; 5,3 GB en cuantizacion de 4 bits (segun la model card).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, encaja en GPUs de 24 GB o mas en BF16 y en GPUs de consumo de 8-12 GB en 4 bits.
- Cabe en GPU de consumo: si, en cuantizacion de 4 bits (5,3 GB); en BF16 requiere al menos 24 GB.
- Opciones de despliegue: `vLLM`, `transformers` (>=5.2.0 con `torch>=2.4.0` y `accelerate`), `Ollama` y `llama.cpp` (formato GGUF disponible).
- Latencia y throughput estimados: 15,5 s por pregunta a 100 GB/s de ancho de banda efectivo (2,6x mas rapido que el base, 40,8 s); no se proporcionan cifras de throughput en tokens por segundo.
- Nota sobre el contexto: aunque el contexto maximo es de 262.144 tokens, la memoria KV a esa longitud no esta cuantificada en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media 6 examenes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Marlin-9B | 9B | 262.144 | 68,3 % | Apache-2.0 | Hugging Face (safetensors, GGUF) |
| Qwen3.5-9B (base) | 9B | 262.144 | 68,8 % | Apache-2.0 | Hugging Face |
| Marlin-4B | 4B | 262.144 | 66,0 % | Apache-2.0 | Hugging Face |
| Gemma 3 12B | 12B | no disponible | 63,9 % | no disponible | Hugging Face |
| Mistral Small 3.2 24B | 24B | no disponible | 63,4 % | no disponible | Hugging Face |

Frente al base Qwen3.5-9B, Marlin-9B sacrifica 0,5 puntos de media en los 6 examenes (68,3 frente a 68,8) a cambio de 2,6x menos tiempo de decodificacion y 7,8x menos tokens visibles. Frente a modelos de mayor tamano como Gemma 3 12B y Mistral Small 3.2 24B, Marlin-9B obtiene medias superiores con menos parametros y menor tiempo de decodificacion estimado.

## Limitaciones y advertencias

- Solo soporta ingles (`language: en`); no se declaran capacidades multilingues.
- El rendimiento en MATH-500 (73,4) e IFEval (74,9) y LiveCodeBench v6 (26,3) es inferior al del base Qwen3.5-9B, por lo que el ajuste fino penaliza tareas de matematicas, seguimiento estricto de instrucciones y codigo competitivo.
- El modo `k=8` rinde peor que `k=1` en 5 de 6 examenes; usar `k=8` por defecto degrada el resultado.
- La salida extremadamente breve (5,0 tokens visibles en GPQA) puede ser insuficiente en aplicaciones que requieran explicaciones detalladas o justificaciones paso a paso.
- Riesgo de alucinacion: no se han publicado estudios especificos de tasas de alucinacion en la informacion disponible; como modelo de 9B, debe validarse en dominios sensibles.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales, pero el modelo base Qwen/Qwen3.5-9B tambien es Apache-2.0, por lo que no hay conflicto de licencias.
- Repositorio recien creado (29 de diciembre de 2026) con 0 descargas y 0 likes; no hay evidencia de uso en produccion ni soporte comunitario.
- Requiere `transformers>=5.2.0` y `torch>=2.4.0`, lo que puede limitar la integracion en entornos con versiones antiguas.
- El metodo Marlin depende de la implementacion del paper arXiv:2612.39723; la reproducibilidad fuera del harness del autor no esta verificada en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SimeronAI/Marlin-9B
- Paper (arXiv:2612.39723): https://arxiv.org/abs/2612.39723
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2612.39723
- Repositorio GitHub: https://github.com/simeronAI/marlin
- Licencia: https://huggingface.co/SimeronAI/Marlin-9B/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
