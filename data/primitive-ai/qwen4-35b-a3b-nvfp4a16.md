# primitive-ai/Qwen4-35B-A3B-NVFP4A16

## Resumen

Qwen4-35B-A3B-NVFP4A16 es una compilación cuantizada del modelo multimodal Qwen4-35B-A3B publicado por el laboratorio primitive-ai. Se trata de un transformer MoE híbrido con 40 capas que combina 30 capas de atención linear Gated DeltaNet con 10 capas de atención dispersa, y que incorpora además una tabla de embeddings n-grama de 20B parámetros y una capa MTP (multi-token prediction) de 2B. El pipeline declarado es image-text-to-text, por lo que el modelo procesa imagen y texto.

La particularidad de esta build es la estrategia de cuantización selectiva: solo los pesos de los 256 expertos enrutados de cada capa se almacenan en NVFP4 (formato E2M1 con escala E4M3 por cada 16 valores y una escala global FP32), mientras que las activaciones permanecen en BF16. El resto de módulos (atención, expertos compartidos, routers, hyper-connections, capa MTP, embeddings, LM head y encoder de visión) se mantienen en BF16 byte a byte idénticos al release original. La tabla n-grama se copia en FP8 desde Qwen4-35B-A3B-FP8.

El resultado es un checkpoint de 46,87 GB frente a los 113,65 GB del release BF16, con una deriva de +22,54×10⁻³ nats por token respecto a BF16 y un acuerdo top-1 del 94,3%. Está pensado para servirse con la imagen `vllm/vllm-openai:qwen4` y aprovecha el formato NVFP4 del KV cache para el que Qwen entrenó el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 30 capas Gated DeltaNet (atención linear) + 10 capas de atención dispersa; 4-stream hyper-connections; encoder de visión de 27 bloques |
| Parametros totales | 56.823.261.843 (según safetensors); el modelo base declara 35B + 20B de tabla n-grama + 2B de capa MTP |
| Parametros activos | 3B (modelo base) |
| Longitud de contexto | 32.768 tokens en la configuración de referencia medida (ventana usada en las pruebas) |
| Tipos de cuantizacion | NVFP4 (W4A16) en expertos enrutados; FP8 en tabla n-grama; BF16 en el resto |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors; librería vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 35B parámetros totales y 3B activos, distribuidos en 40 capas. Cada capa contiene 256 expertos enrutados con top-8 y un experto compartido. La mitad mayoritaria de la profundidad (30 capas) usa Gated DeltaNet, un mecanismo de atención linear, mientras que las 10 restantes emplean atención dispersa. El modelo incorpora además 4-stream hyper-connections, una tabla de embeddings n-grama de 20B parámetros, una capa MTP de 2B y un encoder de visión de 27 bloques.

Esta build concreta no reentrena el modelo: parte de Qwen/Qwen4-35B-A3B y aplica cuantización post-entrenamiento. Los expertos enrutados (proyecciones gate, up y down de las 40 capas) pasan a NVFP4 con activaciones en BF16; las proyecciones gate y up de cada experto comparten una escala global porque vLLM las fusiona. La tabla n-grama se sustituye por la versión FP8 de Qwen4-35B-A3B-FP8, y `text_config.ple_embedding_dtype` se fija a `float8_e4m3fn` para que la imagen cargue esa tabla. El resto de módulos permanece byte-idéntico al release. No se dispone de información sobre el dataset de entrenamiento original ni sobre las fases de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento (thinking) activable.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante encoder de visión de 27 bloques.
- Tool calling y function calling: la receta de Qwen añade `--reasoning-parser qwen4 --tool-call-parser qwen4 --enable-auto-tool-choice`.
- Decodificación especulativa mediante la capa MTP (`--speculative-config '{"method":"mtp","num_speculative_tokens":3}'`).
- Capacidades multilingües: no disponible en la información proporcionada.
- Razonamiento con presupuesto de tokens configurable (las pruebas usan 16.384 tokens de presupuesto).
- Gestión de contexto largo gracias a la ventana de 32.768 tokens y al pool KV ampliado.

## Casos de uso

- Asistencia con documentos e imágenes: el pipeline image-text-to-text permite extraer información de capturas, diagramas o PDFs renderizados y razonar sobre ellos con la ventana de 32.768 tokens.
- Agentes con tool calling en producción: la integración con los parsers `qwen4` de vLLM permite encadenar llamadas a funciones y razonamiento multi-paso en flujos automatizados.
- Generación de código en pipelines de CI/CD: el modo thinking con presupuesto de tokens y el soporte de tool calling permiten integrar el modelo en revisión de parches y generación de tests.
- Servicio de chat multi-turno a escala: con `--max-num-seqs 64` y throughput medido de 1.084 tok/s a concurrencia 32 en una RTX PRO 6000 Blackwell, es viable para atención al cliente con contexto largo.
- Despliegue en hardware de 96 GB: la build de 46,87 GB deja espacio para un pool KV de 4.410.745 tokens a ventana de 32.768, lo que habilita sesiones concurrentes largas en una sola tarjeta.
- Investigación sobre cuantización: sirve como referencia reproducible para estudiar el impacto de W4A16 selectivo frente a W4A4 y BF16, con métricas de deriva y acuerdo top-1 publicadas.
- Razonamiento con decodificación especulativa: activando la capa MTP se puede reducir la latencia en cargas de generación larga manteniendo la calidad del release.

## Benchmarks y rendimiento

Datos medidos en una RTX PRO 6000 Blackwell (96 GB). La accuracy procede de una suite de conocimiento de 1.170 ítems y una suite de tool calling de 200 ítems, a temperature 0,6 / top_p 0,95 / top_k 20 con thinking activo, presupuesto de 16.384 tokens y concurrencia 32. El throughput es 8K entrada / 512 salida, sin prefix cache.

| build | formato | tamaño | deriva (×10⁻³ nats/token) | acuerdo top-1 | knowledge | call | abstain | finished | tok/s @1 | tok/s @32 |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 (release Qwen) | BF16 | 113,65 GB | 0 (referencia) | 100% | 92,1 | 83,1 | 66,7 | 99,6% | 139,0 | 700 |
| NVFP4 (W4A4) | NVFP4 W4A4 expertos, tabla FP8, resto BF16 | 46,88 GB | +38,38 | 93,2% | 93,0 | 80,6 | 63,3 | 99,7% | 145,6 | 1.084 |
| **esta build (W4A16)** | NVFP4 W4A16 expertos, tabla FP8, resto BF16 | 46,87 GB | +22,54 | 94,3% | pendiente | pendiente | pendiente | pendiente | pendiente | pendiente |
| mixed NVFP4/FP8 | NVFP4 W4A4 expertos, proyecciones de atención FP8, tabla FP8 | 45,60 GB | +44,57 | 92,9% | pendiente | 78,1 | 61,7 | pendiente | pendiente | pendiente |

La deriva y el acuerdo top-1 se calculan sobre 400 trazas (142.894 tokens de completion); el error estándar por traza para esta build es 1,64. El tool calling se mide con tres ejecuciones por build, con variaciones de hasta 3,0 puntos en la puntuación agrupada. Las celdas marcadas como pendientes no estaban disponibles en el momento de la publicación.

## Requisitos de hardware

- VRAM estimada: 46,87 GB de pesos; con `--gpu-memory-utilization 0.92` en una tarjeta de 96 GB el pool KV admite 4.410.745 tokens a ventana de 32.768.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) es la plataforma de referencia medida; se requiere soporte de NVFP4, por lo que las GPU consumer con arquitectura anterior a Blackwell no son adecuadas para este formato.
- Cabe en GPU consumer: no disponible; el formato NVFP4 y el tamaño de 46,87 GB lo sitúan fuera del rango de tarjetas consumer habituales.
- Opciones de despliegue: imagen `vllm/vllm-openai:qwen4` de vLLM con `--trust-remote-code`; la tabla n-grama se mantiene por defecto en memoria host (unos 20,5 GB).
- Latencia y throughput: 145,6 tok/s a concurrencia 1 y 1.084 tok/s a concurrencia 32 para la build NVFP4 W4A4; los valores de esta build W4A16 están pendientes de medición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Deriva vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 (Qwen) | 35B + 20B n-grama + 2B MTP | 32.768 (config. medida) | 0 (referencia) | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-NVFP4 (primitive-ai) | 35B + 20B n-grama + 2B MTP | 32.768 (config. medida) | +38,38×10⁻³ nats/token | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-mixed-NVFP4-FP8 (primitive-ai) | 35B + 20B n-grama + 2B MTP | 32.768 (config. medida) | +44,57×10⁻³ nats/token | Apache-2.0 | Hugging Face |
| Esta build (NVFP4A16) | 35B + 20B n-grama + 2B MTP | 32.768 (config. medida) | +22,54×10⁻³ nats/token | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Deriva medible respecto a BF16: +22,54×10⁻³ nats por token y acuerdo top-1 del 94,3%, lo que implica divergencias en la generación frente al release original.
- Las métricas de knowledge, tool calling, abstain y finished para esta build están pendientes; no hay evidencia publicada de su calidad en esas suites.
- Requiere hardware con soporte NVFP4 (Blackwell); no es desplegable en GPU consumer convencionales.
- La tabla n-grama de 20,5 GB se mantiene por defecto en memoria host, lo que añade requisitos de RAM al servidor.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; aplican los riesgos habituales del modelo base.
- Idiomas soportados: no disponible.
- Licencia Apache-2.0 heredada del modelo base, que permite uso comercial; al ser una versión modificada, conviene conservar los avisos de atribución correspondientes.
- El checkpoint usa compressed-tensors y `--trust-remote-code`; la carga fuera de la imagen vLLM recomendada puede no funcionar correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-NVFP4A16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión FP8 del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Build NVFP4 W4A4: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-NVFP4
- Build mixed NVFP4/FP8: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-mixed-NVFP4-FP8
- Sitio del autor: https://primitive.com
