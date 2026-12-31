# PollikLabs/PollikAI-1.3-Flash

## Resumen

PollikAI-1.3-Flash es un modelo de lenguaje conversacional en inglés desarrollado por PollikLabs, con 97.536.768 parámetros y una ventana de contexto de 1.024 tokens. Se trata de un transformer plano (sin la red residual presente en la versión 1.2) afinado mediante rondas de supervisión adicionales sobre el modelo base PollikLabs/PollikAI-1.2, orientadas a mejorar la memoria conversacional, el seguimiento de instrucciones, la aceptación de correcciones y la reducción de invenciones de datos personales.

El modelo se distribuye bajo licencia MIT, en formato safetensors con código personalizado (`modeling_pollik.py`), y requiere `trust_remote_code` para su carga en transformers. Su relevancia radica en ser un experimento de bajo coste computacional (0,4 GB de repositorio) que explora técnicas de alineación conversacional en modelos de menos de 100 millones de parámetros, un régimen poco habitual en el que la mayoría de alternativas son modelos base sin ajuste conversacional específico.

Existe un modelo hermano, PollikAI-1.3-Thinking, que genera un bloque de razonamiento antes de responder, así como versiones GGUF y una demo en navegador. El autor recomienda su uso únicamente con fines experimentales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer plano (sin red residual de la versión 1.2) |
| Parámetros totales | 97.536.768 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantización | No disponible en la información proporcionada; existen ficheros GGUF publicados por el autor |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers, `custom_code`); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer convencional, resultado de eliminar la red residual que caracterizaba a la versión 1.2. Sobre el checkpoint base PollikAI-1.2 se aplicaron nuevas rondas de ajuste supervisado (SFT) centradas en objetivos conversacionales concretos: retención de memoria entre turnos, obediencia a instrucciones literales, aceptación de correcciones del usuario, abstención explícita ante preguntas sobre datos personales ("no lo sé") y reducción de bucles repetitivos.

No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni la existencia de fases de RLHF o DPO. La configuración de muestreo recomendada, incluida en `generation_config.json`, es temperatura 0,5, top-p 0,9 y top-k 30; la demo en navegador añade una pequeña penalización de repetición sobre los tokens recientes de la respuesta.

## Capacidades

- Generación de texto conversacional en inglés con soporte multi-turno dentro de una ventana de 1.024 tokens.
- Memoria conversacional y recuperación de contexto dentro de la sesión (según pruebas internas del autor, 146/150 en un subconjunto de PollikChat y 72/72 en recuperación de contexto).
- Seguimiento de instrucciones directas y aceptación de correcciones del usuario.
- Abstención ante preguntas sobre hechos personales no conocidos, en lugar de inventarlos.
- Aritmética básica y respuestas a preguntas trampa (mejoras medidas en pruebas internas del autor).
- Capacidad reducida de razonamiento de sentido común y conocimiento general (ver benchmarks).
- No soporta tool calling, function calling ni uso como agente multi-paso según la información disponible.
- No dispone de capacidades de visión, audio ni modo de razonamiento (el modo *thinking* corresponde al modelo hermano PollikAI-1.3-Thinking).
- Multilingüismo: solo inglés; responde a otros idiomas con un aviso breve.

## Casos de uso

- Chat conversacional de propósito experimental: el modelo está diseñado para mantener conversaciones multi-turno en inglés con memoria de sesión, adecuado para prototipos de asistentes y pruebas de alineación conversacional en entornos de investigación.
- Evaluación de técnicas de SFT en modelos pequeños: sirve como banco de pruebas para medir el efecto de rondas de ajuste supervisado sobre memoria, seguimiento de instrucciones y reducción de alucinaciones en modelos de menos de 100 M de parámetros.
- Educación e investigación sobre alineación: sus pruebas internas documentadas (Instruction500, PollikChat, recuperación de contexto) permiten reproducir y comparar metodologías de evaluación conversacional.
- Despliegue en dispositivos con recursos muy limitados: con 97,5 M de parámetros y 0,4 GB de repositorio, puede ejecutarse en CPU o GPU de gama baja para demos interactivas, como la demo en navegador publicada por el autor.
- Generación de respuestas breves en inglés para tareas de bajo riesgo: preguntas de cultura general sencilla, completado de frases y tareas de elección múltiple dentro de su rango de conocimiento.
- Prototipado de interfaces conversacionales con memoria: útil para validar flujos de chat con `/reset` y `/exit` en el script de ejemplo incluido, antes de migrar a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados por el autor en precisión FP32 con el mismo harness zero-shot usado para las versiones 1.1 y 1.2:

| Tarea | Métrica | Preguntas | PollikAI-1.2 | PollikAI-1.3-Flash | SmolLM2 135M Instruct |
|---|---|---:|---:|---:|---:|
| ARC-Challenge | acc_norm | 1.172 | 25,51 % | 26,62 % | 27,73 % |
| PIQA | acc | 1.838 | 64,15 % | 64,47 % | 66,59 % |
| ARC-Easy | acc | 2.376 | 50,34 % | 50,67 % | 54,00 % |
| Social IQA | acc | 1.954 | 38,89 % | 39,00 % | 37,77 % |
| SciQ | acc | 1.000 | 77,80 % | 77,40 % | 81,80 % |
| SWAG | acc_norm | 20.006 | 50,73 % | 52,38 % | 58,10 % |
| HellaSwag | acc_norm | 10.042 | 32,50 % | 33,83 % | 42,90 % |
| **Media macro** | Pesos iguales | 38.388 | 48,56 % | 49,20 % | 52,70 % |

El modelo mejora a 1.2 en seis de siete tareas (SciQ baja 0,40 puntos) y sube 0,64 puntos en la media macro, aunque sigue por debajo de SmolLM2 135M Instruct en todas las tareas salvo Social IQA.

Pruebas internas de conversación (decodificación greedy; el autor advierte que los prompts se reutilizaron en desarrollo y sobreestiman el rendimiento en conversaciones nuevas):

| Test | 1.2 | 1.3-Flash |
|---|---:|---:|
| Instruction500 | 62/500 | 105/500 |
| PollikChat (ítems puntuados) | 113/625 | 275/625 |
| Memoria conversacional (subconjunto PollikChat) | 60/150 | 146/150 |
| Recuperación de contexto | 8/72 | 72/72 |
| Banderas de repetición (menor es mejor) | 16/375 | 39/375 |

Pruebas con prompts de la reseña de Sulat (muestras pequeñas, posible sobreestimación):

| Test | 1.2 | 1.3-Flash |
|---|---:|---:|
| Memoria | 37/40 | 39/40 |
| Memoria adicional | 9/10 | 10/10 |
| Hechos | 8/12 | 7/12 |
| Aritmética | 3/10 | 8/10 |
| Instrucciones | 2/10 | 6/10 |
| Preguntas trampa | 4/6 | 6/6 |
| Bucles (menor es mejor) | 0/30 | 2/30 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en FP32 (97,5 M de parámetros × 4 bytes), alrededor de 0,2 GB en FP16/BF16 y menos de 0,1 GB en cuantizaciones de 4 bits vía GGUF.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; no requiere A100, H100 ni RTX 4090. Funciona en GPUs de consumo muy básicas (GTX 1050, RTX 3050) y en CPU.
- Cabe en cualquier GPU de consumo y en dispositivos de borde; también es viable en Raspberry Pi.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requiere revisar `modeling_pollik.py`), llama.cpp u Ollama mediante los ficheros GGUF publicados por el autor.
- Latencia y throughput: no disponibles en la información proporcionada. Dado el tamaño, se espera inferencia en tiempo real en CPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media macro (7 tareas) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| PollikAI-1.3-Flash | 97,5 M | 1.024 | 49,20 % | MIT | safetensors, GGUF, demo |
| PollikAI-1.2 | no disponible | no disponible | 48,56 % | MIT | safetensors |
| SmolLM2 135M Instruct | 135 M | no disponible | 52,70 % | no disponible en la información | transformers |

SmolLM2 135M Instruct supera a PollikAI-1.3-Flash en seis de las siete tareas del harness, con una media macro 3,5 puntos superior. PollikAI-1.3-Flash solo aventaja a SmolLM2 en Social IQA (39,00 % frente a 37,77 %). La principal ventaja de PollikAI-1.3-Flash frente a su predecesor es conversacional (memoria, instrucciones, correcciones), no de conocimiento general.

## Limitaciones y advertencias

- El modelo sigue inventando detalles, malinterpreta mensajes emocionales o inusuales, comete errores aritméticos y puede repetirse.
- Solo entiende inglés; responde a otros idiomas con un aviso breve.
- Ventana de contexto muy corta (1.024 tokens), insuficiente para documentos largos o conversaciones extensas.
- Las banderas de repetición empeoraron respecto a 1.2 (39/375 frente a 16/375), atribuido por el autor a respuestas más largas y variadas.
- Las pruebas internas de conversación se hicieron con prompts reutilizados en desarrollo y sobreestiman el rendimiento en conversaciones nuevas; el propio autor lo advierte.
- Las pruebas con prompts de Sulat usan muestras pequeñas y algunos temas de entrenamiento se eligieron tras leer la reseña, por lo que pueden sobreestimar la mejora.
- Requiere `trust_remote_code=True` y revisión manual de `modeling_pollik.py` antes de ejecutarlo; el código personalizado es un riesgo de seguridad en producción.
- Licencia MIT: permite uso comercial, pero el autor recomienda explícitamente uso solo experimental.
- Sin soporte de tool calling, agentes ni multimodalidad; no apto para pipelines de producción que requieran esas capacidades.
- Rendimiento por debajo de SmolLM2 135M Instruct en conocimiento general y sentido común.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PollikLabs/PollikAI-1.3-Flash
- Modelo base PollikAI-1.2: https://huggingface.co/PollikLabs/PollikAI-1.2
- Modelo hermano PollikAI-1.3-Thinking: https://huggingface.co/PollikLabs/PollikAI-1.3-Thinking
- Ficheros GGUF: https://huggingface.co/PollikLabs/PollikAI-1.3-Flash-GGUF
- Demo en navegador: https://huggingface.co/spaces/PollikLabs/PollikAI-1.3-Flash-Chat
- Resultados completos en precisión completa: https://huggingface.co/PollikLabs/PollikAI-1.3-Flash/blob/main/scores.csv
- Reseña de Sulat: https://news.sulat.com/2026/12/30/pollikai/
