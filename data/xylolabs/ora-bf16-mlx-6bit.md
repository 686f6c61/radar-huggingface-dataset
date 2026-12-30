# Xylolabs/Ora-BF16-MLX-6bit

## Resumen

Ora-BF16-MLX-6bit es una cuantización de 6 bits en formato MLX del modelo Amazon-FAR/Ora-BF16, un modelo visión-lenguaje-acción (VLA) de 9.000 millones de parámetros desarrollado por Amazon FAR y exportado por Xylolabs para su ejecución en Apple Silicon. El modelo base está construido sobre Qwen3.5-9B y combina un codificador visual con un lenguaje que razona en palabras para controlar dos brazos robóticos a 30 Hz.

La relevancia de esta versión concreta es doble: por un lado, reduce el peso de los parámetros del modelo base (originalmente en BF16) a 8,214 GB mediante cuantización afín de 6 bits con `group_size=64`, lo que permite ejecutarlo en hardware de Apple Silicon con memoria unificada; por otro, mantiene sin cambios los 333 tensores del codificador visual y los ficheros del tokenizador de acciones de Ora, de modo que la política robótica conserva su comportamiento de actuación.

El pipeline declarado es `image-text-to-text`, la librería es `mlx` y la licencia es Apache 2.0, heredada del modelo base. Se distribuye como safetensors fragmentados en dos shards con un tamaño de repositorio de 8,3 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Basada en Qwen3.5-9B (transformer multimodal visión-lenguaje-acción) |
| Parámetros totales | 9B (según la model card del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 6-bit affine MLX, `group_size=64` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 2 shards, repo de 8,3 GB |

## Arquitectura y entrenamiento

El modelo procede de Amazon-FAR/Ora-BF16 (revisión `88b958391a`), que según la model card del autor es un modelo VLA de 9.000 millones de parámetros basado en Qwen3.5-9B. Incluye un procesador de cámara, un tokenizador de texto y un tokenizador específico de acciones para la política robótica. El modelo razona en palabras y genera comandos de control para dos brazos robóticos a 30 Hz, lo que implica un bucle de percepción-razonamiento-acción en tiempo real.

Xylolabs ha aplicado únicamente cuantización afín de 6 bits con `group_size=64` sobre los pesos, sin modificar los 333 tensores del codificador visual ni los ficheros del tokenizador de acciones. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO; la model card del modelo base indica que el paper, el código de entrenamiento y la infraestructura de RL están "coming soon".

## Capacidades

- Generación de texto y razonamiento multimodal a partir de imagen y texto (`image-text-to-text`).
- Control robótico: genera acciones para dos brazos robóticos a 30 Hz mediante un tokenizador de acciones específico.
- Razonamiento en palabras previo a la acción (el modelo "reason in words" antes de actuar, según la model card).
- Procesamiento de imagen mediante un codificador visual de 333 tensores.
- Conversación multi-turno (etiqueta `conversational`).
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Control de robots manipuladores en investigación: el modelo puede integrarse en un bucle de control que recibe imágenes de cámara y emite comandos de acción a 30 Hz para dos brazos, siendo adecuado por su naturaleza VLA y su tokenizador de acciones dedicado.
- Prototipado en equipos con Mac Apple Silicon: la versión MLX 6-bit (8,214 GB) permite ejecutar la política localmente en memoria unificada sin GPU NVIDIA, útil para experimentación rápida en laboratorio.
- Evaluación de políticas robóticas antes de desplegar en BF16 o FP8: al conservar intactos el codificador visual y el tokenizador de acciones, sirve como referencia cuantizada con una fidelidad alta (97,06 % de top-1 frente a BF16).
- Descripción de escenas y planificación de acciones: el prompt de ejemplo ("Describe the scene and next robot action") sugiere su uso para generar descripciones de escena y proponer la siguiente acción robótica en tareas de manipulación.
- Investigación en cuantización de modelos VLA: el modelo forma parte de una familia de cuantizaciones (3, 4, 6 y 8 bits, GGUF y NVFP4) con métricas KL publicadas, lo que facilita estudios comparativos sobre el impacto de la cuantización en políticas robóticas.
- Integración en pipelines de agentes de código: la model card incluye un "quickstart with agents" para que un agente de programación ejecute el modelo con `mlx-vlm`, útil para automatizar pruebas de inferencia en CI.

## Benchmarks y rendimiento

Los datos publicados en la model card son métricas de fidelidad de cuantización (KL frente a una referencia BF16 en PyTorch), no benchmarks de tareas estándar. Se evaluaron 80 ventanas de WikiText-2, 39 de chat y 40 held-out, de 512 tokens cada una.

| Cuantización | Bits | Grupo | Tamaño | KL WikiText-2 | KL Chat | KL Held-out | KL medio | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8 | 64 | 10,460 GB | 0,000582 | 0,000499 | 0,000474 | 0,000518 | 98,64 % |
| **Xylolabs MLX 6-bit** | 6 | 64 | 8,214 GB | 0,003531 | 0,003115 | 0,003082 | 0,003243 | 97,06 % |
| Xylolabs MLX 4-bit | 4 | 64 | 5,968 GB | 0,044688 | 0,040213 | 0,035504 | 0,040135 | 89,75 % |
| Xylolabs MLX 3-bit | 3 | 64 | 4,845 GB | 0,173720 | 0,162653 | 0,151198 | 0,162524 | 80,76 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K ni métricas de éxito robótico) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: 8,214 GB de pesos en 6-bit; el repositorio ocupa 8,3 GB. Hay que sumar memoria para el codificador visual, el tokenizador de acciones y las activaciones durante la inferencia.
- GPU recomendadas: orientado a Apple Silicon (etiqueta `apple-silicon`), por lo que se ejecuta en Mac con memoria unificada; no hay requisitos publicados para GPU NVIDIA.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con al menos ~10-12 GB de memoria unificada; no aplica para CUDA (la cuantización es MLX). Para NVIDIA existen las variantes GGUF y NVFP4 en el mismo repositorio de Xylolabs.
- Opciones de despliegue: `mlx-vlm` (probado, con comando de ejemplo), MLX. No se mencionan vLLM, llama.cpp ni Ollama para esta variante concreta, aunque el ecosistema GGUF podría servir para la variante GGUF.
- Latencia y throughput: no disponibles. La model card indica que la política controla robots a 30 Hz, pero no publica latencias de inferencia para esta cuantización.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Tamaño | Fidelidad frente a BF16 | Licencia |
|---|---:|---|---:|---|---|
| Xylolabs Ora-BF16-MLX-8bit | 9B | 8-bit MLX | 10,460 GB | KL medio 0,000518 / Top-1 98,64 % | Apache 2.0 |
| **Xylolabs Ora-BF16-MLX-6bit** | 9B | 6-bit MLX | 8,214 GB | KL medio 0,003243 / Top-1 97,06 % | Apache 2.0 |
| Xylolabs Ora-BF16-MLX-4bit | 9B | 4-bit MLX | 5,968 GB | KL medio 0,040135 / Top-1 89,75 % | Apache 2.0 |
| Xylolabs Ora-BF16-MLX-3bit | 9B | 3-bit MLX | 4,845 GB | KL medio 0,162524 / Top-1 80,76 % | Apache 2.0 |
| Amazon-FAR/Ora-BF16 (base) | 9B | BF16 sin cuantizar | no disponible | referencia | Apache 2.0 |

No se dispone de comparativas con otros modelos VLA (otras familias robóticas) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no disponibles en la información proporcionada; al derivar de Qwen3.5-9B y de un modelo robótico, puede heredar sesgos del corpus de entrenamiento del modelo base.
- Riesgo de alucinación: el modelo razona en palabras antes de actuar; las salidas de texto pueden contener errores. No se han publicado evaluaciones de tasas de alucinación.
- Fidelidad de cuantización: con 6 bits, el top-1 frente a BF16 es del 97,06 % y el KL medio es de 0,003243 (unas seis veces mayor que la versión de 8 bits). Para tareas donde la precisión de la acción robótica sea crítica conviene evaluar la variante de 8 bits o el modelo BF16.
- Corrección reciente: el 2026-12-22 se corrigieron los nombres de los tensores de visión en `model-00002-of-00002.safetensors`; hay que descargar de nuevo si los ficheros son anteriores a esa fecha.
- Licencia: Apache 2.0, lo que permite uso comercial con atribución; no obstante, se recomienda revisar el `LICENSE` y el `NOTICE` del repositorio y la licencia del modelo base.
- Restricciones de idioma: no se especifican idiomas soportados.
- Hardware: la variante MLX solo es ejecutable en Apple Silicon; en otros entornos debe recurrirse a GGUF, NVFP4 o al modelo BF16 original.
- Estado del proyecto: el paper, el código de entrenamiento y la infraestructura de RL del modelo base están "coming soon", por lo que la documentación técnica puede cambiar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ora-BF16-MLX-6bit
- Modelo base: https://huggingface.co/Amazon-FAR/Ora-BF16
- Revisión upstream `88b958391a`: https://huggingface.co/Amazon-FAR/Ora-BF16/tree/88b958391af7f29bcbbd166727d104d45391b713
- Guía Model Zoo run guide: https://modelzoo.xylolabs.com/m/ora-bf16-mlx-6bit/
- Variante 8-bit: https://huggingface.co/Xylolabs/Ora-BF16-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Ora-BF16-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Ora-BF16-MLX-3bit
- Variante GGUF: https://huggingface.co/Xylolabs/Ora-BF16-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/Ora-BF16-NVFP4
- Repositorio upstream: https://github.com/amazon-far/Ora
- README upstream: https://github.com/amazon-far/Ora#usage
- Web del proyecto: https://ora-omni.github.io
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Amazon-FAR/Ora
- Checkpoints de Amazon FAR: https://huggingface.co/collections/Amazon-FAR/ora-6b20afcb4bc1fc17457e350c
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
