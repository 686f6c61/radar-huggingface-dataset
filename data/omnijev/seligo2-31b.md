# OmniJev/Seligo2-31B

## Resumen

Seligo2-31B es un modelo de decisión de tipo "System One" construido por OmniJev sobre google/gemma-4-31B-it. A diferencia de un modelo generativo al uso, recibe un texto de estado (por ejemplo, el cuerpo de un ticket de soporte) junto con un conjunto de preguntas tipadas y devuelve, en un único forward pass, una probabilidad calibrada para cada opción de cada pregunta. El modelo lee una sola vez la parte compartida de la petición y responde a todas las preguntas a partir de esa representación, lo que reduce el coste frente a lanzar una llamada independiente por pregunta.

El modelo tiene 31.273.086.512 parámetros (31,27 mil millones) según los pesos en safetensors, con un repositorio de 65,4 GB. Se distribuye bajo licencia Apache 2.0 y se sirve mediante la librería flide, que expone una API System One compatible con peticiones JSON tipadas (preguntas de tipo noul, choice y score). El predecesor de la familia se publicó como OneJev hasta la versión 1.7g.

Es relevante porque propone un patrón distinto al de los LLM generativos para tareas de clasificación y enrutamiento: en lugar de generar texto y parsearlo, produce directamente distribuciones de probabilidad calibradas sobre opciones predefinidas, lo que facilita su integración en pipelines de decisión automatizados y en sistemas donde la incertidumbre calibrada importa tanto como la etiqueta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de google/gemma-4-31B-it; detalles internos no disponibles) |
| Parametros totales | 31.273.086.512 (31,27 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria de despliegue | flide (>= 0.2.3) |
| Pipeline declarado | text-classification |
| Modalidad | image-text-to-text (segun tags) y text-classification (segun pipeline) |
| Tamano del repositorio | 65,4 GB |

## Arquitectura y entrenamiento

Seligo2-31B parte del modelo instructivo google/gemma-4-31B-it y se presenta como un modelo de decisión "System One": dado un estado textual compartido y un conjunto de preguntas tipadas, computa en un solo paso hacia delante las probabilidades de cada opción. La model card no detalla la arquitectura interna más allá del modelo base, ni especifica si se añaden cabezas de clasificación adicionales, cómo se agregan las representaciones para cada pregunta ni qué mecanismo exacto produce la calibración de probabilidades.

Tampoco se documentan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o ajuste supervisado específico para la tarea de decisión. La única referencia técnica concreta es la integración con la librería flide, que sirve la API System One y define los tipos de pregunta soportados (noul, choice, score). Cualquier afirmación sobre innovaciones adicionales (decodificación especulativa, atención lineal, etc.) no está respaldada por la información proporcionada.

## Capacidades

- Clasificación y decisión calibrada: devuelve probabilidades por opción en lugar de texto generado, lo que permite umbrales y estimaciones de confianza directamente utilizables.
- Preguntas tipadas: soporta al menos tres tipos según los ejemplos de la model card: noul (probabilidad de sí/no), choice (una probabilidad por cada opción de un conjunto de criterios) y score (nivel esperado sobre una escala ordinal).
- Respuesta multi-pregunta en un solo forward pass: lee el estado compartido una vez y responde a todas las preguntas de la petición.
- Enrutamiento y triaje: adecuado para decidir equipo, categoría o prioridad a partir de un texto de entrada.
- Modalidad image-text-to-text declarada en los tags, aunque la model card solo documenta entradas de texto.
- Integración vía API HTTP: el servidor flide expone el endpoint /v1/systemone con payload JSON.
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso, agentes, visión operativa ni modo thinking.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el cuerpo del ticket como estado y devuelve la probabilidad de que requiera reembolso (noul), el equipo responsable (choice entre billing, tech, shipping, sales) y la urgencia (score sobre low/medium/high/critical), tal como muestra el ejemplo de la model card.
- Enrutamiento automático en mesas de ayuda: usar la distribución de probabilidad sobre equipos para asignar el ticket al equipo con mayor probabilidad y derivar a revisión humana los casos con confianza baja.
- Priorización de colas de trabajo: aplicar el score de urgencia para ordenar la cola de atención y reservar capacidad para los casos marcados como critical.
- Moderación y etiquetado de contenido: formular preguntas noul o choice sobre categorías de contenido y usar las probabilidades calibradas para decidir umbrales de actuación.
- Clasificación de correo y documentos entrantes: decidir tipo de documento, departamento destinatario o necesidad de respuesta en un único paso, aprovechando que el estado se procesa una sola vez.
- Señal de confianza para sistemas humanos en el bucle: al devolver probabilidades en lugar de texto, permite fijar umbrales de escalado y medir la incertidumbre del modelo en producción.
- Evaluación de intención en asistentes conversacionales: clasificar la intención del usuario entre un conjunto cerrado de opciones antes de derivar a un generador o a una acción concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 31,27 mil millones de parámetros en safetensors, los pesos en precisión de 16 bits ocuparían aproximadamente 62,5 GB, y en 8 bits alrededor de 31 GB; son estimaciones por tamaño de parámetros, no cifras publicadas por el autor.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño de pesos, la inferencia en 16 bits requiere GPUs de clase A100 80 GB o H100 80 GB; configuraciones en 8 bits podrían ajustarse a GPUs de 40-48 GB, si bien no hay confirmación del autor.
- ¿Cabe en GPU de consumo? No hay datos publicados. Con 31,27 B de parámetros, no es viable en GPUs de consumo de 24 GB sin cuantización agresiva, y no se documentan tipos de cuantización soportados.
- Opciones de despliegue: el autor documenta flide (flide serve --model OmniJev/Seligo2-31B) con Python 3.12 y torchvision. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (modelos de decisión System One con salida de probabilidades calibradas) en los datos proporcionados. Como referencia del modelo base, se incluye la comparación con google/gemma-4-31B-it, del que deriva:

| Modelo | Parametros | Contexto | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Seligo2-31B | 31,27 B | no disponible | Probabilidades calibradas por opción | Apache 2.0 | Hugging Face (OmniJev) |
| google/gemma-4-31B-it | no disponible en esta ficha | no disponible en esta ficha | Texto generado | no disponible en esta ficha | Hugging Face (Google) |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, datos de entrenamiento ni procesos de evaluación; no es posible estimar sesgos de dominio o demográficos a partir de la información disponible.
- Riesgo de calibración deficiente fuera de la distribución de entrenamiento: las probabilidades solo son fiables si el modelo se ha calibrado para el tipo de pregunta y dominio; no se publican métricas de calibración (ECE, Brier, etc.).
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento en castellano ni en otros idiomas distintos del que se usó en el ajuste.
- Longitud de contexto no disponible: no se puede planificar el uso con documentos largos sin verificación empírica.
- Restricciones de licencia: el modelo se publica como Apache 2.0, pero al derivar de google/gemma-4-31B-it conviene revisar los términos del modelo base antes de un uso comercial.
- Dependencia de la librería flide: el despliegue está ligado a esta librería y a su API System One; no se documentan alternativas de servido.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026, por lo que no hay evidencia de uso en producción ni validación independiente.
- El pipeline declarado (text-classification) y los tags (image-text-to-text) no son plenamente coherentes; conviene verificar la modalidad real de entrada antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OmniJev/Seligo2-31B
- Perfil del autor en Hugging Face: https://huggingface.co/OmniJev
- Repositorio GitHub OneJev: https://github.com/OmniJev/OneJev
- Licencia en GitHub: https://github.com/OmniJev/OneJev/blob/main/LICENSE
- Librería Flide: https://github.com/OmniJev/Flide
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
