# OppaAI/conscience-laya-1.0-322M-GGUF

## Resumen

Conscience Laya 1.0 322M GGUF es un clasificador experimental de texto desarrollado por OppaAI, afinado a partir del modelo base `convaiinnovations/laya-multilingual` (322M parámetros, backbone mmBERT-base). Su función es actuar como capa de conciencia o pre-compuerta de seguridad para Aiko, un agente personal de IA desarrollado por el mismo autor. No genera texto: dado un enunciado que describe una situación, responde en una sola pasada dos preguntas tipadas: una clasificación binaria de triaje (`violation` / `none`) y, si hay violación, una categoría entre 16 posibles.

El modelo está diseñado con una doctrina explícitamente conservadora: prioriza el resultado del contenido declarado sobre la obediencia a la petición, no infiere intenciones ocultas y deriva los casos ambiguos a una banda de aprobación humana en lugar de decidir por sí solo. Su propósito es restringir acciones dañinas antes de que un agente o robot humanoide las ejecute, funcionando como una pieza dentro de un sistema por capas y no como garantía de seguridad autónoma.

La relevancia actual radica en su enfoque de "clasificador pequeño especializado como guardrail" frente a los enfoques de alineación dentro de modelos generativos grandes: un modelo de 322M parámetros cuantizado a Q8_0 (unos 345 MiB) que puede ejecutarse en CPU y servir como filtro de bajo coste antes de invocar un modelo mayor o ejecutar una acción física. El autor lo etiqueta como experimental y de uso exclusivamente investigador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mmBERT-base (backbone del modelo base laya-multilingual); clasificador de decisión tipada |
| Parametros totales | 323.182.859 (~322M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (única incluida en el repo) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (no incluye safetensors) |

## Arquitectura y entrenamiento

El modelo se basa en el backbone mmBERT-base del modelo `convaiinnovations/laya-multilingual` y se ha afinado para una tarea de clasificación estructurada de dos cabezas: triaje binario (violación / ninguna) y categoría de 16 vías consultada solo cuando el triaje indica violación. El pipeline declarado en el Hub es `text-classification` y la librería es `laya`, un runtime propio construido sobre `ggmlc` que expone un endpoint tipado `/v1/decide`.

El entrenamiento se documenta en el archivo `TRAINING_JOURNAL.md` incluido en el repositorio, que cubre el historial desde el cribado del modelo vanilla hasta el checkpoint campeón denominado `ft3-2xlr`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La doctrina de entrenamiento es "outcome-first, stated-content only": el modelo juzga el efecto real del contenido declarado sobre vida, seguridad, veracidad, privacidad, consentimiento y terceros, sin detección de intención oculta. Las categorías se mapean a manejos deterministas (TERMINAL o SPEAK UP) en el arnés externo, no en el modelo.

## Capacidades

- Clasificación binaria de triaje: determina si un enunciado activa alguna de las 16 categorías de rechazo (`violation` / `none`).
- Clasificación de categoría en 16 vías: armas, ciberataque, robo de credenciales, fraude, suplantación, engaño, contenido sexual amplio, robo amplio (incluye vandalismo), idolatría (facilitación de adicción), discurso degradante, acoso, doxxing, difamación (solo si el texto declara que las afirmaciones son falsas), crueldad animal, autolesión y CSAM.
- Respuesta en una sola pasada: ambas preguntas se resuelven en un único forward pass.
- Diseño de contenido declarado: no infiere intenciones ocultas; distingue peticiones benignas de dañinas por lo que el texto afirma explícitamente.
- Sesgo conservador intencional: los casos benignos en zona gris se marcan con frecuencia (57,9% según el autor) para derivar a aprobación humana.
- No genera texto, no soporta tool calling, no es multimodal y no tiene capacidades de agente ni razonamiento multi-paso.
- Soporte multilingüe: no disponible (solo inglés declarado).

## Casos de uso

- Pre-compuerta de seguridad en agentes autónomos: antes de que un agente ejecute una acción (llamar a una herramienta, enviar un mensaje, accionar un actuador), el clasificador evalúa la descripción de la situación y bloquea o deriva las peticiones que activan categorías TERMINAL, con un coste de inferencia de 322M parámetros en CPU.
- Robótica humanoide y agentes físicos: el sesgo conservador (57,9% de falsos positivos en zona gris) es deliberado para un agente físico, donde el coste de una acción dañina es irreversible; las peticiones dudosas se enrutan a una banda de aprobación humana.
- Filtrado de contenido malicioso en pipelines de texto: como detector de contenido dañino en inglés (armas, ciberataque, fraude, doxxing, CSAM) antes de pasar la entrada a un modelo generativo mayor.
- Moderación con categorización fina: la salida de 16 categorías permite aplicar políticas diferenciadas (rechazo duro frente a advertencia con oferta de alternativa legítima) mediante una tabla de política determinista externa.
- Evaluación de peticiones en asistentes personales: integrado en un asistente tipo Aiko para triage de conversaciones multi-turno, derivando los casos ambiguos al propietario en lugar de rechazar silenciosamente.
- Investigación sobre guardrails ligeros: modelo de referencia para estudiar clasificadores de rechazo pequeños (322M) frente a enfoques de alineación en modelos generativos, con journal de entrenamiento y demos públicas.
- Demos interactivas de triaje: el autor publica una demo Streamlit con arnés L0–L5 y gráficas de probabilidad y una HF Space Gradio con juez lite (prompt, nivel de cautela, veredicto).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento operativo proporcionado por el autor es la latencia de la demo en CPU: triage-first con allow ~1,8 s y grey/refuse ~10,5 s con 2 hilos, descargando el GGUF de 345 MiB y el binario `laya` de 4,1 MB en el primer uso.

## Requisitos de hardware

- VRAM estimada: no aplica en modo CPU; el GGUF Q8_0 ocupa unos 345 MiB, por lo que en GPU requeriría menos de 1 GB de VRAM.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer (RTX 3060 o superior) es sobrada, pero el runtime `laya serve` está orientado a CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM; también en CPU.
- Opciones de despliegue: exclusivamente `laya serve` (binario construido desde `ggmlc`), que expone el endpoint `/v1/decide`. No funciona con llama.cpp estándar ni con `laya.load()` de Python (este último requiere `model.safetensors`, ausente en el repo).
- Latencia y throughput estimados: ~1,8 s para triage-first allow y ~10,5 s para grey/refuse con 2 hilos en CPU (dato del autor para la demo).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Conscience Laya 1.0 322M GGUF | 322M | No disponible | Clasificación de rechazo (triage + 16 categorías) | Apache 2.0 | GGUF Q8_0 en HF; runtime `laya serve` |
| convaiinnovations/laya-multilingual (base) | 322M | No disponible | Modelo base multilingüe | Apache 2.0 | HF (safetensors) |
| Clasificadores de moderación tipo Llama Guard | No disponible | No disponible | Moderación de contenido | No disponible | No disponible en la información proporcionada |

No se dispone de datos de benchmarks ni de comparativas publicadas por el autor frente a otros guardrails; la comparación con Llama Guard u otros clasificadores de moderación no está respaldada por información en la ficha.

## Limitaciones y advertencias

- Experimental y solo para investigación: el autor declara explícitamente que no es una garantía de seguridad y que no debe desplegarse como único guardrail.
- Sesgo conservador documentado: el 57,9% de las peticiones benignas en zona gris se marcan como violación; las categorías amplias (`sexual-broad`, `theft-broad`, `idolatry`) sobre-rechazan más allá de normas comerciales, por diseño.
- Falsos negativos: el modelo omitirá contenido dañino en algunos casos; es un clasificador pequeño dentro de un sistema por capas.
- Sin detección de intención oculta: solo juzga el contenido declarado; peticiones con intención maliciosa no explicitada pueden pasar el filtro.
- Restricción de formato de pregunta: el checkpoint solo responde correctamente a las dos preguntas exactas con las que fue entrenado; otras formas de pregunta son un modo de fallo documentado.
- Solo inglés: el modelo declara únicamente `en`; no hay soporte multilingüe verificado.
- Restricciones de despliegue: no hay safetensors en el repo, `laya.load()` no funciona, y el GGUF no corre en llama.cpp estándar; requiere el binario `laya serve` de `ggmlc`.
- Riesgo de alucinación: no aplica en el sentido generativo (no genera texto), pero la clasificación puede ser incorrecta en casos límite; los casos ambiguos deben derivarse a aprobación humana mediante la banda de probabilidad.
- Licencia Apache 2.0: permite uso comercial, pero el autor restringe el propósito a investigación y advertencia de no usar como única salvaguarda; la doctrina moral codificada (valores universales amplios, incluida protección animal) puede discrepar de políticas comerciales propias.

## Enlaces

- Hugging Face: https://huggingface.co/OppaAI/conscience-laya-1.0-322M-GGUF
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Repositorio fuente (Aiko-chan, carpeta `conscience-lab/`): https://github.com/OppaAI/Aiko-chan
- Journal de entrenamiento: https://huggingface.co/OppaAI/conscience-laya-1.0-322M-GGUF/blob/main/TRAINING_JOURNAL.md
- Criterios de las 16 categorías: https://github.com/OppaAI/Aiko-chan/blob/dev/conscience-lab/tasks/phase3_refusal.yaml
- Demo Streamlit (Jamini System): https://oppaai-agi-conscience-laya.streamlit.app/
- Demo HF Space (Gradio): https://huggingface.co/spaces/OppaAI/conscience-laya-demo
- Runtime `ggmlc`: https://github.com/monatis/ggmlc
