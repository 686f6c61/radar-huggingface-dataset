# Vemloir/Qwen4-35B-A3B-VTQ

## Resumen

Qwen4-35B-A3B-VTQ es una coleccion de checkpoints cuantizados del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario Vemloir. Utiliza una tecnica propia denominada VTQ (trellis quantization, formato `.vtq` v2) junto con un esquema de calibracion llamado YAQA Sketch-A (`vtq-sketcha-2d`). El modelo base es un MoE de 35.040 millones de parametros en el cuerpo principal, mas 21.790 millones adicionales en modulos auxiliares (PLE, vision y MTP), lo que da un total de aproximadamente 56,8 mil millones de parametros.

El objetivo de esta publicacion es ofrecer el modelo en nueve tasas de bits por peso (de 2,50 a 6,00 bpw), permitiendo elegir el equilibrio entre tamano en disco y fidelidad respecto al BF16 original. Los modulos auxiliares (PLE, vision y MTP) se mantienen en INT8, mientras que el cuerpo principal se cuantiza con trellis quantization. El autor publica evaluaciones de divergencia KL (KLD) frente al modelo exacto en BF16 sobre cuatro trazas de evaluacion oficiales de Qwen4, lo que permite comparar directamente con otras cuantizaciones del mismo modelo (EXL3 de turboderp y GGUF Dynamic de Unsloth).

Es relevante porque demuestra que una cuantizacion de 4,00 bpw (40,76 GB en disco) alcanza una KLD media de 0,03131 y un 94,92% de acuerdo top-1, superando en fidelidad a FP8 (0,01829 de KLD a 8,65 bpw) con menos de la mitad del tamano, y compitiendo con EXL3 y GGUF en el mismo rango de bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos), multimodal image-text-to-text |
| Parametros totales | 56,83B (35,04B cuerpo principal + 21,79B auxiliares PLE/vision/MTP) |
| Parametros activos | A3B (aproximadamente 3B activos, segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VTQ trellis quantization (`.vtq` v2), ramas de 2,50 a 6,00 bpw; auxiliares en INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.vtq` (formato propietario v2), con ramas separadas por tasa de bits |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos (MoE) de 35.040 millones de parametros en el cuerpo principal, mas 21.790 millones en modulos auxiliares que incluyen PLE (probablemente positional/parallel language embedding), vision y MTP (multi-token prediction). El pipeline declarado es image-text-to-text, por lo que el modelo procesa tanto texto como imagenes.

Esta publicacion no entrena el modelo desde cero: cuantiza los pesos del modelo base mediante trellis quantization (VTQ), un esquema de cuantizacion vectorial con estructura de trellis que busca mejores tasas de compresion que la cuantizacion escalar o de bloque tradicional. La calibracion se realizo con 2.069.209 tokens distribuidos en 344 secuencias de hasta 200.064 tokens, procedentes de un corpus de auto-calibracion de Qwen3.8-Flash-Next re-tokenizado para Qwen4. Los modulos auxiliares (23,23 GB en INT8) no se cuantizan con VTQ, solo el cuerpo principal (35.037.607.075 parametros). El esquema de cuantizacion se denomina VTQ + YAQA Sketch-A (`vtq-sketcha-2d`). No se dispone de datos sobre el entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen4-35B-A3B.
- Procesamiento multimodal image-text-to-text (entrada de imagenes y texto).
- Capacidades de agente y razonamiento multi-paso, evaluadas por el autor en la traza "Agent".
- Capacidades multilingues, evaluadas por el autor en la traza "Multilingual".
- Razonamiento tipo Nemotron, evaluado en la traza "Nemotron".
- Multi-token prediction (MTP) como modulo auxiliar del modelo base.
- No se dispone de informacion sobre tool calling, function calling ni modos de pensamiento especificos en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU de consumo: la rama `2.50bpw` ocupa 34,19 GB totales (10,95 GB de cuerpo), lo que permite ejecutar un MoE de 35B en tarjetas de 24-48 GB con cuantizacion agresiva, manteniendo un 89,52% de acuerdo top-1 con BF16.
- Servicio de inferencia multimodal en produccion: la rama `4.00bpw` (40,76 GB) ofrece una KLD media de 0,03131 y 94,92% de top-1, adecuada para pipelines image-text-to-text donde se requiere fidelidad cercana a FP8 con menor huella de memoria.
- Evaluacion de agentes: el modelo base esta disenado para razonamiento multi-paso; la rama `4.50bpw` o `5.00bpw` mantiene KLD de 0,02353 y 0,01901 respectivamente, apropiadas para tareas de agente donde los errores se acumulan.
- Investigacion en cuantizacion: la publicacion incluye tablas comparativas de KLD frente a EXL3 y GGUF Dynamic, util para estudiar el compromiso bits/fidelidad en modelos MoE multimodales.
- Generacion de codigo y matematicas: el modelo base Qwen4-35B-A3B cubre estas tareas; las ramas de 4,00-5,00 bpw preservan el 94,92-96,17% de top-1, suficiente para asistencia de codigo en entornos con VRAM limitada.
- Procesamiento de documentos con imagenes: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o PDF renderizados; la rama `3.50bpw` (38,57 GB) ofrece un equilibrio razonable para lotes grandes.
- Fine-tuning ligero o adaptacion: las ramas de mayor bpw (`5.50bpw`, `6.00bpw`) con KLD de 0,01699 y 0,01586 sirven como base cuantizada para experimentos donde no se dispone de BF16 completo.

## Benchmarks y rendimiento

El autor publica evaluaciones de divergencia KL (KLD) y acuerdo top-1 frente al modelo BF16 exacto sobre 170 dialogos, 784.376 tokens y 92.089 tokens puntuados, en cuatro trazas oficiales de Qwen4 (Nemotron, Multilingual, Agent, Held-out).

| Rama VTQ | Core BPW | Tam. total | Nemotron | Multilingual | Agent | Held-out | KLD media | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `2.50bpw` | 2,50 | 34,19 GB | 0,10414 | 0,19937 | 0,06430 | 0,15174 | 0,12989 | 89,52% |
| `3.00bpw` | 3,00 | 36,38 GB | 0,05790 | 0,11867 | 0,03552 | 0,08062 | 0,07318 | 92,17% |
| `3.25bpw` | 3,25 | 37,48 GB | 0,04343 | 0,09481 | 0,02854 | 0,06324 | 0,05750 | 93,05% |
| `3.50bpw` | 3,50 | 38,57 GB | 0,03484 | 0,07707 | 0,02341 | 0,04802 | 0,04584 | 93,78% |
| `4.00bpw` | 4,00 | 40,76 GB | 0,02412 | 0,05573 | 0,01415 | 0,03123 | 0,03131 | 94,92% |
| `4.50bpw` | 4,50 | 42,95 GB | 0,01826 | 0,04275 | 0,01072 | 0,02237 | 0,02353 | 95,66% |
| `5.00bpw` | 5,00 | 45,14 GB | 0,01456 | 0,03454 | 0,00897 | 0,01795 | 0,01901 | 96,17% |
| `5.50bpw` | 5,50 | 47,33 GB | 0,01244 | 0,03171 | 0,00799 | 0,01581 | 0,01699 | 96,33% |
| `6.00bpw` | 6,00 | 49,52 GB | 0,01171 | 0,02903 | 0,00735 | 0,01533 | 0,01586 | 96,51% |
| Qwen FP8 | 8,65 | 60,16 GB | 0,01414 | 0,03327 | 0,00811 | 0,01763 | 0,01829 | 96,17% |

Comparativa con EXL3 (turboderp) y GGUF Dynamic v3.1 (Unsloth):

| Checkpoint | Core BPW | KLD media | Top-1 |
|---|---:|---:|---:|
| EXL3 `2.65bpw` | 2,90 | 0,07839 | 91,98% |
| EXL3 `3.17bpw` | 3,40 | 0,04986 | 93,42% |
| EXL3 `3.65bpw` | 3,88 | 0,03334 | 94,85% |
| EXL3 `4.17bpw` | 4,38 | 0,02507 | 95,55% |
| EXL3 `5.13bpw` | 5,31 | 0,01773 | 96,24% |
| EXL3 `6.08bpw` | 6,23 | 0,01510 | 96,46% |
| GGUF `UD-IQ2_XXS` | 2,60 | 0,11765 | 89,77% |
| GGUF `UD-IQ2_S` | 3,09 | 0,07508 | 91,83% |
| GGUF `UD-Q2_K_XL` | 3,58 | 0,05052 | 93,43% |
| GGUF `UD-Q3_K_XL` | 4,31 | 0,03370 | 94,66% |
| GGUF `UD-Q4_K_XL` | 5,51 | 0,02215 | 95,85% |
| GGUF `UD-Q5_K_XL` | 6,19 | 0,01777 | 96,37% |
| GGUF `UD-Q6_K_XL` | 6,74 | 0,01602 | 96,46% |
| GGUF `UD-Q8_K_XL` | 8,86 | 0,01433 | 96,71% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible; solo se ofrecen metricas de fidelidad frente a BF16.

## Requisitos de hardware

- VRAM estimada: entre 34,19 GB (rama `2.50bpw`) y 49,52 GB (rama `6.00bpw`) solo para pesos. Hay que anadir KV cache y overhead de runtime, por lo que en la practica se necesitan aproximadamente 40-60 GB para las ramas bajas y 55-70 GB para las altas.
- GPU recomendadas: A100 80GB, H100 80GB, H200, o configuraciones multi-GPU (2x RTX 4090 24GB = 48GB, 2x A6000 48GB). Para la rama `2.50bpw` puede caber en una unica RTX A6000 48GB o RTX 6000 Ada 48GB.
- GPU de consumo: las ramas `2.50bpw` (34,19 GB) y `3.00bpw` (36,38 GB) caben en tarjetas de 48 GB; en 24 GB no cabe ninguna rama completa. No se ha publicado una rama por debajo de 2,50 bpw.
- Opciones de despliegue: el formato `.vtq` v2 es propietario de VTQ; no se menciona soporte en vLLM, llama.cpp, Ollama ni TGI en la informacion disponible. Es necesario el runtime de VTQ del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD media (mejor rama comparable) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-VTQ (esta publicacion) | 35,04B cuerpo + 21,79B aux | no disponible | 0,03131 (4,00 bpw, 40,76 GB) | Apache 2.0 | Hugging Face, ramas 2,50-6,00 bpw |
| Qwen4-35B-A3B-FP8 | 35,04B cuerpo + 21,79B aux | no disponible | 0,01829 (8,65 bpw, 60,16 GB) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-exl3 (turboderp) | 35,04B cuerpo + 21,79B aux | no disponible | 0,02507 (4,38 bpw) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-GGUF (Unsloth Dynamic v3.1) | 35,04B cuerpo + 21,79B aux | no disponible | 0,02215 (5,51 bpw) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El formato `.vtq` v2 es propietario: no hay evidencia de soporte en ecosistemas estandar (llama.cpp, vLLM, TGI, Ollama), lo que limita su uso en produccion fuera del runtime del autor.
- La cuantizacion a 2,50-3,00 bpw degrada notablemente la fidelidad: KLD de 0,12989 y 0,07318, con acuerdo top-1 de 89,52% y 92,17%, insuficiente para tareas sensibles a errores acumulativos.
- Los modulos de vision, PLE y MTP se mantienen en INT8, por lo que la cuantizacion no es homogenea y el comportamiento multimodal puede diferir del texto.
- No se dispone de datos de benchmarks de tareas (MMLU, HumanEval, GSM8K) ni de evaluaciones de alucinacion o sesgos; solo hay metricas de fidelidad frente a BF16.
- No se especifican los idiomas soportados ni la longitud de contexto en la informacion disponible.
- La licencia Apache 2.0 del modelo base aplica a esta publicacion, pero el uso comercial del runtime VTQ y del formato `.vtq` no esta documentado.
- El autor es un usuario individual (Vemloir) con 0 descargas y 1 like en el momento de la consulta; no hay garantia de mantenimiento ni soporte.
- Las ramas `3.00bpw-test` y `4.00bpw-test` estan archivadas y no deben usarse en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vemloir/Qwen4-35B-A3B-VTQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Qwen4-35B-A3B-FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- EXL3 de turboderp: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3
- GGUF Dynamic v3.1 de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
