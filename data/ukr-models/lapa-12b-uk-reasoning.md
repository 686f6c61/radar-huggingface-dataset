# ukr-models/lapa-12b-uk-reasoning

## Resumen

Lapa 12B Ukrainian Reasoning es un ajuste fino mediante LoRA del modelo Lapa v0.1.3 Instruct (12B, basado en Google Gemma 3 y adaptado al ucraniano) desarrollado por ukr-models. El modelo está especializado en responder preguntas de exámenes escolares ucranianos (ZNO / NMT: lengua y literatura ucranianas, historia, geografía y matemáticas) razonando paso a paso en ucraniano antes de emitir la respuesta final.

Su rasgo diferencial es el modo de razonamiento explícito: el modelo abre un bloque de razonamiento con etiquetas think, escribe su cadena de pensamiento en ucraniano, lo cierra y a continuación emite una línea final parseable con el formato "Відповідь: …" (letra única, números separados por punto y coma o un valor numérico). Además, decide cuándo razonar: activa el razonamiento en preguntas de examen, matemáticas y opción múltiple, y responde directamente en comprensión lectora, QA factual breve y resumen.

El repositorio contiene únicamente el adaptador LoRA (unos 2,1 GB) junto con el tokenizer y la plantilla de chat, no los pesos completos del modelo base. Es relevante ahora porque cubre un nicho poco atendido —razonamiento verificable en ucraniano para evaluación educativa— y porque su salida estructurada facilita la evaluación automática en pipelines de benchmarking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3) con adaptador LoRA sobre Lapa v0.1.3 Instruct |
| Parametros totales | 12B (modelo base); adaptador LoRA de ~2,1 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 12K tokens recomendados en la documentación de despliegue |
| Tipos de cuantizacion | no disponible (la model card solo menciona bf16 para el base) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Lapa v0.1.3 Instruct, un modelo de 12B basado en Gemma 3 y adaptado al ucraniano. Sobre esa base se entrenó un adaptador LoRA (librería PEFT) que enseña al modelo a producir cadenas de razonamiento en ucraniano dentro de etiquetas think y a cerrar con una línea de respuesta parseable. La plantilla de chat incluida en el repositorio termina el prompt de generación con la apertura del bloque think, de modo que el modelo arranca directamente su razonamiento.

El entrenamiento utilizó tareas de examen ZNO / NMT ucranianas y problemas matemáticos de GSM8K (tanto la versión original en inglés como la traducción al ucraniano de INSAIT-Institute), con razonamiento paso a paso en ucraniano. Los exámenes de años recientes se reservaron como conjunto de evaluación y no se usaron para entrenar. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto en ucraniano con razonamiento paso a paso visible (bloque think en ucraniano).
- Resolución de preguntas de examen tipo test: opción única (una letra), opción múltiple (números separados por ";") y respuesta numérica.
- Razonamiento matemático con problemas de tipo GSM8K.
- Razonamiento selectivo: solo activa la cadena de pensamiento en tareas de examen, matemáticas y opción múltiple; responde de forma directa en comprensión lectora, QA factual breve y resumen.
- Salida estructurada y parseable mediante la línea final "Відповідь: …", lo que facilita la evaluación automática.
- Conversación multi-turno mediante plantilla de chat con rol de sistema.
- Capacidad de visión heredada del modelo base (la carga se hace con AutoModelForImageTextToText), aunque la model card no documenta tareas de visión específicas.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta modo de agentes ni razonamiento multi-paso más allá de la cadena de pensamiento.

## Casos de uso

- Evaluación automática de exámenes ZNO / NMT: el modelo emite una línea final "Відповідь: …" con formato fijo (letra, números separados por ";" o valor numérico), lo que permite corregir respuestas de forma programática sin postprocesado complejo.
- Prototipos de tutoría educativa: al mostrar el razonamiento paso a paso en ucraniano antes de la respuesta, el estudiante puede seguir la resolución de problemas de historia, geografía, lengua o matemáticas.
- Benchmarking de razonamiento en ucraniano: sirve como línea base reproducible para investigar razonamiento y evaluación en ucraniano, con conjuntos de evaluación reservados (NLPForUA/zno-eval).
- Asistente general en ucraniano: comprensión lectora, QA factual breve y resumen, tareas en las que el modelo responde directamente sin cadena de pensamiento.
- Generación de explicaciones de problemas matemáticos: a partir de problemas de tipo GSM8K, produce la resolución razonada en ucraniano y el resultado numérico final.
- Investigación sobre razonamiento selectivo: permite estudiar cuándo conviene activar cadena de pensamiento y cuándo responder de forma directa, comparando latencia y precisión.
- Integración en pipelines de datos educativos: generar soluciones razonadas etiquetadas para construir o ampliar datasets de entrenamiento en ucraniano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA ocupa unos 2,1 GB; el modelo base en bf16 ocupa aproximadamente 24 GB. Con contextos de 12K tokens se recomienda una GPU de 40–48 GB para trabajar con comodidad.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs de 48 GB como RTX A6000 / L40S para contextos largos.
- GPU de consumo: el modelo base en bf16 (24 GB) no cabe en GPUs de consumo de 24 GB o menos sin cuantización; la model card no documenta opciones de cuantización.
- Opciones de despliegue: vLLM u otros motores de inferencia requieren fusionar el adaptador una vez con merge_and_unload() y guardar el resultado junto con el tokenizer del repositorio. La carga con PEFT y Transformers es posible sin fusionar, aunque fusionar acelera la generación.
- Latencia y throughput: no disponibles en la información proporcionada. La model card recomienda sampling con temperatura 0,6, top-p 0,95 y top-k 20, y permitir hasta 8K tokens nuevos en preguntas de examen difíciles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ukr-models/lapa-12b-uk-reasoning | 12B (base) + LoRA | hasta 12K recomendados | Razonamiento y exámenes en ucraniano | Gemma Terms of Use | Adaptador LoRA en Hugging Face |
| ukr-models/qwen3.5-9b-uk-reasoning | 9B (base) + LoRA | no disponible | Misma tarea sobre Qwen3.5-9B | no disponible | Modelo hermano en Hugging Face |
| lapa-llm/lapa-v0.1.3-instruct | 12B | no disponible | Asistente instructivo en ucraniano (base) | Gemma Terms of Use | Pesos completos en Hugging Face |

El modelo hermano qwen3.5-9b-uk-reasoning cubre la misma tarea sobre una base distinta (Qwen3.5-9B), lo que permite comparar familias de modelos en razonamiento ucraniano. Frente a Lapa v0.1.3 Instruct, este modelo añade el modo de razonamiento explícito y la salida parseable para exámenes.

## Limitaciones y advertencias

- El repositorio contiene solo el adaptador LoRA; es imprescindible descargar el modelo base lapa-llm/lapa-v0.1.3-instruct para usarlo.
- Licencia Gemma Terms of Use: el uso debe cumplir la Gemma Prohibited Use Policy; hay que revisar las restricciones antes de un uso comercial.
- Los textos de examen pertenecen al Centro Ucraniano de Evaluación de la Calidad Educativa (UCEQA); no se redistribuye contenido de exámenes con el modelo.
- El modelo está orientado al ucraniano; no se documenta rendimiento en otros idiomas.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en preguntas factuales de historia o geografía; la cadena de pensamiento visible ayuda a auditar pero no garantiza corrección.
- La salida depende de la plantilla de chat del repositorio, que abre el bloque think; usar otra plantilla puede degradar el formato de respuesta.
- El formato "Відповідь: …" requiere prompts específicos para opción única, opción múltiple y respuesta numérica; no es un formato universal.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa pública del rendimiento frente a alternativas.
- El número de descargas (3) y likes (0) indica un modelo muy reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ukr-models/lapa-12b-uk-reasoning
- Modelo base: https://huggingface.co/lapa-llm/lapa-v0.1.3-instruct
- Modelo hermano: https://huggingface.co/ukr-models/qwen3.5-9b-uk-reasoning
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Dataset de entrenamiento (ZNO): https://huggingface.co/datasets/NLPForUA/dumy-zno-ukrainian-math-history-geo-r1-o1
- Dataset de evaluación (ZNO): https://huggingface.co/datasets/NLPForUA/zno-eval
- GSM8K en ucraniano: https://huggingface.co/datasets/INSAIT-Institute/gsm8k_ukr
- GSM8K original: https://huggingface.co/datasets/openai/gsm8k
