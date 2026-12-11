# SkootrAI/Nanbeige4.3-3B-premix

## Resumen

Nanbeige4.3-3B-premix es una cuantizacion mixta no oficial del modelo Nanbeige4.3-3B, empaquetada por Skootr en el formato de pesos propietario `.2sw` para su motor de inferencia 2stroke. No se trata de un modelo nuevo ni de un fine-tune: es una redistribucion comprimida del checkpoint original de Nanbeige (3.000 millones de parametros, licencia Apache 2.0) junto con su drafter especulativo DFlash2, reduciendo el peso combinado de 9,99 GB en BF16 a 4,67 GB.

El paquete emplea cuantizacion de 6 bits con grupos de 128 para las capas del transformer (que el autor describe como "looped", 22 capas fisicas con 2 loops), 8 bits para la cabeza de salida, BF16 para embeddings y layer norms, y NVFP4 combinado con q8 para el drafter especulativo de 5 capas. La innovacion principal no esta en el modelo base sino en el formato de empaquetado y en el motor 2stroke, que integra decodificacion especulativa, cache KV de 4 bits (`turbo4`) y offload de memoria.

Su relevancia practica es acotada pero clara: permite ejecutar un modelo de 3B con decodificacion especulativa en hardware muy diverso, desde una GPU Blackwell de 96 GB hasta un Apple A18 Pro con 8 GB de memoria unificada, con una degradacion de perplejidad medida de solo +1,38% respecto al BF16 original en una evaluacion de 32.736 tokens. La contrapartida es que solo funciona con el motor 2stroke, no es compatible con GGUF, safetensors, MLX ni con los runners habituales (llama.cpp, vLLM, Ollama, TGI).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas "looped" (22 capas fisicas x 2 loops) segun la model card; arquitectura base de Nanbeige4.3-3B no detallada |
| Parametros totales | 3B (heredados del modelo base Nanbeige4.3-3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: q6 group-128 (capas), q8 group-128 (lm_head), BF16 host-mapped (embeddings), BF16/FP32 (layer norms), NVFP4 + q8 + codebooks BF16 host-mapped (drafter DFlash2) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.2sw` (exclusivo del motor 2stroke); no es GGUF, safetensors ni MLX |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura transformer con capas recurrentes o "looped": la model card del paquete indica 22 capas fisicas que se ejecutan en 2 loops, lo que da una profundidad efectiva mayor sin incrementar el numero de parametros. El paquete incluye ademas un drafter especulativo DFlash2 de 5 capas, tambien proveniente de Nanbeige, que se usa para decodificacion especulativa en el motor 2stroke.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base, ya que la model card del paquete solo documenta el proceso de cuantizacion. La innovacion tecnica destacable es el propio pipeline de cuantizacion mixta: q6 con grupos de 128 en las capas del transformer, q8 en la cabeza de salida, embeddings mantenidos en BF16 mapeados en host y un drafter en NVFP4 con codebooks en BF16. El resultado son 518 tensores en un unico fichero de 4,67 GB con SHA-256 verificado (`0407323752d648174b58431ad7b832bbf151e5701499fdbefd19251af261d0fe`).

## Capacidades

- Generacion de texto: es la unica capacidad declarada explicitamente en el pipeline (`text-generation`).
- Razonamiento y codigo: la evaluacion de calidad del paquete incluye dominios de codigo y matematicas, lo que sugiere que el modelo base esta entrenado para estas tareas, aunque no se detallan capacidades especificas.
- Decodificacion especulativa: soportada de forma nativa mediante el drafter DFlash2 incluido en el paquete, activable con `--spec` en el motor 2stroke.
- Compatibilidad con API OpenAI: el servidor 2stroke expone un endpoint `/v1` compatible con clientes OpenAI, lo que permite integracion con herramientas existentes.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas no esta relleno en la model card.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware de gama alta con maxima velocidad: en una NVIDIA RTX PRO 6000 Blackwell (96 GB) el motor alcanza 8.152 tok/s en prefill de 512 tokens y 200,9 tok/s en decodificacion plana, lo que lo hace adecuado para servir generacion de texto interactiva a baja latencia.
- Inferencia en estaciones de trabajo AMD: en una Radeon AI PRO R9700 (32 GB) se obtienen 3.863 tok/s de prefill y 74,1 tok/s de decodificacion, suficiente para prototipos y entornos de desarrollo con GPU profesionales AMD.
- Ejecucion en Apple Silicon de sobremesa: en un M1 Ultra con 64 GB unificados rinde 551 tok/s de prefill y 58,8 tok/s de decodificacion, util para entornos de desarrollo locales sin GPU dedicada.
- Despliegue en iGPU de portatiles: en AMD Strix Halo la decodificacion especulativa alcanza 45,5-61,9 tok/s, lo que permite usar el modelo en portatiles sin GPU discreta para tareas de asistencia y generacion de texto.
- Pruebas en movilidad: en un Apple A18 Pro con 8 GB unificados se obtienen 8,7 tok/s en decodificacion plana y 11,0-13,8 tok/s con especulacion, adecuado para demos y validacion de integraciones en dispositivos moviles.
- Evaluacion de cuantizacion y motores de inferencia: el paquete incluye una evaluacion comparativa contra BF16 en 32.736 tokens con divergencia KL, acuerdo top-1 y perplejidad por dominio, lo que lo convierte en un caso de estudio util para quien investigue tecnicas de cuantizacion mixta.
- Integracion via API compatible con OpenAI: sirviendo con `2stroke serve --port=8080`, cualquier cliente OpenAI puede conectarse a `http://127.0.0.1:8080/v1` con el identificador `nanbeige4.3-3b`, lo que facilita incorporarlo a pipelines existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible. La model card proporciona dos conjuntos de mediciones: rendimiento del motor y calidad de la cuantizacion frente a BF16.

Rendimiento del motor 2stroke (v2026.12.11, temperatura 0, cache KV `turbo4` de 4 bits):

| Hardware | pp512 (tok/s) | pp2048 (tok/s) | Decode plano (tok/s) | Decode especulativo (tok/s) |
|---|---:|---:|---:|---:|
| NVIDIA RTX PRO 6000 Blackwell (96 GB) | 8.152 | 9.212 | 200,9 | 187,9-227,5 |
| AMD Radeon AI PRO R9700 (32 GB) | 3.863 | 3.481 | 74,1 | 77,5-101,9 |
| Apple M1 Ultra (64 GB unificados) | 551 | 537 | 58,8 | 55,4-66,3 |
| AMD Strix Halo iGPU (unificados) | 1.610 | 1.413 | 32,0 | 45,5-61,9 |
| Apple A18 Pro (8 GB unificados) | 80,4 | 68,8 | 8,7 | 11,0-13,8 |

Calidad de la cuantizacion frente a BF16 (32.736 tokens evaluados, 32 ventanas de 1.024 tokens):

| Dominio (8.184 tok) | KL Divergence | Top-1 agree | Top-5 agree | PPL BF16 | PPL premix | dPPL |
|---|---:|---:|---:|---:|---:|---:|
| Codigo | 0,0365 | 95,71% | 99,85% | 3,5311 | 3,5520 | +0,59% |
| Matematicas | 0,0144 | 96,27% | 99,98% | 3,9919 | 4,0240 | +0,80% |
| WikiText-2 (test) | 0,0359 | 91,80% | 99,80% | 47,1156 | 48,0006 | +1,88% |
| UltraChat (test_sft) | 0,0324 | 92,91% | 99,74% | 12,1779 | 12,4504 | +2,24% |
| Global (32.736 tok) | 0,0298 | 94,17% | 99,84% | - | - | +1,38% |

## Requisitos de hardware

- VRAM estimada: 4,67 GB para el fichero completo (4,35 GiB), de los cuales 2,78 GiB son pesos del modelo objetivo (3,23 GiB con el drafter DFlash2 incluido) y 1,19 GB son embeddings y codebooks mapeados en host.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (sm_120) para maximo rendimiento; AMD Radeon AI PRO R9700 (gfx1201, 32 GB) como alternativa profesional; Apple M1 Ultra (Metal, 64 GB unificados) y AMD Strix Halo (gfx1151) para entornos integrados.
- Cabe en GPU de consumo: si, el paquete de 4,67 GB cabe en cualquier GPU con 8 GB o mas de VRAM. La model card confirma funcionamiento en Apple A18 Pro con 8 GB unificados.
- Opciones de despliegue: exclusivamente el motor 2stroke (instalacion via `curl -fsSL https://skootr.ai/2stroke.sh | bash`). No es compatible con vLLM, llama.cpp, Ollama, TGI ni MLX.
- Latencia y throughput: medidos en la tabla anterior. El prefill varia de 80,4 tok/s (A18 Pro) a 9.212 tok/s (RTX PRO 6000 Blackwell en pp2048); la decodificacion de 8,7 a 227,5 tok/s segun hardware y modo especulativo.
- Cache KV: el motor permite `turbo4` (4 bits) para reducir memoria en contexto largo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Motores compatibles |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-premix (este) | 3B | no disponible | `.2sw` | Apache 2.0 | Solo 2stroke |
| Nanbeige/Nanbeige4.3-3B (BF16) | 3B | no disponible | safetensors | Apache 2.0 | vLLM, TGI, transformers, llama.cpp (via conversion) |
| Nanbeige/Nanbeige4.3-3B-Dflash2 | 3B + drafter | no disponible | safetensors | Apache 2.0 | 2stroke y motores con soporte de especulacion |

La comparativa con alternativas de otros desarrolladores (Qwen2.5-3B, Llama-3.2-3B, Phi-3.5-mini) no esta disponible en la informacion proporcionada, ya que no se aportan datos de rendimiento del modelo base frente a terceros.

## Limitaciones y advertencias

- Compatibilidad restringida: el formato `.2sw` solo funciona con el motor 2stroke. No se puede cargar en vLLM, llama.cpp, Ollama, TGI, MLX ni en la libreria `transformers` estandar.
- Cuantizacion no oficial: Skootr no esta afiliado ni respaldado por Nanbeige ni por BOSS Zhipin. La calidad del paquete depende del proceso de cuantizacion de un tercero.
- Degradacion medible: la perplejidad aumenta un +1,38% de media frente a BF16, con mayor impacto en dominios conversacionales (UltraChat +2,24%) que en matematicas (+0,80%). El acuerdo top-1 cae al 91,80% en WikiText-2.
- Sesgos: no se documentan sesgos conocidos del modelo base ni del proceso de cuantizacion.
- Alucinacion: no se aportan datos especificos; como todo modelo de 3B, el riesgo de alucinacion es inherente y no se mitiga en este paquete.
- Idiomas: el campo de idiomas no esta relleno; no se puede confirmar el soporte multilingue del modelo base.
- Contexto: la longitud de contexto no se especifica en la model card, lo que impide planificar su uso en tareas de contexto largo.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y del motor 2stroke por separado, ya que el motor puede tener terminos propios.
- Verificacion: el paquete incluye SHA-256 y verificacion integrada (`2stroke models verify`); se recomienda validar la integridad antes de desplegar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/SkootrAI/Nanbeige4.3-3B-premix
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Modelo base con drafter: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2
- Motor de inferencia 2stroke: https://github.com/SkootrAI/2stroke
- Sitio del autor: https://skootr.ai
- Script de instalacion: https://skootr.ai/2stroke.sh
