# Xylolabs/gemma-4-26B-A4B-MLX-4bit

## Resumen

`Xylolabs/gemma-4-26B-A4B-MLX-4bit` es una cuantización de 4 bits en formato MLX del modelo `google/gemma-4-26B-A4B`, un transformer de tipo Mixture-of-Experts (MoE) con 26 mil millones de parámetros totales y aproximadamente 4 mil millones activos por token. Lo publica Xylolabs, que convierte los pesos BF16 originales de Google DeepMind a MLX y los cuantiza para su ejecución en `mlx-lm`. El modelo resuelve el problema de ejecutar un modelo de razonamiento y código de gran capacidad en hardware Apple Silicon con memoria unificada limitada, reduciendo el tamaño del repositorio a 14,5 GB.

La relevancia de esta ficha radica en que la familia Gemma 4 introduce ventanas de contexto de hasta 256K tokens en los modelos medianos, modos de razonamiento configurables, soporte nativo de llamadas a funciones y una arquitectura de atención híbrida que alterna atención local con ventana deslizante y atención global completa. Esta cuantización concreta es de solo texto, aunque el modelo base es multimodal (texto, imagen, vídeo y audio en las variantes E2B, E4B y 12B).

El modelo está publicado bajo licencia Apache 2.0, con 547 descargas y 0 "likes" en el momento de la consulta. La model card incluye métricas de fidelidad frente a los pesos BF16 de Transformers mediante divergencia KL y concordancia top-1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atención híbrida (ventana deslizante local + atención global completa) |
| Parametros totales | 26B (según el nombre del modelo; el recuento no está verificado por la plataforma) |
| Parametros activos | Aproximadamente 4B (según la nomenclatura A4B del modelo base) |
| Longitud de contexto | Hasta 256K tokens en los modelos medianos de Gemma 4 (dato de la model card del modelo base; no verificado para esta cuantización) |
| Tipos de cuantizacion | 4 bits (pesos MLX cuantizados) |
| Idiomas soportados | Más de 140 idiomas según la model card del modelo base; la lista concreta no está disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 14,5 GB de tamaño de repositorio |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-26B-A4B` emplea una arquitectura Mixture-of-Experts con atención híbrida que intercala atención local de ventana deslizante con atención global completa, garantizando que la última capa sea siempre global. Este diseño busca combinar la velocidad y el bajo consumo de memoria de un modelo ligero con la capacidad de manejar contextos largos de hasta 256K tokens. La familia Gemma 4 se publica en variantes densas y MoE, en cinco tamaños: E2B, E4B, 12B, 26B A4B y 31B.

La model card del modelo base indica que Gemma 4 está diseñado como razonador con modos de pensamiento configurables (etiquetas think), soporte nativo del rol `system` y capacidades de código y agentes con function calling nativo. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. Xylolabs convierte los pesos a MLX y los cuantiza; el detalle del proceso de cuantización está en el archivo `NOTICE` del repositorio, que no se incluye en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Generación y asistencia de código, con mejoras en benchmarks de programación según la model card del modelo base.
- Soporte nativo de llamadas a funciones (function calling) y de flujos de agentes autónomos.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Capacidades multilingües en más de 140 idiomas según el modelo base.
- Multimodalidad en el modelo base (texto, imagen, vídeo y audio en algunas variantes); esta cuantización concreta es solo de texto.

## Casos de uso

- Asistente de código local en Mac: ejecutar `mlx-lm` con los pesos de 4 bits (14,5 GB) permite autocompletar, refactorizar y explicar código en un portátil con memoria unificada alta (por ejemplo, 32 GB o más), sin recurrir a la nube.
- Agentes autónomos con llamadas a funciones: el soporte nativo de function calling y del rol `system` facilita orquestar agentes multi-paso en entornos de desarrollo locales.
- Razonamiento con contexto largo: ventanas de hasta 256K tokens permiten analizar documentos extensos, registros de conversaciones o bases de código completas en una sola pasada.
- Atención al cliente automatizada: conversaciones multi-turno con historial extenso gracias al contexto largo y al soporte multilingüe en más de 140 idiomas.
- Generación de informes y resúmenes técnicos en entornos sin conexión: al ejecutarse localmente con MLX, no requiere acceso a internet ni envío de datos a terceros.
- Prototipado de pipelines de agentes en Apple Silicon: la cuantización de 4 bits reduce el coste de memoria y permite iterar sobre prompts y herramientas en una máquina de sobremesa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Lo que sí se publica es la fidelidad de la cuantización frente a los pesos BF16 de Transformers, medida con `mlx-lm`:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Raw chat KL | top-1 | Held-out KL | top-1 | Media KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 14,47 GB | 0,03088 | 92,90% | 0,02682 | 92,96% | 0,03142 | 91,69% | 0,02971 | 92,52% |
| Xylolabs MLX 8-bit | 26,81 GB | 0,00469 | 97,37% | 0,00412 | 97,10% | 0,00381 | 97,26% | 0,00421 | 97,24% |

Ambas cuantizaciones se comparan contra los pesos BF16 del modelo. La versión de 4 bits muestra una divergencia KL media de 0,02971 y una concordancia top-1 media del 92,52 %, mientras que la de 8 bits alcanza una KL media de 0,00421 y un 97,24 % de top-1, con un tamaño casi el doble.

## Requisitos de hardware

- VRAM o memoria unificada estimada: unos 14,5 GB de pesos en formato MLX de 4 bits, más la memoria necesaria para el contexto y el estado de la inferencia. Con contextos largos (hasta 256K tokens) el consumo de memoria por el caché KV crece de forma apreciable.
- Hardware recomendado: Apple Silicon con memoria unificada de 24 GB o más para contextos moderados; 32 GB o más para contextos largos. El formato MLX está orientado a chips de Apple.
- Caben en GPU de consumo: la cuantización de 4 bits está pensada para Apple Silicon; la ejecución en GPU NVIDIA no está soportada por `mlx-lm` sin conversión adicional.
- Opciones de despliegue: `mlx-lm` (versión 0.32.2 documentada en la model card). No se mencionan opciones de vLLM, llama.cpp, Ollama ni TGI para esta variante MLX.
- Latencia y throughput estimados: no disponibles. La model card no publica métricas de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-MLX-4bit | 26B (aprox., MoE, A4B) | Hasta 256K (modelo base) | Apache 2.0 | safetensors MLX 4-bit |
| Xylolabs/gemma-4-26B-A4B-MLX-8bit | 26B (aprox., MoE, A4B) | Hasta 256K (modelo base) | Apache 2.0 | safetensors MLX 8-bit |
| google/gemma-4-26B-A4B (base) | 26B (aprox., MoE, A4B) | 256K | Apache 2.0 | BF16 |

No se dispone de datos de rendimiento en benchmarks ni de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Esta cuantización es de solo texto: se pierden las capacidades multimodales del modelo base Gemma 4.
- El recuento de parámetros no está verificado por la plataforma; no se debe inferir el tamaño de los pesos ni la VRAM a partir de él.
- La convergencia top-1 de la cuantización de 4 bits es del 92,52 % de media frente al BF16, con una pérdida media de divergencia KL de 0,02971; si la tarea exige máxima fidelidad, la versión de 8 bits reduce la divergencia a 0,00421.
- El software `mlx-lm` está orientado a Apple Silicon; no se documenta soporte para GPU NVIDIA con esta variante.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, por lo que no se puede compara su rendimiento con otros modelos.
- La longitud de contexto de 256K corresponde al modelo base; no se ha verificado su comportamiento en esta cuantización con contextos largos.
- Riesgo de alucinación y sesgos: no se documentan en la model card referencias a sesgos conocidos ni a medidas de mitigación.
- Licencia Apache 2.0: permite uso comercial, pero la ficha no incluye el detalle de obligaciones de atribución del modelo base ni del proceso de cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Guía del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/gemma-4-26b-a4b-mlx-4bit/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Variante de 8 bits: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-MLX-8bit
- Informe técnico: https://arxiv.org/abs/2607.02770
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
