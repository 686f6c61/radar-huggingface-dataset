# Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-NVFP4

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-NVFP4 es una version cuantizada en formato NVFP4 del modelo Nemotron-Labs-Cascade-3-30B-A3B de NVIDIA, un Mixture-of-Experts (MoE) abierto de 30.000 millones de parametros totales con 3.000 millones de parametros activos. La cuantizacion la ha realizado Xylolabs partiendo de la revision `69f8b672dd15` del modelo base, empleando el formato ModelOpt NVFP4 (`group_size=16`, con `input_scale` calibrado). El objetivo es reducir el tamano de los pesos y la huella de memoria hasta aproximadamente 21 GB sin degradar de forma apreciable la fidelidad respecto al modelo BF16.

El modelo base esta disenado especificamente para tareas de programacion agentica: se ha entrenado con Cascade RL y destilacion on-policy multidisciplinar (MOPD) sobre casi un millon de entornos y tareas que cubren ingenieria de software, uso de terminal, desarrollo front-end, ciberseguridad y creacion 3D. Es relevante ahora porque ofrece un rendimiento competitivo frente a modelos de tamano similar (Qwen3.6, Qwen3.8, Muse Glimmer-30B) en benchmarks de programacion agentica, y esta disponible con pesos abiertos bajo licencia OpenMDW 1.1, lo que facilita su despliegue en produccion con vLLM sobre hardware compatible con NVFP4.

La version NVFP4 mantiene las capas Mamba-2, atencion, experto compartido, embedding y salida en BF16, y cuantiza exclusivamente las 5.888 matrices de expertos MoE enrutadas, un enfoque selectivo que preserva la calidad del modelo mientras reduce el coste de almacenamiento e inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) híbrida con capas Mamba-2 y atencion (`nemotron_h`) |
| Parametros totales | 30B (30.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (ModelOpt, `group_size=16`, `input_scale` calibrado); precision mixta: expertos MoE enrutados en NVFP4 W4A16/W4A4, resto de capas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (`openmdw-1.1`) |
| Formato de pesos | safetensors (repo de 21,0 GB; 20,93 GB de pesos NVFP4) |

## Arquitectura y entrenamiento

El modelo base Nemotron-Labs-Cascade-3-30B-A3B combina un Mixture-of-Experts con 30B parametros totales y 3B activos por token, e integra en su arquitectura capas Mamba-2 junto con capas de atencion (arquitectura `nemotron_h`). Se post-entrena a partir de `NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16`, el mismo modelo base que Nemotron-Cascade 2. El entrenamiento posterior emplea Cascade RL y destilacion on-policy multidisciplinar (MOPD), con escalado masivo de entornos de tarea para programacion agentica (cerca de un millon de entornos que cubren SWE, uso de terminal, front-end, ciberseguridad y 3D).

La cuantizacion realizada por Xylolabs aplica NVFP4 especificamente a las 5.888 matrices de los expertos MoE enrutados, utilizando calibracion basada en Hessian. El resto de componentes criticos (Mamba-2, atencion, experto compartido, embeddings y capa de salida) permanecen en BF16. Se ofrecen dos modos de evaluacion: NVFP4 W4A16 (pesos en 4 bits con activaciones efectivas de 16 bits) y NVFP4 W4A4 (tanto pesos como activaciones en 4 bits).

## Capacidades

- Generacion de texto y razonamiento general.
- Programacion y resolucion de tareas de ingenieria de software (SWE) de extremo a extremo.
- Programacion agentica multi-paso, incluyendo uso de terminal y entornos interactivos.
- Desarrollo front-end y generacion de codigo en contextos de aplicacion completos.
- Tareas de ciberseguridad y creacion 3D dentro del dominio de entrenamiento.
- Razonamiento matematico y cientifico (evaluado en GPQA-Diamond).
- Capacidad multilingue parcial (evaluada en SWE Multilingual).
- No se dispone de datos sobre soporte explicito de tool calling/function calling ni sobre modo de razonamiento (thinking mode) en la informacion proporcionada.
- Licencia OpenMDW 1.1 para uso comercial abierto.

## Casos de uso

- **Agentes de reparacion de bugs (SWE agents):** el modelo puntua 75,7 en SWE Verified y 59,4 en SWE Pro V1, lo que lo hace adecuado para integrarse en pipelines que reciben una issue del repositorio y generan un parche validable, automatizando tareas repetitivas de mantenimiento en CI/CD.
- **Programacion agentica con herramientas:** dado su entrenamiento en uso de terminal y entornos interactivos, puede orquestar un agente que ejecute comandos, inspeccione el sistema de archivos y complete tareas de configuracion o despliegue multi-paso.
- **Generacion front-end automatizada:** su dominio incluye desarrollo front-end, por lo que puede asistir en la generacion de componentes y vistas completas a partir de descripciones en lenguaje natural.
- **Asistencia de ciberseguridad defensiva automatizada:** el modelo se ha entrenado en tareas de ciberseguridad; puede usarse para analisis de codigo, reproduccion de vulnerabilidades o generacion de parches dentro de flujos supervisados.
- **Copiloto de codigo en lenguajes multiples:** dada su evaluacion en SWE Multilingual (73,1), resulta util para entornos poliglotas donde se requiere asistencia en varios lenguajes de programacion.
- **Razonamiento cientifico y tecnico:** su rendimiento en GPQA-Diamond permite su uso en asistencia a preguntas de posgrado en ciencias, con supervisión humana por el riesgo de alucinacion.
- **Despliegue con reduccion de memoria en infraestructura NVFP4:** la cuantizacion a ~21 GB facilita servir el modelo en GPUs de gama alta con menor huella que la variante BF16, usando vLLM con `--quantization modelopt_fp4`.

## Benchmarks y rendimiento

Resultados publicados del modelo base Nemotron-Labs-Cascade-3-30B-A3B comparado con modelos de tamano similar (extraidos de la model card del autor):

| Benchmark | Qwen3.6 35B-A3B | Qwen3.8 27B | Muse Glimmer-30B | Inkling2 Mini 26B-A5B (loop) | Qwen4 35B-A3B | Nemotron-Labs-Cascade-3-30B-A3B |
|---|---|---|---|---|---|---|
| SWE Verified | 73,4 | — | 76,0 | 79,2 | — | 75,7 |
| SWE Multilingual | 67,2 | — | 66,9 | 73,7 | — | 73,1 |
| SWE Pro V1 | 49,5 | 61,7 | 51,2 | — | — | 59,4 |
| SWE Pro V2 | — | — | — | — | — | 95,3 |

Resultados de la cuantizacion NVFP4 (Xylolabs):

| Modo de evaluacion | Tamano (GB) | Mean KL | Top-1 | ans7 |
|---|---|---|---|---|
| NVFP4 W4A16 | 20,93 | 0,0479 | 90,30 % | 7/7 |
| NVFP4 W4A4 | 20,93 | 0,1213 | 84,76 % | 6/7 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- **VRAM para inferencia:** el repo pesa 21,0 GB (20,93 GB de pesos NVFP4). Se necesita adicionalmente memoria para KV cache y activaciones; el valor exacto depende de la longitud de contexto (no disponible). Estimar en torno a 24 GB o mas en placas de 24 GB en configuraciones conservadoras.
- **GPU recomendadas:** GPUs NVIDIA con soporte NVFP4 (arquitecturas recientes de datacenter como Blackwell); no se proporcionan datos de compatibilidad explicita con A100, H100 ni RTX 4090 en la informacion disponible.
- **Cabe en consumer GPU:** no disponible (no se confirma compatibilidad con RTX 4090 ni similares en la informacion proporcionada).
- **Opciones de despliegue:** vLLM con `--quantization modelopt_fp4 --trust-remote-code` (comando proporcionado en la model card). Otras opciones (llama.cpp, Ollama, TGI) no estan confirmadas.
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE Verified | SWE Pro V1 | Licencia |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (NVFP4) | 30B totales / 3B activos | no disponible | 75,7 | 59,4 | OpenMDW 1.1 |
| Qwen3.6 35B-A3B | 35B totales / 3B activos | no disponible | 73,4 | 49,5 | no disponible |
| Qwen3.8 27B | 27B | no disponible | — | 61,7 | no disponible |
| Muse Glimmer-30B | 30B | no disponible | 76,0 | 51,2 | no disponible |
| Inkling2 Mini 26B-A5B (loop) | 26B totales / 5B activos | no disponible | 79,2 | — | no disponible |

El modelo destaca en SWE Multilingual (73,1) y SWE Pro V1 (59,4), siendo superado por Inkling2 Mini en SWE Verified (79,2 frente a 75,7). La disponibilidad de pesos abiertos y licencia OpenMDW 1.1 es un diferencial frente a las alternativas, cuyas licencias no estan detalladas en la informacion proporcionada.

## Limitaciones y advertencias

- **Sesgos conocidos:** no hay informacion proporcionada sobre sesgos.
- **Riesgo de alucinacion:** como todo modelo de generacion de texto, puede producir codigo o explicaciones incorrectas; en tareas agenticas conviene validar resultados en entornos aislados.
- **Degradacion por cuantizacion:** el modo NVFP4 W4A4 reduce la fidelidad (Top-1 del 84,76 % frente al 90,30 % en W4A16); para tareas sensibles a la precision se recomienda W4A16 o el modelo BF16 original.
- **Idiomas soportados:** no disponibles; no se confirma cobertura completa de idiomas fuera del ingles.
- **Contexto:** la longitud de contexto no esta especificada y limita el aprovechamiento en tareas de repositorios grandes.
- **Dependencias de despliegue:** requiere vLLM con soporte `modelopt_fp4` y `--trust-remote-code`; la compatibilidad con otros motores de inferencia no esta confirmada.
- **Licencia:** OpenMDW 1.1 (enlazada en `https://openmdw.ai/license/1-1/`); conviene revisar sus terminos exactos antes de uso comercial.
- **Parametros y VRAM:** el recuento de parametros del repo es de alcance limitado; el tamano de pesos y la VRAM deben inferirse del peso real del repo (21,0 GB) y no del recuento de parametros.
- **Estado del modelo:** creado el 2026-12-20 y actualizado el 2026-12-24, con 476 descargas y 2 likes; es un modelo muy reciente con poca traccion todavia.

## Enlaces

- Hugging Face (modelo cuantizado): https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-NVFP4
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Modelo base de la familia: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16
- Coleccion Nemotron-Cascade: https://huggingface.co/collections/nvidia/nemotron-cascade
- Coleccion Nemotron-Cascade 2: https://huggingface.co/collections/nvidia/nemotron-cascade-2
- Blog de NVIDIA: https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Metricas detalladas: BENCHMARKS.md y accuracy-by-size.csv (referenciados en la model card, accesibles desde el repo de Hugging Face)
