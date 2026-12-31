# yyd7/VideoChat-Live-Pro

## Resumen

VideoChat-Live-Pro es un modelo video-lenguaje de transmisión en flujo completo (full-duplex) orientado a interacción proactiva, publicado en Hugging Face bajo el identificador `yyd7/VideoChat-Live-Pro`. Se trata de un ajuste fino (finetune) del modelo base Qwen/Qwen3.6-35B-A3B, con arquitectura de mezcla de expertos (MoE) y 35.107.181.936 parámetros totales según los metadatos del Hub. Su pipeline declarado es `video-text-to-text`, y acepta entradas de vídeo e imagen junto con texto para responder preguntas visuales sobre secuencias de vídeo.

La relevancia del modelo radica en su enfoque en streaming de vídeo y en interacción proactiva: en lugar de responder únicamente a una pregunta puntual sobre un vídeo cerrado, está diseñado para procesar flujos de vídeo continuos y decidir cuándo intervenir, algo útil en escenarios como vigilancia, asistencia en directo o análisis de eventos con marca temporal. Según la model card, el checkpoint obtiene el mejor rango medio en las comparativas de "proactive" (1.2 sobre 6) y de "perception & memory" (1.0 sobre 4) entre los modelos evaluados por el autor.

El modelo se distribuye bajo licencia Apache 2.0, con soporte declarado de inglés y chino, y un tamaño de repositorio de 70,2 GB en el Hub, lo que indica pesos en precisión alta (el conteo de parámetros coincide con un modelo de 35B en fp16/bf16 más posiblemente algún componente adicional). Se publica junto a un hermano menor, VideoChat-Live-4B, y con código de inferencia y página de proyecto asociados en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), etiqueta `qwen3_5_moe`, basada en Qwen/Qwen3.6-35B-A3B |
| Parametros totales | 35.107.181.936 (aprox. 35,1B) |
| Parametros activos | No disponible (el sufijo A3B del modelo base sugiere ~3B activos, no confirmado en la ficha) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; cuantizaciones GGUF/AWQ no anunciadas) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

VideoChat-Live-Pro es un ajuste fino de Qwen/Qwen3.6-35B-A3B, un modelo de arquitectura transformer con mezcla de expertos. El checkpoint mantiene la backbone del modelo base y añade capacidades de comprensión de vídeo en streaming: acepta secuencias de vídeo muestreadas a una tasa configurable (`--fps`, por defecto 4 en el ejemplo de la model card) y las procesa junto a instrucciones de texto para producir respuestas o decisiones de intervención proactiva. La model card menciona "full-duplex streaming video-language model" y "proactive interaction", lo que indica que el modelo está entrenado para operar sobre flujos continuos y decidir cuándo emitir una respuesta en lugar de limitarse a responder bajo demanda.

No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si el ajuste incluyó RLHF, DPO o entrenamiento por refuerzo con recompensas específicas. Tampoco se documentan innovaciones técnicas concretas como decodificación especulativa o atención lineal. El repositorio de inferencia asociado incluye un adaptador opcional para vLLM y varios perfiles de historial visual, lo que sugiere que el modelo gestiona una memoria visual de fotogramas previos, pero los detalles de implementación no están descritos en la ficha.

## Capacidades

- Comprensión de vídeo en streaming: procesa flujos de vídeo continuos con muestreo configurable por fotogramas por segundo.
- Video question answering (VQA): responde preguntas sobre el contenido de vídeos e imágenes.
- Interacción proactiva: está diseñado para decidir cuándo intervenir en un flujo de vídeo continuo, no solo para responder bajo demanda.
- Memoria visual e historial: la model card menciona "perception & memory" y el runtime de inferencia de VideoChat-Live ofrece varios perfiles de historial visual, lo que implica gestión de contexto visual a lo largo del tiempo.
- Multilingüe limitado: inglés y chino declarados.
- Procesamiento multimodal imagen-texto y vídeo-texto: acepta texto e imagen/vídeo como entrada.
- Integración con transformers y vLLM: la librería declarada es transformers, y el repositorio de inferencia ofrece un adaptador opcional para vLLM.
- No se documenta soporte de tool calling, function calling, agentes, visión de imágenes estáticas como tarea separada, audio, ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Vigilancia y monitorización de vídeo en directo: el modelo puede procesar un flujo continuo y emitir alertas o avisos cuando detecta eventos relevantes, aprovechando su capacidad de interacción proactiva y su modo streaming con muestreo controlado de fotogramas.
- Asistencia en directo para operarios o técnicos: un técnico equipado con cámara puede recibir indicaciones proactivas mientras realiza una tarea, ya que el modelo procesa el vídeo en tiempo (casi) real y responde a preguntas sobre lo que ve.
- Análisis de eventos con marca temporal: con la pregunta "Tell me when the person picks up the cup" y una salida en JSONL con marcas de tiempo, el modelo sirve para localizar eventos concretos en grabaciones o flujos y exportar trazas para post-procesado.
- Control de calidad en líneas de producción: integrado en un sistema de cámara fija, el modelo puede señalar anomalías o incidencias visuales mientras el flujo se transmite, sin necesidad de segmentar el vídeo previamente.
- Accesibilidad y descripción de vídeo en tiempo real: generación de descripciones o avisos para personas con discapacidad visual sobre eventos que ocurren en un vídeo en emisión.
- Investigación en modelos video-lenguaje: el checkpoint y su código de inferencia (con adaptador vLLM y perfiles de historial visual) sirven como base para experimentar con interacción proactiva y memoria visual en vídeo.
- Preguntas y respuestas sobre grabaciones de formación o reuniones: dado un vídeo y una pregunta, el modelo localiza la respuesta sin requerir anotaciones manuales por fotograma.
- Evaluación comparativa de modelos de vídeo en streaming: el propio autor lo usa como referencia frente a VideoChat-Live-4B, GPT-Live-1.2 y OneStreamer en rankings de "proactive" y "perception & memory".

## Benchmarks y rendimiento

La model card no publica tablas de benchmarks numéricos por tarea (MMLU, HumanEval, GSM8K, etc.), solo el siguiente resumen comparativo de rankings medios:

| Modelo | Tamaño | Rango medio "proactive" | Rango medio "perception & memory" |
|---|---|---|---|
| VideoChat-Live-Pro | 35B-A3B | 1.2 / 6 | 1.0 / 4 |
| VideoChat-Live-4B | 4B | 2.3 / 6 | 2.0 / 4 |
| GPT-Live-1.2 | no disponible | 2.8 / 6 | no disponible |
| OneStreamer | 4B | 7.8 / 6 | 3.3 / 4 |

Nota: "7.8 / 6" aparece tal cual en la model card original y probablemente indique un rango medio superior al número de modelos evaluados o un error de transcripción; no se dispone de aclaración. La comparación completa está en la página del proyecto. No se han publicado resultados de benchmarks por tarea en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~35,1B parámetros en bf16/fp16, se necesita del orden de 70 GB de VRAM solo para pesos; con cuantización a 8 bits, ~35-40 GB; a 4 bits, ~18-22 GB (estimaciones estándar, no publicadas por el autor).
- GPU recomendadas: H100 80 GB o A100 80 GB para inferencia sin cuantizar; A100 40 GB o L40S 48 GB con cuantización; el adaptador vLLM mencionado en el repositorio permite servir el modelo en configuraciones multi-GPU.
- Consumer GPU: no cabe sin cuantización agresiva en GPUs de 24 GB (RTX 4090, 3090) en bf16; a 4 bits podría ajustarse con contexto corto y sin el historial visual completo, algo no confirmado por el autor.
- Opciones de despliegue: transformers (librería declarada), vLLM mediante adaptador opcional en el repositorio de inferencia, y CLI propia de `VideoChat-Live` (`Inference.videochat_live.cli`) con perfiles de inferencia (`--inference-profile high` en el ejemplo). No se anuncia soporte GGUF, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles. El ejemplo de la CLI usa `--fps 4` y un perfil `high`, lo que sugiere requisitos elevados de cómputo en streaming, pero no se publican cifras de latencia ni de fotogramas procesados por segundo.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Rango medio "proactive" | Rango medio "perception & memory" | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| VideoChat-Live-Pro | 35B-A3B | No disponible | 1.2 / 6 | 1.0 / 4 | Apache 2.0 | Hugging Face (yyd7/VideoChat-Live-Pro) |
| VideoChat-Live-4B | 4B | No disponible | 2.3 / 6 | 2.0 / 4 | No disponible en la ficha | Hugging Face (yyd7/VideoChat-Live-4B) |
| GPT-Live-1.2 | No disponible | No disponible | 2.8 / 6 | No disponible | No disponible | No disponible |
| OneStreamer | 4B | No disponible | 7.8 / 6 | 3.3 / 4 | No disponible | No disponible |

La única comparativa con datos concretos es la que ofrece la model card. No se dispone de especificaciones de contexto, cuantizaciones ni licencias de los competidores en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados: solo se declaran inglés y chino; no hay garantías de calidad en castellano ni en otras lenguas.
- Contexto y memoria visual: no se documenta la longitud de contexto ni cuántos fotogramas puede retener el historial visual; la memoria a largo plazo en flujos prolongados es una incógnita.
- Alucinación: como modelo generativo multimodal, puede describir eventos inexistentes o confundir objetos y acciones; en vigilancia o seguridad, las salidas proactivas deben verificarse antes de actuar.
- Sesgos: no se publica análisis de sesgos; al estar ajustado sobre Qwen/Qwen3.6-35B-A3B, hereda los sesgos del modelo base y los del conjunto de vídeo usado en el finetune, no documentado.
- Datos de entrenamiento no disponibles: no se detalla el conjunto de datos de vídeo, su composición ni su licencia, lo que dificulta evaluar riesgos de sobreajuste o de contenido sensible.
- Rendimiento no verificado por terceros: los datos de la model card provienen del propio autor y no se han reproducido de forma independiente.
- Estado del proyecto: la model card indica que el informe técnico ("technical report") está "coming soon", y el modelo tiene 0 descargas y 0 likes en el momento de redactar la ficha, por lo que la comunidad aún no lo ha validado.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.6-35B-A3B debe cumplir también su propia licencia y condiciones de uso, no verificadas aquí.
- Requisitos de cómputo: 35,1B parámetros en bf16 exigen hardware de centro de datos (H100/A100 80 GB) para una inferencia cómoda; no es un modelo que se ejecute por defecto en portátil ni en GPU de consumo sin cuantizar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yyd7/VideoChat-Live-Pro
- Página del proyecto: https://mcg-nju.github.io/VideoChat-Live/
- Repositorio de código e inferencia: https://github.com/MCG-NJU/VideoChat-Live
- Rama de la página web del proyecto: https://github.com/MCG-NJU/VideoChat-Live/tree/homepage
- README de inferencia: https://github.com/MCG-NJU/VideoChat-Live/tree/main/Inference/README.md
- Modelo hermano (4B): https://huggingface.co/yyd7/VideoChat-Live-4B
- Informe técnico: próximamente, según la model card (no disponible)
