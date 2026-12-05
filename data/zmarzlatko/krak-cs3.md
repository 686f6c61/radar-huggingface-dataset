# zmarzlatko/krak-cs3

## Resumen

Krak CS-3 es un ajuste fino (fine-tune) del modelo Qwen3.5-9B, desarrollado por el autor independiente zmarzlatko, especializado en responder preguntas sobre registros de empresas ficticias en polaco. El modelo resuelve un problema concreto: cuando una pregunta requiere un dato que solo aparece de forma desactualizada en las notas de la empresa, Krak CS-3 es capaz de consultar el sistema de inventario mediante herramientas antes de responder, aplicando las reglas de la propia compañía sobre la antigüedad máxima de una cifra. Es relevante porque demuestra cómo un ajuste fino pequeño (1.695 filas de entrenamiento) puede mejorar sustancialmente la fiabilidad y reducir las respuestas erróneas con confianza en tareas de recuperación aumentada con herramientas.

El modelo parte de la arquitectura Qwen3.5-9B, con 9.653.104.368 parámetros totales, y se distribuye como pesos fusionados (el adaptador LoRA ya está integrado en el checkpoint). La licencia es Apache-2.0, heredada del modelo base. El repositorio ocupa 19,3 GB y está pensado para ejecutarse con la librería transformers usando la plantilla de chat del modelo base con definiciones de herramientas.

La propuesta técnica se centra en el comportamiento agéntico y la abstención calibrada: el modelo emite una línea de razonamiento antes de actuar, etiqueta cada respuesta con su fuente (`[ZW]` notas, `[SYSTEM]` sistema, `[NW]` no lo sé, `[ODMOWA]` rechazo) y añade una lección aprendida tras cada caso. En la evaluación del autor sobre 404 casos retenidos, obtuvo 378 respuestas correctas frente a 312 del Qwen base con las mismas herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B, ajuste fino con LoRA fusionado) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF no publicadas) |
| Idiomas soportados | polaco (pl) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Krak CS-3 es un ajuste fino del modelo Qwen3.5-9B, un transformer de 9.653 millones de parámetros. El entrenamiento se realizó con LoRA sobre 1.695 filas derivadas de casos de empresas ficticias; un mismo caso puede generar varias filas (por ejemplo, 129 casos que requerían consulta al sistema produjeron 287 filas). Los datos incluyen ejemplos generados por el Qwen base con instrucciones detalladas y ejecuciones exitosas de un checkpoint anterior, CS-1. Las preguntas de conocimiento general provienen del conjunto PUGG en polaco, mientras que las reglas de empresa (como la antigüedad máxima de una cifra de stock) permanecen en las notas del caso. El repositorio contiene los pesos fusionados del entrenamiento con semilla 0.

La innovación principal no está en la arquitectura, sino en el protocolo de interacción: el modelo sigue un prompt de sistema que le exige escribir una línea "MYŚL: …" antes de usar una herramienta o responder, finalizar con "ODPOWIEDŹ: [metka] treść" donde la etiqueta indica la fuente del dato, y añadir una línea "LEKCJA: …" tras cada respuesta. Este formato estructurado permite auditar la procedencia de cada afirmación y facilita la detección de respuestas no fundamentadas. No se dispone de información sobre el número total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en polaco sobre registros y notas de empresa con fechas.
- Consulta de herramientas (tool calling): el modelo puede solicitar datos al sistema de inventario antes de responder.
- Comportamiento agéntico de múltiples pasos: razona, actúa, recibe el resultado y responde.
- Abstención calibrada: emite `[NW]` (no lo sé) cuando no encuentra el dato, en lugar de inventarlo.
- Etiquetado de fuentes en cada respuesta: notas (`[ZW]`), sistema (`[SYSTEM]`), otro modelo (`[NARZĄD]`), cuaderno (`[ZESZYT]`), conocimiento propio (`[ZAŁ]`), desconocido (`[NW]`) o rechazo (`[ODMOWA]`).
- Capacidad multimodal de entrada imagen-texto heredada del pipeline image-text-to-text del modelo base (no evaluada en la model card para este ajuste).
- Registro de lecciones aprendidas tras cada caso ("LEKCJA").

## Casos de uso

- Atención al cliente sobre registros corporativos: el modelo gestiona consultas multi-turno en polaco, consulta el sistema cuando la cifra de las notas está desactualizada y etiqueta la fuente de cada dato, lo que permite derivar a un humano las respuestas `[NW]`.
- Verificación de stock en inventarios: ante una pregunta sobre existencias, comprueba la antigüedad de la cifra en las notas y, si supera la regla de la empresa, lanza una consulta al sistema de inventario antes de contestar.
- Auditoría de respuestas en producción: el etiquetado `[SYSTEM]` permite comparar la respuesta con la llamada a la herramienta y el registro devuelto, facilitando la trazabilidad y el control de calidad.
- Automatización de back office con reglas de negocio: las reglas de empresa permanecen en las notas del caso, de modo que el modelo las aplica sin necesidad de reentrenamiento cuando cambian.
- Asistentes internos de consulta documental: integrado en un pipeline con herramientas, responde preguntas sobre expedientes ficticios o sintéticos en polaco con abstención explícita cuando falta información.
- Evaluación de sistemas agénticos: el formato de etiquetas y el protocolo de razonamiento lo hacen útil como banco de pruebas para medir fiabilidad y calibración de abstención en tareas de recuperación aumentada.

## Benchmarks y rendimiento

| Evaluación | Krak CS-3 | Qwen3.5-9B base (con instrucciones y herramientas) |
|---|---|---|
| Casos retenidos (404 casos, empresas ficticias) | 378 correctos, 11 incorrectos con confianza | 312 correctos, 66 incorrectos con confianza |
| Abstención incorrecta (respuesta disponible) | 6 casos | no disponible |
| Examen reducido 1 | 58/60 | no medido |
| Examen reducido 2 | 59/60 | no medido |

El autor indica que CS-3 utilizó un prompt más corto que el modelo base en la evaluación principal. Los exámenes reducidos no se midieron sobre el modelo base. La evaluación se realizó sobre casos sintéticos en polaco; el rendimiento en inglés y con registros reales de empresa es desconocido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 9.653 millones de parámetros en safetensors (19,3 GB en el repositorio), la inferencia en bf16 requiere aproximadamente 20 GB de VRAM; en cuantización de 8 bits, en torno a 10-11 GB; en 4 bits, alrededor de 6-7 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 o H100 para bf16 sin cuantizar; RTX 4090 (24 GB) para bf16 ajustado o cuantización de 8 bits.
- GPU de consumo: cabe en RTX 4090 en bf16 con margen limitado; en RTX 3090 (24 GB) de forma similar; en GPUs de 12-16 GB requeriría cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers (librería indicada en la model card), con soporte de plantilla de chat y definiciones de herramientas; vLLM, TGI, llama.cpp u Ollama no están confirmados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Krak CS-3 | 9,65 B | no disponible | pl | Apache-2.0 | Ajuste fino para QA sobre registros de empresa con herramientas y abstención |
| Qwen3.5-9B (base) | 9 B | no disponible | multilingüe | Apache-2.0 | Modelo generalista multimodal |
| Qwen3.5-9B + instrucciones detalladas | 9 B | no disponible | multilingüe | Apache-2.0 | Mismo modelo base con prompt largo y herramientas (312/404 en la evaluación del autor) |

La comparativa directa disponible se limita al modelo base: Krak CS-3 mejora en 66 respuestas correctas sobre 404 casos y reduce las respuestas incorrectas con confianza de 66 a 11, a costa de 6 abstenciones incorrectas. No se dispone de comparación con otros ajustes finos similares.

## Limitaciones y advertencias

- Evaluado únicamente sobre casos sintéticos en polaco con empresas ficticias; el rendimiento en inglés y con registros reales de empresa es desconocido.
- Riesgo de alucinación: aunque reduce las respuestas incorrectas con confianza (11 de 404), no las elimina por completo.
- Puede abstenerse incorrectamente: en 6 casos dijo no saber la respuesta aunque estaba disponible.
- Soporte de idioma limitado al polaco según la model card; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- La longitud de contexto no está documentada; conviene verificar el límite del modelo base antes de usar notas extensas.
- El protocolo de etiquetas (`[ZW]`, `[SYSTEM]`, etc.) y las líneas "MYŚL" y "LEKCJA" forman parte del comportamiento entrenado; desviarse del prompt de sistema puede degradar la calidad y la trazabilidad.
- Uso comercial permitido por la licencia Apache-2.0, sujeta a los términos del modelo base Qwen3.5-9B.
- Las cuantizaciones no están publicadas; la conversión a GGUF u otros formatos corre por cuenta del usuario.
- El repositorio tiene un uso muy bajo (48 descargas, 0 likes) y una única evaluación del autor; no hay validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zmarzlatko/krak-cs3
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Informe del proyecto: https://github.com/zmrlk/krak
- Ejemplo de 12 casos: https://github.com/zmrlk/krak/tree/main/example
