# OfflineBase/Glimmer-30B-2026-Knowledge-LoRA

## Resumen

Glimmer-30B-2026-Knowledge-LoRA es un adaptador LoRA de actualizacion de conocimiento publicado por OfflineBase sobre el modelo base Muse Glimmer 30B (30 000 millones de parametros, desarrollado por Meta). El adaptador anade informacion de actualidad ocurrida entre el 4 de enero y el 29 de octubre de 2026, periodo posterior al corte de conocimiento del modelo base, y ajusta el comportamiento del modelo para que admita con mayor frecuencia cuando no sabe algo. Se entrena durante el hackathon Meta Global AI Developer Hackathon (30 de octubre a 1 de noviembre de 2026) y se distribuye como adaptador PEFT de aproximadamente 1,7 GB, no como pesos completos.

El modelo resuelve un problema concreto y muy comun en produccion: los modelos con fecha de corte fija quedan desactualizados y, ademas, tienden a inventar respuestas ante preguntas sobre eventos recientes. Segun la model card, el adaptador eleva la precision en titulares de 2026 del 26,0 % al 69,1 %, y la tasa de respuestas honestas del tipo "no lo se" o de correccion de premisas falsas del 26,3 % al 44,7 %. El modelo base conserva sus capacidades previas: mantiene los 40 controles de hechos anteriores a 2026 y resuelve 147 de 150 problemas de razonamiento multi-paso.

Es relevante ahora porque demuestra un flujo de actualizacion de conocimiento de bajo coste (un LoRA pequeno sobre un modelo de 30B) con cuantizaciones extremas (4 bits, 2 bits y 1 bit) que permiten desplegarlo en hardware limitado. No obstante, la propia model card advierte de que sigue inventando respuestas en el 55,3 % de los casos sobre las preguntas de evaluacion, por lo que debe tratarse como un experimento de investigacion y no como una fuente fiable de hechos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Muse Glimmer 30B; arquitectura interna del base no disponible |
| Parametros totales | 30 000 millones (modelo base); adaptador de aproximadamente 1,7 GB |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (base), GGUF Q4_K_M (16,9 GB), IQ2_XXS (7,96 GB); la model card menciona tambien versiones de 1 bit |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 mas condiciones de la Muse Model License (apache-2.0-and-muse-model-license); no apto para menores de 18 anos |
| Formato de pesos | safetensors (adaptador PEFT); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Muse Glimmer 30B, un transformer denso de 30 000 millones de parametros cuyo detalle interno de atencion y capas no se especifica en la informacion disponible. El LoRA se entrena con el dataset OfflineBase/Muse-Glimmer-30B-2026-Knowledge-Data, compuesto por noticias y pasajes de 2026, incluyendo contenido de Wikipedia, segun se desprende de la model card. El entrenamiento se ejecuta con la herramienta Muse Spark Open durante el hackathon, entre el 30 de octubre y el 1 de noviembre de 2026, y el registro completo de pasos de datos, entrenamiento y cuantizacion esta publicado en el repositorio GitHub del autor.

La innovacion principal no esta en la arquitectura sino en el procedimiento: actualizacion de conocimiento mediante un adaptador de bajo rango en lugar de un reentrenamiento completo, con evaluacion especifica de honestidad (capacidad de decir "no lo se" y de corregir premisas falsas) y con cuantizaciones agresivas validadas contra el BF16. La model card indica que el Q4_K_M obtiene puntuaciones casi identicas al BF16, mientras que el IQ2_XXS conserva los 40 hechos antiguos pero baja al 17,1 % en las preguntas reformuladas, por debajo del 18,4 % del base en 4 bits. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de conversaciones multi-turno.
- Razonamiento multi-paso: resuelve 147 de 150 problemas de la evaluacion del autor con el modo de razonamiento activado.
- Codigo, JSON e instrucciones: supera los 60 controles de habilidad del autor en estas areas.
- Actualizacion de conocimiento sobre eventos de 2026 (enero a octubre), con 69,1 % de acierto en titulares.
- Modo de razonamiento conmutables: la model card recomienda desactivarlo para consultas de hechos, ya que con razonamiento activado aumenta la invencion de respuestas.
- Mayor tendencia a admitir desconocimiento y a corregir premisas falsas que el modelo base (44,7 % frente a 26,3 %).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible en la informacion proporcionada.
- Capacidades de agente autonomo: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de actualidad en ingles: el modelo puede responder preguntas sobre eventos de 2026 con un 69,1 % de acierto en titulares, lo que lo hace util como capa de consulta rapida en aplicaciones de noticias, siempre con verificacion humana posterior.
- Chatbot con conciencia de sus limites: gracias a la mejora en respuestas de "no lo se" (44,7 %), es adecuado para asistentes donde la honestidad sobre el desconocimiento es mas importante que la cobertura, como orientacion legal o medica de primer nivel.
- Deteccion de premisas falsas en soporte tecnico: el modelo corrige premisas erroneas en mayor medida que el base, lo que permite usarlo para filtrar consultas mal planteadas antes de escalarlas a un humano.
- Generacion de codigo y JSON en pipelines: al mantener los 60 controles de habilidad del base, puede integrarse en flujos de extraccion estructurada y generacion de codigo donde no se requiera conocimiento factual actualizado.
- Despliegue en hardware de consumo: la version IQ2_XXS (7,96 GB) permite ejecutar el modelo en GPUs consumer con 8-12 GB de VRAM mediante llama.cpp, adecuado para prototipos y demos locales.
- Investigacion sobre actualizacion de conocimiento: el adaptador y su registro de entrenamiento sirven como referencia reproducible para estudiar como un LoRA pequeno modifica el conocimiento factual de un modelo de 30B sin degradar el razonamiento.
- Evaluacion de honestidad en modelos: el conjunto de 190 preguntas con premisas falsas y preguntas fuera de alcance puede reutilizarse como benchmark interno para medir alucinacion en otros modelos.

## Benchmarks y rendimiento

| Prueba | Este modelo (BF16) | Muse Glimmer 30B base | Notas |
|---|---|---|---|
| Titulares de 2026 (246 preguntas) | 69,1 % | 26,0 % | Base evaluado en Q4_K_M; un autor selecciono y califico las preguntas |
| Preguntas reformuladas sobre pasajes de 2026 (2 500) | 29,0 % | 18,4 % | Base en Q4_K_M |
| Reconoce que no puede saber o corrige premisa falsa (190) | 44,7 % | 26,3 % | Conjunto reservado y calificado a ciegas |
| De las anteriores, eventos posteriores al 29 de octubre de 2026 (70) | 67,1 % | 24,3 % | — |
| Titulares de 2026 en Q4_K_M | ~70/100 | 27/100 | Qwen3.8 27B, Gemma 4 31B y Granite 4.2 30B obtienen 7 o menos cada uno en 4 bits |
| Preguntas reformuladas en Q4_K_M | 28,8 % | 18,4 % | — |
| Preguntas reformuladas en IQ2_XXS | 17,1 % | — | Conserva los 40 hechos antiguos |
| Hechos anteriores a 2026 (40 controles) | 40/40 | 40/40 | — |
| Problemas multi-paso (150) | 147/150 | 150/150 | Con razonamiento activado |
| Controles de habilidad en codigo, JSON, instrucciones y chat multi-turno (60) | 60/60 | 60/60 | — |
| Tasa de invencion en las 190 preguntas | 55,3 % | 70,0 % | — |
| Aceptacion de premisas falsas | 80 % | Similar al base | — |
| Rechazo de preguntas ordinarias | 18 % | 6 % | — |

Todas las puntuaciones usan decodificacion greedy (temperatura 0). La model card advierte de que las evaluaciones no son ciegas en todos los casos y que las respuestas sobre noticias pueden solaparse con las paginas de Wikipedia usadas en el entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 60 GB en BF16 (30B parametros), unos 17 GB en Q4_K_M y unos 8 GB en IQ2_XXS.
- GPU recomendadas: A100 80 GB o H100 para BF16; RTX 4090 (24 GB) o A6000 (48 GB) para Q4_K_M; GPUs consumer de 8-12 GB para IQ2_XXS.
- Cabe en GPU consumer: si, en las versiones cuantizadas Q4_K_M e IQ2_XXS.
- Opciones de despliegue: llama.cpp y Ollama mediante los ficheros GGUF del repositorio OfflineBase/Muse-Glimmer-30B-2026-Knowledge-GGUF; el adaptador PEFT puede cargarse sobre el base BF16 con la libreria peft. Soporte de vLLM o TGI no disponible en la informacion proporcionada.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en titulares de 2026 (4 bits) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glimmer-30B-2026-Knowledge (este modelo) | 30B (base) | no disponible | ~70/100 | Apache 2.0 + Muse Model License | Hugging Face (adaptador, BF16 y GGUF) |
| Muse Glimmer 30B base | 30B | no disponible | 27/100 | Muse Model License | Hugging Face |
| Qwen3.8 27B | 27B | no disponible | 7 o menos | no disponible | Hugging Face |
| Gemma 4 31B | 31B | no disponible | 7 o menos | no disponible | Hugging Face |
| Granite 4.2 30B | 30B | no disponible | 7 o menos | no disponible | Hugging Face |

Segun la model card, en tareas de razonamiento Qwen3.8 y Gemma 4 igualan o superan a este modelo. La ventaja del adaptador se limita al conocimiento de eventos de 2026, no a la capacidad de razonamiento general.

## Limitaciones y advertencias

- Alta tasa de alucinacion: inventa una respuesta en el 55,3 % de las 190 preguntas de evaluacion, aunque mejora respecto al 70,0 % del base.
- Acepta premisas falsas en el 80 % de los casos, sin mejora significativa frente al base.
- Rechaza mas preguntas ordinarias que el base (18 % frente a 6 %), lo que puede degradar la experiencia en produccion.
- El modo de razonamiento activado aumenta la invencion de respuestas factuales; la model card recomienda desactivarlo para consultas de hechos.
- El conocimiento solo cubre hasta el 29 de octubre de 2026; los eventos posteriores se responden con un 67,1 % de honestidad, pero no con informacion.
- Solo soporta ingles; no hay soporte multilingue declarado.
- Las evaluaciones no son completamente ciegas (un autor selecciono y califico los titulares) y parte de las respuestas puede solaparse con datos de entrenamiento, lo que infla las metricas.
- Licencia restrictiva adicional: Apache 2.0 mas Muse Model License, con restriccion de uso para menores de 18 anos; conviene revisar las condiciones antes de un uso comercial.
- Es un fine-tune comunitario, no una version oficial de Meta, y no ha sido revisado ni respaldado por la compania.
- El adaptador debe combinarse con el modelo base BF16 de Meta, lo que anade requisitos de hardware y dependencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OfflineBase/Glimmer-30B-2026-Knowledge-LoRA
- Pesos fusionados BF16: https://huggingface.co/OfflineBase/Muse-Glimmer-30B-2026-Knowledge
- Ficheros GGUF: https://huggingface.co/OfflineBase/Muse-Glimmer-30B-2026-Knowledge-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/OfflineBase/Muse-Glimmer-30B-2026-Knowledge-Data
- Repositorio de codigo: https://github.com/Offline-Base/muse-muse
- Registro del entrenamiento: https://github.com/Offline-Base/muse-muse/blob/main/docs/KNOWLEDGE_RUN_LOG.md
- Documentacion de dispositivos: https://github.com/Offline-Base/muse-muse/blob/main/docs/GLIMMER_DEVICES.md
- Licencia Muse Model License: https://huggingface.co/OfflineBase/Muse-Glimmer-30B-2026-Knowledge-LoRA/blob/main/MUSE_MODEL_LICENSE.md
