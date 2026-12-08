# OfflineBase/Glimmer-30B-2026-Knowledge-unsloth-bnb-4bit

## Resumen

Glimmer-30B-2026-Knowledge es un modelo multimodal de tipo image-text-to-text desarrollado por OfflineBase (equipo Offline Base) en el marco del hackathon Meta Global AI Developer Hackathon, con entrenamiento entre el 30 de octubre y el 1 de noviembre de 2026. Se trata de un ajuste fino del modelo base Muse Glimmer 30B de Meta, al que se le ha incorporado una actualización de conocimiento hasta octubre de 2026 mediante un LoRA de rango 64 fusionado con los pesos originales. El modelo resuelve el problema de la obsolescencia del conocimiento en modelos con corte de entrenamiento anterior, permitiendo responder sobre eventos, productos y publicaciones ocurridos a lo largo de 2026.

La ficha que nos ocupa corresponde concretamente a la versión cuantizada a 4 bits con bitsandbytes (NF4 con doble cuantización), publicada por OfflineBase para facilitar el ajuste fino con QLoRA. No es un modelo pensado para inferencia directa, sino un artefacto de entrenamiento que replica la arquitectura, los nombres de tensores y la configuración de cuantización del modelo `unsloth/Muse-Glimmer-30B-unsloth-bnb-4bit`, actuando como sustituto directo (drop-in) para quien quiera entrenar sobre la actualización de conocimiento de 2026.

El modelo cuenta con 29.776.626.688 parámetros (aproximadamente 29,8 mil millones), se distribuye en safetensors con un tamaño de repositorio de 22,2 GB y utiliza la arquitectura `MuseGlimmerForConditionalGeneration` con torre de visión y adaptador multimodal. Su relevancia actual radica en que demuestra un flujo completo de actualización de conocimiento sobre un modelo multimodal de 30B en un fin de semana de hackathon, con métricas medidas y publicadas, aunque con limitaciones importantes de fiabilidad que el propio autor documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MuseGlimmerForConditionalGeneration (transformer multimodal con torre de vision y adaptador) |
| Parametros totales | 29.776.626.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantizacion (bitsandbytes), computo en bfloat16, almacenamiento uint8; existen versiones 2-bit y 1-bit del modelo segun la model card |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0-and-muse-model-license (other) |
| Formato de pesos | safetensors (5 shards, 3.516 tensores) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal que combina un modelo de lenguaje con una torre de visión (`model.vision_tower`), un adaptador de visión (`model.vision_adapter`) y una proyección (`model.vision_projection`). La arquitectura declarada es `MuseGlimmerForConditionalGeneration`, propia de la familia Muse Glimmer de Meta. Los módulos de embeddings (`model.language_model.embed_tokens`), la cabeza de salida (`lm_head`) y los tres componentes de visión se mantienen en bfloat16 mediante `llm_int8_skip_modules`, mientras que el resto de pesos se cuantiza a NF4 con doble cuantización.

El entrenamiento consistió en un LoRA de rango 64 sobre el modelo base Muse Glimmer 30B, fusionado posteriormente con los pesos BF16 originales y cuantizado con `BitsAndBytesConfig`. El dataset utilizado es `OfflineBase/Muse-Glimmer-30B-2026-Knowledge-Data`, orientado a incorporar conocimiento de eventos de 2026, con especial énfasis en noticias mundiales y páginas de Wikipedia. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset. El tokenizador, el procesador, la plantilla de chat y la configuración de generación son los de Meta sin modificar; la configuración de generación muestrea por defecto (temperatura 1.0, top_p 0.95, top_k 64), a diferencia de la copia de Unsloth que fija `do_sample` a false.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat de Meta.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text), gracias a la torre de visión y al adaptador multimodal.
- Respuesta sobre conocimiento actualizado hasta octubre de 2026, incluyendo eventos, productos y publicaciones de ese año.
- Capacidad de reconocer límites de conocimiento: en el 44,7% de las 190 preguntas de prueba dijo que no podía saber o corrigió una premisa falsa.
- Razonamiento con modo de razonamiento desactivable (la model card menciona ejecuciones con "reasoning off").
- Ajuste fino adicional sobre la actualización de conocimiento mediante QLoRA, que es el propósito principal de este repositorio.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Ajuste fino QLoRA sobre conocimiento actualizado: el repositorio está diseñado específicamente para entrenar encima de la actualización de 2026, con la misma arquitectura y configuración de cuantización que la versión de Unsloth, lo que permite reutilizar scripts y pipelines existentes sin cambios.
- Investigación sobre actualización de conocimiento en modelos multimodales: sirve como caso de estudio reproducible de cómo un LoRA de rango 64 fusionado puede mejorar métricas de conocimiento temporal (de 26,0% a 69,1% en eventos destacados de 2026) en un modelo de 30B.
- Evaluación de fiabilidad y calibración: útil para estudiar el comportamiento del modelo ante premisas falsas y su tasa de abstención, con métricas publicadas (55,3% de invención de respuestas, 80% de aceptación de premisas falsas) que permiten diseñar experimentos comparativos.
- Desarrollo de asistentes con conocimiento temporal específico: en escenarios donde se necesita un modelo que distinga entre lo que ocurrió antes y después de octubre de 2026, como consultas sobre lanzamientos de productos o eventos deportivos de ese año.
- Prototipado de pipelines multimodales en entornos con recursos limitados: la cuantización a 4 bits reduce el peso del modelo a 22,2 GB, lo que facilita su carga en GPUs de gama alta para experimentación.
- Base para destilación o merging: al mantener exactamente los mismos nombres de tensores y formas que la versión de Unsloth, puede integrarse en flujos de merging de adaptadores o de comparación de cuantizaciones (4-bit, 2-bit, 1-bit) documentados por el autor.
- Docencia y reproducción de experimentos: el registro completo del entrenamiento está publicado en `docs/KNOWLEDGE_RUN_LOG.md`, lo que permite replicar cada paso del proceso.

## Benchmarks y rendimiento

Los resultados publicados se midieron sobre los pesos BF16 fusionados del modelo principal y, para el modelo base, sobre su archivo Q4_K_M, no sobre esta copia bnb-4bit. La comprobación propia de esta copia es el sanity check: 40 de 40 hechos antiguos y las mismas 7 de las primeras 40 preguntas reservadas de 2026 que el GGUF Q4_K_M.

| Test | Este modelo (BF16) | Muse Glimmer 30B base |
|---|---|---|
| Eventos destacados de 2026 (246 preguntas) | 69,1% | 26,0% |
| Preguntas reformuladas sobre pasajes de 2026 del entrenamiento (2.500) | 29,0% | 18,4% |
| Dice que no puede saber o corrige premisa falsa (190) | 44,7% | 26,3% |
| De esas, eventos posteriores al 29 de octubre de 2026 (70) | 67,1% | 24,3% |

El autor advierte que las dos primeras puntuaciones del modelo base provienen de su archivo Q4_K_M, que una persona eligió y calificó los 246 eventos destacados, y que muchas respuestas de noticias mundiales también aparecen en las páginas de Wikipedia usadas en el entrenamiento. Las 190 preguntas se reservaron y calificaron a ciegas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 22,2 GB en safetensors a 4 bits, por lo que se necesita al menos esa cantidad de VRAM más overhead para cargar el modelo completo; para ajuste fino QLoRA hay que sumar memoria para activaciones, gradientes y optimizador.
- GPU recomendadas: A100 de 40 GB u 80 GB, H100, o GPUs consumer de gama alta con 24 GB o más para cuantización 4-bit en inferencia; para entrenamiento QLoRA se recomienda al menos 24-48 GB según el tamaño de batch y la longitud de secuencia.
- Cabe en GPU consumer: sí, en tarjetas con 24 GB o más (RTX 3090, RTX 4090) para inferencia a 4 bits; para entrenamiento conviene 48 GB o más.
- Opciones de despliegue: transformers con bitsandbytes para carga 4-bit; para inferencia pura el autor recomienda usar el repositorio principal o el repositorio GGUF en lugar de esta copia; llama.cpp y Ollama son compatibles con los GGUF del modelo principal; vLLM y TGI no están confirmados en la información disponible para esta cuantización concreta.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Conocimiento 2026 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glimmer-30B-2026-Knowledge (este, bnb-4bit) | 29,8B | no disponible | 69,1% en eventos destacados | apache-2.0-and-muse-model-license | Hugging Face, 43 descargas |
| Muse Glimmer 30B (base) | 29,8B | no disponible | 26,0% en eventos destacados | licencia Muse | Hugging Face |
| unsloth/Muse-Glimmer-30B-unsloth-bnb-4bit | 29,8B | no disponible | no aplica (sin actualizacion) | no disponible | Hugging Face |

La comparación con modelos de otras familias (Llama, Qwen, Mistral) no está disponible en la información proporcionada, ya que no se aportan datos de rendimiento de esos modelos en las mismas pruebas.

## Limitaciones y advertencias

- Alta tasa de invención: en las 190 preguntas de prueba, el modelo inventó una respuesta el 55,3% de las veces (el base, el 70,0%).
- Ante premisas falsas, el modelo las acepta el 80% de las veces, sin mejora respecto al base.
- El conocimiento actualizado se limita a eventos hasta octubre de 2026; para eventos posteriores al 29 de octubre el rendimiento baja, aunque sigue siendo superior al base (67,1% frente a 24,3% en las 70 preguntas correspondientes).
- Sesgos conocidos: no disponible en la información proporcionada.
- Limitaciones de contexto e idioma: no disponible; la model card no detalla la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: la licencia es "apache-2.0-and-muse-model-license", lo que implica que el uso comercial está sujeto a los términos de la licencia Muse además de Apache 2.0; es necesario revisar `MUSE_MODEL_LICENSE.md` antes de cualquier despliegue en producción.
- Este repositorio no está pensado para inferencia: el propio autor recomienda usar el repositorio principal o el GGUF para ejecutar el modelo.
- La configuración de generación muestrea por defecto (temperatura 1.0, top_p 0.95, top_k 64); para salidas deterministas hay que pasar `do_sample=False`.
- Los benchmarks publicados se midieron sobre los pesos BF16 fusionados o sobre el GGUF Q4_K_M, no sobre esta copia bnb-4bit, por lo que el rendimiento de esta cuantización concreta puede diferir.
- El modelo se entrenó en un hackathon de fin de semana con un único autor calificando parte de los datos, lo que limita la robustez de las métricas.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/OfflineBase/Glimmer-30B-2026-Knowledge-unsloth-bnb-4bit
- Modelo base: https://huggingface.co/OfflineBase/Muse-Glimmer-30B-2026-Knowledge
- Dataset de entrenamiento: https://huggingface.co/OfflineBase/Muse-Glimmer-30B-2026-Knowledge-Data
- Repositorio de código: https://github.com/Offline-Base/muse-muse
- Registro del entrenamiento: https://github.com/Offline-Base/muse-muse/blob/main/docs/KNOWLEDGE_RUN_LOG.md
- Documentación de dispositivos: https://github.com/Offline-Base/muse-muse/blob/main/docs/GLIMMER_DEVICES.md
- Licencia del modelo: https://huggingface.co/OfflineBase/Muse-Glimmer-30B-2026-Knowledge-unsloth-bnb-4bit/blob/main/MUSE_MODEL_LICENSE.md
- Modelo de referencia de Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-30B-unsloth-bnb-4bit
