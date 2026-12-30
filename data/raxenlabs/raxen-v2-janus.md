# raxenlabs/Raxen-v2-Janus

## Resumen
Raxen-v2-Janus (anteriormente JaneGPT-v2-Janus) es un modelo transformer multitarea de pequeno tamano (unos 7,95 millones de parametros de pesos completos) desarrollado por Raxen Labs, disenado para clasificacion de intenciones, deteccion de dominio y extraccion de slots en asistentes virtuales y de voz. Resuelve el problema del enrutado de comandos en runtime de asistente: dado un enunciado en ingles, predice el dominio, la accion y los slots asociados, incluyendo la deteccion de entradas fuera de dominio (OOD).

El modelo se distribuye en formato PyTorch y safetensors con licencia Apache 2.0 y un unico idioma soportado (ingles). Su relevancia actual radica en que esta pensado para despliegue offline en el borde (edge) y en entornos de asistente en tiempo real, con un tamano de repositorio de 0,1 GB que lo hace apto para CPU y GPU consumer.

Forma parte de una familia: Raxen-v2 (clasificador base de 22 intenciones), este Raxen-v2-Janus (context-aware con dominio, accion y slots) y Raxen-v3 (frases completas con hasta cuatro acciones). La model card incluye una demo web interactiva construida con React y Vite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multitarea (tag `janegpt_v2_janus`, `transformer`, `multitask-learning`) |
| Parametros totales | 7.949.626 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en PyTorch/safetensors; no se documentan variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch y safetensors |
| Pipeline | text-classification |
| Tamano del repositorio | 0,1 GB |
| Descargas / likes | 40 descargas, 2 likes (a fecha de 2026-12-30) |

## Arquitectura y entrenamiento
Se trata de un modelo transformer de pequeno tamano con aprendizaje multitarea orientado a NLU: clasificacion de dominio, clasificacion de accion y slot filling (etiquetado de secuencia). Los tags de la model card indican uso para `intent-classification`, `slot-filling` y `multitask-learning`, ademas de estar pensado como `assistant-runtime` para asistentes virtuales y de voz con despliegue offline en el borde.

No se ha publicado informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de optimizacion (RLHF/DPO) ni innovaciones arquitectonicas especificas. La model card menciona que es la misma arquitectura y los mismos ficheros que JaneGPT-v2-Janus, renombrado tras el traslado del repositorio de RavinduSen a Raxen Labs.

## Capacidades
- Clasificacion de intenciones y deteccion de dominio a partir de texto en ingles.
- Prediccion de la accion (action) asociada a un comando de asistente.
- Extraccion de slots (slot filling) en enunciados de usuario.
- Deteccion de entradas fuera de dominio (OOD), util para rechazar peticiones que no pertenecen al ambito del asistente.
- Aprendizaje multitarea: dominio, accion y slots en una misma pasada de inferencia.
- Orientado a runtimes de asistente virtual y de voz, con enfasis en despliegue offline y en el borde.
- No se documentan capacidades de generacion de texto libre, razonamiento generativo, vision, audio, tool calling ni agentes.

## Casos de uso
- Enrutado de comandos en asistentes de voz offline: el modelo clasifica el dominio y la accion de una transcripcion corta en ingles para disparar la skill correspondiente en un dispositivo sin conexion, aprovechando su tamano minimo.
- Deteccion de peticiones fuera de dominio en un chatbot: gracias a las metricas OOD (precision OOD = 1,0 y F1 OOD de 0,97 en BANKING77), sirve como filtro previo para derivar a un humano o a otro modelo cuando la entrada no encaja en el catalogo.
- Extraccion de slots en formularios conversacionales: el slot filling (F1 declarado de 0,9933 en validacion) permite capturar entidades como fecha, importe o nombre a partir de frases de usuario y rellenar campos de un flujo transaccional.
- Atencion al cliente automatizada en banca: las metricas sobre BANKING77 sugieren un uso directo en clasificacion de intenciones bancarias, enrutando consultas sobre tarjetas, transferencias o reclamaciones.
- Integracion en un runtime de asistente de voz en el borde: por su tamano (0,1 GB de repo y ~8 M de parametros) cabe en dispositivos con recursos limitados y responde con baja latencia en CPU.
- Preprocesado NLU en pipelines de terceros: el modelo puede actuar como primera etapa de clasificacion (dominio/accion/slots) antes de pasar a un LLM generativo, reduciendo el coste y la latencia del pipeline.
- Filtrado y telemetria de logs de asistente: clasificar millones de turnos de usuario en lote para analisis de intenciones y deteccion de comandos no soportados.

## Benchmarks y rendimiento
Los resultados son los declarados por el autor en el model-index de la model card (no verificados de forma independiente, campo `verified: false`).

| Dataset | Metrica | Valor |
|---|---|---|
| BANKING77 (mteb/banking77) | OOD Precision | 1,0000 |
| BANKING77 (mteb/banking77) | OOD F1 | 0,9730 |
| BANKING77 (mteb/banking77) | OOD Recall | 0,9475 |
| CLINC OOS (clinc/clinc_oos) | OOD Precision | 1,0000 |
| CLINC OOS (clinc/clinc_oos) | OOD F1 | 0,9418 |
| CLINC OOS (clinc/clinc_oos) | OOD Recall | 0,8900 |
| Validacion interna (sin dataset especificado) | Domain Accuracy | 0,9887 |
| Validacion interna (sin dataset especificado) | Action Accuracy | 0,9847 |
| Validacion interna (sin dataset especificado) | Slot Extraction F1 | 0,9933 |

No se proporcionan resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 32 MB en FP32 para unos 8 millones de parametros; en FP16/bf16 aproximadamente 16 MB. El repo ocupa 0,1 GB, por lo que cualquier GPU con mas de 1 GB es suficiente.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en aceleradores de borde.
- Cabe holgadamente en GPU consumer y en dispositivos embebidos.
- Opciones de despliegue: al estar en formato PyTorch/safetensors y con tag `transformers`, es desplegable con la libreria `transformers` y servidores compatibles con modelos de `text-classification` (por ejemplo, servidores de inferencia basados en PyTorch). No se documentan configuraciones para vLLM, llama.cpp ni Ollama (no dispone de GGUF oficial).
- Latencia y throughput estimados: no disponibles. Dado el tamano, cabria esperar latencias de milisegundos en CPU, pero no se han publicado mediciones oficiales.

## Comparativa con modelos similares
No se han publicado comparativas con modelos de la misma categoria en la informacion disponible. A modo de contexto de familia, la propia model card lista:

| Modelo | Descripcion |
|---|---|
| Raxen-v2 | Modelo base de generacion 2: clasificador de comandos de 22 intenciones |
| Raxen-v2-Janus (este) | Modelo context-aware: dominio, accion y slots |
| Raxen-v3 | Generacion 3: frases completas con hasta cuatro acciones |

No hay datos publicados de parametros, contexto o benchmarks de los modelos hermanos para realizar una comparativa cuantitativa.

## Limitaciones y advertencias
- Solo soporta ingles; no se documenta cobertura multilingue.
- Las metricas declaradas por el autor estan marcadas como no verificadas (`verified: false`) en el model-index; deben tomarse como referencia y validarse en el dominio propio.
- Las metricas de validacion (Domain/Accuracy, Action Accuracy, Slot F1) no indican el conjunto de evaluacion ni el protocolo, por lo que no son reproducibles tal cual.
- El recall OOD en CLINC OOS es de 0,89, inferior al de BANKING77 (0,9475), lo que sugiere una deteccion de fuera de dominio menos robusta en ese conjunto.
- Al ser un clasificador de intenciones, no es un modelo generativo: no produce texto libre ni mantiene conversaciones; su utilidad es el enrutado, la clasificacion y la extraccion de slots.
- No se documenta la longitud maxima de entrada ni el comportamiento con textos largos.
- La licencia Apache 2.0 permite uso comercial sin regalias, siempre que se cumplan las condiciones de la licencia (atribucion y avisos).
- No hay garantia de soporte a largo plazo: el modelo ha cambiado de nombre y de repositorio en el pasado, lo que puede afectar a enlaces y dependencias.

## Enlaces
- Hugging Face: https://huggingface.co/raxenlabs/Raxen-v2-Janus
- Demo web: https://janus-web-demo.vercel.app/
- Modelo hermano Raxen-v2: https://huggingface.co/raxenlabs/Raxen-v2
- Modelo hermano Raxen-v3: https://huggingface.co/raxenlabs/Raxen-v3
- Repositorio original (redirige): https://huggingface.co/RavinduSen/JaneGPT-v2-Janus
