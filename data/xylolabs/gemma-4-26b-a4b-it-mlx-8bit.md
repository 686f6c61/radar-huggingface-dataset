# Xylolabs/gemma-4-26B-A4B-it-MLX-8bit

## Resumen

`Xylolabs/gemma-4-26B-A4B-it-MLX-8bit` es una cuantización de 8 bits en formato MLX del modelo `google/gemma-4-26B-A4B-it`, publicada por Xylolabs para su uso con la librería `mlx-lm` en Apple Silicon. El modelo base es un modelo multimodal de Google de tipo mixture-of-experts (MoE), con 26B de parámetros totales y 4B activos por token según la nomenclatura del identificador, orientado a tareas de conversación e image-text-to-text.

La relevancia de esta ficha radica en que ofrece una versión optimizada para el stack de Apple (MLX) que mantiene una fidelidad alta respecto al BF16 de referencia: la model card reporta una divergencia KL de 0,005099 y un acuerdo top-1 del 97,60 % frente al GGUF BF16 de llama.cpp en texto con plantilla de chat. El repositorio ocupa 26,8 GB y está pensado para equipos Apple Silicon con memoria unificada de 128 GB o superior, con una ventana de contexto indicada de 32K.

La licencia declarada es Apache 2.0, heredada del modelo base, lo que facilita su uso comercial. La ficha se centra en la versión cuantizada de Xylolabs; los detalles de entrenamiento y benchmarks del modelo original no se incluyen en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo mixture-of-experts (MoE), según el identificador del modelo base; detalles internos no disponibles |
| Parametros totales | 26B (según el identificador `gemma-4-26B-A4B-it`) |
| Parametros activos | 4B (según el identificador `A4B`); confirmación oficial no disponible |
| Longitud de contexto | 32K (según la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit (MLX); existe también una versión 4-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (librería `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-26B-A4B-it` emplea una arquitectura de mezcla de expertos (MoE), a juzgar por la nomenclatura `26B-A4B` (26 mil millones de parámetros totales, 4 mil millones activos por token). Esta ficha corresponde a una conversión y cuantización a 8 bits realizada por Xylolabs sobre los pesos del modelo base, no a un entrenamiento nuevo. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable de esta publicación es la cuantización en MLX con métricas de fidelidad publicadas frente a un BF16 GGUF de llama.cpp. Según la model card, la versión 8-bit logra una KL de 0,005099 y un top-1 del 97,60 %, mientras que la versión 4-bit del mismo autor obtiene una KL de 0,076783 y un top-1 del 90,142 %. El pipeline declarado es `image-text-to-text`, lo que indica capacidades multimodales de imagen y texto, aunque la propia model card describe estos pesos como "text-only MLX weights", una discrepancia que conviene verificar antes de usarlos en tareas de visión.

## Capacidades

- Generación de texto conversacional en formato chat, con plantilla de chat compatible con `mlx-lm`.
- Procesamiento image-text-to-text según el pipeline declarado, aunque la model card indica que los pesos son text-only; capacidad de visión no confirmada.
- Razonamiento y matemáticas: no disponible en la información proporcionada.
- Generación de código: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el campo de idiomas del repositorio está vacío.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo está empaquetado en MLX y se ejecuta con `mlx-lm` en equipos con 128 GB o más de memoria unificada, lo que permite desplegar un MoE de 26B en local sin GPU dedicada.
- Asistentes conversacionales de contexto medio: con 32K de ventana, es adecuado para chats multi-turno con documentos adjuntos de extensión moderada en un entorno de escritorio.
- Prototipado de aplicaciones de IA en macOS: al integrarse con `mlx-lm`, sirve para validar pipelines de generación de texto antes de migrar a infraestructura de servidor.
- Evaluación comparativa de cuantizaciones: las métricas KL y top-1 publicadas permiten usar esta versión como referencia de calidad 8-bit frente a la 4-bit en estudios de compromiso precisión/memoria.
- Investigación sobre eficiencia de MoE: el modelo permite medir el coste real de activar 4B de parámetros sobre 26B totales en hardware Apple.
- Generación de texto con plantilla de chat: la model card valida el comportamiento en chat-template text, por lo que es apto para tareas de respuesta a instrucciones en ese formato.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización frente a un BF16 GGUF de llama.cpp, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K, etc.), que no están disponibles.

| Modelo | Tamaño | KL | Top-1 |
|---|---:|---:|---:|
| Xylolabs MLX 8-bit | 26,81 GB | 0,005099 | 97,60 % |
| Xylolabs MLX 4-bit | 14,467689 GB | 0,076783 | 90,142 % |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: la model card recomienda Apple Silicon con 128 GB, 256 GB o 512 GB de memoria unificada para el archivo de 26,8 GB con contexto de 32K.
- GPU recomendadas: no aplica GPU dedicada; el formato MLX está orientado a Apple Silicon (M-series). No hay datos para A100, H100 o RTX 4090.
- Cabe en consumer GPU: no está soportado en GPUs NVIDIA/AMD con este formato; en Apple Silicon requiere al menos 128 GB de memoria unificada según la model card.
- Opciones de despliegue: `mlx-lm` versión 0.32.2 (comando `mlx_lm.generate`). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-it-MLX-8bit | 26B totales / 4B activos | 32K | MLX 8-bit | Apache 2.0 | Hugging Face, 394 descargas |
| Xylolabs/gemma-4-26B-A4B-it-MLX-4bit | 26B totales / 4B activos | no disponible | MLX 4-bit | Apache 2.0 | Hugging Face |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos | no disponible | Pesos originales | Apache 2.0 | Hugging Face |

La comparativa se limita al mismo modelo base en distintas cuantizaciones, ya que no se dispone de datos de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La model card describe los pesos como "text-only MLX weights", aunque el pipeline declarado es `image-text-to-text`; la capacidad multimodal no está confirmada y podría no funcionar en tareas de visión.
- El campo de idiomas está vacío: no hay confirmación oficial de los idiomas soportados.
- No se publican benchmarks de tareas (razonamiento, código, matemáticas), por lo que el rendimiento real en esas áreas es desconocido.
- La cuantización 8-bit introduce una divergencia medible frente al BF16 (KL 0,005099, top-1 97,60 %); para aplicaciones sensibles a la precisión conviene validar con datos propios.
- Requiere Apple Silicon con al menos 128 GB de memoria unificada según la model card, lo que excluye la mayoría de equipos de consumo.
- El formato MLX no es portable a GPUs NVIDIA/AMD sin reconversión.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse los avisos de `NOTICE` y `LICENSE` incluidos en el repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Versión 4-bit: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-4bit
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-26b-a4b-it-mlx-8bit/
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
