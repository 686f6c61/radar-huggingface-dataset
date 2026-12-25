# PatrickBLB/popeye-125m-gym-context-sft

## Resumen

POPEYE 125M – Gym Coach (context SFT, v2) es un modelo de lenguaje de 125,8 millones de parametros, con arquitectura decoder estilo LLaMA, desarrollado por PatrickBLB a partir del modelo base `AhmedYasserEssam/popeye-125m-release`. Está entrenado desde cero sobre 2.000 millones de tokens en arabe e ingles y posteriormente ha recibido un ajuste fino completo (full fine-tune) para especializarse como entrenador de gimnasio y fitness bilingue en ingles y arabe egipcio.

El modelo resuelve el problema de responder preguntas sobre ejercicios, musculos y equipamiento de gimnasio apoyandose en contexto recuperado (RAG): recibe un bloque con ejercicios y sus musculos objetivo, y genera una respuesta fiel a ese contexto. Es relevante ahora porque esta version v2 corrige problemas de la v1: el contexto ahora coincide con el alfabeto y el idioma de la pregunta (arabe egipcio para preguntas en escritura arabe, ingles para el resto), y las respuestas se regeneraron para garantizar que citan ejercicios o musculos presentes en el contexto.

El modelo no usa un formato de chat estandar de transformers, sino un formato de prompt propio con etiquetas `### System`, `### Context`, `### User` y `### Assistant`, y requiere `trust_remote_code=True` al cargarse. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | decoder estilo LLaMA (125,8 M parametros), codigo personalizado (custom code) |
| Parametros totales | 125.848.320 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (safetensors como formato de pesos) |
| Idiomas soportados | inglés (en), arabe (ar, arabe egipcio) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

Se trata de un transformer decoder de tipo LLaMA con 125,8 millones de parametros, entrenado desde cero sobre 2.000 millones de tokens árabe-ingles del dataset `PatrickBLB/2B_Arabic_english`. Sobre ese modelo base se ha realizado un full fine-tune como entrenador de gimnasio bilingüe que responde a partir de contexto recuperado (RAG), con prompts del formato `### System` / `### Context` / `### User` / `### Assistant`. El bloque de contexto es opcional: cuando está vacío se omite por completo la etiqueta `### Context`. Cada entrada del contexto ocupa una línea con el patrón `- Nombre: músculos principales + musculatura auxiliar (equipo)`; las entradas de un solo ejercicio incluyen también nivel, mecánica y `Steps: 1. ... 2. ...` (en árabe `الخطوات: 1. ... 2. ...`). La generación termina en `EOS` (id 0).

La version v2 cambia la estrategia de datos: el contexto ahora es bilingüe y coincide con la escritura de la pregunta, con contexto en arabe egipcio para preguntas de tipo `arabic_only`, construido a partir de un glosario de 251 ejercicios en arabe egipcio (`PatrickBLB/gym_exercise_qa_context`). De 4.061 filas de entrenamiento y validación, 1.653 se marcaron para reescritura: las 1.000 filas `arabic_only` (contexto y respuesta nuevos), 225 `code_switched` y 428 `english` cuyas respuestas no superaban una comprobación de grounding ("cita un ejercicio o músculo del contexto"). 1.644 de esas 1.653 reescrituras pasaron validación y 9 conservaron su contenido original.

En la generación se recomienda decodificación contextual (context-aware decoding, CAD, alpha 0.5) con penalización de repetición aplicada solo a los tokens generados, no al prompt ni al contexto. El modelo no soporta `model.generate()` en transformers 5.x por su KV cache personalizado, por lo que el autor recomienda un bucle greedy manual que ejecuta el modelo dos veces por paso (una con contexto y otra sin él) y combina los logits como `(1 + alpha) * logits_con_contexto - alpha * logits_sin_contexto`. No se documentan datos de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional sobre gimnasio y fitness.
- Respuesta grounded a partir de contexto recuperado (RAG), con citas de los ejercicios y músculos presentes en el contexto.
- Bilingüe inglés / arabe egipcio, con contexto que coincide con la escritura de la pregunta.
- Soporte de preguntas de tipo `arabic_only`, `english` y `code_switched` (mezcla de idiomas).
- Formato de prompt propio con system prompt de entrenador y bloque de contexto opcional.
- Decodificación contextual (CAD) recomendada para reducir alucinaciones sobre el contexto.
- Generación limitada a 256 tokens nuevos en la configuración recomendada por el autor.
- No se documentan capacidades de tool calling, function calling, uso de agentes, razonamiento multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Asistente de dudas sobre ejercicios de gimnasio: el modelo recibe un bloque con los ejercicios y sus músculos objetivo y responde en el mismo idioma y estilo que la pregunta, lo que permite integrarlo como capa de generación sobre un buscador de ejercicios.
- Help desk para gimnasios y entrenadores: respuestas reproducibles sobre qué músculo trabaja un ejercicio, con qué equipo y cómo ejecutarlo, usando el contexto de un glosario controlado de 251 ejercicios.
- Sistemas RAG en aplicaciones de fitness: el prompt con contexto opcional y la decodificación contextual permiten construir un pipeline de recuperación + generación sin que el modelo invente ejercicios fuera del catálogo.
- Atención bilingüe a usuarios de Egipto y del Golfo: el modelo responde en arabe egipcio cuando la pregunta está en escritura arabe y en inglés cuando la pregunta está en ingles o es code-switched.
- Contenido educativo sobre rutinas y musculatura: generar descripciones a partir de las fichas de cada ejercicio, con las indicaciones de nivel y mecánica que ya vienen en el contexto.
- Detección de respuestas no fundamentadas en tarjetas de ejercicio: el grounding de las respuestas, validado en la compilación de datos, puede servir como núcleo de un sistema de control de calidad sobre respuestas generadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica de rendimiento documentada es la de la compilación de datos: 1.644 de 1.653 respuestas reescritas superaron la comprobación de grounding ("nombra un ejercicio o músculo del contexto"). No hay datos de MMLU, HumanEval, GSM8K, latencia ni throughput.

## Requisitos de hardware

- Con 125,8 millones de parametros, el modelo cabe sobradamente en cualquier GPU de consumo actual; en una GPU con 8 GB de VRAM o menos, la inferencia en precisión completa es viable.
- En GPUs de consumo (RTX 3060, RTX 4070, RTX 4090, series anteriores) el modelo es de tamaño muy reducido; se espera alta velocidad incluso con bucle greedy de dos pasos por CAD.
- En GPUs de datacenter (A100, H100, L40) el modelo ocupa una fracción minima del hardware y permite muchas instancias simultáneas, aunque no existen cifras oficiales de throughput.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (obligatorio por el codigo personalizado) y bucle manual de generación; vLLM, llama.cpp, Ollama y TGI no están documentados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| POPEYE 125M gym-context-sft (v2) | 125,8 M | no disponible | Apache 2.0 | Hugging Face | Bilingue en/ar egipcio, full fine-tune sobre popeye-125m-release |
| popeye-125m-release (modelo base) | 125,8 M | no disponible | no disponible | Hugging Face | Modelo base previo al ajuste fino de gimnasio |
| Otros modelos comparables de 125 M | no disponible | no disponible | no disponible | no disponible | No hay datos de benchmark ni de modelos alternativos en la información disponible |

## Limitaciones y advertencias

- Es un modelo muy pequeño (125,8 M) y especializado exclusivamente en gimnasio y fitness; no debe usarse para tareas generales de razonamiento o código.
- Riesgo de alucinación cuando el contexto no contiene la respuesta; el diseño de grounding del v2 reduce este riesgo, pero no lo elimina.
- El modelo requiere un formato de prompt propio y `trust_remote_code=True`; cargarlo con un chat template estándar probablemente no funcione y `model.generate()` falla con el KV cache personalizado en transformers 5.x según el autor.
- La longitud de contexto no está documentada; con 2.000 millones de tokens de entrenamiento y 125 M de parámetros, se desaconseja asumir ventanas largas.
- El alcance lingüístico se limita a inglés y arabe egipcio; el vocabulario de ejercicios está fijado por un glosario de 251 ejercicios.
- La penalización de repetición debe aplicarse solo a tokens generados; aplicada al prompt penaliza al modelo por copiar el contexto (bug documentado en la v1).
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de licencia, pero deben cumplirse las condiciones del texto Apache 2.0.
- Los datos de entrenamiento incluyen respuestas reescritas y validadas solo en 1.644 de 1.653 casos; 9 filas conservan contenido original sin verificar; no se documentan sesgos lingüísticos ni culturales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PatrickBLB/popeye-125m-gym-context-sft
- Dataset de preguntas y respuestas de gimnasio: https://huggingface.co/datasets/PatrickBLB/gym_exercise_qa
- Dataset de contexto: https://huggingface.co/datasets/PatrickBLB/gym_exercise_qa_context
- Dataset de preentrenamiento (2B token arabe-ingles): https://huggingface.co/datasets/PatrickBLB/2B_Arabic_english
- Modelo base: https://huggingface.co/AhmedYasserEssam/popeye-125m-release
- Paper de context-aware decoding citado por el autor: Shi et al. 2023 (no se proporciona URL en la información disponible)
