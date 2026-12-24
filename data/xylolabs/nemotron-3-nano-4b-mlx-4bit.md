# Xylolabs/Nemotron-3-Nano-4B-MLX-4bit

## Resumen

Nemotron-3-Nano-4B-MLX-4bit es una cuantización a 4 bits en formato MLX del modelo NVIDIA-Nemotron-3-Nano-4B-BF16, desarrollado originalmente por NVIDIA y convertido por el usuario Xylolabs. El artefacto publicado ocupa 2,24 GB y está pensado para inferencia local en hardware Apple Silicon mediante la librería `mlx-lm`, lo que lo convierte en una opción práctica para ejecutar un modelo de 4.000 millones de parámetros en equipos de consumo con memoria unificada.

El modelo base emplea la arquitectura `nemotron_h`, una arquitectura híbrida propia de NVIDIA cuya configuración se distribuye como código personalizado (`configuration_nemotron_h.py` y `modeling_nemotron_h.py`), por lo que requiere confiar en código remoto o descargar esos ficheros. La cuantización utiliza técnicas OBS/GPTQ y mantiene una fidelidad alta frente a la referencia BF16: el KL en WikiText-2 es de 0,019778 y la coincidencia top-1 media ronda el 92,65-93,30 %.

Su relevancia actual reside en la combinación de tamaño reducido, licencia abierta de NVIDIA y compatibilidad con el stack MLX, que permite desplegar generación de texto conversacional en macOS sin GPU dedicada. No obstante, al ser una conversión de terceros con solo 236 descargas y 0 likes, debe evaluarse con cautela antes de llevarla a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h (código personalizado, `modeling_nemotron_h.py`); el modelo base es NVIDIA-Nemotron-3-Nano-4B-BF16 |
| Parametros totales | 4B (según el nombre del modelo base; recuento sin verificar en el repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (OBS/GPTQ), pesos MLX; el autor publica también variantes de 6-bit y 8-bit |
| Idiomas soportados | no disponible (la model card no los detalla) |
| Licencia | NVIDIA Nemotron Open Model License (`license: other`); el código `configuration_nemotron_h.py` y `modeling_nemotron_h.py` es Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (`library_name: mlx`) |
| Tamano del repo | 2,3 GB (pesos cuantizados: 2,24 GB) |
| Fecha de creacion | 2026-12-07 |
| Ultima actualizacion | 2026-12-23 |
| Descargas / likes | 236 / 0 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `nemotron_h` definida por NVIDIA en el modelo base `nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16`. Esta arquitectura se distribuye como código personalizado junto a los pesos, con dos ficheros principales (`configuration_nemotron_h.py` y `modeling_nemotron_h.py`) bajo licencia Apache-2.0, lo que obliga a ejecutar el modelo con `trust_remote_code` o con una versión de `mlx-lm` que incluya el soporte correspondiente. La documentación disponible no detalla si la arquitectura es transformer denso, MoE o híbrida con capas SSM, ni la longitud de contexto nativa.

El entrenamiento del modelo original corresponde a NVIDIA y no se describe en esta ficha, ya que la model card de la conversión únicamente remite a la ficha upstream. Lo que sí documenta el autor es el proceso de cuantización: conversión de los pesos BF16 (commit `dfaf35de`) a MLX y cuantización a 4 bits mediante OBS/GPTQ, con evaluación frente a la referencia BF16 en tres conjuntos (WikiText-2, Chat y Held-out) medidos con divergencia KL y coincidencia top-1. El resultado es una pérdida de fidelidad moderada pero acotada (KL de 0,019778 en WikiText-2 y top-1 del 92,65 %), claramente inferior a la de las variantes 6-bit y 8-bit del mismo autor.

## Capacidades

- Generación de texto conversacional: la pipeline declarada es `text-generation` con tag `conversational`.
- Razonamiento y diálogo multi-turno: el modelo base está orientado a tareas de chat, aunque la longitud de contexto no está documentada en esta conversión.
- Ejecución nativa en Apple Silicon mediante MLX (`mlx_lm.generate`), sin necesidad de CUDA.
- Cuantización de bajo peso (4-bit) que permite cargar el modelo en memoria unificada de equipos Mac.
- Soporte de tool calling y agentes: no disponible (no se documenta en la ficha ni en la model card).
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio, modo de razonamiento con etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Asistentes locales en macOS: el modelo puede ejecutarse íntegramente en un Mac con Apple Silicon usando `mlx_lm`, sin enviar datos a la nube, lo que resulta adecuado para aplicaciones de productividad con requisitos de privacidad.
- Prototipado rápido de chatbots: la instalación se reduce a un comando (`mlx_lm.generate --model Xylolabs/Nemotron-3-Nano-4B-MLX-4bit`), ideal para validar ideas de producto antes de escalar a modelos mayores.
- Procesamiento de texto por lotes en portátiles: con 2,24 GB de pesos, el modelo puede permanecer cargado junto a otras aplicaciones en equipos de 16-32 GB de memoria unificada.
- Evaluación de calidad de cuantizaciones: las métricas publicadas (KL y top-1 frente a BF16) lo convierten en un caso de estudio útil para comparar el impacto de 4, 6 y 8 bits en modelos de 4B.
- Generación de borradores de código o texto técnico en entornos sin GPU, siempre que se acepten las limitaciones de una cuantización de 4 bits.
- Investigación en modelos híbridos: la arquitectura `nemotron_h` con código personalizado permite estudiar el comportamiento de arquitecturas propietarias de NVIDIA en entornos de inferencia locales.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a la referencia BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 2,24 GB | 0,019778 | 92,65 % | 0,020367 | 93,30 % | 0,018886 | 92,78 % | 7/7 |
| Xylolabs MLX 6-bit | 3,23 GB | 0,001836 | 97,63 % | 0,001770 | 98,28 % | 0,001746 | 97,82 % | 7/7 |
| Xylolabs MLX 8-bit | 4,22 GB | 0,000684 | 98,51 % | 0,000598 | 99,02 % | 0,000621 | 98,77 % | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos ocupan 2,24 GB; con la caché KV y el overhead de MLX se recomienda un margen de 4-6 GB para contexto moderado (la longitud de contexto no está documentada).
- GPU recomendadas: Apple Silicon (series M1/M2/M3/M4 y sus variantes Pro, Max y Ultra) mediante MLX. Para CUDA no está soportado de forma nativa, ya que el formato es MLX.
- Cabe en GPU de consumo: sí, en Mac con memoria unificada de 8 GB o superior; el margen dependerá del contexto configurado.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`); no compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin conversión previa.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3-Nano-4B-MLX-4bit | 4B (sin verificar) | no disponible | MLX 4-bit | NVIDIA Nemotron Open Model License | Hugging Face, 236 descargas |
| Nemotron-3-Nano-4B-MLX-6bit | 4B (sin verificar) | no disponible | MLX 6-bit (3,23 GB) | NVIDIA Nemotron Open Model License | Hugging Face |
| Nemotron-3-Nano-4B-MLX-8bit | 4B (sin verificar) | no disponible | MLX 8-bit (4,22 GB) | NVIDIA Nemotron Open Model License | Hugging Face |
| NVIDIA-Nemotron-3-Nano-4B-BF16 | 4B | no disponible | BF16 | NVIDIA Nemotron Open Model License | Upstream de NVIDIA |

No se dispone de datos sobre modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce degradación frente a BF16: KL de 0,019778 y top-1 del 92,65 % en WikiText-2, lo que supone una pérdida apreciable en comparación con 6 y 8 bits.
- Es una conversión de terceros (Xylolabs) con pocas descargas y cero likes; conviene verificar la integridad de los pesos y ejecutar evaluaciones propias antes de usarla en producción.
- Requiere ejecutar código personalizado (`modeling_nemotron_h.py`, `configuration_nemotron_h.py`), lo que implica aceptar el riesgo de código remoto (aunque esté bajo Apache-2.0).
- La licencia NVIDIA Nemotron Open Model License es "other" con condiciones específicas; hay que revisar el enlace de licencia antes de cualquier uso comercial.
- La longitud de contexto y los idiomas soportados no están documentados en la ficha, lo que dificulta planificar despliegues con requisitos de ventana larga o multilingües.
- Solo es compatible con el ecosistema MLX (Apple Silicon); no funciona en GPUs NVIDIA de forma directa.
- Riesgo de alucinación y sesgos: no se han publicado análisis específicos para esta conversión cuantizada; se heredan los del modelo base, que no están documentados aquí.
- Los números de parámetros se basan en el nombre del modelo base y no han sido verificados en el repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-4bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Variante 6-bit: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-8bit
- Guía de ejecución en el Model Zoo: https://modelzoo.xylolabs.com/m/nemotron-3-nano-4b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Fichero de benchmarks: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-4bit/blob/main/BENCHMARKS.md
