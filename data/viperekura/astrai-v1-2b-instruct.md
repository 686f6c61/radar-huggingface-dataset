# ViperEkura/AstrAI-V1-2B-instruct

## Resumen

AstrAI-V1-2B-Instruct es un modelo de lenguaje de 1.997 millones de parámetros (aproximadamente 2B) desarrollado por ViperEkura, diseñado para generación de texto conversacional e instrucciones en inglés y chino. Se distribuye con pesos en formato safetensors y está pensado para cargarse mediante el framework nativo AstrAI del mismo autor, disponible en su repositorio de GitHub. El modelo incorpora dos modos de operación diferenciados: un modo de razonamiento opcional activable por turno y un modo de llamada a funciones con formato propio de herramientas.

La arquitectura es un transformer decoder-only de 24 capas con atención por grupos (GQA) de 16 cabezas de consulta y 4 de clave/valor, dimensión oculta de 2048 y FFN de 8192, con un vocabulario de 131.072 tokens. Soporta una ventana de contexto nativa de 16K tokens, con RoPE extendido hasta 32K según la model card. Su relevancia radica en ofrecer capacidades de razonamiento y tool calling en un tamaño compacto, aunque sus resultados en benchmarks públicos son moderados y la información sobre entrenamiento y licencia es escasa.

El modelo se publicó en octubre de 2026 y se actualizó en diciembre del mismo año, acumulando 214 descargas y 1 like en Hugging Face. La licencia no está especificada en la información disponible, lo que supone una limitación importante para su adopción en producción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA |
| Parametros totales | 1.996.589.056 (aproximadamente 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16K nativo (RoPE hasta 32K) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | No disponible |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only con 24 capas, dimensión oculta de 2048, FFN de 8192 y atención por grupos con 16 cabezas de consulta y 4 de clave/valor. El vocabulario es de 131.072 tokens y los pesos se distribuyen en BF16. La ventana de contexto nativa es de 16K tokens, con RoPE configurado hasta 32K.

La model card no especifica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La innovación técnica destacable es la plantilla de chat, que soporta dos conmutadores ortogonales: `enable_thinking` para activar o desactivar el razonamiento por turno mediante etiquetas think, y `tools` para habilitar el formato de llamada a funciones con etiquetas tool_call y tool_response. El modelo requiere el framework AstrAI para su carga nativa.

## Capacidades

- Generación de texto conversacional e instrucciones en inglés y chino.
- Razonamiento opcional por turno mediante etiquetas think, activable con el conmutador `enable_thinking`.
- Llamada a funciones y tool calling mediante el conmutador `tools`, con formato de etiquetas tool_call y tool_response.
- Razonamiento matemático básico (GSM8K con 37,23 en modo no thinking y 45,87 en modo thinking).
- Generación de código (HumanEval con 46,95 pass@1 en modo greedy).
- Seguimiento de instrucciones (IFEval con 50,09 estricto y 52,87 laxo en prompt).
- Capacidad de recuperación en contexto largo (NIAH con resultados variables entre 70 y 100 según longitud).
- Soporte multilingüe limitado a inglés y chino.

## Casos de uso

- Asistentes conversacionales bilingües inglés-chino: el modelo puede gestionar diálogos multi-turno con 16K tokens de contexto, adecuado para aplicaciones de atención al cliente en ambos idiomas.
- Agentes con tool calling: gracias al soporte de etiquetas tool_call y tool_response, puede integrarse en pipelines de agentes que necesiten invocar APIs o funciones externas de forma estructurada.
- Razonamiento paso a paso bajo demanda: el conmutador `enable_thinking` permite activar el modo de razonamiento solo en consultas complejas, optimizando coste computacional en consultas simples.
- Generación de código asistida: con 46,95 pass@1 en HumanEval, puede emplearse como asistente de autocompletado o generación de fragmentos de código en entornos de desarrollo, aunque con limitaciones en tareas complejas.
- Procesamiento de documentos largos: la ventana de 16K tokens permite resumir o extraer información de documentos de extensión media, con rendimiento decreciente a partir de 8K según NIAH.
- Prototipado e investigación: su tamaño de 2B y formato safetensors facilitan experimentación en entornos con recursos limitados, así como estudios sobre modos de razonamiento y tool calling en modelos pequeños.

## Benchmarks y rendimiento

| Benchmark | Métrica | Non-Thinking | Thinking |
|---|---|---:|---:|
| MMLU | 5-shot accuracy (raw) | 41,62 | — |
| GSM8K | 0-shot chat (flexible extract) | 37,23 | 45,87 |
| IFEval | Strict prompt / instruction | 50,09 / 61,51 | — |
| IFEval | Loose prompt / instruction | 52,87 / 64,27 | — |
| HumanEval | Greedy pass@1 (chat) | 46,95 | — |
| NIAH | 2K / 4K / 8K / 12K / 16K | 100 / 90 / 100 / 70 / 70 | — |

Los resultados corresponden a la model card del autor. IFEval usa el verificador oficial; HumanEval y GSM8K usan prompts de chat con decodificación greedy, y HumanEval ejecuta una completación por tarea.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 4 GB solo para pesos, más overhead de activaciones y caché KV, lo que sitúa el requisito práctico en torno a 6-8 GB.
- En cuantización de 8 bits: aproximadamente 2 GB de pesos; en 4 bits: aproximadamente 1 GB, aunque los tipos de cuantización no están documentados por el autor.
- GPU recomendadas: cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4080 y RTX 4090. Para despliegue en servidor, A100 o H100 son sobredimensionadas para este tamaño.
- Opciones de despliegue: el modelo requiere el framework nativo AstrAI según la model card; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Formato |
|---|---:|---|---|---|---|
| AstrAI-V1-2B-Instruct | 2B | 16K | No disponible | en, zh | safetensors |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K | Apache 2.0 | multilingüe | safetensors, GGUF |
| Llama-3.2-1B-Instruct | 1,2B | 128K | Llama 3.2 Community | multilingüe | safetensors, GGUF |
| Gemma-2-2B-it | 2,6B | 8K | Gemma Terms | multilingüe | safetensors, GGUF |

La comparativa se basa en datos públicos de los modelos alternativos; los resultados de benchmarks de AstrAI no son directamente comparables con los de estos modelos sin una evaluación homogénea. AstrAI destaca por su soporte nativo de tool calling y modo thinking, pero carece de licencia declarada y de ecosistema de despliegue amplio.

## Limitaciones y advertencias

- Licencia no especificada: no se puede garantizar el uso comercial sin contactar con el autor.
- Idiomas limitados a inglés y chino; no hay soporte documentado para castellano.
- Resultados moderados en benchmarks: MMLU de 41,62 y HumanEval de 46,95 indican capacidad limitada en conocimiento general y código.
- Rendimiento en contexto largo decreciente: NIAH baja a 70 en 12K y 16K tokens, lo que limita la fiabilidad en documentos extensos.
- Riesgo de alucinación inherente a modelos de 2B sin datos publicados sobre alineación o mitigación.
- Dependencia del framework AstrAI: no se documenta compatibilidad con herramientas estándar de despliegue, lo que dificulta la integración en producción.
- Sin información sobre sesgos, dataset de entrenamiento ni procesos de RLHF/DPO.
- Fecha de creación futura (2026) en los metadatos, lo que puede indicar inconsistencias en la publicación.

## Enlaces

- Hugging Face: https://huggingface.co/ViperEkura/AstrAI-V1-2B-instruct
- Repositorio del framework AstrAI: https://github.com/ViperEkura/AstrAI
