# RavinduSen/JaneGPT-v2-Janus

## Resumen

JaneGPT-v2-Janus (renombrado Raxen-v2-Janus) es un modelo de clasificación de intenciones desarrollado por Raxen Labs (publicado originalmente por el usuario RavinduSen en Hugging Face). Resuelve la tarea de NLU (comprensión del lenguaje natural) para asistentes virtuales: identifica dominio, acción y extracción de slots en una sola pasada. Es un transformer multitarea de aproximadamente 7,95 millones de parámetros activos, orientado a despliegue en el borde (edge) y ejecución completamente offline.

El modelo destaca por su enfoque en detección de intenciones fuera de dominio (OOD) con métricas declaradas muy altas (precisión OOD de 1,0 en BANKING77 y CLINC OOS), y por integrarse con un runtime de asistente interactivo (React/Vite) pensado para asistentes de voz y texto sin conexión. Su tamaño reducido y licencia Apache 2.0 lo hacen relevante para aplicaciones de atención al cliente o sistemas embebidos donde el coste de inferencia y la privacidad son críticos.

No es un modelo generativo general-purpose: su función es clasificar y estructurar comandos, no producir texto libre. El repo ocupa 0,1 GB y se distribuye en safetensors/PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multitarea (clasificación de dominio y acción + extracción de slots) |
| Parametros totales | 7.949.626 (≈ 7,95 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo safetensors/PyTorch estándar) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors / PyTorch |
| Tarea principal | Text classification / NLU (intent + slot filling) |

## Arquitectura y entrenamiento

Se trata de un transformer de ~7,95 millones de parámetros entrenado con aprendizaje multitarea (multitask learning) para resolver de forma conjunta tres subproblemas de NLU: clasificación de dominio, clasificación de acción y extracción de slots. La model card no detalla el número de capas, la dimensión de los embeddings ni el número de tokens de entrenamiento, por lo que esos datos figuran como no disponibles.

La información pública indica que el entrenamiento se orienta a un runtime de asistente interactivo (tags: assistant-runtime, slot-filling, intent-classification, offline-ai, edge-deployment). No se documenta si se empleó RLHF, DPO u otras técnicas de alineación. La model card menciona que el modelo forma parte de una familia (Raxen-v2 como base de 22 intenciones, Raxen-v2-Janus como versión context-aware con dominio/acción/slots y Raxen-v3 como generación 3 con soporte de hasta cuatro acciones por frase), lo que sugiere evolución iterativa del mismo backbone.

## Capacidades

- Clasificación de intención (intent classification) en inglés.
- Detección de comandos fuera de dominio (OOD) con alta precisión declarada.
- Clasificación de dominio y de acción de forma conjunta.
- Extracción de slots (slot filling) para parámetros de comandos.
- Aprendizaje multitarea (tres cabeceras/salidas sobre el mismo encoder).
- Pensado para asistentes virtuales de voz y texto (voice-assistant, virtual-assistant).
- Ejecución offline y despliegue en edge (sin dependencias de servicios remotos).
- Integración con un runtime de asistente (asistente interactivo Janus, frontend React/Vite).
- No dispone de generación de texto libre, razonamiento abierto, visión ni audio (según la información disponible).

## Casos de uso

- **Asistente de voz offline en dispositivos de borde:** el modelo clasifica comandos y extrae parámetros localmente, sin enviar audio/transcripciones a la nube; con ~8 M de parámetros cabe en CPU o GPU integrada.
- **Enrutado de peticiones en atención al cliente:** clasifica dominio y acción de cada mensaje para dirigirlo al flujo correcto (reclamación, cambio de tarjeta, cancelación, etc.) con contexto multi-turno gestionado por el runtime.
- **Detección de comandos fuera de alcance (OOD):** gracias a la gran precisión OOD declarada (1,0 en BANKING77 y CLINC OOS), rechaza comandos no soportados y evita respuestas erróneas.
- **Frontends interactivos con React/Vite:** el modelo se integra en el runtime Janus para menús de acción dinámicos y confirmación de parámetros de slots en aplicaciones web.
- **Preprocesado de pipelines de NLU:** extrae intención y slots antes de invocar herramientas o APIs (p. ej., búsqueda de reservas, gestión de tickets) sustituyendo modelos pesados en entornos con poca VRAM.
- **Prototipado rápido de asistentes internos:** al estar en Apache 2.0 y ser safetensors/PyTorch, se puede cargar con la librería `transformers` y desplegar en portátiles o Raspberry Pi para demos.
- **Sistemas embebidos con privacidad estricta:** aplicaciones médicas o financieras donde el procesamiento local del lenguaje es requisito.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados externamente, marca `verified: false` en el model-index):

| Conjunto / tarea | Métrica | Valor |
|---|---|---|
| BANKING77 | OOD Precision | 1.000 |
| BANKING77 | OOD F1 | 0.973 |
| BANKING77 | OOD Recall | 0.9475 |
| CLINC OOS | OOD Precision | 1.000 |
| CLINC OOS | OOD F1 | 0.9418 |
| CLINC OOS | OOD Recall | 0.8900 |
| Validación interna (sin nombre público) | Validation Domain Accuracy | 0.9887 |
| Validación interna (sin nombre público) | Validation Action Accuracy | 0.9847 |
| Validación interna (sin nombre público) | Slot Extraction F1 | 0.9933 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- **VRAM estimada:** alrededor de 16–32 MB en FP32 para 7,95 M de parámetros; aproximadamente 8–16 MB en FP16. La cuantización NO está documentada en la información disponible.
- **GPU recomendadas:** cualquier GPU moderna sirve; no se requiere A100, H100 ni RTX 4090 para inferencia.
- **Consumer GPU:** sí cabe holgadamente en cualquier GPU de consumo (RTX 3060, 4060, portátiles) e incluso en CPU y dispositivos de borde (Raspberry Pi, SoC ARM con NPU).
- **Opciones de despliegue:** PyTorch (librería `transformers`) directamente; despliegue en runtime propio (assistant-runtime Janus). No se documentan soporte específico para vLLM, llama.cpp, Ollama o TGI (no disponibles en la información proporcionada).
- **Latencia y throughput:** no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Raxen-v2-Janus (este) | ≈ 7,95 M | no disponible | Apache 2.0 | HF (RavinduSen/JaneGPT-v2-Janus) |
| Raxen-v2 (base) | no disponible | no disponible | no disponible | HF (raxenlabs/Raxen-v2) |
| Raxen-v3 | no disponible | no disponible | no disponible | HF (raxenlabs/Raxen-v3) |

Los tres forman la familia Raxen/JaneGPT según la model card; no se dispone de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- **Solo inglés:** el campo `language` es únicamente `en`; el uso en castellano u otros idiomas no está soportado oficialmente.
- **No es generativo:** no produce texto libre, respuestas conversacionales ni razonamiento abierto; solo clasifica y extrae slots.
- **Métricas no verificadas:** todos los resultados de benchmarks del model-index tienen `verified: false`; deben tratarse como declaraciones del autor.
- **Datos de entrenamiento no documentados:** no se detalla el corpus, tamaño, composición ni técnicas de alineación, lo que dificulta auditar sesgos.
- **Contexto desconocido:** no se especifica la longitud máxima de entrada; conviene validar la ventana real antes de producción.
- **Riesgo de alucinación:** inherente al slot filling; puede extraer valores espurios en entradas ambiguas.
- **Sesgos:** al ser un modelo de ~8 M de parámetros entrenado con datos no públicos, puede incurrir en sesgos por dominio de entrenamiento; recomendar evaluación en el dominio objetivo.
- **Licencia Apache 2.0:** permite uso comercial sin restricciones significativas; no obstante, revisar atribución si se redistribuye.
- **Renombrado de IDs:** el modelo ha pasado a llamarse Raxen-v2-Janus; enlaces antiguos redirigen automáticamente, pero los scripts que apunten al ID antiguo pueden verse afectados.
- **Producción:** el modelo está pensado para un runtime propio (Janus/React/Vite); la integración con stacks estándar de NLU (Rasa, spaCy, etc.) no está documentada.

## Enlaces

- Hugging Face: https://huggingface.co/RavinduSen/JaneGPT-v2-Janus
- Demo web: https://janus-web-demo.vercel.app/
- Raxen-v2 (base): https://huggingface.co/raxenlabs/Raxen-v2
- Raxen-v3: https://huggingface.co/raxenlabs/Raxen-v3
- Repo alternativo (nuevo nombre): https://huggingface.co/raxenlabs/Raxen-v2-Janus
