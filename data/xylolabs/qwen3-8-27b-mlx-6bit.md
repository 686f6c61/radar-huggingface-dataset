# Xylolabs/Qwen3.8-27B-MLX-6bit

## Resumen

Qwen3.8-27B-MLX-6bit es una conversión cuantizada a 6 bits del modelo Qwen/Qwen3.8-27B, publicada por Xylolabs para su uso con la librería MLX de Apple en equipos con Apple Silicon. El modelo base es un transformer denso de la familia Qwen3.8, la generación más reciente de la saga de modelos abiertos de Alibaba Qwen, y está diseñado como un modelo nativo visión-lenguaje con control flexible de razonamiento. Esta conversión concreta es solo texto: se omiten la torre de visión y la capa MTP del modelo original.

El interés de esta ficha reside en que ofrece un modelo de aproximadamente 27.000 millones de parámetros (26.895.993.856 según los pesos safetensors) en un paquete de 21,9 GB que cabe en Macs con 36-48 GB de memoria unificada, manteniendo una calidad cercana al BF16 de referencia según las métricas de divergencia KL publicadas por el autor. La cuantización se ha realizado con OBS de Hessiano completo y reconstrucción por bloques, con escalas y sesgos en float16 y grupo de tamaño 64.

La licencia es Apache 2.0, lo que facilita el uso comercial, y la arquitectura base combina atención estándar con capas de atención lineal, lo que explica el desglose por clases de tensores que aparece en la model card. Es relevante ahora porque permite ejecutar localmente en hardware de consumo Apple un modelo de casi 27B con contexto configurable entre 64K y 128K en esta cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con capas de atención estándar y atención lineal (familia Qwen3.5/Qwen3.8) |
| Parametros totales | 26.895.993.856 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 64K-128K en esta cuantización de 6 bits según la tabla de hardware del autor; 256K en la variante de 8 bits con 64-512 GB |
| Tipos de cuantizacion | 6 bits afín (6,50 bpw), grupo de tamaño 64, escalas y sesgos en float16; normas y parámetros no cuantizados en float16 (A_log en bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería mlx-lm 0.32.2 |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso construido sobre la base arquitectónica de Qwen3.5, según indica la model card. La conversión de Xylolabs distribuye las capas cuantizadas de la siguiente forma: 16 capas con proyecciones de auto-atención (`q`, `k`, `v`, `o`), 48 capas con proyecciones de atención lineal (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`) y 64 capas con proyecciones MLP (`gate`, `up`, `down`). Esta mezcla de atención estándar y atención lineal es la innovación estructural más destacable de la familia.

El proceso de cuantización emplea OBS de Hessiano completo con reconstrucción por bloques, según el aviso del autor, y se ha calibrado contra una referencia BF16 ejecutada en GPU completa (con control de auto-KL de 0,000000). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La model card del modelo base menciona control flexible de razonamiento con modo thinking activado por defecto, desactivable por petición, y un parámetro `reasoning_effort` para ajustar la profundidad del razonamiento, además de retención del contexto de razonamiento de mensajes históricos.

## Capacidades

- Generación de texto y conversación multi-turno, con modo thinking activado por defecto y desactivable mediante configuración de plantilla de chat.
- Razonamiento con profundidad ajustable mediante el parámetro `reasoning_effort` del modelo base.
- Capacidades de codificación, trabajo profesional, investigación y tareas agénticas de horizonte largo, según los destacados del modelo base.
- Ejecución de agentes con planificación autónoma y manejo de retroalimentación del entorno.
- Capacidades de visión y vídeo en el modelo base, aunque la torre de visión se omite en esta conversión MLX de solo texto.
- Compatibilidad con arneses y herramientas de desarrollo populares, según el modelo base.
- Capacidades multilingües: no disponible en detalle en la información proporcionada.

## Casos de uso

- Asistencia de código en local: el modelo puede generar y revisar código en un Mac con 36-48 GB de memoria unificada, sin depender de servicios en la nube, gracias a su ventana de 64K-128K tokens en esta cuantización.
- Agentes autónomos de larga duración: su capacidad de planificación y manejo de retroalimentación del entorno lo hace adecuado para pipelines multi-paso que requieren mantener contexto durante muchas iteraciones.
- Análisis de documentos extensos: con 64K-128K de contexto puede procesar informes, contratos o bases de código completas en una sola pasada, útil para investigación y revisión técnica.
- Razonamiento matemático y analítico: el modo thinking y el ajuste de `reasoning_effort` permiten equilibrar latencia y profundidad según la tarea, adecuado para problemas que requieren cadenas de razonamiento largas.
- Prototipado y experimentación en investigación: al ser Apache 2.0 y ejecutable en hardware Apple, sirve para validar hipótesis sobre modelos de 27B sin infraestructura GPU.
- Atención al cliente o asistentes conversacionales: la conversación multi-turno con contexto largo y el control de thinking permiten respuestas directas cuando se desactiva el razonamiento, reduciendo latencia.
- Automatización de tareas de oficina y trabajo profesional: generación de borradores, resúmenes y transformación de contenido con calidad cercana al BF16 según las métricas del autor.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para el modelo base. Sí incluye métricas de fidelidad de la cuantización frente a la referencia BF16 en GPU completa:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 28,580 GB | 0,000384 | 99,186% | 0,001776 | 99,294% | 0,000244 | 99,078% | 7/7 |
| MLX 6-bit | 21,856 GB | 0,001938 | 97,304% | 0,005080 | 97,804% | 0,003460 | 97,755% | 7/7 |
| MLX 4-bit | 15,133 GB | 0,024419 | 92,245% | 0,033275 | 93,908% | 0,044713 | 92,137% | 7/7 |
| MLX 3-bit | 13,401 GB | 0,071032 | 88,755% | 0,134871 | 88,892% | 0,124342 | 88,147% | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 21,9 GB para los pesos de esta cuantización de 6 bits; el autor recomienda 36-48 GB de memoria unificada para contexto de 64K-128K.
- GPU recomendadas: Apple Silicon con memoria unificada; el autor cita Mac Studio M5 Max de 40 núcleos GPU con 48 GB para la variante de 8 bits.
- Cabe en GPU de consumo: sí, en Macs con 36-48 GB de memoria unificada; para 24 GB el autor recomienda la variante de 4 bits (15,1 GB) o la de 3 bits (13,4 GB).
- Opciones de despliegue: `mlx-lm` versión 0.32.2 mediante `mlx_lm.generate` y `mlx_lm.chat`. No está pensado para vLLM, llama.cpp, Ollama ni TGI, que no soportan este formato MLX.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.8-27B-MLX-6bit | 26,9B | 64K-128K (esta cuantización) | Apache 2.0 | safetensors MLX | Hugging Face, 0 descargas |
| Xylolabs/Qwen3.8-27B-MLX-8bit | 26,9B | 80K-256K según hardware | Apache 2.0 | safetensors MLX | Hugging Face |
| Xylolabs/Qwen3.8-27B-MLX-4bit | 26,9B | 64K-147K | Apache 2.0 | safetensors MLX | Hugging Face |
| Qwen/Qwen3.8-27B (BF16) | 26,9B | No disponible | Apache 2.0 | safetensors Transformers | Hugging Face, vLLM, SGLang, TokenSpeed |

Las variantes 8-bit y 4-bit del mismo autor son las alternativas más directas: la de 8 bits ofrece mayor fidelidad (KL de 0,000384 frente a 0,001938 en WikiText-2) a cambio de 28,6 GB, mientras que la de 4 bits reduce el tamaño a 15,1 GB con un aumento notable de la divergencia (KL de 0,024419).

## Limitaciones y advertencias

- Esta conversión es solo texto: la torre de visión y la capa MTP del modelo base se han omitido, por lo que no puede procesar imágenes ni vídeo.
- La cuantización a 6 bits introduce divergencia respecto al BF16: la concordancia top-1 es del 97,3-97,8% según el conjunto de evaluación, no del 100%.
- El modelo base no publica benchmarks de tareas en la información disponible, lo que dificulta comparar su rendimiento real con alternativas.
- Los idiomas soportados no están especificados en la información proporcionada; no se puede confirmar cobertura multilingüe concreta.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la información disponible.
- El formato MLX limita el despliegue a hardware Apple Silicon y a `mlx-lm`; no es compatible con vLLM, SGLang, llama.cpp ni TGI.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo NOTICE del repositorio por si incluye condiciones adicionales sobre la conversión.
- El modo thinking está activado por defecto, lo que incrementa la latencia si no se desactiva mediante la configuración de plantilla de chat.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación independiente de las métricas publicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-3bit
- Librería MLX: https://github.com/ml-explore/mlx
- Repositorio de herramientas de cuantización del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Servicio alojado Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
