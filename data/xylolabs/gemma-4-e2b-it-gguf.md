# Xylolabs/gemma-4-E2B-it-GGUF

## Resumen

Gemma 4 E2B IT es un modelo de lenguaje de Google disponible en formato GGUF, cuantizado por Xylolabs para su uso con llama.cpp. Esta ficha describe la versión cuantizada publicada en Hugging Face bajo el identificador `Xylolabs/gemma-4-E2B-it-GGUF`, que incluye los pesos de texto del modelo original con las torres de visión y audio omitidas en el paquete principal, aunque se ofrecen ficheros `mmproj` separados para entrada multimodal.

El modelo cuenta con aproximadamente 4.647 millones de parámetros totales (según los datos de safetensors del modelo base) y está orientado a generación de texto conversacional. La cuantización permite ejecutarlo en hardware de consumo, con ficheros que van desde 1,98 GB (IQ1_S) hasta 4,95 GB (Q8_0), lo que lo hace accesible en GPUs de gama media y alta, así como en CPU.

La relevancia de esta publicación radica en que Xylolabs proporciona una matriz completa de cuantizaciones (Q2 a Q6, además de variantes IQ) con métricas de fidelidad respecto a BF16 (KL divergence y top-1 agreement) sobre conversaciones retenidas, lo que permite a los desarrolladores elegir el equilibrio entre tamaño y calidad de forma informada. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, detalles no disponibles en la información proporcionada) |
| Parametros totales | 4.647.450.147 |
| Parametros activos | no disponible |
| Longitud de contexto | 128K (según tabla de hardware de la model card) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ4_NL, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con ficheros mmproj separados para multimodal) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base `google/gemma-4-E2B-it` más allá de su pertenencia a la familia Gemma 4 y su pipeline de text-generation. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal.

Lo que sí se documenta es el proceso de cuantización realizado por Xylolabs: se generaron múltiples variantes GGUF con distintos esquemas de cuantización (K-quants e I-quants), utilizando un fichero `imatrix` (5,66 MB) para guiar la cuantización. La model card incluye métricas de fidelidad respecto a BF16 sobre WikiText-2, conversaciones retenidas en la plantilla de chat del modelo y un conjunto held-out, reportando KL divergence y top-1 agreement para cada cuantización. Además, se ofrecen ficheros `mmproj` en BF16 (0,987 GB) y Q8_0 (0,557 GB) para habilitar entrada multimodal mediante `llama-mtmd-cli`.

## Capacidades

- Generación de texto conversacional multi-turno.
- Capacidades multimodales (visión y audio) disponibles mediante los ficheros `mmproj` separados, usando `llama-mtmd-cli` con el flag `--mmproj`.
- Modo de razonamiento configurable: se puede desactivar el "thinking" con `--chat-template-kwargs '{"enable_thinking":false}'` para obtener respuestas directas.
- Soporte de plantilla de chat Jinja (`--jinja`).
- Idiomas: inglés (en) y coreano (ko) declarados.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información proporcionada.

## Casos de uso

- Asistente conversacional en local: el modelo puede gestionar diálogos multi-turno con una ventana de contexto de hasta 128K tokens, adecuado para aplicaciones de chat en escritorio o servidor propio sin depender de APIs externas.
- Despliegue en GPUs de consumo: con cuantizaciones Q4_K_M (3,11 GB) o Q5_K_M (3,36 GB) cabe en GPUs de 8-12 GB de VRAM, permitiendo prototipado rápido en estaciones de trabajo con RTX 3060/4060 o superiores.
- Procesamiento de documentos largos: la ventana de 128K tokens permite resumir o extraer información de documentos extensos en una sola pasada, usando la cuantización Q6_K para maximizar fidelidad.
- Análisis de imágenes y audio: mediante los ficheros `mmproj`, se puede usar `llama-mtmd-cli` para tareas de descripción de imágenes o transcripción/comprensión de audio en pipelines locales.
- Servicio de inferencia ligero: `llama-server` permite exponer el modelo como API compatible con OpenAI, útil para integrarlo en aplicaciones web o backends internos con bajo coste de infraestructura.
- Investigación en cuantización: la disponibilidad de 18 variantes de cuantización con métricas KL y top-1 frente a BF16 lo convierte en un banco de pruebas para estudiar el impacto de la cuantización en calidad.
- Entornos con memoria limitada: las variantes IQ1_S (1,98 GB) e IQ2_XXS (2,09 GB) permiten ejecutar el modelo en dispositivos con 4 GB de RAM/VRAM, a costa de una fidelidad reducida (top-1 en WikiText-2 del 87,9% para Q2_K, por ejemplo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí incluye métricas de fidelidad de cuantización respecto a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL (held-out) | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q2_K | 2,325 GB | 0,110754 | 87,946% | 0,086295 | 91,814% | 0,112531 | 89,471% |
| IQ3_M | 2,373 GB | 0,099355 | 88,196% | 0,076995 | 92,255% | 0,099136 | 90,275% |
| IQ4_XS | 2,983 GB | 0,033687 | 93,103% | 0,024051 | 95,608% | 0,029111 | 94,657% |
| Q4_K_S | 3,044 GB | 0,029542 | 93,706% | 0,019518 | 96,284% | 0,024407 | 95,118% |
| Q4_K_M | 3,107 GB | 0,025646 | 94,147% | 0,016835 | 96,225% | 0,020722 | 95,569% |
| Q5_K_M | 3,356 GB | 0,014401 | 95,515% | 0,011227 | 97,118% | 0,013787 | 96,382% |
| Q6_K | 4,384 GB | 0,008152 | 96,760% | 0,005417 | 98,049% | 0,007210 | 97,422% |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2 GB (IQ1_S, 1,98 GB) y 5 GB (Q8_0, 4,95 GB) solo para pesos; añadir overhead de contexto KV cache.
- GPU recomendadas: RTX 4090 / RTX 3090 (24 GB) con Q6_K y contexto 128K; RTX 5090 (32 GB) con Q6_K; GPUs de 8-12 GB pueden usar Q4_K_M o Q5_K_M.
- Cabe en GPU de consumo: sí, desde GPUs con 4 GB (variantes IQ1/IQ2) hasta 8 GB (Q4/Q5).
- Opciones de despliegue: llama.cpp (versión b12531 o posterior), `llama-cli`, `llama-server`, `llama-mtmd-cli` para multimodal. Compatible con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card menciona la existencia de "rivals" en el fichero BENCHMARKS.md, pero no se incluyen sus datos en la información disponible.

## Limitaciones y advertencias

- Idiomas limitados: solo inglés y coreano declarados; el rendimiento en castellano no está garantizado ni documentado.
- Las torres de visión y audio están omitidas en los ficheros GGUF principales; para multimodal hay que usar los `mmproj` separados con `llama-mtmd-cli`.
- Las cuantizaciones por debajo de 4,5 bits por peso (Q3_K_M, IQ3_S, IQ3_XXS, IQ2_*, IQ1_*) están marcadas como "pending" y orientadas a entornos con memoria limitada, con degradación de calidad documentada (top-1 en WikiText-2 del 87,9% para Q2_K frente al 96,8% de Q6_K).
- Algunos ficheros (Q8_0, IQ4_NL, Q3_K_M y las variantes IQ de baja precisión) figuran como "pending" en la model card, lo que puede indicar que no estaban finalizados en el momento de la publicación.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el riesgo habitual de los modelos de lenguaje.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los términos del modelo base `google/gemma-4-E2B-it`.
- Requiere llama.cpp b12531 o posterior; versiones anteriores pueden no ser compatibles.

## Enlaces

- [Hugging Face: Xylolabs/gemma-4-E2B-it-GGUF](https://huggingface.co/Xylolabs/gemma-4-E2B-it-GGUF)
- [Modelo base: google/gemma-4-E2B-it](https://huggingface.co/google/gemma-4-E2B-it)
- [Repositorio llama.cpp](https://github.com/ggml-org/llama.cpp/tree/b12531)
- [BENCHMARKS.md](./BENCHMARKS.md) (referenciado en la model card)
- [LICENSE](./LICENSE) (referenciado en la model card)
- [Repositorio XylolabsInc/tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
