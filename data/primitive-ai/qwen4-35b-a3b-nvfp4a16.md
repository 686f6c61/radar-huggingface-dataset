# primitive-ai/Qwen4-35B-A3B-NVFP4A16

## Resumen

Qwen4-35B-A3B-NVFP4A16 es una cuantización de la familia Qwen4-35B-A3B publicada por primitive-ai. Se trata de un modelo multimodal (image-text-to-text) de arquitectura Mixture of Experts con 35B parámetros nominales y 3B activos por token, más una tabla de embeddings n-gram de 20B parámetros y una capa MTP de 2B. El checkpoint real en safetensors suma 56.823.261.843 parámetros, coherente con esa suma de componentes. La build reduce el peso de 113,65 GB (BF16) a 46,87 GB manteniendo activaciones en BF16 y cuantizando solo los pesos de los expertos enrutados a NVFP4.

El interés de esta versión es práctico: permite servir un modelo de 35B-A3B con ventana de 32.768 tokens en una única GPU de 96 GB (RTX PRO 6000 Blackwell), con un pool de KV cache de 4.410.745 tokens frente a los 1.331.415 del release BF16. El autor reporta 1.004 tok/s a concurrencia 32 y 157,7 tok/s en un solo stream, con una deriva de +20,49×10⁻³ nats por token respecto a BF16 y un 94,5% de acuerdo top-1.

La relevancia actual es doble: demuestra que la cuantización selectiva de expertos (W4A16) preserva la calidad del modelo base en tareas de conocimiento y tool calling, y ofrece un camino de despliegue en vLLM con el parser de razonamiento y el speculative decoding MTP ya integrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 40 capas (30 Gated DeltaNet linear-attention + 10 sparse-attention), 256 expertos enrutados (top 8) + 1 experto compartido por capa, 4-stream hyper-connections, capa MTP |
| Parametros totales | 56.823.261.843 (35B nominales + 20B tabla n-gram + 2B capa MTP) |
| Parametros activos | 3B (nominal, según nomenclatura A3B) |
| Longitud de contexto | 32.768 tokens (configuración de servicio recomendada) |
| Tipos de cuantizacion | NVFP4 W4A16 en expertos enrutados (E2M1, escala E4M3 por 16 valores, escala global FP32); tabla n-gram en FP8; resto BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), librería vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina atención lineal Gated DeltaNet en 30 de sus 40 capas con atención dispersa en las 10 restantes, una configuración híbrida pensada para reducir el coste de atención en contextos largos. Cada capa incorpora 256 expertos enrutados con activación top-8 y un experto compartido, además de hyper-conexiones de 4 streams y un encoder de visión de 27 bloques. La capa MTP (multi-token prediction) habilita decodificación especulativa con 3 tokens borrador.

Esta build no reentrena el modelo: es una cuantización post-entrenamiento. Los expertos enrutados (proyecciones gate, up y down de las 40 capas) almacenan pesos NVFP4 con activaciones BF16; la tabla de embeddings n-gram de 20B se copia byte a byte desde Qwen4-35B-A3B-FP8 en FP8; y el resto de módulos (atención, expertos compartidos, routers, hyper-conexiones, capa MTP, embeddings, LM head y encoder de visión) permanecen en BF16 idénticos al release. Las proyecciones gate y up de cada experto comparten una escala global porque vLLM las fusiona. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre etapas de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con modo thinking (etiquetas think) y modo sin thinking, con parsers dedicados en vLLM.
- Comprensión de imagen y texto (pipeline image-text-to-text) mediante encoder de visión de 27 bloques.
- Tool calling y function calling nativo, con parser `qwen4` y soporte de auto tool choice.
- Razonamiento multi-paso y flujos de agente, con presupuesto de tokens de razonamiento configurable.
- Decodificación especulativa MTP con 3 tokens borrador para acelerar la generación.
- Capacidades multilingües: no disponible en la información proporcionada.
- Generación de código y matemáticas: no hay datos específicos publicados en la información disponible, aunque la suite de conocimiento y tool calling sugiere competencia general.

## Casos de uso

- Atención al cliente automatizada: con 32.768 tokens de contexto y un pool de KV cache de más de 4 millones de tokens en una sola tarjeta de 96 GB, el modelo puede mantener conversaciones multi-turno largas y gestionar colas concurrentes (64 secuencias configuradas) sin degradar el throughput.
- Agentes con tool calling en producción: el soporte nativo de function calling con parser `qwen4` y auto tool choice permite integrar el modelo en orquestadores de agentes que invocan APIs, bases de datos o servicios internos, con una puntuación de 84,0 en la suite de tool calling del autor.
- Asistentes sobre documentación técnica con imágenes: el pipeline image-text-to-text permite responder preguntas sobre capturas, diagramas y documentación escaneada junto a texto, útil en soporte de producto o mesas de ayuda internas.
- Generación y revisión de código en pipelines de CI/CD: el modelo puede actuar como revisor automático de pull requests o generador de parches, con el modo thinking activado para tareas de razonamiento y desactivado para respuestas rápidas de formato.
- Extracción estructurada de información: con tool calling y contexto largo, se puede usar para convertir informes, correos o transcripciones en JSON validado contra un esquema, reduciendo la necesidad de post-procesado.
- Despliegue en una sola GPU para equipos pequeños: al caber en una RTX PRO 6000 Blackwell de 96 GB con 46,87 GB de pesos, permite servir un modelo de 35B-A3B sin clúster multi-GPU, con 157,7 tok/s en un stream y 1.004 tok/s a concurrencia 32.
- Investigación sobre cuantización: la disponibilidad de variantes NVFP4 W4A4, W4A16 y mixta NVFP4/FP8 del mismo modelo base permite estudiar el impacto de cada esquema en deriva, acuerdo top-1 y precisión de tareas.

## Benchmarks y rendimiento

Datos medidos por el autor en una RTX PRO 6000 Blackwell (96 GB). La accuracy proviene de una suite de conocimiento de 1.170 ítems y una de tool calling de 200 ítems, a temperature 0.6, top_p 0.95, top_k 20, thinking activado, presupuesto de 16.384 tokens y concurrencia 32. El throughput es 8K de entrada / 512 de salida, sin prefix cache.

| Build | Formato | Tamano | Deriva (×10⁻³ nats/token) | Acuerdo top-1 | Conocimiento | Tool calling | Abstain | Tok/s @1 | Tok/s @32 |
|---|---|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 | BF16 | 113,65 GB | 0 (referencia) | 100% | 92,1 | 83,1 | 66,7 | 139,0 | 700 |
| NVFP4 (W4A4) | NVFP4 W4A4 expertos, tabla n-gram FP8 | 46,88 GB | +35,61 | 93,5% | 92,7 | 81,9 | 65,0 | 148,1 | 1.077 |
| **Esta build (W4A16)** | NVFP4 W4A16 expertos, tabla n-gram FP8 | 46,87 GB | +20,49 | 94,5% | 92,3 | 84,0 | 64,2 | 157,7 | 1.004 |
| Mixta NVFP4/FP8 | FP8 W8A8 en capas 10-29, NVFP4 W4A16 en el resto | 53,98 GB | +11,37 | 95,1% | 92,4 | 82,7 | 63,3 | 157,6 | 961 |

Notas metodológicas del autor: la deriva y el acuerdo top-1 se calculan sobre 400 trazas (142.894 tokens de completion), con error estándar de 1,49 para esta build. El tool calling es la media de tres ejecuciones por build, con variaciones de hasta 4,0 puntos entre ejecuciones. El conocimiento es una única ejecución por build.

## Requisitos de hardware

- VRAM estimada: 46,87 GB de pesos; con `--gpu-memory-utilization 0.92` en una tarjeta de 96 GB quedan aproximadamente 41 GB para KV cache y buffers. El autor reporta un pool de 4.410.745 tokens con ventana de 32.768.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) es la plataforma validada. Se requiere soporte de NVFP4, por lo que no es viable en GPUs sin ese formato (por ejemplo, generaciones anteriores a Blackwell).
- Consumer GPU: no cabe en tarjetas de 24 GB ni de 48 GB; requiere al menos una GPU de 80-96 GB con soporte NVFP4.
- Despliegue: imagen `vllm/vllm-openai:qwen4` con `--trust-remote-code`, `--kv-cache-dtype nvfp4`, `--attention-config.indexer_kv_dtype fp8`, `--reasoning-parser qwen4`, `--tool-call-parser qwen4` y `--speculative-config '{"method":"mtp","num_speculative_tokens":3}'`. La tabla n-gram se mantiene por defecto en memoria de host (unos 20,5 GB).
- Throughput: 157,7 tok/s en un stream y 1.004 tok/s a concurrencia 32 en una sola tarjeta, según las mediciones del autor.
- Parámetros de muestreo recomendados: temperature 1.0, top_p 0.95, top_k 20 con thinking; temperature 0.7, top_p 0.8, top_k 20, presence_penalty 1.5 sin thinking.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Deriva vs BF16 | Conocimiento | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Esta build (NVFP4 W4A16) | 56,8B totales, 3B activos | 32.768 | +20,49×10⁻³ nats/token | 92,3 | 84,0 | Apache-2.0 | Hugging Face, vLLM |
| Qwen4-35B-A3B NVFP4 (W4A4) | 56,8B totales, 3B activos | 32.768 | +35,61×10⁻³ nats/token | 92,7 | 81,9 | Apache-2.0 | Hugging Face, vLLM |
| Qwen4-35B-A3B mixta NVFP4/FP8 | 56,8B totales, 3B activos | 32.768 | +11,37×10⁻³ nats/token | 92,4 | 82,7 | Apache-2.0 | Hugging Face, vLLM |
| Qwen4-35B-A3B BF16 | 56,8B totales, 3B activos | 32.768 | 0 (referencia) | 92,1 | 83,1 | Apache-2.0 | Hugging Face, vLLM |

No se dispone de datos de benchmarks frente a modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Deriva medible respecto a BF16: +20,49×10⁻³ nats por token y 94,5% de acuerdo top-1; no es una réplica exacta del modelo original.
- El modo "abstain" baja de 66,7 (BF16) a 64,2, lo que sugiere una ligera menor tendencia a rechazar respuestas cuando no sabe.
- La variabilidad entre ejecuciones del tool calling llega a 4,0 puntos, por lo que las diferencias pequeñas entre builds no deben interpretarse como señal robusta.
- Requiere hardware con soporte NVFP4 (Blackwell); no es desplegable en GPUs Ampere o Ada sin conversión adicional.
- La tabla n-gram de 20,5 GB en memoria de host añade requisitos de RAM del sistema además de la VRAM.
- No hay información publicada sobre idiomas soportados ni sobre sesgos conocidos en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje: no se han publicado evaluaciones específicas de factualidad en la información disponible.
- Licencia Apache-2.0 heredada del modelo base, que permite uso comercial; conviene verificar los términos del modelo base Qwen4-35B-A3B por si hubiera condiciones adicionales no reflejadas aquí.
- Es una versión modificada del modelo base; el autor no ofrece garantías sobre el comportamiento en dominios no evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-NVFP4A16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión FP8 del base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Variante NVFP4 W4A4: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-NVFP4
- Variante mixta NVFP4/FP8: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-mixed-NVFP4-FP8
- Web del autor: https://primitive.com
