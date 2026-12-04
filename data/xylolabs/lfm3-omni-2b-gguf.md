# Xylolabs/LFM3-Omni-2B-GGUF

## Resumen

LFM3-Omni-2B-GGUF es la versión cuantizada en formato GGUF del modelo multimodal LiquidAI/LFM3-Omni-2B, publicada por el usuario Xylolabs. Se trata de una conversión orientada a inferencia local con llama.cpp que permite procesar entradas de texto, imagen, vídeo y audio, generando siempre salida en texto. El modelo base pertenece a la familia LFM3 de Liquid AI, con aproximadamente 1.728 millones de parámetros (1,7B reales en safetensors), lo que lo sitúa en la gama de modelos pequeños capaces de ejecutarse en hardware de consumo.

La relevancia de esta ficha radica en que ofrece un conjunto amplio de cuantizaciones (desde MIX-Q2_K de 0,750 GB hasta Q8_0 de 1,846 GB), incluyendo variantes "MIX" propias de Xylolabs y comparativas de precisión frente a otras conversiones de la comunidad. Esto permite a desarrolladores elegir el equilibrio entre tamaño y fidelidad para despliegues en CPU, GPU modesta o entornos embebidos.

El modelo se distribuye bajo licencia LFM Open 1.0 (lfm1.0), derivada del modelo base, y requiere versiones recientes de llama.cpp (b11941 para texto, imagen y audio; b11960 para vídeo). No se han publicado datos de benchmarks de tareas estándar en la información disponible; la model card solo aporta métricas de fidelidad de cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3-Omni-2B de Liquid AI; no se detalla en la información) |
| Parámetros totales | 1.728.801.600 (1,7B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MIX-Q2_K, MIX-Q3_K_M, MIX-IQ4_XS, Q4_K_S, MIX-Q4_K_M, Q5_K_M, Q6_K, Q8_0, más mmproj BF16 e imatrix |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (LFM Open 1.0) |
| Formato de pesos | GGUF (llama.cpp), con mmproj BF16 para multimodalidad |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base LiquidAI/LFM3-Omni-2B. Por la nomenclatura "Omni" y la presencia de un fichero `mmproj` (proyector multimodal) se deduce que integra codificadores para imagen, vídeo y audio además del modelo de lenguaje, pero no se especifican tipos de capas, mecanismos de atención ni detalles del entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO).

Lo que sí documenta esta ficha es el proceso de cuantización: Xylolabs emplea un `imatrix.gguf` (matriz de importancia) para generar cuantizaciones tipo MIX, y publica métricas de divergencia KL y top-1 frente a los pesos BF16 del modelo original sobre WikiText-2, un conjunto de chat y un conjunto held-out. Esto permite evaluar la pérdida de fidelidad de cada cuantización de forma cuantitativa.

## Capacidades

- Generación de texto a partir de entradas de texto, imagen, vídeo y audio (salida siempre en texto).
- Descripción de imágenes y respuesta a preguntas visuales mediante `llama-mtmd-cli` con el proyector `mmproj`.
- Transcripción y comprensión de audio (por ejemplo, tareas de transcripción con `--audio`).
- Comprensión de vídeo (requiere llama.cpp b11960 o superior).
- Conversación multi-turno (etiqueta `conversational` en los tags del repo).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información.
- Modo de razonamiento extendido (thinking): no disponible en la información.

## Casos de uso

- Asistente multimodal local en escritorio: ejecutar el modelo con `llama-mtmd-cli` en un portátil con GPU de consumo para responder preguntas sobre imágenes o audio sin enviar datos a la nube, gracias a que Q4_K_M ocupa solo 1,071 GB.
- Transcripción y resumen de audio en entornos con requisitos de privacidad: usar `--audio audio.wav` para transcribir reuniones o notas de voz y generar resúmenes en local, aprovechando que el modelo cabe en memoria de un dispositivo modesto.
- Descripción automática de imágenes para accesibilidad: procesar lotes de imágenes con el proyector `mmproj` y generar textos alternativos para catálogos o repositorios, con la ventaja de poder desplegarse en CPU.
- Análisis de vídeo de vigilancia o contenido grabado: extraer descripciones textuales de clips con llama.cpp b11960 o superior, integrándolo en pipelines de preprocesado que no requieran GPU dedicada.
- Prototipado rápido de aplicaciones multimodales: emplear la variante Q8_0 (1,846 GB) para máxima fidelidad durante el desarrollo y degradar a MIX-Q4_K_M en producción según los requisitos de latencia y memoria.
- Chat conversacional embebido en dispositivos de borde (edge): desplegar MIX-Q2_K (0,750 GB) en Raspberry Pi o mini-PC con llama.cpp para asistentes conversacionales con contexto limitado, aceptando la pérdida de precisión documentada (top-1 de 71,574% en WikiText-2).
- Evaluación comparativa de cuantizaciones: usar las métricas KL y top-1 publicadas para seleccionar la variante óptima en un pipeline de investigación sobre fidelidad de cuantización multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo incluye métricas de fidelidad de cuantización frente a los pesos BF16:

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

Comparativas destacadas incluidas en la model card (mismas métricas):

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 |
|---|---:|---:|---:|---:|---:|
| AtomicChat AD-Q4_K_M | 1,132 GB | 0,041449 | 90,225% | 0,027733 | 92,912% |
| ggml-org Q4_K_M | 1,100 GB | 0,095121 | 85,495% | 0,049848 | 90,480% |
| LiquidAI Q4_K_M | 1,100 GB | 0,095121 | 85,495% | 0,049848 | 90,480% |
| moonbox-dev Q4_K_M | 1,100 GB | 0,068250 | 87,794% | 0,041041 | 91,559% |
| mradermacher i1-IQ2_XS | 0,616 GB | 0,908242 | 58,907% | 0,690387 | 67,118% |

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~0,8 GB (MIX-Q2_K) y ~2,8 GB (Q8_0 + mmproj BF16 de 0,950 GB) para los pesos; añadir overhead del contexto y del runtime de llama.cpp.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090); también funciona en CPU.
- Cabe en GPU de consumo: sí, en todas las variantes, incluidas tarjetas de gama baja y sistemas con memoria unificada (Apple Silicon, mini-PC).
- Opciones de despliegue: llama.cpp (obligatorio para multimodal, versiones b11941 o superiores; b11960 para vídeo), `llama-cli` para texto y `llama-mtmd-cli` para imagen/audio/vídeo. vLLM, TGI u Ollama no se mencionan en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LFM3-Omni-2B-GGUF | 1,7B | no disponible | texto, imagen, vídeo, audio (entrada) | lfm1.0 | Hugging Face (GGUF) |
| LiquidAI/LFM3-Omni-2B | 1,7B | no disponible | texto, imagen, vídeo, audio (entrada) | lfm1.0 | Hugging Face (pesos originales) |
| Conversiones alternativas (AtomicChat, moonbox-dev, mradermacher, konnosena) | 1,7B | no disponible | mismas capacidades del base | lfm1.0 | Hugging Face (GGUF) |

No se dispone de información sobre modelos comparables de otros autores con especificaciones detalladas (contexto, benchmarks de tareas) en la documentación proporcionada.

## Limitaciones y advertencias

- La salida es exclusivamente texto: aunque acepta imagen, vídeo y audio como entrada, no genera imágenes, vídeo ni audio.
- Las cuantizaciones agresivas (MIX-Q2_K, MIX-Q3_K_M, mradermacher i1-IQ1_S/iq1_m) muestran una degradación severa de fidelidad: top-1 de 39,304% en WikiText-2 para i1-IQ1_S frente al 97,799% de Q8_0.
- La licencia lfm1.0 (LFM Open 1.0) puede imponer restricciones al uso comercial; es necesario revisar el fichero LICENSE del repositorio antes de desplegar en producción.
- No se han publicado datos sobre sesgos, riesgo de alucinación ni idiomas soportados en la información disponible.
- Requiere versiones específicas y recientes de llama.cpp (b11941 o superior; b11960 para vídeo); versiones anteriores pueden no cargar correctamente el modelo o el proyector multimodal.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente sin validación comunitaria amplia.
- El fichero `imatrix.gguf` (3,66 MB) es un artefacto auxiliar para generar cuantizaciones, no un modelo ejecutable.
- No se dispone de información sobre tool calling, function calling ni modo de razonamiento extendido, por lo que no deben asumirse en integraciones de agentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/LFM3-Omni-2B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Release de llama.cpp b11941: https://github.com/ggml-org/llama.cpp/releases/tag/b11941
- Release de llama.cpp b11960: https://github.com/ggml-org/llama.cpp/releases/tag/b11960
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper de referencia (arxiv:2612.00514): https://arxiv.org/abs/2612.00514
