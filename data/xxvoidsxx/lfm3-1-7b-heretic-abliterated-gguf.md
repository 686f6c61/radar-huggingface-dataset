# xxvoidsxx/LFM3-1.7B-Heretic-Abliterated-GGUF

## Resumen

LFM3-1.7B-Heretic-Abliterated-GGUF es una recopilación de cuantizaciones en formato GGUF del modelo LFM3-1.7B, un modelo de lenguaje de 1.700 millones de parámetros desarrollado originalmente por Liquid AI sobre su arquitectura tri-híbrida y orientado a agentes locales y despliegue en el borde (edge). Esta variante concreta ha sido modificada mediante la técnica de "abliteration" (ablación de las direcciones de rechazo en el espacio de activaciones) por el usuario xxvoidsxx a partir del modelo base Vortecks/LFM3-1.7B-Heretic-Abliterated, lo que elimina los mecanismos de rechazo del ajuste de instrucciones original y da lugar a una versión "uncensored".

El modelo destaca por su ventana de contexto de 256.000 tokens, su soporte para tool calling, salidas estructuradas y su diseño para ejecutarse en hardware modesto. Las cuantizaciones van desde F32 (6,92 GB) hasta IQ3_M (0,87 GB), todas generadas con llama.cpp sin matriz de importancia (cuantización estática). Es relevante para desarrolladores que necesitan un modelo pequeño, multilingüe (16 idiomas) y sin filtros de seguridad para experimentación local, prototipado de agentes o entornos donde el control total del comportamiento del modelo es un requisito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tri-híbrida (Liquid AI), transformer con componentes no estándar |
| Parametros totales | 1,7B (según nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256.000 tokens |
| Tipos de cuantizacion | F32, F16, BF16, Q8_0, Q6_K, Q5_1, Q5_K_M, Q5_K_S, Q5_0, Q4_1, Q4_K_M, IQ4_NL, Q4_K_S, Q4_0, IQ4_XS, Q3_K_L, Q3_K_M, IQ3_M |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (other) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B emplea la arquitectura tri-híbrida de Liquid AI, que combina capas de atención con componentes de estado recurrente o lineal para reducir el coste computacional en contextos largos y en inferencia en el borde. Está diseñado específicamente para agentes locales, llamadas a herramientas y salidas estructuradas, con una ventana de contexto de 256.000 tokens.

Esta versión concreta es una variante "heretic abliterated": se han identificado las direcciones de rechazo en el espacio de activaciones del modelo y se han ablacionado, eliminando el comportamiento de negativa aprendido durante el ajuste de instrucciones. El resultado es un modelo que responde a un rango más amplio de prompts sin las salvaguardas de alineación de seguridad habituales. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Todas las cuantizaciones se generaron con llama.cpp sin matriz de importancia (cuantización estática).

## Capacidades

- Generación de texto conversacional y de uso general.
- Soporte de tool calling y function calling, orientado a agentes locales.
- Salidas estructuradas (JSON y formatos restringidos).
- Razonamiento multi-paso y flujos de agente.
- Capacidades multilingües en 16 idiomas (inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, español, vietnamita, tailandés, indonesio, hindi, ruso y polaco).
- Comportamiento "uncensored": ausencia de rechazos por alineación de seguridad, lo que permite un rango más amplio de prompts.
- Contexto largo de hasta 256.000 tokens para tareas de recuperación y resumen sobre documentos extensos.
- No se mencionan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode) en la información disponible.

## Casos de uso

- Agentes locales en el borde: el modelo puede ejecutarse en dispositivos con recursos limitados (portátiles, mini-PC, Raspberry Pi con suficiente RAM) para gestionar flujos de agente con tool calling y salidas estructuradas, gracias a su tamaño de 1,7B y a las cuantizaciones de ~1 GB.
- Asistente conversacional multilingüe: cubre 16 idiomas, lo que permite atender usuarios en español, árabe, chino, hindi, etc., sin cambiar de modelo, con contexto de 256K tokens para conversaciones largas.
- Procesamiento de documentos extensos: la ventana de 256.000 tokens permite resumir, extraer información o responder preguntas sobre contratos, informes o bases de código completas en una sola pasada.
- Generación de código y scripting en pipelines de CI/CD: con tool calling y salidas estructuradas, puede integrarse en herramientas de automatización para generar parches, comandos o configuraciones.
- Investigación sobre seguridad y alineación: al ser una variante abliterada, sirve para estudiar el efecto de la ablación de direcciones de rechazo en el comportamiento del modelo y comparar con la versión base alineada.
- Prototipado de chatbots sin restricciones de contenido: útil en entornos de investigación o creación donde se necesita control total sobre las respuestas del modelo y no se aplican políticas de moderación.
- Inferencia en CPU con llama.cpp: las cuantizaciones Q4_0, IQ4_NL e IQ4_XS ofrecen repacking en línea para ARM y AVX, lo que permite desplegar el modelo en servidores sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia según el archivo GGUF elegido: F32 ~6,92 GB; F16/BF16 ~3,47 GB; Q8_0 ~1,85 GB; Q6_K ~1,43 GB; Q5_K_M ~1,26 GB; Q4_K_M ~1,10 GB; IQ4_XS ~1,01 GB; IQ3_M ~0,87 GB. A esto hay que sumar el espacio para la caché KV, que crece con la longitud de contexto (hasta 256K tokens).
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU con ≥2 GB de VRAM puede ejecutar las cuantizaciones Q4; para contexto largo se recomienda ≥8 GB.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o Apple Silicon con memoria unificada, usando cuantizaciones Q4/Q5.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, LM Studio, y servidores compatibles con la API de endpoints. No se indica soporte para vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-1.7B-Heretic-Abliterated-GGUF | 1,7B | 256K | lfm1.0 | GGUF en HF |
| LFM3-1.7B (base, Liquid AI) | 1,7B | 256K | lfm1.0 | HF |
| Vortecks/LFM3-1.7B-Heretic-Abliterated | 1,7B | 256K | lfm1.0 | HF |
| Otros modelos de ~1,7B (p. ej. Qwen2.5-1.5B, Llama-3.2-1B) | 1-1,7B | 32K-128K | Apache 2.0 / Llama | HF |

No se dispone de datos de rendimiento comparativo en la información proporcionada. La principal diferencia frente a la versión base es la eliminación de los rechazos por alineación; frente a otros modelos de tamaño similar, destaca el contexto de 256K y el soporte de 16 idiomas.

## Limitaciones y advertencias

- Al ser una variante abliterada, el modelo carece de salvaguardas de seguridad y puede generar contenido dañino, ilegal o sensible; no es adecuado para producción orientada al público sin moderación externa.
- Riesgo de alucinación inherente a modelos de 1,7B, especialmente en tareas de razonamiento complejo o conocimiento factual.
- La cuantización estática sin matriz de importancia puede degradar la calidad en niveles bajos (Q3, IQ3) en comparación con cuantizaciones dinámicas.
- La licencia lfm1.0 (other) puede imponer restricciones al uso comercial; es necesario revisar el texto completo de la licencia antes de desplegar.
- El contexto de 256K tokens exige gran cantidad de memoria para la caché KV; en hardware limitado habrá que reducir la longitud efectiva.
- El recuento de parámetros no está verificado y el tamaño de los pesos no debe inferirse de él.
- No se dispone de información sobre sesgos específicos del modelo ni sobre su comportamiento en idiomas distintos del inglés.

## Enlaces

- Hugging Face: https://huggingface.co/xxvoidsxx/LFM3-1.7B-Heretic-Abliterated-GGUF
- Modelo base en Hugging Face: https://huggingface.co/Vortecks/LFM3-1.7B-Heretic-Abliterated
- Modelo original de Liquid AI: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Web de Liquid AI: https://www.liquid.ai
