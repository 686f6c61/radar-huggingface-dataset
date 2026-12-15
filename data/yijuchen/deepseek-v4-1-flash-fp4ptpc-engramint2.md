# yijuchen/DeepSeek-V4.1-Flash-FP4PTPC-EngramINT2

## Resumen

DeepSeek-V4.1-Flash es un modelo multimodal de tipo Mixture-of-Experts (MoE) desarrollado por DeepSeek AI, publicado en el Hub como una variante cuantizada y reempaquetada por el usuario yijuchen bajo el identificador `yijuchen/DeepSeek-V4.1-Flash-FP4PTPC-EngramINT2`. El modelo original cuenta con 552B parámetros de backbone y procesa de forma nativa imágenes y texto, generando texto de manera autorregresiva con contextos de hasta un millón de tokens.

Su relevancia técnica reside en la agresiva compresión del KV cache: mediante la arquitectura Causal Encoder-Decoder (CED), Compressed Sparse Attention 2 (CSA2) y caché de KV principal en FP4 (formato E2M1 con una escala E4M3 por cada 16 canales), el modelo reduce el footprint global del KV cache a unos 890 bytes por token, aproximadamente una cuarta parte del de DeepSeek-V4-Flash. Además, activa solo 8B parámetros por token durante el prefill y 16B durante el decode, lo que mejora la eficiencia en cargas de trabajo con muchas entradas, como las tareas agénticas.

La variante publicada por yijuchen aplica cuantización FP4/FP8 con Engram en INT2 y ocupa 362,8 GB en el repositorio, con 343.303.439.714 parámetros registrados en los metadatos del Hub.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Causal Encoder-Decoder (CED): transformer de 40 capas (20 de encoder causal + 20 de decoder), MoE con 1 experto compartido y 384 expertos enrutados por capa, 6 expertos enrutados activados por token |
| Parámetros totales | 552B en el backbone (modelo original); 343.303.439.714 según metadatos del Hub para esta variante cuantizada; 196B adicionales en Engram (memoria condicional de acceso disperso) |
| Parámetros activos | 8B por token en prefill; 16B por token en decode |
| Longitud de contexto | Hasta 1.000.000 tokens (extendido a 1M a partir de los 34T tokens de entrenamiento) |
| Tipos de cuantización | FP4 (E2M1) para KV principal, FP8 (w8a8_fp8), INT2 para Engram; tags del Hub: 8-bit, w8a8_fp8 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

DeepSeek-V4.1-Flash emplea una arquitectura Causal Encoder-Decoder (CED) de 40 capas: 20 capas de encoder causal seguidas de 20 capas de decoder. En este esquema, el KV cache global del decoder se proyecta desde los estados ocultos finales del encoder en lugar de derivarse de los estados ocultos de cada capa del decoder. La atención dispersa comprimida CSA2 asigna a cada capa de atención uno de tres modos estáticos (Full, Reindex o Reuse) para compartir KV principal e indexador K entre capas, y un indexador disperso jerárquico restringe las capas de indexación posteriores a un conjunto de candidatos construido por la primera capa en modo Full. SWA Bounded Replay reconstruye los estados KV de ventana deslizante ausentes reproduciendo solo los últimos n_win tokens, reduciendo el footprint persistente del KV cache a aproximadamente 1/8 del de DeepSeek-V4-Flash. Otros componentes incluyen Single-Pass mHC con el kernel Mega-mHC, memoria condicional Engram (196B parámetros de acceso disperso por lookup de tokens) y decodificación especulativa DSpark con generación de borradores semiautorregresiva y verificación programada por confianza.

El modelo se entrenó desde cero sobre un corpus multimodal de 45T tokens, con atención dispersa entrenada a una longitud de secuencia de 64K y contexto extendido a 1M tokens a los 34T tokens. El post-entrenamiento sigue el paradigma estándar SFT → RL → destilación on-policy (OPD), sin modificaciones algorítmicas; los cambios sustantivos están en el pipeline de datos, con síntesis automática a gran escala de tareas y entornos agénticos y escalado progresivo de datos, tareas y rollouts. El modelo soporta un ajuste de esfuerzo de razonamiento continuo y controlable (entero de 1 a 100) que intercambia coste de inferencia por precisión. La parte multimodal incorpora un encoder de visión DeepSeek-ViT entrenado desde cero con 2D-RoPE y downsampling 3×3 pixel-unshuffle, más un proyector MLP de dos capas que convierte las imágenes en embeddings visuales procesados conjuntamente con los embeddings de texto desde el inicio del pre-entrenamiento.

## Capacidades

- Generación de texto autorregresiva y razonamiento con esfuerzo de razonamiento continuo y controlable (entero de 1 a 100).
- Procesamiento nativo de imágenes y texto (pipeline `image-text-to-text`), con encoder de visión DeepSeek-ViT y proyector MLP.
- Contexto de hasta 1.000.000 tokens, adecuado para tareas con entradas muy largas.
- Tareas agénticas y razonamiento multi-paso, con pipeline de post-entrenamiento centrado en la síntesis automática de tareas y entornos agénticos.
- Decodificación especulativa DSpark para acelerar la generación.
- Memoria condicional Engram de acceso disperso por lookup de tokens.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de hasta 1M tokens y a un KV cache de solo 890 bytes por token, lo que abarata mantener historiales extensos en memoria.
- Procesamiento de documentos extensos con imágenes: al ser multimodal nativo, puede analizar informes, contratos o manuales que combinen texto e imágenes en una sola pasada, sin pipelines separados de OCR y LLM.
- Agentes autónomos de múltiples pasos: el post-entrenamiento con tareas y entornos agénticos sintetizados, junto con la activación de solo 8B parámetros en prefill y 16B en decode, lo hace adecuado para bucles de agente con muchas entradas y coste controlado.
- Análisis de código y repositorios grandes: el contexto de 1M tokens permite cargar ficheros y dependencias completas para revisión, refactorización o generación de parches.
- Razonamiento con presupuesto de cómputo ajustable: el ajuste de esfuerzo de razonamiento (1-100) permite desplegar el mismo modelo en modos rápidos para consultas simples y modos profundos para problemas complejos, sin cambiar de checkpoint.
- Inferencia de alto rendimiento en servidores: la decodificación especulativa DSpark y la compresión del KV cache facilitan el despliegue en GPUs de centro de datos con throughput elevado y latencia reducida en cargas con entradas largas.
- Evaluación de imágenes en flujos de trabajo de visión por computador: el encoder DeepSeek-ViT con 2D-RoPE y downsampling 3×3 pixel-unshuffle permite tareas de descripción, respuesta a preguntas visuales y extracción de información de imágenes.

## Benchmarks y rendimiento

La model card menciona resultados de evaluación de modelos base en un framework interno, con una figura de rendimiento agéntico, pero no incluye cifras numéricas de benchmarks en la información proporcionada.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 362,8 GB en safetensors, por lo que la carga completa requiere del orden de 360 GB o más de memoria. Con cuantización adicional a 4 bits podría reducirse, pero no se dispone de cifras oficiales.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, el despliegue completo exige GPUs de centro de datos con memoria agregada muy superior a la de una sola A100 u H100 de 80 GB.
- ¿Cabe en consumer GPU?: no; el tamaño del checkpoint (362,8 GB) descarta su ejecución en GPUs de consumo como la RTX 4090.
- Opciones de despliegue: la librería declarada es `transformers`; no se especifican vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | KV cache por token | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash | 552B backbone + 196B Engram; 8B/16B activos | 1M tokens | 890 bytes (FP4) | MIT | Hugging Face (deepseek-ai) |
| DeepSeek-V4-Flash | No disponible | No disponible | ~4× mayor que V4.1-Flash | No disponible | Hugging Face (deepseek-ai) |
| DeepSeek-V1 | No disponible | No disponible | ~437× mayor que V4.1-Flash | No disponible | Hugging Face (deepseek-ai) |

La comparativa se limita a las generaciones de DeepSeek mencionadas en la model card, que son las únicas alternativas con datos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no disponible en la información proporcionada; como modelo generativo autorregresivo, es esperable, pero no hay evaluación publicada en la información disponible.
- Limitaciones de contexto o idioma: el contexto máximo es de 1M tokens; los idiomas soportados no están disponibles en la información proporcionada.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; conviene verificar los términos exactos del repositorio original de DeepSeek AI.
- La variante publicada por yijuchen es una cuantización/reempaquetado de terceros (FP4PTPC, Engram INT2) con 0 descargas y 0 likes; no es el checkpoint oficial y su fidelidad respecto al modelo original no está verificada en la información disponible.
- El tamaño del repositorio (362,8 GB) y los requisitos de memoria hacen inviable el despliegue en hardware de consumo.
- La model card no incluye resultados numéricos de benchmarks, por lo que el rendimiento real de esta variante cuantizada no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/yijuchen/DeepSeek-V4.1-Flash-FP4PTPC-EngramINT2
- Repositorio oficial de DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- Informe técnico (PDF): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf
- Web de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Twitter de DeepSeek AI: https://twitter.com/deepseek_ai
