# Xylolabs/Qwen3.8-27B-MLX-6bit

## Resumen

Qwen3.8-27B-MLX-6bit es una conversión a formato MLX, cuantizada a 6 bits, del modelo denso Qwen3.8-27B desarrollado por el equipo Qwen de Alibaba. La conversión la firma Xylolabs, que publica una familia completa de cuantizaciones (3, 4, 6 y 8 bits) orientadas a ejecución local en Apple Silicon mediante `mlx-lm`. El modelo base es un transformer causal de 27.000 millones de parámetros con codificador de visión, 64 capas y una longitud de contexto que en esta cuantización se sitúa entre 64K y 128K tokens según la memoria unificada disponible.

La relevancia de esta ficha es doble. Por un lado, Qwen3.8 es la generación más reciente de la familia abierta de Qwen, con mejoras declaradas en código, trabajo profesional, investigación y tareas agénticas de horizonte largo. Por otro, esta conversión concreta permite ejecutar un modelo de 27B en un Mac con 36-48 GB de memoria unificada manteniendo, según el autor, un 97,3 % de coincidencia top-1 con la versión BF16 en WikiText-2. El precio es la omisión del torre de visión y de la capa MTP: el resultado es un modelo solo de texto.

El interés práctico está en la relación calidad/memoria: 21,9 GB de pesos para un 27B con contexto largo y licencia Apache 2.0, sin necesidad de GPU dedicada. Es una opción realista para desarrollo local, prototipado agéntico y despliegue en estaciones de trabajo Mac, no para servidores de alto throughput.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con Vision Encoder (torre de visión omitida en esta conversión MLX); layout híbrido Gated DeltaNet + Gated Attention |
| Parametros totales | 27B (modelo base); tamaño del repo cuantizado: 21,9 GB |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 64K-128K tokens en esta cuantización según memoria unificada (hasta 256K con la variante 8-bit en 64-512 GB) |
| Tipos de cuantizacion | 6 bits por peso (familia completa: 3, 4, 6 y 8 bits) |
| Idiomas soportados | no disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer causal denso de 27B parámetros con 64 capas, dimensión oculta de 5120 y un vocabulario de 248.320 tokens (con padding). La innovación arquitectónica principal es el layout híbrido: 16 bloques que alternan tres capas de Gated DeltaNet (atención lineal con 48 cabezas para V y 16 para QK, dimensión de cabeza 128) seguidas de una capa de Gated Attention clásica. Este esquema reduce el coste de atención en contextos largos manteniendo la capacidad de recuperación exacta de la atención completa. El modelo base incluye además un codificador de visión y una capa MTP (multi-token prediction), ambos ausentes en esta conversión MLX.

Sobre el entrenamiento, la información disponible indica que Qwen3.8-27B pasa por pre-entrenamiento y post-entrenamiento, con control flexible de modo pensamiento (activado por defecto, desactivable por petición), ajuste de profundidad de razonamiento mediante `reasoning_effort` y retención de contexto de razonamiento histórico con `preserve_thinking`. No se detalla el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO; esos datos no están disponibles en la información proporcionada. La cuantización la realiza Xylolabs con las técnicas OBS y block reconstruction, y publica métricas de divergencia KL frente a BF16 medidas en NVIDIA H200 con `mlx-lm`.

## Capacidades

- Generación de texto conversacional y de formato largo, con modo pensamiento activado por defecto y desactivable por petición.
- Razonamiento multi-paso con profundidad ajustable mediante `reasoning_effort` y retención de trazas de razonamiento previas con `preserve_thinking`.
- Programación y tareas de ingeniería de software, con mejoras declaradas en código respecto a generaciones anteriores de Qwen.
- Tareas agénticas de horizonte largo: planificación autónoma y manejo de feedback del entorno para completar tareas de extremo a extremo.
- Compatibilidad con harnesses y herramientas de desarrollo populares, lo que facilita su integración en stacks existentes.
- Capacidades multilingües: no detalladas en la información disponible.
- Visión y vídeo: el modelo base las soporta de forma nativa, pero esta conversión MLX las omite explícitamente (solo texto).
- Tool calling / function calling: el modelo base lo soporta; en esta conversión depende de la plantilla de chat y del runtime `mlx-lm`.

## Casos de uso

- Asistente de código en local: con 27B parámetros y contexto de 64K-128K, se puede integrar en un editor o CLI para refactorizaciones multi-archivo y explicación de repositorios medianos sin enviar código a la nube, ejecutándose en un Mac de 48 GB.
- Automatización agéntica de tareas de desarrollo: el modelo base está optimizado para planificación multi-paso y manejo de feedback del entorno, por lo que encaja en bucles de agente que ejecutan tests, leen errores y corrigen código de forma iterativa.
- Análisis de documentación técnica extensa: la ventana de 128K permite cargar especificaciones, RFCs o manuales completos y hacer preguntas de detalle manteniendo coherencia entre secciones.
- Prototipado de producto conversacional: para equipos que desarrollan en Apple Silicon, permite validar flujos de chat multi-turno con modo pensamiento y plantillas de chat personalizadas antes de migrar a un despliegue en servidor con el modelo BF16.
- Investigación reproducible sin GPU: al ser Apache 2.0 y ejecutable con `mlx-lm`, sirve para experimentos académicos de razonamiento y evaluación de cuantización en hardware de consumo, comparando directamente con las variantes 3, 4 y 8 bits publicadas por el mismo autor.
- Generación de documentación y resúmenes técnicos: con el modo pensamiento desactivado (`enable_thinking: false`) se obtienen respuestas directas de baja latencia adecuadas para pipelines de resumen por lotes.
- Evaluación de cuantización como caso de estudio: la familia de Xylolabs incluye métricas KL y top-1 frente a BF16, útil para decidir qué nivel de cuantización tolera un caso de uso concreto antes de desplegar.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad frente a BF16 (no benchmarks de tareas como MMLU o HumanEval). Se midieron en NVIDIA H200 con `mlx-lm`:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 28,580 GB | 0,000384 | 99,186 % | 0,001776 | 99,294 % | 0,000244 | 99,078 % | 7/7 |
| MLX 6-bit (esta ficha) | 21,856 GB | 0,001938 | 97,304 % | 0,005080 | 97,804 % | 0,003460 | 97,755 % | 7/7 |
| MLX 4-bit | 15,133 GB | 0,024419 | 92,245 % | 0,033275 | 93,908 % | 0,044713 | 92,137 % | 7/7 |
| MLX 3-bit | 13,401 GB | 0,071032 | 88,755 % | 0,134871 | 88,892 % | 0,124342 | 88,147 % | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 21,9 GB solo para pesos; con overhead de runtime y caché KV, planificar 36-48 GB de memoria unificada para contexto de 64K-128K.
- Apple Silicon: Mac con 36-48 GB de memoria unificada para esta variante 6-bit; 24-36 GB para la 4-bit; 24 GB para la 3-bit (uso limitado por memoria); Mac Studio M5 Max o Ultra con 64-512 GB para la 8-bit con contexto de hasta 256K.
- GPU dedicadas: la información disponible no reporta requisitos para CUDA; las métricas se midieron en H200 pero el runtime objetivo es `mlx-lm`, específico de Apple Silicon.
- ¿Cabe en GPU de consumo? No aplica en el sentido habitual: está pensado para memoria unificada de Mac, no para VRAM de RTX. En una RTX 4090 (24 GB) no cabría con contexto útil en 6 bits.
- Opciones de despliegue: `mlx-lm` 0.32.2 o superior (`mlx_lm.generate`, `mlx_lm.chat`). Para el modelo base BF16 existen vLLM, SGLang, TokenSpeed y Transformers, pero no para esta conversión MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.8-27B-MLX-6bit | 27B (denso) | 64K-128K | MLX safetensors 6-bit | Apache 2.0 | Hugging Face, 612 descargas |
| Xylolabs/Qwen3.8-27B-MLX-4bit | 27B (denso) | 64K-147K | MLX safetensors 4-bit | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.8-27B-MLX-8bit | 27B (denso) | 80K-256K | MLX safetensors 8-bit | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27B (denso, con visión) | hasta 1M en servicio alojado | Transformers BF16 | Apache 2.0 | Hugging Face, vLLM, SGLang |

La comparación con modelos de otros fabricantes (Llama, Mistral, Gemma) no está disponible en la información proporcionada; no se han publicado benchmarks de tareas que permitan situar Qwen3.8-27B frente a ellos.

## Limitaciones y advertencias

- Esta conversión es solo texto: se omiten el torre de visión y la capa MTP del modelo base, por lo que no puede procesar imágenes ni vídeo aunque Qwen3.8-27B sí lo haga.
- La cuantización a 6 bits introduce una divergencia medible frente a BF16: KL de 0,0019 en WikiText-2 y top-1 del 97,3 %, con degradación mayor en dominios fuera de la distribución de calibración.
- El contexto efectivo depende de la memoria disponible; en 36-48 GB conviene planificar 64K-128K, no el máximo teórico del modelo base.
- Riesgo de alucinación inherente a los modelos generativos; el modo pensamiento activado por defecto puede aumentar la latencia y el consumo de tokens si no se desactiva explícitamente.
- Sesgos conocidos: no documentados en la información disponible; se recomienda evaluar en el dominio de aplicación antes de producción.
- Idiomas soportados: no disponibles; la model card no detalla cobertura lingüística.
- Requiere `mlx-lm` 0.32.2 o superior y hardware Apple Silicon; no es portable a CUDA sin reconversión.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero `NOTICE` por las técnicas de cuantización empleadas (OBS y block reconstruction).
- El recuento de descargas (612) y de likes (0) es bajo; el soporte de la comunidad sobre esta conversión concreta es limitado.

## Enlaces

- [Xylolabs/Qwen3.8-27B-MLX-6bit en Hugging Face](https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-6bit)
- [Modelo base Qwen/Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B)
- [Variante MLX 8-bit](https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-8bit)
- [Variante MLX 4-bit](https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-4bit)
- [Variante MLX 3-bit](https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-3bit)
- [Repositorio MLX](https://github.com/ml-explore/mlx)
- [Repositorio tensix-bfp-gptq de Xylolabs](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [Qwen Cloud: overview de Qwen3.8-27B](https://www.qwencloud.com/models/qwen3.8-27b)
