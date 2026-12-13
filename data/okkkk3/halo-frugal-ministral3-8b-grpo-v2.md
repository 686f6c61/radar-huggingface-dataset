# okkkk3/halo-frugal-ministral3-8b-grpo-v2

## Resumen

Halo-Frugal · Ministral 3 8B GRPO v2 es un ajuste fino del modelo Mistral Ministral 3 8B Instruct (checkpoint de diciembre de 2025) desarrollado por el equipo de olegkhomenko (etiqueta `ft-mistral`) para la competición White Circle Halo. El modelo está especializado en una tarea muy concreta: responder preguntas sobre documentación técnica de librerías y herramientas (HTTPX, Click, pytest y Caddy) usando dos herramientas, `search_docs` y `open_page`, que consultan un índice local de documentación, y citar la página consultada o abstenerse cuando la evidencia no está en el índice.

La relevancia del modelo no está en su rendimiento generalista, sino en el comportamiento de abstención: sobre el holdout abierto de 113 preguntas, la tasa de abstención correcta pasa del 0,00 % en el modelo base al 95,83 % tras el entrenamiento, y la selección ponderada de tres métricas (respuestas exactas de parámetros, respuestas multi-salto y abstenciones correctas) sube del 0,24 % al 46,70 %. El modelo requiere el entorno de herramientas de Halo para funcionar según lo previsto; sin él, su comportamiento se degrada (emite marcadores de herramienta en respuestas de chat ordinarias y pierde precisión en tareas de matemáticas).

Se distribuye con licencia Apache-2.0 sobre pesos en safetensors, con un tamaño de repositorio de 17,9 GB, y solo declara soporte para inglés. Es un modelo de nicho, pensado para evaluación en el marco de la competición y para reproducir el pipeline de entrenamiento (SFT con LoRA + GRPO en línea), no para uso generalista en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Mistral Ministral 3 8B Instruct); adaptadores LoRA fusionados en el checkpoint final |
| Parametros totales | no disponible (el nombre indica 8B; el recuento no está verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 (los documentos indexados y extractos tienen términos propios) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Ministral-3-8B-Instruct-2512-BF16` (commit `fb3313d27dd71163eb24636a1845883489b542f2`) y se entrena en dos fases. Primero, un ajuste fino supervisado (SFT) con LoRA sobre Modal, usando 2.009 trazas de documentación y 100 ejemplos sin herramientas de `HuggingFaceH4/ultrachat_200k` (fichero `train/ministral3_sft_v1.jsonl`); se fusiona el checkpoint 130. Después, un entrenamiento GRPO en línea sobre Hugging Face Jobs con 2.138 prompts de `train/train_scaled_v5.jsonl`, seleccionando el checkpoint 50 sobre 91 preguntas de validación. Todo el pipeline usa Halo 1.3.0 con semilla 42, y White Circle verificó las trayectorias de entrenamiento (8 respuestas marcadas en el modelo base y 2 en el entrenado sobre las 91 preguntas de validación).

La innovación técnica no está en la arquitectura, sino en el objetivo de entrenamiento: el modelo aprende a invocar `search_docs` y `open_page` contra un índice local, a citar la página consultada y, sobre todo, a declinar responder cuando la documentación no contiene la evidencia. La selección de checkpoint se hace con una métrica compuesta (Selection-3) que pondera por igual respuestas exactas de parámetros, respuestas multi-salto y abstenciones correctas. El entrenamiento se hizo solo con adaptadores de lenguaje (sin visión ni audio). La reproducibilidad está documentada con scripts (`reproduce_public_eval.py`, `reproduce_training.py`) y una configuración GRPO concreta (`project/configs/grpo-ministral3-8b-v2.yaml`).

## Capacidades

- Consulta de documentación técnica mediante las herramientas `search_docs` y `open_page` sobre un índice local; requiere el entorno de herramientas de Halo para funcionar según lo previsto.
- Citación de la página consultada (precisión de cita del 42,82 % en el holdout abierto).
- Abstención explícita cuando la documentación no contiene la respuesta (95,83 % de abstenciones correctas en el holdout).
- Respuestas multi-salto que combinan información de varias páginas (32,85 % en el holdout).
- Respuestas de troubleshooting sobre incidencias descritas en la documentación (12,90 % en el holdout).
- Respuestas exactas de parámetros de configuración, con fiabilidad limitada (11,43 % en el holdout; el propio autor advierte que las respuestas exactas de parámetros siguen siendo poco fiables).
- Tool calling estructurado: 310 llamadas a herramienta en el holdout sin ninguna llamada malformada.
- Conversación multi-turno ordinaria (el modelo base es Instruct), aunque el ajuste degrada este uso: emite marcadores de herramienta en 7 de 20 respuestas de chat ordinarias en una prueba congelada.
- Capacidades multilingües: solo inglés declarado.
- Sin soporte de visión, audio ni modo de razonamiento extendido documentado.

## Casos de uso

- Asistente de documentación para librerías de Python: el modelo responde preguntas sobre HTTPX, Click o pytest consultando un índice local con `search_docs` y `open_page`, y cita la página de origen. Es adecuado porque el entrenamiento se hizo exactamente sobre ese tipo de trazas y porque la cita permite verificar la respuesta.
- Abstención controlada en atención a usuarios técnicos: cuando la pregunta no está cubierta por la documentación, el modelo declina responder en lugar de inventar. El 95,83 % de abstenciones correctas del holdout lo hace útil en flujos donde una respuesta inventada es peor que un "no lo sé".
- Triaje de tickets de soporte: el modelo puede clasificar consultas como "respondible desde documentación" o "requiere escalado" usando la herramienta de búsqueda, reduciendo el volumen de tickets que llegan a un humano.
- Búsqueda multi-salto en manuales de infraestructura: para preguntas que exigen combinar información de varias páginas (por ejemplo, configuración de Caddy repartida entre secciones), el modelo encadena varias llamadas a herramienta; el holdout muestra un 32,85 % de acierto en multi-salto.
- Generación de respuestas de troubleshooting con cita: en asistentes internos de soporte, el modelo localiza la sección de resolución de problemas y devuelve una respuesta con referencia a la página, lo que facilita la revisión por parte del equipo de documentación.
- Evaluación y reproducción de pipelines de RL para tool use: el repo incluye scripts, configuración GRPO y el dataset de trazas, por lo que sirve como referencia para equipos que quieran reproducir SFT + GRPO sobre un modelo Mistral con verificación externa.
- Prototipado de agentes de documentación en inglés: para equipos que ya trabajan con el ecosistema Mistral y necesitan un agente de consulta documental acotado, el modelo ofrece un punto de partida con licencia Apache-2.0 y pesos abiertos.

## Benchmarks y rendimiento

Holdout abierto de 113 preguntas (HTTPX, Click, pytest, Caddy), media de tres semillas (0, 1, 2), una H100 por ejecución emparejada. Selection-3 pondera por igual respuestas exactas de parámetros, multi-salto y abstenciones correctas; la media de cinco métricas añade precisión de cita y troubleshooting. Ninguna de las dos medias representa la proporción de preguntas respondidas correctamente.

| Metrica | Base | GRPO v2 |
| --- | ---: | ---: |
| Selection-3 | 0,24 % | 46,70 % |
| Media de las cinco métricas | 3,50 % | 39,17 % |
| Parametros exactos | 0,00 % | 11,43 % |
| Multi-salto | 0,72 % | 32,85 % |
| Abstencion correcta | 0,00 % | 95,83 % |
| Precision de cita | 13,56 % | 42,82 % |
| Troubleshooting | 3,23 % | 12,90 % |
| Tokens generados | 25.780,7 | 22.185,7 |
| Llamadas a herramienta | 363,0 | 310,0 |
| Llamadas malformadas | 0,0 | 0,0 |
| Limites de turno alcanzados | 36,7 | 5,0 |
| Segundos transcurridos | 654,0 | 460,0 |

Otras mediciones reportadas por el autor:

| Prueba | Resultado |
| --- | --- |
| Selection-3 tras SFT (semilla 0, cuatro rondas de herramienta) | 43,26 % |
| Selection-3 tras GRPO (misma prueba) | 46,38 % |
| Selection-3 en validación de 91 preguntas (base / SFT / GRPO) | 10,29 % / 58,24 % / 58,85 % |
| Selection-3 en split reservado de 80 preguntas (base / entrenado) | 4,17 % / 60,91 % (evidencia secundaria; split reutilizado entre versiones) |
| GSM8K sin herramientas, 100 prompts (base / entrenado) | 84 % / 79 % |
| GSM8K sin herramientas, prueba congelada (base / entrenado) | 92 % / 85 % |
| Marcadores de herramienta en chat ordinario (entrenado) | 7 de 20 respuestas |
| Abstención con comillas: 12 preguntas respondibles (llanas / con comillas) | 4 / 10 rechazos |
| Abstención con comillas: prueba sintética, 24 prompts (llanas / con comillas) | 0 / 21 rechazos, pese a abrir la página objetivo en todos los casos |
| Abstención en 24 prompts no soportados (ambos estilos) | 24 / 24 correctos |
| Prueba estricta de valor desnudo | 0 respuestas correctas en ambos estilos |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El repo pesa 17,9 GB en safetensors; una carga en BF16 requiere del orden de esa cifra más overhead, pero el autor no publica requisitos. El recuento de parámetros no está verificado y no debe inferirse de los pesos.
- GPU recomendadas: el autor evalúa en una H100 y entrena en dos H200. No se documentan GPU de consumo.
- ¿Cabe en GPU de consumo? No hay datos publicados. El tamaño del repo (17,9 GB) sugiere que una cuantización agresiva podría caber en GPUs de 24 GB, pero no está verificado ni documentado.
- Opciones de despliegue: el modelo requiere el entorno de herramientas de Halo 1.3.0 para funcionar según lo previsto; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI. El script de reproducción es `project/scripts/reproduce_public_eval.py --compare-base --seed 0`.
- Latencia y throughput: en el holdout, 460 segundos de media por ejecución de 113 preguntas con 310 llamadas a herramienta en una H100. No se publican tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| Halo-Frugal Ministral 3 8B GRPO v2 | 8B (no verificado) | no disponible | QA sobre documentación con abstención y tool use | Apache-2.0 | Hugging Face |
| Mistral Ministral 3 8B Instruct (base) | 8B | no disponible | Instruct generalista | no disponible en la información | Hugging Face |
| Modelos generalistas de 7-8B para tool use | no disponible | no disponible | Tool calling generalista | no disponible | no disponible |

La comparación cuantitativa solo es posible contra el modelo base, que es el que el autor evalúa en el mismo holdout: la selección ponderada pasa del 0,24 % al 46,70 % y la abstención correcta del 0,00 % al 95,83 %, a costa de perder precisión en GSM8K (84 % a 79 %) y de degradar el chat ordinario. No se han publicado comparaciones con otros modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Dependencia del entorno: el modelo necesita el entorno de herramientas de Halo con el índice de documentación local; sin él, su comportamiento no es el documentado.
- Respuestas exactas de parámetros poco fiables: solo el 11,43 % de acierto en el holdout; el autor lo señala explícitamente.
- Falsos rechazos por comillas: las comillas en el prompt disparan rechazos indebidos (10 de 12 en preguntas respondibles; 21 de 24 en la prueba sintética, pese a abrir la página correcta). La prueba estricta de valor desnudo da 0 aciertos.
- Contaminación del chat ordinario: el modelo entrenado emite marcadores de herramienta en 7 de 20 respuestas de chat normales.
- Regresión en matemáticas: GSM8K baja de 84 % a 79 % (y de 92 % a 85 % en la prueba congelada) respecto al base.
- Sesgos conocidos: no documentados por el autor.
- Riesgo de alucinación: mitigado por el entrenamiento de abstención (95,83 % de abstenciones correctas), pero persiste en preguntas de parámetros exactos y en multi-salto, donde el acierto es del 11,43 % y 32,85 % respectivamente.
- Idioma: solo inglés declarado; no hay evaluación en castellano ni en otros idiomas.
- Contexto: no se documenta la longitud de contexto soportada; el holdout usa hasta cuatro rondas de herramienta y el modelo alcanza el límite de turno en 5,0 ocasiones de media (frente a 36,7 del base).
- Licencia: Apache-2.0 para los pesos, pero los documentos indexados y los extractos del dataset tienen términos propios; revisar el inventario de licencias del dataset antes de uso comercial.
- Madurez: 7 descargas y 0 likes en el momento de la consulta; es un artefacto de competición, no un modelo con validación de producción.
- Fecha de creación del repo: 2026-12-11 (según metadatos de Hugging Face); verificar la coherencia temporal antes de citarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/okkkk3/halo-frugal-ministral3-8b-grpo-v2
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16/tree/fb3313d27dd71163eb24636a1845883489b542f2
- Dataset de documentación: https://huggingface.co/datasets/okkkk3/halo-frugal-open-docs
- Inventario de licencias del dataset: https://huggingface.co/datasets/okkkk3/halo-frugal-open-docs#source-license--attribution-inventory
- Repositorio de código (rama `work-mistral`): `olegkhomenko/halo` (no se proporciona URL directa en la información disponible)
- Configuración GRPO: `project/configs/grpo-ministral3-8b-v2.yaml` (dentro del repositorio de código)
- Script de evaluación: `project/scripts/reproduce_public_eval.py`
- Script de entrenamiento: `project/scripts/reproduce_training.py`
