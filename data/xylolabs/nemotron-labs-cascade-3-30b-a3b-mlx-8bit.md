# Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit

## Resumen
Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit es una cuantizacion en 8 bits del modelo MoE Nemotron-Labs-Cascade-3-30B-A3B de NVIDIA Labs, publicada por Xylolabs para su ejecucion con MLX (Apple Silicon). El modelo base es un transformer de mezcla de expertos de 30.000 millones de parametros totales y 3.000 millones activos, disenado y entrenado especificamente para tareas de codigo agentico (ingenieria de software, uso de terminal, desarrollo front-end, ciberseguridad y creacion 3D). Se deriva del modelo base NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 y sigue el linaje previo Nemotron-Cascade y Cascade-2.

Esta version MLX 8-bit reduce el repositorio a 33,4 GB (frente al BF16 de referencia) con `group_size=64` y alcanza, segun los datos publicados por Xylolabs frente a la referencia PyTorch BF16, un Top-1 de concordancia del 95,23% y un KL medio de 0,0119. El repositorio fue creado el 20-12-2026 y actualizado el 28-12-2026, con 260 descargas y 0 likes. Su relevancia practica es acotada: es una cuantizacion orientada a entornos Apple (MLX) para desarrollar agentes de codigo en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), tipo `nemotron_h`; cuantizacion MLX con `group_size=64` |
| Parametros totales | 30B (etiqueta del nombre; recuento no verificado) |
| Parametros activos | 3B (etiqueta del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (esta version); la familia Xylolabs ofrece tambien 3-bit, 4-bit y 6-bit en MLX |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento
El modelo base Nemotron-Labs-Cascade-3-30B-A3B es un Mixture-of-Experts de 30B totales con 3B activos. Segun la model card, se post-entrena a partir de NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 —el mismo modelo base que Nemotron-Cascade 2— y utiliza Cascade RL junto con destilacion on-policy multidominio (MOPD). El entrenamiento se escalo con cerca de 1 millon de entornos y tareas repartidas entre ingenieria de software (SWE), uso de terminal, programacion front-end, ciberseguridad y creacion 3D.

La model card no detalla la longitud de contexto del modelo, el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron RLHF o DPO mas alla de Cascade RL. Tampoco se especifican innovaciones adicionales como decodificacion especulativa o atencion lineal.

La cuantizacion la realiza Xylolabs con MLX para el formato `nemotron_h`, con `group_size=64`, y se evalua frente a la referencia PyTorch BF16 en los splits Wiki, Chat y Held-out, comparandose con 8 builds MLX de la comunidad segun la documentacion del repositorio.

## Capacidades
- Generacion de texto conversacional (`text-generation`, `conversational`).
- Codigo agentico: resolucion de incidencias en repositorios (SWE Verified se situa en 75,7 segun la tabla oficial), uso de terminal, desarrollo front-end.
- Ciberseguridad y creacion 3D, segun los dominios de entorno usados durante el entrenamiento.
- Capacidad multilingue de codigo: el benchmark SWE Multilingual es evaluado en el informe del modelo; no hay lista de idiomas naturales confirmada.
- Razonamiento cientifico: la model card muestra GPQA-Diamond en su figura comparativa.
- Soporte de tool calling, function calling, uso de agentes y razonamiento multi-paso: no confirmado de forma explicita en la informacion disponible, aunque las tareas de uso de terminal y SWE implican interaccion con herramientas.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso
- Desarrollo de agentes de codigo en local sobre macOS: el modelo puede resolver tareas en entornos de terminal y repositorios mediante MLX. Su licencia abierta y el consumo reducido de memoria (activa 3B de parametros) permiten rizar un asistente de codigo agentico sin depender de la nube.
- Correccion de bugs y revision de PRs: en un flujo de SWE, el modelo puede recibir el contexto de un repositorio y proponer parches; su desempeño en SWE Verified (75,7) lo hace adecuado para asistencia automatizada en pipelines de integracion continua.
- Generacion de interfaces front-end: la especializacion en desarrollo front-end del modelo lo hace util para producir componentes HTML/CSS/JS a partir de descripciones; en un Mac se ejecutaria con `mlx_lm.generate`.
- Prototipado de tareas de ciberseguridad: al haber sido entrenado en entornos de ciberseguridad, puede apoyar laboratorios de analisis de vulnerabilidades o scripts de auditoria dentro de entornos controlados.
- Creacion asistida de activos 3D: la model card menciona creacion 3D como dominio entrenado; puede usarse para generar descripciones o scripts de modelado.
- Evaluacion de alternativas cuantizadas: para investigadores que comparan degradacion de precision en MLX, esta build 8-bit (Top-1 95,23%) sirve de referencia frente a las versiones 3-bit, 4-bit y 6-bit de la misma familia.
- Razonamiento cientifico y preguntas de dominio: el modelo aparece comparado en GPQA-Diamond, por lo que puede usarse en cuestionarios tecnicos de nivel avanzado dentro de un entorno conversacional.

## Benchmarks y rendimiento
La model card incluye una tabla comparativa parcial (del informe de NVIDIA) en la que se presentan resultados de benchmarks de codigo agentico. Los valores mostrados son los siguientes:

| Benchmark | Qwen3.6 35B-A3B | Qwen3.8 27B | Muse Glimmer-30B | Inkling2 Mini 26B-A5B (loop) | Qwen4 35B-A3B | Nemotron-Labs-Cascade-3-30B-A3B |
|---|---:|---:|---:|---:|---:|---:|
| SWE Verified | 73.4 | — | 76.0 | 79.2 | — | 75.7 |
| SWE Multilingual | 67.2 | — | 66.9 | 73.7 | — | no disponible |

Un guion indica puntuacion no disponible u omitida en el informe oficial. La informacion disponible no incluye resultados de MMLU, HumanEval, GSM8K ni otros benchmarks para el modelo base.

Para la version cuantizada MLX 8-bit, Xylolabs publica metricas de concordancia frente a la referencia BF16:

| Cuantizacion | Tamano (GB) | KL medio | Top-1 |
|---|---:|---:|---:|
| Xylolabs MLX 3-bit | 15.20 | 0.1063 | 85.76% |
| Xylolabs MLX 4-bit | 17.76 | 0.0531 | 89.83% |
| Xylolabs MLX 6-bit | 26.18 | 0.0196 | 93.90% |
| Xylolabs MLX 8-bit | 33.38 | 0.0119 | 95.23% |

## Requisitos de hardware
- VRAM/memoria unificada estimada: el repositorio ocupa 33,4 GB en disco; para cargar los pesos 8-bit en MLX se necesita memoria unificada en torno a esa cifra mas el espacio de contexto y activaciones (no cuantificado en la informacion disponible).
- Hardware objetivo: la libreria `mlx` esta orientada a Apple Silicon (familias M). Ejecucion en GPU NVIDIA/AMD no esta soportada por esta build.
- ¿Cabe en GPU de consumo: no en GPUs NVIDIA por la libreria (MLX); en Apple Silicon, configuraciones con 48 GB o 64 GB de memoria unificada son las plausibles para la version 8-bit, aunque el autor no publica requisitos minimos.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`), segun la guia "Slowstart for humans" y la guia del Model Zoo de Xylolabs. No se reportan soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
Segun la tabla comparativa de la model card (solo para SWE Verified y SWE Multilingual):

| Modelo | Parametros | Licencia | Disponibilidad | SWE Verified |
|---|---:|---|---|---:|
| Nemotron-Labs-Cascade-3-30B-A3B | 30B totales / 3B activos | OpenMDW-1.1 | Hugging Face (esta build MLX 8-bit de Xylolabs) | 75.7 |
| Qwen3.6 35B-A3B | 35B / 3B activos | no disponible | no disponible | 73.4 |
| Muse Glimmer-30B | 30B | no disponible | no disponible | 76.0 |
| Inkling2 Mini 26B-A5B (loop) | 26B / 5B activos | no disponible | no disponible | 79.2 |

Para longitud de contexto, idiomas y rendimiento general (MMLU, HumanEval, etc.) no hay datos que permitan una comparativa completa.

## Limitaciones y advertencias
- Es una cuantizacion de terceros: Xylolabs, no NVIDIA, produce esta build. La licencia hereda OpenMDW-1.1 del modelo base, por lo que las condiciones de uso comercial deben verificarse en el enlace de la licencia.
- Al ser una cuantizacion 8-bit, existe degradacion frente al BF16: Top-1 del 95,23% y KL medio de 0,0119, de modo que no es equivalente numerico exacto al original.
- La degradacion se evalua solo en los splits Wiki, Chat y Held-out del autor; no hay datos de benchmarks de tareas agenticas tras cuantizacion.
- Requiere `custom_code`: el loading en MLX depende de implementacion especifica de la arquitectura `nemotron_h` en `mlx-lm`, lo que reduce la portabilidad a otros runtimes.
- No hay informacion publicada sobre sesgos, riesgos de alucinacion, idiomas naturales soportados ni longitud de contexto; estos datos quedan como no disponibles y suponen un riesgo para despliegues en produccion.
- El recuento de parametros (30B/3B) procede de la etiqueta del repositorio y no esta verificado; no debe usarse para inferir consumo de VRAM.
- El numero de descargas (260) y de likes (0) en el momento de la consulta es bajo para un modelo de este tamano, lo que sugiere poca validacion comunitaria.

## Enlaces
- [Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit en Hugging Face](https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit)
- [Modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B)
- [NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16)
- [Blog de NVIDIA Labs sobre Nemotron Cascade 3](https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/)
- [Coleccion Nemotron-Cascade en Hugging Face](https://huggingface.co/collections/nvidia/nemotron-cascade)
- [Coleccion Nemotron-Cascade-2](https://huggingface.co/collections/nvidia/nemotron-cascade-2)
- [Licencia OpenMDW 1.1](https://openmdw.ai/license/1-1/)
- [Guia de ejecucion en el Model Zoo de Xylolabs](https://modelzoo.xylolabs.com/m/nemotron-labs-cascade-3-30b-a3b-mlx-8bit/)
- [Repositorio ml-explore/mlx-lm](https://github.com/ml-explore/mlx-lm)
- [BENCHMARKS.md del repositorio](https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit/blob/main/BENCHMARKS.md)
- [Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-3bit](https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-3bit)
- [Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit](https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit)
- [Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-6bit](https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-6bit)
- [Repositorio tensix-bfp-gptq de Xylolabs](https://github.com/XylolabsInc/tensix-bfp-gptq)
