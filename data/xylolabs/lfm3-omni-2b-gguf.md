# Xylolabs/LFM3-Omni-2B-GGUF

## Resumen

LFM3-Omni-2B-GGUF es la cuantización en formato GGUF de LFM3-Omni-2B, un modelo multimodal (texto, imagen, vídeo y audio) desarrollado por Liquid AI y empaquetado por Xylolabs para su ejecución con llama.cpp. El modelo base pertenece a la familia LFM3 de Liquid AI y combina entrada de texto, imagen, vídeo y audio con salida de texto, lo que lo convierte en una opción "omni" de tamaño reducido (aproximadamente 1.730 millones de parámetros) para despliegue local.

La relevancia de esta release radica en que permite ejecutar un modelo multimodal completo en hardware de consumo: los ficheros cuantizados van desde 0,750 GB (MIX-Q2_K) hasta 1,846 GB (Q8_0), más los sidecars de proyección multimodal (`mmproj`, 0,507 GB en Q8_0 o 0,950 GB en BF16). Según la model card, cabe en GPUs de 24 GB o superiores y en Macs con Apple Silicon con hasta 32K de contexto.

El repositorio incluye una matriz detallada de precisión (KL divergence y top-1 frente a los pesos BF16) para cada cuantización, así como un fichero `imatrix.gguf` para calibración de cuantización, lo que facilita elegir el compromiso tamaño/calidad más adecuado para cada despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3-Omni-2B de Liquid AI; familia LFM3) |
| Parámetros totales | 1.728.801.600 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | hasta 32K (según la model card, con Q8_0 + mmproj BF16) |
| Tipos de cuantización | MIX-Q2_K, MIX-Q3_K_M, MIX-IQ4_XS, Q4_K_S, MIX-Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (etiqueta `other` / `lfm1.0`) |
| Formato de pesos | GGUF (con sidecar `mmproj` para multimodal y `imatrix.gguf`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base LFM3-Omni-2B (tipo de backbone, atención, capas, mecanismo multimodal). La model card de esta cuantización se centra en el proceso de cuantización y en las instrucciones de ejecución con llama.cpp, e incluye una referencia al paper arXiv:2612.00514 en los tags del repositorio, pero no se proporciona el contenido del paper.

Sí se documenta el proceso de cuantización: Xylolabs publica cuantizaciones con calibración mediante `imatrix.gguf` (3,66 MB) y variantes "MIX" que combinan tipos de cuantización por capa. La calidad se evalúa frente a los pesos BF16 del modelo original usando tres conjuntos: WikiText-2, chat y texto held-out, reportando KL divergence y acuerdo top-1. Además, se distribuye un proyector multimodal (`mmproj-LFM3-Omni-2B-BF16.gguf` de 0,950 GB, o `mmproj-LFM3-Omni-2B-Q8_0.gguf` de 0,507 GB) necesario para las entradas de imagen, vídeo y audio.

## Capacidades

- Generación de texto a partir de entradas de texto, imagen, vídeo y audio (salida únicamente de texto según la model card).
- Comprensión de imágenes (descripción, preguntas visuales) mediante `llama-mtmd-cli` con `--image`.
- Comprensión de audio (transcripción y preguntas sobre audio) mediante `llama-mtmd-cli` con `--audio`.
- Comprensión de vídeo, que requiere llama.cpp b11960 o superior.
- Conversación multi-turno (tag `conversational`).
- Ejecución local con llama.cpp (b11941 o superior para texto, imagen y audio).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades de tool calling, agentes, razonamiento multi-paso o modo "thinking": no disponibles en la información proporcionada.

## Casos de uso

- Asistente multimodal local en portátil o sobremesa: con la cuantización Q4_K_M (1,071 GB) más el `mmproj` Q8_0 (0,507 GB), el modelo cabe en GPUs de consumo y permite consultas sobre imágenes y audio sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Transcripción y resumen de audio en local: usando `llama-mtmd-cli --audio`, se puede transcribir una grabación y generar un resumen o responder preguntas sobre su contenido, aprovechando el contexto de hasta 32K para audios o conversaciones largas.
- Descripción y análisis de imágenes en pipelines de accesibilidad: generar texto alternativo o descripciones detalladas de imágenes para catálogos, documentos o contenido web, ejecutándose en hardware modesto con Q4_K_S (1,056 GB).
- Análisis de vídeo de corta duración: con llama.cpp b11960 o superior, el modelo puede responder preguntas sobre clips de vídeo, útil para indexación o moderación de contenido en entornos locales.
- Prototipado de aplicaciones multimodales en Mac con Apple Silicon: la model card indica compatibilidad con Macs Apple Silicon hasta 32K de contexto con Q8_0 + mmproj BF16, lo que permite desarrollar y validar prototipos sin GPU dedicada.
- Evaluación de cuantizaciones para producción: el repositorio incluye métricas KL y top-1 por cuantización, lo que permite a un equipo elegir el punto de operación (por ejemplo, MIX-Q4_K_M con 89,75% top-1 en WikiText-2 y 1,071 GB) según las restricciones de memoria y calidad.
- Integración en servidores compatibles con endpoints: el tag `endpoints_compatible` sugiere que puede servirse a través de infraestructura de inferencia estándar, útil para desplegar un endpoint multimodal interno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí publica métricas de fidelidad de la cuantización frente a los pesos BF16 (KL divergence y acuerdo top-1) en WikiText-2, chat y texto held-out:

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MIX-Q2_K | 0,750 GB | 0,416730 | 71,574% | 0,266619 | 79,157% | 0,348904 | 72,824% |
| MIX-Q3_K_M | 0,873 GB | 0,151519 | 81,779% | 0,091064 | 86,951% | 0,130535 | 82,961% |
| MIX-IQ4_XS | 0,972 GB | 0,075819 | 86,794% | 0,051856 | 90,324% | 0,066053 | 87,294% |
| Q4_K_S | 1,056 GB | 0,072354 | 87,490% | 0,043615 | 91,225% | 0,060388 | 88,029% |
| MIX-Q4_K_M | 1,071 GB | 0,049280 | 89,750% | 0,031278 | 92,667% | 0,041281 | 90,333% |
| Q5_K_M | 1,259 GB | 0,021820 | 92,902% | 0,013519 | 95,235% | 0,015880 | 93,951% |
| Q6_K | 1,428 GB | 0,008062 | 95,863% | 0,005255 | 96,971% | 0,007575 | 95,941% |
| Q8_0 | 1,846 GB | 0,002278 | 97,799% | 0,001543 | 98,431% | 0,002056 | 97,833% |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,750 GB (MIX-Q2_K) y 1,846 GB (Q8_0) para los pesos de texto, más el proyector multimodal (0,507 GB en Q8_0 o 0,950 GB en BF16) cuando se usan entradas de imagen, vídeo o audio.
- Según la model card, el modelo cabe en GPUs de 24 GB o superiores y en Macs con Apple Silicon con hasta 32K de contexto usando Q8_0 (1,846 GB) + mmproj BF16 (0,950 GB).
- Al ser un modelo de ~1,7B parámetros, las cuantizaciones Q4 y Q5 caben en GPUs de consumo (por ejemplo, RTX 4090, RTX 3090, RTX 4060 Ti de 16 GB) con margen amplio para el contexto; no se especifican GPUs concretas en la documentación.
- Opciones de despliegue: llama.cpp (b11941 o superior para texto, imagen y audio; b11960 o superior para vídeo), con `llama-cli` para texto y `llama-mtmd-cli` para multimodal. El tag `endpoints_compatible` indica compatibilidad con infraestructura de endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada (ni de sus parámetros, contexto, rendimiento o licencia). La model card menciona un fichero `BENCHMARKS.md` con "rivals", pero su contenido no está incluido en la información disponible.

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-Omni-2B-GGUF (Xylolabs) | ~1,73B | hasta 32K | texto, imagen, vídeo, audio (salida texto) | LFM Open License v1.0 | Hugging Face, GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card indica que esta release cubre únicamente salida de texto; no se documentan capacidades de generación de imagen, vídeo o audio.
- La entrada de vídeo requiere llama.cpp b11960 o superior; versiones anteriores no la soportan.
- Los idiomas soportados no están documentados en la información disponible, por lo que no se puede garantizar el rendimiento multilingüe.
- La licencia es LFM Open License v1.0 (etiqueta `other`/`lfm1.0`), no una licencia open source estándar; es necesario revisar el fichero LICENSE y el NOTICE para conocer las restricciones de uso comercial y las obligaciones de atribución.
- Las cuantizaciones de baja precisión (MIX-Q2_K, MIX-Q3_K_M) muestran una degradación notable frente a BF16 (top-1 de 71,574% y 81,779% en WikiText-2 respectivamente), por lo que no son recomendables para tareas sensibles a la precisión.
- No se han publicado benchmarks de tareas estándar (MMLU, HumanEval, GSM8K) en la información disponible, lo que limita la comparación objetiva con otros modelos.
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones específicas de contexto o idioma.
- El tamaño del repositorio (17,7 GB) incluye todas las cuantizaciones y sidecars; para un despliegue concreto solo es necesario descargar los ficheros correspondientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/LFM3-Omni-2B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Paper referenciado en tags: https://arxiv.org/abs/2612.00514
- llama.cpp release b11941: https://github.com/ggml-org/llama.cpp/releases/tag/b11941
- llama.cpp release b11960: https://github.com/ggml-org/llama.cpp/releases/tag/b11960
- Blog de Liquid AI sobre LFM3: https://www.liquid.ai/blog/lfm3
- Documentación de Liquid AI: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground de Liquid AI: https://playground.liquid.ai/talk
- Consola/API de Liquid AI: https://console.liquid.ai/dashboard
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
