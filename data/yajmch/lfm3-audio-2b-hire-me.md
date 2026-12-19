# yajmch/LFM3-Audio-2B-Hire-Me

## Resumen

LFM3-Audio-2B-Hire-Me es un ajuste fino (finetune) del modelo multimodal de audio LFM3-Audio-2B de Liquid AI, desarrollado por el usuario yajmch y publicado en Hugging Face. Su propósito es la llamada a herramientas por voz (spoken tool calling): el modelo recibe audio y decide qué función invocar, con qué argumentos y cuándo pedir aclaraciones o confirmación al usuario. Se entrenó con aproximadamente 19 000 tareas sintéticas generadas sin datos de test, combinando supervisión fina (SFT) y aprendizaje por refuerzo (RL).

El modelo tiene 1 977 548 032 parámetros (cerca de 2B) y se distribuye en formato safetensors con el pipeline `any-to-any` de Transformers. Su relevancia actual radica en que la llamada a herramientas mediante voz es un cuello de botella habitual en asistentes conversacionales y agentes de voz, y este ajuste demuestra mejoras sustanciales en escenarios de múltiples turnos, dependencias entre llamadas y solicitud de confirmación o aclaración. Está publicado bajo la licencia LFM Open License v1.0, derivada del modelo base de Liquid AI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `lfm3_audio` (modelo multimodal de audio de Liquid AI, con código personalizado `custom_code`) |
| Parámetros totales | 1 977 548 032 (aproximadamente 2B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | LFM Open License v1.0 (`lfm1.0`) |
| Formato de pesos | safetensors (tamaño del repo: 4,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de LFM3-Audio-2B de Liquid AI, un modelo multimodal de audio con arquitectura `lfm3_audio` que procesa entradas de audio y genera salidas de texto o llamadas a funciones. El ajuste se realizó mediante SFT seguido de RL sobre un conjunto de aproximadamente 19 000 tareas sintéticas de llamada a herramientas por voz, sin incluir datos de test en el entrenamiento. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni los hiperparámetros del proceso de RL.

La innovación principal es la especialización en tool calling hablado, evaluada con el conjunto AudioFC v1.0 (1 000 escenarios, 20 herramientas por escenario). El ajuste mejora de forma notable las categorías más difíciles: las llamadas dependientes entre sí pasan de 56,0 a 61,0, y la solicitud de confirmación sube de 50,0 a 95,0.

## Capacidades

- Reconocimiento automático de voz y comprensión de audio en inglés, con salida de texto y llamadas a funciones.
- Llamada a herramientas y function calling por voz, incluyendo selección de herramienta y generación de argumentos.
- Razonamiento multi-turno con memoria de la conversación para encadenar llamadas dependientes.
- Solicitud de aclaraciones cuando faltan datos y solicitud de confirmación antes de ejecutar acciones.
- Detección de escenarios sin herramienta adecuada (rechazo correcto de la llamada).
- Capacidad `any-to-any` según el pipeline declarado, con soporte de audio como entrada.
- No se documentan capacidades de visión, audio de salida ni modo de razonamiento explícito.

## Casos de uso

- Asistentes de voz para atención al cliente: el modelo puede gestionar conversaciones multi-turno y decidir qué herramienta invocar (consultar pedidos, abrir incidencias) a partir del audio del usuario, pidiendo confirmación antes de acciones irreversibles.
- Automatización de reservas y agenda: a partir de una petición hablada, el modelo extrae fecha, hora y servicio y llama a la API de calendario, solicitando aclaraciones si faltan datos.
- Control por voz de sistemas internos: integración en interfaces de voz para operar herramientas de back-office (consultas de stock, creación de tickets) con encadenamiento de llamadas dependientes.
- Agentes de voz para comercio electrónico: búsqueda de productos, comprobación de disponibilidad y confirmación de compra mediante llamadas sucesivas a herramientas.
- Evaluación y prototipado de pipelines de tool calling hablado: el modelo sirve como referencia para medir la calidad de selección de herramientas y argumentos en escenarios sintéticos como AudioFC.
- Asistentes de accesibilidad: interacción por voz con aplicaciones que exponen funciones mediante APIs, útil para usuarios que prefieren dictado frente a teclado.
- Automatización de soporte técnico telefónico: el modelo identifica la herramienta de diagnóstico adecuada y solicita los datos necesarios al usuario antes de ejecutarla.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre AudioFC v1.0 (1 000 escenarios, 20 herramientas por escenario, juez GPT-5.4, autoinformados):

| Modelo | Limited | Continued |
|---|---|---|
| LFM3-Audio-2B (Liquid AI) | 58,1 | 51,8 |
| LFM3-Audio-2B-Hire-Me (este modelo) | 69,6 | 69,8 |

Desglose por categoría (modo limited, ejecuciones del autor, juez GPT-6 Luna):

| Categoría | LFM3-Audio-2B | Este modelo |
|---|---|---|
| Un turno, una llamada | 70,0 | 70,9 |
| Multi-turno, una llamada | 63,3 | 73,4 |
| Un turno, varias llamadas | 57,1 | 63,6 |
| Multi-turno, varias llamadas | 46,5 | 56,4 |
| Llamadas dependientes entre sí | 56,0 | 61,0 |
| Solicitar datos faltantes | 11,7 | 65,0 |
| Solicitar confirmación | 50,0 | 95,0 |
| Sin herramienta adecuada | 70,0 | 100,0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 1,98B parámetros en safetensors (4,1 GB), una carga en fp16 rondaría los 4 GB de pesos, aunque el procesador de audio añade overhead no cuantificado.
- GPU recomendadas: no disponible; por tamaño, cabría en GPUs consumer de gama alta (RTX 4090, RTX 3090) y en A100/H100 para despliegues con mayor concurrencia.
- Cabe en GPU consumer: previsiblemente sí en GPUs con 8 GB o más de VRAM, aunque no se documenta oficialmente.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (requiere `custom_code`); no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool calling por voz | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-Audio-2B-Hire-Me | ~2B | no disponible | Sí (especializado) | LFM Open License v1.0 | Hugging Face |
| LFM3-Audio-2B (base) | ~2B | no disponible | Parcial (58,1 / 51,8 en AudioFC) | LFM Open License v1.0 | Hugging Face |
| Otros modelos de audio con tool calling | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta multilingüismo.
- Los benchmarks son autoinformados por el autor y usan jueces LLM (GPT-5.4 y GPT-6 Luna), no evaluaciones humanas ni conjuntos estándar.
- El entrenamiento se realizó con datos sintéticos (~19 000 tareas), lo que puede limitar la generalización a dominios reales no representados.
- Riesgo de alucinación en la selección de herramientas y argumentos no cuantificado; no hay datos de calibración.
- Licencia LFM Open License v1.0 con restricciones para uso comercial que deben revisarse antes de producción.
- Requiere `trust_remote_code=True` por el uso de `custom_code`, lo que implica ejecutar código del repositorio.
- No se documentan longitud de contexto, cuantizaciones soportadas ni requisitos de hardware oficiales.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yajmch/LFM3-Audio-2B-Hire-Me
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- Dataset de evaluación AudioFC v1.0: https://huggingface.co/datasets/LiquidAI/audio-fc
- Licencia: archivo LICENSE en el repositorio del modelo
