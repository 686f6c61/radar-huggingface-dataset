# Xylolabs/gemma-4-12B-it-MLX-6bit

## Resumen

`Xylolabs/gemma-4-12B-it-MLX-6bit` es una cuantización de 6 bits en formato MLX del modelo instructivo `google/gemma-4-12B-it`, publicada por Xylolabs el 8 de diciembre de 2026 y actualizada el 24 de diciembre de 2026. El objetivo es ofrecer una versión de ~12B parámetros que quepa en equipos Apple Silicon con 16 GB de memoria unificada, manteniendo una degradación de precisión medida y acotada frente al modelo original.

La cuantización se ha realizado con la técnica OBS (Optimal Brain Scale, según indica la model card) sobre pesos safetensors en formato MLX, con un tamaño de repositorio de 9,676 GB, lo que supone un ahorro de ~3 GB frente a la versión de 8 bits del mismo autor (12,652 GB). Se distribuye bajo licencia Apache 2.0, heredada del modelo base, lo que facilita su uso comercial sin restricciones adicionales.

Es relevante ahora porque permite ejecutar localmente un modelo de 12B con calidad de chat cercana a la del modelo sin cuantizar (89,11% de acuerdo top-1 en datos de chat según la tabla del autor) en portátiles Mac con 16 GB, sin depender de GPU dedicadas ni de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4), formato `gemma4_unified` en MLX |
| Parametros totales | ~12B (según el nombre del modelo base `google/gemma-4-12B-it`; recuento no verificado por Hugging Face) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (pesos MLX cuantizados con OBS) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, librería `mlx`) |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento a 6 bits de `google/gemma-4-12B-it`, realizada con la técnica OBS y empaquetada para la librería `mlx-lm` (versión recomendada 0.32.2). La arquitectura subyacente es la del modelo base Gemma 4 en variante instructiva (`-it`), orientada a generación de texto y conversación. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO, ya que esa información corresponde al modelo base y no está incluida en la model card de esta cuantización.

La innovación destacable de esta ficha es el proceso de cuantización: el autor reporta métricas de fidelidad frente al modelo sin cuantizar (divergencia KL y acuerdo top-1) sobre WikiText-2, datos de chat y prosa reservada, lo que permite evaluar el coste de precisión de forma cuantitativa antes de desplegar. El repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv` con comparativas entre las variantes de 3, 4, 6 y 8 bits del mismo autor.

## Capacidades

- Generación de texto y conversación multi-turno en modo instructivo (`-it`).
- Razonamiento y respuesta a instrucciones (capacidad heredada del modelo base, sin datos específicos en esta ficha).
- Generación de código y matemáticas (capacidad esperable en un modelo Gemma 4 instructivo; no verificada en la información disponible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (la ficha no lista idiomas).
- Capacidad especial: cuantización de 6 bits en MLX con fidelidad medida (KL de 0,389 en WikiText-2 y 0,194 en chat, con 89,11% de acuerdo top-1 en chat).

## Casos de uso

- **Asistente de chat local en MacBook Pro/Mac mini con 16 GB**: el modelo cabe en 9,676 GB de memoria unificada y se ejecuta con `mlx-lm`, permitiendo conversaciones privadas sin enviar datos a la nube. Es adecuado porque el formato MLX está optimizado para Apple Silicon y la ventana de memoria de 16 GB es el mínimo recomendado por el autor para esta variante.
- **Prototipado de aplicaciones de generación de texto en desarrollo**: con `mlx_lm.generate` y una única línea de instalación (`pip install mlx-lm==0.32.2`), un desarrollador puede evaluar respuestas de un modelo de 12B sin configurar servidores GPU ni contenedores.
- **Evaluación de calidad de cuantización en pipelines de investigación**: los archivos `BENCHMARKS.md` y `accuracy-by-size.csv` permiten comparar la degradación de 6 bits frente a 8, 4 y 3 bits en KL y top-1, útil para decidir el compromiso precisión/memoria en un despliegue concreto.
- **Generación de texto en entornos con restricciones de memoria (edge/portátil)**: frente a la variante de 8 bits (12,652 GB), esta de 6 bits libera ~3 GB, lo que permite ejecutar el modelo junto con otras aplicaciones en equipos de 16 GB.
- **Integración en agentes de código locales**: la model card incluye un prompt de "quickstart with agents" para que un agente de programación ejecute el modelo en `mlx-lm`, lo que facilita su uso como backend local en flujos de asistencia al desarrollo.
- **Investigación sobre cuantización OBS en modelos instructivos**: el modelo sirve como caso de estudio reproducible de cuantización post-entrenamiento con métricas de fidelidad publicadas por el autor.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización (divergencia KL y acuerdo top-1 frente al modelo sin cuantizar) sobre WikiText-2, chat y prosa reservada:

| Variante | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Xylolabs MLX 6-bit** | 9,676 | 0,389066 | 81,03% | 0,194013 | 89,11% | 0,302420 | 85,05% | - |
| Xylolabs MLX 8-bit | 12,652 | 0,291552 | 84,32% | 0,179488 | 89,66% | 0,186692 | 88,50% | - |
| Xylolabs MLX 4-bit (<4,5 bpw) | 6,896 | 1,145092 | 62,83% | 0,688582 | 76,06% | 0,724360 | 72,08% | 6/7 |
| Xylolabs MLX 3-bit (<4,5 bpw) | 5,071 | 2,345752 | 46,72% | 1,708824 | 60,41% | 2,014449 | 53,67% | 7/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM/memoria estimada para inferencia**: 9,676 GB de pesos en 6 bits; el autor recomienda 16 GB de memoria unificada para esta variante (MacBook Pro / Mac mini con 16 GB). Para la variante de 8 bits recomienda 24 GB o más (MacBook Pro / Mac Studio).
- **GPU recomendadas**: el formato es MLX, orientado a Apple Silicon (unified memory); no se indican GPUs NVIDIA/AMD compatibles en la información disponible.
- **Cabe en GPU de consumo**: sí, en equipos Apple Silicon con 16 GB de memoria unificada según la tabla del autor; no hay datos para GPUs de consumo NVIDIA.
- **Opciones de despliegue**: `mlx-lm` (versión 0.32.2 recomendada) vía `mlx_lm.generate`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Tamano en disco | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs gemma-4-12B-it-MLX-6bit (esta ficha) | ~12B | no disponible | MLX 6-bit | Apache 2.0 | 9,676 GB | Hugging Face |
| Xylolabs gemma-4-12B-it-MLX-8bit | ~12B | no disponible | MLX 8-bit | Apache 2.0 | 12,652 GB | Hugging Face |
| Xylolabs gemma-4-12B-it-MLX-4bit | ~12B | no disponible | MLX 4-bit | Apache 2.0 | 6,896 GB | Hugging Face |
| google/gemma-4-12B-it (modelo base) | ~12B | no disponible | safetensors sin cuantizar | Apache 2.0 | no disponible | Hugging Face |

Todas las variantes comparten licencia Apache 2.0 y modelo base; la diferencia principal es el compromiso memoria/precisión. La de 6 bits ocupa 9,676 GB con 89,11% de top-1 en chat, frente al 89,66% de la de 8 bits (12,652 GB) y el 76,06% de la de 4 bits (6,896 GB).

## Limitaciones y advertencias

- **Pérdida de precisión por cuantización**: frente al 8-bit, la variante de 6 bits empeora el KL en WikiText-2 (0,389 vs 0,292) y en prosa reservada (0,302 vs 0,187), con un top-1 de 85,05% frente a 88,50% en held-out.
- **Recuento de parámetros sin verificar**: Hugging Face advierte que el recuento de parámetros no está verificado y que no debe inferirse el tamaño de los pesos ni la VRAM a partir de él; los datos de memoria proceden de la model card del autor.
- **Idiomas no disponibles**: la ficha no lista idiomas soportados, por lo que no se puede garantizar cobertura multilingüe sin consultar el modelo base.
- **Contexto desconocido**: no se indica la longitud de contexto soportada en la información disponible.
- **Riesgo de alucinación**: no hay datos específicos en la información proporcionada; al ser una cuantización de un modelo instructivo, el riesgo es el inherente al modelo base.
- **Hardware restringido**: el formato MLX está orientado a Apple Silicon; no hay indicios de compatibilidad con GPUs NVIDIA/AMD ni con runtimes como vLLM o llama.cpp.
- **Licencia**: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia y el archivo `NOTICE` del repositorio.
- **Fecha de creación reciente**: el repositorio se creó el 8 de diciembre de 2026 y tiene 789 descargas y 0 likes, por lo que la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-6bit
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-3bit
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-12b-it-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
