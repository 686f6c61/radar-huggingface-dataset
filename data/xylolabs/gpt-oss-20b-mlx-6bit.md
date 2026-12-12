# Xylolabs/gpt-oss-20b-MLX-6bit

## Resumen

`gpt-oss-20b-MLX-6bit` es una cuantización de 6 bits del modelo `openai/gpt-oss-20b`, publicada por Xylolabs para su uso con la librería MLX en hardware Apple Silicon. El modelo base es un transformer con arquitectura Mixture of Experts (MoE) desarrollado por OpenAI, con 20.914 millones de parámetros totales y aproximadamente 3.600 millones de parámetros activos por token, diseñado para razonamiento, tareas agénticas y uso general con baja latencia.

Esta versión concreta aplica una técnica de cuantización denominada Full-Hessian Block-OBS combinada con GPTQ intra-bloque, preservando los pesos de los expertos MoE en su formato nativo MXFP4 de 4 bits (sin recuantizar) y aplicando 6 bits afines a las capas de atención y a `lm_head`. El resultado ocupa 11,8 GB en disco, lo que permite ejecutar el modelo en equipos con memoria unificada de 16 GB o más.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue local en Mac para un modelo de razonamiento de OpenAI con licencia Apache 2.0, manteniendo una fidelidad alta respecto al modelo original (KL de 0,064 en WikiText-2 y 83,55 % de acuerdo top-1). No obstante, al ser una cuantización de la comunidad con cero descargas y cero likes en el momento de la consulta, debe evaluarse con cautela antes de usarla en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con decodificación autorregresiva |
| Parametros totales | 20.914.755.648 (≈20,9 mil millones) |
| Parametros activos | ≈3.600 millones (3,6B, según model card de OpenAI) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | 6 bits afines (gs=64) en atención y `lm_head`; 8 bits (gs=64) en embeddings y router; MXFP4 nativo (4 bits, gs=32) en expertos MoE; BF16 en RMSNorms, attention sinks y biases |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 11,8 GB |
| Libreria | mlx |
| Modelo base | openai/gpt-oss-20b |
| Fecha de creacion | 2026-12-12 |

## Arquitectura y entrenamiento

El modelo base `gpt-oss-20b` es un transformer con capas MoE que activa aproximadamente 3,6 mil millones de parámetros de un total de 20,9 mil millones por token. OpenAI indica que los pesos de los expertos fueron post-entrenados con cuantización MXFP4, lo que reduce el requisito de memoria a unos 16 GB para el modelo original. El modelo se entrenó con el formato de respuesta harmony, y la model card advierte que debe usarse exclusivamente con dicho formato para funcionar correctamente.

La versión de Xylolabs no reentrena el modelo, sino que recuantiza selectivamente: mantiene los expertos MoE en MXFP4 bit-exacto respecto al original, aplica 6 bits afines con grupo de tamaño 64 a las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y a `lm_head` mediante un algoritmo Full-Hessian OBS de dos pasadas con reconstrucción por bloques, y deja embeddings y router en 8 bits. Las normas RMSNorm, attention sinks y biases se conservan en BF16 sin pérdida. La model card reporta métricas de divergencia KL medidas contra una referencia completa en GPU (expertos MXFP4 nativos y capas no-expertas en BF16), con control de auto-KL de 0,000000.

## Capacidades

- Generación de texto y razonamiento con esfuerzo configurable (low, medium, high) según la model card de OpenAI.
- Cadena de pensamiento completa y accesible (full chain-of-thought) para depuración; no pensada para mostrarse al usuario final.
- Capacidades agénticas nativas: function calling, navegación web y ejecución de código Python según la documentación de OpenAI.
- Soporte de Structured Outputs.
- Formato de respuesta harmony obligatorio para un funcionamiento correcto.
- Capacidades multilingües: no disponible en la información proporcionada.
- Fine-tuning: la model card del base indica que es ajustable, aunque esta cuantización concreta no documenta recetas de fine-tuning.

## Casos de uso

- Razonamiento local en Mac: ejecución de tareas de razonamiento multi-paso en equipos Apple Silicon con 16 GB o más de memoria unificada, aprovechando MLX y el tamaño de 11,8 GB del repositorio.
- Asistente de código en el escritorio: generación y revisión de código en local sin enviar datos a la nube, con la ventaja de privacidad y la licencia Apache 2.0 para integración comercial.
- Automatización agéntica con tool calling: construcción de agentes que invocan funciones y APIs mediante el soporte nativo de function calling del modelo base, ejecutados en hardware de consumo.
- Prototipado de pipelines de razonamiento: uso del modo de esfuerzo configurable para comparar latencia y calidad en fases de diseño antes de migrar a infraestructura GPU.
- Educación e investigación: experimentación con modelos MoE cuantizados y análisis de la fidelidad de la cuantización 6 bits frente al original, gracias a las métricas KL publicadas.
- Despliegue de bajo coste en entornos Apple: sustitución de instancias GPU en la nube por estaciones de trabajo Mac para cargas de generación de texto no críticas.
- Procesamiento por lotes de documentos: generación de resúmenes y extracción de información en local, siempre que se valide la calidad frente al modelo sin cuantizar.

## Benchmarks y rendimiento

La model card de Xylolabs publica métricas de fidelidad respecto a la referencia completa, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). Se reproducen a continuación los datos disponibles:

| Variante | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 11,772 | 0,063642 | 83,55 % | 0,086693 | 84,29 % | 0,065725 | 86,83 % | 7/7 |
| Xylolabs MLX 8-bit | 12,076 | 0,050752 | 86,03 % | 0,070100 | 85,93 % | 0,051645 | 88,58 % | 7/7 |
| Xylolabs MLX 4-bit | 11,468 | 0,090175 | 78,58 % | 0,140215 | 77,64 % | 0,098732 | 82,03 % | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible para esta cuantización concreta. Las evaluaciones del modelo base por parte de OpenAI no se incluyen en los datos proporcionados.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al menos 12 GB para cargar los pesos (11,8 GB de repositorio); se recomienda 16 GB o más de memoria unificada para margen de contexto y caché KV.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no está pensado para GPU NVIDIA o AMD.
- GPU de consumo: no aplica en el sentido tradicional; el equivalente es un Mac con memoria unificada suficiente. No cabe en GPUs de consumo con 8 GB.
- Opciones de despliegue: `mlx_lm.generate` según la model card; también `mlx-lm` como librería. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en esta variante MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gpt-oss-20b-MLX-6bit | 20,9B totales / 3,6B activos | no disponible | 6 bits (MLX) | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/gpt-oss-20b-MLX-8bit | 20,9B totales / 3,6B activos | no disponible | 8 bits (MLX) | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/gpt-oss-20b-MLX-4bit | 20,9B totales / 3,6B activos | no disponible | 4 bits (MLX) | Apache 2.0 | Hugging Face, MLX |
| openai/gpt-oss-20b (base) | 20,9B totales / 3,6B activos | no disponible | MXFP4 nativo | Apache 2.0 | Hugging Face, múltiples runtimes |

La comparativa se limita a las variantes publicadas por el mismo autor y al modelo base, ya que no se dispone de datos de otros modelos comparables en la información proporcionada. La variante de 6 bits ofrece un equilibrio entre tamaño (11,772 GB) y fidelidad (KL 0,064), situándose entre la de 4 bits (más pequeña pero con KL 0,090) y la de 8 bits (mejor fidelidad pero mayor tamaño).

## Limitaciones y advertencias

- Modelo de la comunidad con cero descargas y cero likes en el momento de la consulta; no ha sido validado de forma independiente.
- Es una cuantización: introduce divergencia respecto al original (KL de 0,064 en WikiText-2 y 83,55 % de acuerdo top-1), lo que puede degradar tareas sensibles a la precisión.
- Requiere el formato harmony de OpenAI; usarlo con otro formato produce resultados incorrectos según la model card del base.
- La cadena de pensamiento no debe mostrarse al usuario final según las indicaciones de OpenAI.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas para esta cuantización.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento multilingüe equivalente al del modelo sin cuantizar.
- Longitud de contexto: no disponible; conviene verificar la configuración del modelo base antes de usarlo con contextos largos.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe cumplir las condiciones del modelo base y de la librería MLX.
- Compatibilidad limitada a MLX y Apple Silicon; no es portable a otros runtimes sin conversión adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-6bit
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Variante 8 bits: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-4bit
- Paper del modelo: https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Formato harmony: https://github.com/openai/harmony
- Guías de OpenAI Cookbook: https://cookbook.openai.com/topic/gpt-oss
- Repositorio gpt-oss: https://github.com/openai/gpt-oss
- Sitio del modelo: https://gpt-oss.com
