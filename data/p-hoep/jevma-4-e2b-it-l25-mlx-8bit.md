# p-hoep/jevma-4-E2B-it-L25-MLX-8bit

## Resumen

Jevma-4-E2B-it-L25-MLX-8bit es una variante cuantizada a 8 bits en formato MLX del modelo de decision probabilistica Jevma-4-E2B-it-L25, desarrollado por el autor independiente p-hoep. El modelo parte de `google/gemma-4-E2B-it` (licencia Apache 2.0), al que se le ha podado la torre de vision para dejar unicamente el decodificador de texto (`Gemma4TextModel`) y se le ha anadido una cabeza de decision MLP de dos capas en float32 (`1536 -> 512 -> 10`) con enmascaramiento dinamico de logits para entre 2 y 10 opciones. No es un modelo generativo: es un clasificador de decision de un solo paso (estilo "System 1") que devuelve una distribucion calibrada sobre un conjunto de alternativas.

La propuesta de valor es la latencia y la calibracion en entornos de Apple Silicon. Con 3.303.875.865 parametros totales y un peso en disco de 3,5 GB, el modelo esta pensado para ejecutarse en Macs con chip M-series mediante la libreria MLX, alcanzando una latencia mediana de 453,1 ms en un Apple M2 con un pico de memoria GPU de 3,56 GB. Su caso de uso canonico es la toma de decisiones automatizada con probabilidades calibradas (ECE bajo) en escenarios de operaciones, triaje o enrutamiento.

El modelo es relevante ahora porque demuestra un patron de despliegue poco habitual: destilar un modelo grande de Google, recortarlo a una tarea concreta (decision entre opciones), cuantizarlo en multiples formatos (bf16, 8-bit, 6-bit, 4-bit, 3-bit, ONNX-Q4) y ofrecer una familia completa con benchmarks propios (JevBench) para cada variante. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Gemma4TextModel podado) + cabeza MLP de decision (1536 -> 512 -> 10) |
| Parametros totales | 3.303.875.865 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (esta variante); la familia incluye bf16, 6-bit, 4-bit, 3-bit y ONNX-Q4 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un decodificador transformer derivado de `google/gemma-4-E2B-it`, podado a la parte de texto (`Gemma4TextModel`) con 25 capas (variante L25, frente a las 35 capas de la variante original L35). Sobre la representacion del decodificador se monta una cabeza MLP de dos capas en float32 (`1536 -> 512 -> 10`) que proyecta el estado oculto a un maximo de 10 logits, con enmascaramiento dinamico para soportar entre 2 y 10 opciones de decision. La cuantizacion a 8 bits se aplica sobre los pesos del decodificador en formato MLX; la cabeza de decision permanece sin cuantizar para preservar la calibracion.

El entrenamiento se realizo sobre el dataset `SargeDev/jev-distill-corpus-v3`, un corpus de destilacion orientado a decisiones probabilisticas. La model card no detalla el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion no esta disponible. La innovacion tecnica principal es el diseno de "single-pass decision": en lugar de generar texto y parsearlo, el modelo produce directamente una distribucion de probabilidad sobre las opciones, lo que reduce la latencia y permite medir calibracion (ECE, Brier) de forma nativa. La variante L25 se entreno sobre el corpus completo, mientras que la L35 original uso un slice de 150k.

## Capacidades

- Clasificacion de decision probabilistica: dado un contexto y un conjunto de 2 a 10 opciones, devuelve una distribucion de probabilidad calibrada sobre ellas.
- Razonamiento probabilistico de un solo paso (estilo System 1), sin generacion autoregresiva de texto.
- Calibracion explicita: el modelo reporta ECE y Brier, y esta optimizado para minimizar el error de calibracion (ECE 0,0224 en `easy`).
- Enmascaramiento dinamico de logits para adaptarse a un numero variable de opciones (2-10).
- Soporte de tool calling / function calling: no disponible como capacidad generativa; el modelo no emite llamadas a herramientas.
- Soporte de agentes y razonamiento multi-paso: no disponible; el diseno es de un unico paso.
- Capacidades multilingues: solo ingles (`en`).
- Capacidades especiales: early-exit (etiqueta `early-exit`), optimizado para baja latencia, ejecucion en Apple Silicon via MLX, y variante WebGPU via ONNX-Q4 en la familia.
- Clasificacion de texto (`pipeline_tag: text-classification`) y decision-making.

## Casos de uso

- Triaje de incidentes en operaciones: dado un contexto de alerta (por ejemplo, CPU al 100% y pool de conexiones agotado) y un conjunto de acciones posibles (failover, reinicio, silenciar), el modelo devuelve la accion mas probable con su probabilidad calibrada. Es adecuado por su baja latencia (453 ms en M2) y su ECE bajo, que permite fijar umbrales de confianza.
- Enrutamiento de tickets o consultas: clasificar una consulta entrante entre un conjunto cerrado de departamentos o colas, usando la distribucion de probabilidad para decidir si se necesita escalado humano cuando la confianza es baja.
- Automatizacion de decisiones en pipelines de CI/CD: elegir entre acciones de remediacion (rollback, reintentar, escalar) a partir de logs o metricas, con umbrales calibrados para evitar acciones destructivas.
- Asistentes de decision en aplicaciones de escritorio para Mac: integracion en apps nativas de Apple Silicon mediante MLX, con un peso de 3,5 GB y 3,56 GB de pico de memoria GPU, apto para portatiles M2/M3.
- Sistemas de recomendacion de accion en soporte al cliente: sugerir la siguiente accion al agente entre opciones predefinidas, aprovechando la calibracion para priorizar casos inciertos.
- Clasificacion de riesgo o severidad: asignar una categoria de severidad (2-10 niveles) a un evento descrito en texto, con probabilidades calibradas para agregacion posterior.
- Despliegue en navegador (variante ONNX-Q4 de la familia): decision en cliente sin backend, usando WebGPU en Chrome/Edge/Safari, con 209 ms de latencia en CUDA como referencia.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente), sobre JevBench Public (231 tareas: 48 `easy`, 72 `original`, 111 `hard`), con 0 fallos y 100% de validez estricta de esquema:

| Dataset | Accuracy | ECE | Otras metricas |
|---|---|---|---|
| JevBench Public (easy, 48 tareas) | 1,0 (100%) | 0,0224 | Brier 0,0080 |
| JevBench Public (original, 72 tareas) | 0,8056 (80,56%) | 0,0444 | Paraphrase 83,3% |
| JevBench Public (hard, 111 tareas) | 0,4144 (41,44%) | no disponible | Brier 0,7861 |

Comparativa dentro de la familia L25 (datos del autor):

| Variante / Hardware | Disco (GB) | easy Acc | easy ECE | original Acc | original ECE | hard Acc | original p50 (ms) |
|---|---|---|---|---|---|---|---|
| L25 bf16 (RTX 5090) | 6,19 | 100,00% | 0,0221 | 80,56% | 0,0428 | 44,14% | 18,1 |
| L25-MLX-4bit (M2) | 1,76 | 100,00% | 0,0423 | 80,56% | 0,0723 | 44,14% | 301,7 |
| L25-ONNX-Q4 (WebGPU/ORT) | 1,96 | 100,00% | 0,0413 | 79,17% | 0,0463 | 42,34% | 209,0 (CUDA) |
| L25-MLX-6bit (M2) | 2,53 | 100,00% | 0,0220 | 80,56% | 0,0596 | 41,44% | 320,5 |
| L25-MLX-8bit (M2) | 3,30 | 100,00% | 0,0224 | 80,56% | 0,0444 | 41,44% | 453,1 |
| L25-MLX-3bit (M2) | 1,38 | 97,92% | 0,1598 | 72,22% | 0,1888 | 36,04% | 284,5 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks genericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 3,56 GB de pico de memoria GPU en Apple M2 para esta variante 8-bit; peso en disco de 3,30 GB.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) mediante MLX; la variante bf16 de la familia reporta 18,1 ms p50 en una RTX 5090.
- Cabe en GPU de consumo: si, en cualquier Mac con chip M-series con al menos 8 GB de memoria unificada; la variante 4-bit (1,76 GB) es la recomendada por el autor para Apple Silicon.
- Opciones de despliegue: MLX / mlx-lm (libreria `mlx`, paquete `jevmma_mlx`), ONNX Runtime y WebGPU para la variante ONNX-Q4; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: p50 de 453,1 ms en Apple M2 para la variante 8-bit; 301,7 ms para 4-bit y 320,5 ms para 6-bit en el mismo hardware. No se reporta throughput (peticiones por segundo).

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma categoria (clasificadores de decision probabilisticos derivados de Gemma) en la informacion proporcionada. La comparacion mas directa es dentro de la propia familia Jevma:

| Variante | Parametros | Disco (GB) | Contexto | original Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| jevma-4-E2B-it-L25-MLX-8bit | 3.303.875.865 | 3,30 | no disponible | 80,56% | apache-2.0 | Hugging Face (MLX) |
| jevma-4-E2B-it-L25 (bf16) | no disponible | 6,19 | no disponible | 80,56% | apache-2.0 | Hugging Face (CUDA) |
| jevma-4-E2B-it-L25-MLX-4bit | no disponible | 1,76 | no disponible | 80,56% | apache-2.0 | Hugging Face (MLX) |
| jevma-4-E2B-it-L25-ONNX-Q4 | no disponible | 1,96 | no disponible | 79,17% | apache-2.0 | Hugging Face (ONNX/WebGPU) |

## Limitaciones y advertencias

- Solo ingles: el modelo declara `en` como unico idioma; el rendimiento en castellano u otros idiomas no esta evaluado y probablemente sea deficiente.
- No es un modelo generativo: no produce texto libre, solo una distribucion sobre opciones predefinidas (2-10). No sirve para chat, resumen, codigo ni generacion.
- Riesgo de alucinacion: al ser un clasificador, el riesgo se manifiesta como sobreconfianza en opciones incorrectas; la calibracion reportada (ECE 0,0444 en `original`) mitiga pero no elimina este riesgo.
- Rendimiento bajo en tareas dificiles: 41,44% de accuracy en JevBench `hard`, lo que limita su uso en escenarios complejos.
- Sesgos: no se documentan sesgos conocidos en la model card; al derivar de Gemma, puede heredar sesgos del modelo base, no evaluados.
- Limitaciones de contexto: la longitud de contexto no esta disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `google/gemma-4-E2B-it`.
- Caveat de produccion: los benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false`); ademas, la cuantizacion a 8 bits degrada ligeramente la calibracion frente a bf16 (ECE 0,0444 vs 0,0428 en `original`) y el accuracy en `hard` (41,44% vs 44,14%).
- Dependencia de hardware: la variante MLX solo se ejecuta en Apple Silicon; para otros entornos hay que usar las variantes CUDA u ONNX de la familia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-MLX-8bit
- Modelo base (bf16): https://huggingface.co/p-hoep/jevma-4-E2B-it-L25
- Modelo original L35: https://huggingface.co/p-hoep/jevma-4-E2B-it
- Variante MLX-4bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-MLX-4bit
- Variante MLX-6bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-MLX-6bit
- Variante MLX-3bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-MLX-3bit
- Variante ONNX-Q4: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-ONNX-Q4
- Modelo base de Google: https://huggingface.co/google/gemma-4-E2B-it
- Demo en vivo (HF Space): https://huggingface.co/spaces/p-hoep/jevma-playground
- Demo en vivo (Cloudflare): https://jevma-playground.pages.dev
- Repositorio GitHub: https://github.com/P-Hoep/Jevmma-2b
- Todos los modelos Jevma: https://huggingface.co/p-hoep
- Benchmark JevBench: https://github.com/fstandhartinger/jevbench
- Dataset de destilacion: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
