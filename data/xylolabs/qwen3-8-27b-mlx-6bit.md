# Xylolabs/Qwen3.8-27B-MLX-6bit

## Resumen

Qwen3.8-27B-MLX-6bit es una conversión cuantizada a 6 bits del modelo denso Qwen3.8-27B de Alibaba Qwen, publicada por Xylolabs para su uso con la librería MLX de Apple en hardware Apple Silicon. El modelo original es un transformer denso de 26.895.993.856 parámetros (aproximadamente 27B) con capacidades nativas de visión y lenguaje, control flexible del modo de razonamiento y orientación a tareas agénticas de largo horizonte. Esta versión concreta es solo texto: se han omitido la torre de visión y la capa MTP del modelo base.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 27B en Macs con memoria unificada de 36-48 GB, algo imposible con los pesos en BF16 (que rondarían los 54 GB). La cuantización se ha realizado con reconstrucción por bloques y OBS con Hessiano completo, y el autor publica métricas de divergencia KL frente a la referencia BF16 en GPU completa, lo que permite evaluar la pérdida de calidad de forma objetiva antes de desplegar.

El repo ocupa 21,9 GB y se distribuye bajo licencia Apache 2.0. La librería es `mlx-lm` (versión recomendada 0.32.2) y el pipeline es text-generation. No se especifican idiomas soportados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5, base de Qwen3.8); vision tower y capa MTP omitidas en esta build |
| Parametros totales | 26.895.993.856 (aproximadamente 27B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 64K-128K segun memoria unificada disponible (hasta 256K con la build de 8 bits en 64-512 GB) |
| Tipos de cuantizacion | 6 bits afines, group_size=64, escalas y sesgos en float16; 6,50 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria `mlx-lm` |
| Tamano del repo | 21,9 GB (21,856 GB de pesos) |
| Modelo base | Qwen/Qwen3.8-27B |
| Precisión de normas y parámetros sin cuantizar | float16 (`A_log` en bfloat16) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso construido sobre la base arquitectónica de Qwen3.5, con atención híbrida: la model card de la conversión distingue 16 capas con `self_attn` (atención estándar) y 48 capas con `linear_attn` (atención lineal, con proyecciones `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj`), más 64 capas con proyecciones MLP (`gate`, `up`, `down`). Es un modelo nativo visión-lenguaje en su forma original, con control flexible del modo de razonamiento (thinking activado por defecto) y orientación explícita a tareas agénticas de múltiples pasos. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO.

La innovación técnica de esta build concreta es el proceso de cuantización: pesos convertidos a MLX y cuantizados con OBS (Optimal Brain Surgeon) de Hessiano completo y reconstrucción por bloques, con escalas y sesgos en float16 y grupo de 64. El autor publica métricas de divergencia KL y acuerdo top-1 frente a una referencia BF16 ejecutada en GPU completa, con un control de auto-KL de 0,000000. Las capas de atención lineal, las MLP y las proyecciones de atención estándar se cuantizan todas a 6 bits afines; las normas y parámetros auxiliares se mantienen en float16.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento con modo thinking activado por defecto y desactivable por petición mediante `enable_thinking: false` en la configuración de plantilla de chat.
- Codificación y trabajo profesional: el modelo base declara mejoras sustanciales en código, trabajo profesional, investigación y tareas agénticas de largo horizonte.
- Planificación autónoma y manejo de retroalimentación del entorno para completar tareas de extremo a extremo.
- Compatibilidad con harnesses y herramientas de desarrollo populares (según la model card del modelo base).
- Capacidades multilingües: no disponible en la información proporcionada.
- Visión y vídeo: presentes en el modelo base, pero omitidas en esta build MLX (solo texto).
- Capa MTP (multi-token prediction): omitida en esta build.

## Casos de uso

- Asistente de código en local para desarrolladores con Mac: el modelo puede generar y revisar código en un flujo de chat o generación por lotes usando `mlx_lm.generate`, sin enviar código a servicios externos, gracias a que los 21,9 GB de pesos caben en 36-48 GB de memoria unificada.
- Automatización de tareas agénticas de varios pasos: el modelo base está optimizado para planificación autónoma y manejo de retroalimentación del entorno, por lo que puede orquestar secuencias de acciones con verificación intermedia en un pipeline local.
- Procesamiento de documentos largos: con contexto de 64K-128K tokens en esta build, es adecuado para resumir, extraer y razonar sobre contratos, informes o bases de código extensas en una sola pasada.
- Prototipado e investigación sin GPU dedicada: investigadores con un Mac Studio o MacBook de gama alta pueden reproducir experimentos de razonamiento y generación con un modelo de 27B, algo inviable con los pesos BF16 en ese hardware.
- Generación de texto por lotes en estaciones de trabajo Apple: el formato MLX y la integración con `mlx-lm` permiten scripts de generación masiva para tareas de anotación, parafraseo o aumento de datos.
- Evaluación de calidad de cuantización: las métricas KL y top-1 publicadas por el autor permiten comparar el impacto de 3, 4, 6 y 8 bits en una tarea concreta antes de elegir el fichero definitivo para producción.
- Chat conversacional local con control de razonamiento: se puede desactivar el modo thinking para respuestas directas de baja latencia en asistentes de escritorio.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad frente a la referencia BF16 (divergencia KL y acuerdo top-1) sobre WikiText-2, un conjunto de chat y un conjunto held-out. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Respuestas correctas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 28,580 GB | 0,000384 | 99,186% | 0,001776 | 99,294% | 0,000244 | 99,078% | 7/7 |
| MLX 6-bit (esta ficha) | 21,856 GB | 0,001938 | 97,304% | 0,005080 | 97,804% | 0,003460 | 97,755% | 7/7 |
| MLX 4-bit | 15,133 GB | 0,024419 | 92,245% | 0,033275 | 93,908% | 0,044713 | 92,137% | 7/7 |
| MLX 3-bit | 13,401 GB | 0,071032 | 88,755% | 0,134871 | 88,892% | 0,124342 | 88,147% | 6/7 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 21,9 GB solo para pesos; con contexto de 64K-128K se recomienda un Mac con 36-48 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (Mac con memoria unificada). El autor cita Mac Studio M5 Max con GPU de 40 núcleos y 48 GB para la build de 8 bits; para esta build de 6 bits, Macs de 36-48 GB.
- GPU NVIDIA: no es el objetivo de esta build; para A100, H100 o RTX 4090 habría que usar los pesos originales en Transformers, vLLM, SGLang o TokenSpeed.
- Cabe en GPU de consumo: no en el sentido habitual (esta build es MLX); en Mac de consumo de gama alta sí, con al menos 36 GB de memoria unificada.
- Opciones de despliegue: `mlx-lm` 0.32.2 (`mlx_lm.generate`, `mlx_lm.chat`). Para los pesos originales: Transformers, vLLM, SGLang y TokenSpeed.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs Qwen3.8-27B MLX 6-bit | 26,9B | 64K-128K | 6 bits (21,9 GB) | Apache 2.0 | Hugging Face, MLX |
| Xylolabs Qwen3.8-27B MLX 8-bit | 26,9B | 80K-256K | 8 bits (28,6 GB) | Apache 2.0 | Hugging Face, MLX |
| Xylolabs Qwen3.8-27B MLX 4-bit | 26,9B | 64K-147K | 4 bits (15,1 GB) | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen3.8-27B (original) | 26,9B | hasta 1M en servicio alojado | BF16 | Apache 2.0 | Hugging Face, Transformers, vLLM, SGLang |

La comparativa con modelos de otros fabricantes del mismo tamaño no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Esta build es solo texto: la torre de visión y la capa MTP del modelo base se han omitido, por lo que no puede procesar imágenes ni vídeo.
- La cuantización a 6 bits introduce una divergencia medible frente a BF16 (KL de 0,001938 en WikiText-2, top-1 del 97,304%); en tareas sensibles a la precisión conviene evaluar la build de 8 bits.
- El contexto efectivo depende de la memoria unificada disponible: 64K-128K en esta build, no el contexto máximo del modelo base.
- El modelo piensa por defecto; si no se desactiva el modo thinking, las respuestas incluyen razonamiento previo y aumentan la latencia y el consumo de tokens.
- No se dispone de información sobre sesgos, idiomas soportados ni tasas de alucinación en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el aviso `NOTICE` del repo por si añade condiciones sobre la conversión.
- Requiere `mlx-lm` 0.32.2 y hardware Apple Silicon; no es directamente portable a CUDA sin reconvertir los pesos.
- El modelo base declara un servicio alojado en Qwen Cloud con contexto de 1M por defecto, pero esa disponibilidad es futura ("coming soon") según la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Build de 8 bits: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-8bit
- Build de 4 bits: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-4bit
- Build de 3 bits: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-3bit
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio del proceso de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Servicio alojado Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
