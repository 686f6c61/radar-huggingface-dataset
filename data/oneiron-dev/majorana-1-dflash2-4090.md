# oneiron-dev/Majorana-1-DFlash2-4090

## Resumen

Majorana-1-DFlash2-4090 es un runtime de inferencia, no un modelo de pesos: un repositorio que empaqueta un motor propio en Triton y CUDA Graphs estáticos para ejecutar decodificación especulativa sobre un modelo MoE con bucles (looped transformer) en una única GPU de consumo RTX 4090. Lo publica el desarrollador oneiron-dev bajo licencia Apache-2.0 y combina dos checkpoints descargados aparte: el modelo objetivo SyzygyResearch/Majorana-1 (Inkling-2-Mini con cuantización trellis de 1,716 bits por peso) y el borrador especulativo de cinco capas incoai/Inkling-2-Mini-DFlash2.

El problema que resuelve es concreto: el checkpoint original de Majorana-1 llega comprimido con tablas trellis de 16 bits y obligaba a descomprimirlo a pesos densos antes de servirlo. Este runtime decodifica esas tablas al vuelo dentro de kernels Triton fusionados (Gate+Up Hadamard, SwiGLU softcap y verificación agrupada con tensor cores en bloques de ocho tokens), envuelve tanto el modelo objetivo como el borrador en CUDA Graphs estáticos y ejecuta el MoE de tres pasadas sin descompresión densa previa.

La relevancia es práctica: demuestra que un MoE con bucles y decodificación especulativa puede correr en una GPU consumer con un pico de VRAM de entre 8,75 y 10,17 GiB y alcanzar hasta 61,90 tok/s en decodificación, con una aceleración de 1,867x frente a la generación autorregresiva equivalente. El repositorio no incluye pesos; el CLI los descarga de Hugging Face en la primera ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer MoE (Inkling-2-Mini) con cuantizacion trellis; runtime Triton + CUDA Graphs estaticos |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 2048 tokens por defecto (fijado por `--max-seq-len`) |
| Tipos de cuantizacion | trellis-coded de 1,716 bits por peso (MoE); no-experto en BF16 o FP8 W8A16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors descargados de los checkpoints base; el repositorio no contiene pesos |

## Arquitectura y entrenamiento

El modelo objetivo es un transformer con bucles (looped transformer) de tipo MoE: la misma pila de capas se aplica tres veces (three-pass looping fijo), lo que multiplica la profundidad efectiva sin aumentar el número de parámetros. Majorana-1 es una variante de Inkling-2-Mini comprimida con cuantización trellis a 1,716 bpw, un esquema que empaqueta los pesos en tablas de 16 bits y requiere decodificación para usarse. El borrador especulativo DFlash-2 es un modelo de cinco capas que propone tokens candidatos, verificados en bloque por el modelo objetivo.

El runtime aporta la innovación técnica principal: decodificación de las tablas trellis dentro de kernels Triton fusionados (Hadamard en Gate+Up, softcap en SwiGLU y verificación agrupada con tensor cores sobre bloques de ocho tokens), CUDA Graphs estáticos para eliminar el overhead de lanzamiento de kernels y dos modos de precisión para las capas no-expertas (BF16 o FP8 W8A16). No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto autorregresiva con decodificación especulativa (DFlash-2, K7, factor de aceptación medio tau de 4,502 a 4,645).
- Razonamiento matemático: evaluado en GSM8K con precisión de 0,9219 (BF16) y 0,9062 (FP8).
- Razonamiento de sentido común: ARC-Challenge con precisión de 0,8750 en ambos niveles.
- Inferencia en una sola GPU consumer con soporte Triton.
- Modo comparativo autorregresivo vs especulativo (`--compare-ar`) para validar aceleraciones.
- Dos niveles de precisión seleccionables (`--non-expert-mode bf16` o `fp8`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo en la información disponible.

## Casos de uso

- Evaluación de decodificación especulativa en hardware consumer: el runtime permite medir la aceleración real (1,749x en BF16, 1,867x en FP8) frente a generación autorregresiva sobre la misma RTX 4090, útil para investigar drafters y verificadores.
- Investigación sobre cuantización trellis: al decodificar las tablas al vuelo sin descompresión densa, sirve para estudiar el impacto de 1,716 bpw en precisión (GSM8K 0,9219 vs 0,8906 en autorregresivo BF16) y en uso de VRAM.
- Despliegue interactivo de un solo usuario: con batch size uno y pico de 8,75 GiB en FP8, encaja en estaciones de trabajo con una RTX 4090 para asistentes de código o chat de baja concurrencia.
- Prototipado de MoE con bucles: el three-pass looping fijo permite experimentar con profundidad efectiva sin reentrenar, comparando precisión en GSM8K y ARC-Challenge entre configuraciones.
- Benchmarking de kernels Triton: los kernels fusionados (Hadamard, SwiGLU softcap, verificación agrupada) sirven como referencia para optimizar MoE en GPUs de consumo con CUDA Graphs.
- Validación de pipelines de decodificación especulativa: el modo `--compare-ar` facilita comparar salidas y detectar diferencias de redacción por empates de logits cercanos sin degradar la precisión retenida.
- Reproducción de resultados held-out: los 96 prompts sellados (`majorana_inkling_heldout_v1.jsonl`) permiten replicar las cifras publicadas en la run `LP-086d-majorana-dflash2-release`.

## Benchmarks y rendimiento

Resultados held-out en una RTX 4090, 96 prompts (64 GSM8K hasta 256 tokens generados y 32 ARC-Challenge con tres pasadas de bucle), batch size uno, decodificación greedy:

| Nivel | Metodo | Decode tok/s | E2E tok/s | Aceleracion vs AR del nivel | Aceleracion vs AR base | Tau medio | GSM8K | ARC | VRAM pico |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 no-experto + MoE trellis | Autorregresivo | 33,15 | 29,51 | 1,000x | 1,000x | - | 0,8906 | 0,8750 | 9,19 GiB |
| BF16 no-experto + MoE trellis | DFlash2 K7 | 57,97 | 47,43 | 1,749x | 1,749x | 4,502 | 0,9219 | 0,8750 | 10,17 GiB |
| FP8 W8A16 no-experto + MoE trellis | Autorregresivo | 34,53 | 30,57 | 1,000x | 1,042x | - | 0,9062 | 0,8750 | 8,27 GiB |
| FP8 W8A16 no-experto + MoE trellis | DFlash2 K7 | 61,90 | 50,02 | 1,793x | 1,867x | 4,645 | 0,9062 | 0,8750 | 8,75 GiB |

## Requisitos de hardware

- GPU: una única NVIDIA RTX 4090 (consumer); requiere soporte Triton. No se documentan otras GPU.
- VRAM pico: 8,27 GiB (FP8 autorregresivo), 8,75 GiB (FP8 con DFlash2), 9,19 GiB (BF16 autorregresivo) y 10,17 GiB (BF16 con DFlash2).
- Cabe en GPUs consumer con al menos ~11 GiB libres; no se confirman otros modelos además de la RTX 4090.
- Despliegue: script propio `fast_serve_majorana_dflash2.py` con dependencias `torch`, `triton`, `safetensors`, `tokenizers`, `huggingface_hub` y `numpy`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Contexto máximo configurable con `--max-seq-len` (por defecto 2048) mediante CUDA Graphs estáticos.
- Throughput: 57,97–61,90 tok/s en decodificación y 47,43–50,02 tok/s extremo a extremo en los niveles DFlash2; la latencia no se publica en milisegundos.

## Comparativa con modelos similares

No se dispone de comparativas con otros modelos en la información proporcionada. La única comparación interna es entre los dos niveles del propio runtime (BF16 vs FP8) y frente a la generación autorregresiva del mismo modelo, ya recogida en la tabla de benchmarks.

| Alternativa | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Majorana-1-DFlash2-4090 (BF16) | no disponible | 2048 | 57,97 tok/s decode, GSM8K 0,9219 | Apache-2.0 | Hugging Face |
| Majorana-1-DFlash2-4090 (FP8) | no disponible | 2048 | 61,90 tok/s decode, GSM8K 0,9062 | Apache-2.0 | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Diseñado para inferencia interactiva con batch size uno en una sola GPU NVIDIA con Triton; no es un motor de serving multiinquilino por lotes.
- Las CUDA Graphs estáticas limitan la secuencia a `--max-seq-len` (2048 por defecto) con tres pasadas de bucle fijas.
- La verificación agrupada y la decodificación autorregresiva usan reducciones de tiles MoE distintas, por lo que empates de logits cercanos pueden producir diferencias menores de redacción sin degradar la precisión retenida.
- El repositorio no incluye pesos: depende de la descarga de SyzygyResearch/Majorana-1 e incoai/Inkling-2-Mini-DFlash2 en la primera ejecución, con la disponibilidad y licencia que tengan en el Hub (Apache-2.0 según la model card).
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación específicos; al ser un modelo de 1,716 bpw, la compresión puede afectar a tareas fuera de GSM8K y ARC-Challenge.
- Solo se validan resultados en RTX 4090; el rendimiento en otras GPU no está medido.
- Las sesiones de investigación con agentes detrás del lanzamiento se pueden licenciar por separado (contact@oneiron.dev), lo que no afecta a la licencia Apache-2.0 del código.

## Enlaces

- Repositorio: https://huggingface.co/oneiron-dev/Majorana-1-DFlash2-4090
- Modelo base objetivo: https://huggingface.co/SyzygyResearch/Majorana-1
- Borrador especulativo: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Contacto del autor: contact@oneiron.dev
