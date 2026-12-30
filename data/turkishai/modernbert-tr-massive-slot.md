# turkishai/modernbert-tr-massive-slot

## Resumen
`turkishai/modernbert-tr-massive-slot` es un modelo de clasificacion de tokens (etiquetado de secuencias) para turco, publicado como espejo del modelo `ytu-ce-cosmos/modernbert-tr-massive-slot`. Lo mantiene el usuario `turkishai`, que declara explicitamente que no ha entrenado el modelo: se limita a redistribuir los mismos pesos del modelo original acompanados de una model card en turco con ejemplos practicos. La tarea principal es el etiquetado de slots (reconocimiento de entidades tipo BIO) sobre el corpus MASSIVE en turco, con foco en dominios como fecha (`B-date`) y hora (`B-time`).

El modelo se basa en la arquitectura ModernBERT y tiene 149.413.743 parametros, un tamano tipico de la variante base de esta familia. Se distribuye en formatos `safetensors` y `onnx`, con la libreria `transformers`, y la licencia es Apache 2.0. El repositorio ocupa 1,3 GB, lo que refleja la presencia de pesos en multiples formatos (incluido ONNX).

Es relevante ahora porque ModernBERT ha popularizado una nueva generacion de encoders de contexto largo (hasta 8.192 tokens en la familia original) y porque este modelo ejemplifica el uso de encoders pequenos y rapidos para tareas estructuradas de extraccion dentro de asistentes conversacionales (por ejemplo, detectar dia y hora en una frase para agendar una alarma). La model card del espejo incluye una prueba manual con dos frases ("Beni cuma gunu saat yedide uyandir" y "Beni pazar gunu saat sekizde uyandir") en la que el modelo etiqueta correctamente `B-date` para "cuma"/"pazar" y `B-time` para "yedi"/"sekiz", sin marcar los sufijos inflexivos como parte de la entidad de tiempo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder) |
| Parametros totales | 149.413.743 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el repositorio incluye pesos ONNX y safetensors; no se documenta cuantizacion explicita) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |
| Pipeline | token-classification |
| Dataset | mrbesher/massive-tr |
| Biblioteca | transformers |
| Modelo base | ytu-ce-cosmos/modernbert-tr-massive-slot |
| Tamano del repositorio | 1,3 GB |

## Arquitectura y entrenamiento
La arquitectura es ModernBERT, un encoder tipo transformer disenado para secuencias largas y eficiencia computacional. Los metadatos confirman 149.413.743 parametros en el checkpoint, en la linea de la variante base de ModernBERT. El modelo se usa para `token-classification`, lo que implica una cabeza de clasificacion sobre cada token con etiquetas de tipo BIO (por ejemplo `B-date`, `B-time`, y previsiblemente etiquetas `I-` y `O`, aunque la model card solo muestra `B-date` y `B-time`).

No se dispone de informacion detallada sobre el proceso de entrenamiento en la documentacion disponible: no se indica el numero de tokens de preentrenamiento, la composicion exacta del dataset de fine-tuning (mas alla de que se vincula al dataset `mrbesher/massive-tr`), ni si se aplicaron tecnicas de RLHF/DPO (poco habituales en un encoder de token classification). El modelo original pertenece a la organizacion `ytu-ce-cosmos`; el repositorio aqui descrito es un espejo de `turkishai` sin cambios en los pesos. Una innovacion destacable de la familia ModernBERT, segun la documentacion general disponible, es el uso de atencion eficiente con ventanas rotatorias que habilita contextos mas largos que los encoders BERT clasicos; en este espejo no se documenta la longitud concreta de contexto del checkpoint.

## Capacidades
- Clasificacion de tokens (etiquetado BIO) en turco para extraccion de slots.
- Deteccion de entidades de fecha y hora a partir de frases naturales en turco, incluyendo dias de la semana ("cuma", "pazar") y numeros o expresiones de hora ("yedi", "sekiz").
- Separacion de raiz y sufijos inflexivos en la etiquetacion de entidades de tiempo (segun los ejemplos de la model card, los sufijos no se etiquetan como parte de la entidad de tiempo).
- Procesamiento de texto en turco, un idioma aglutinante en el que la tokenizacion y el etiquetado de sufijos suponen un reto especifico.
- Ejecucion en CPU y en GPU; el repositorio incluye artefactos ONNX compatibles con el despliegue en entornos de inferencia optimizados.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento (thinking). No es un modelo generativo: no produce texto libre.

## Casos de uso
- Asistentes de alarma y recordatorios: extraer el dia y la hora de una orden como "Beni cuma gunu saat yedide uyandir" para construir una regla de calendario o alarma; el modelo etiqueta "cuma" como `B-date` y "yedi" como `B-time`, exactamente el escenario documentado por el autor.
- Enrutado de intenciones en chatbots de atencion al cliente: usar las etiquetas de slot para extraer fechas de cita o de reserva ("para manana a las tres") antes de pasar la peticion a un sistema de agenda.
- Extraccion de citas en formularios por voz o texto en turco: un pipeline ASR + clasificador de tokens puede convertir una transcripcion en campos estructurados de fecha y hora.
- Busqueda con filtros temporales: etiquetar consultas del usuario ("noticias del lunes a las nueve") para construir filtros de fecha en un buscador documental.
- Preprocesamiento de conversaciones para analitica: anotar automaticamente turnos con referencias temporales para clasificacion posterior o generacion de lineas base en evaluacion de sistemas de dialogos.
- Evaluacion y comparacion de modelos turcos de slot filling: como checkpoint de referencia rapido (encoder de 149M de parametros) frente a variantes mayores o generativas en tareas MASSIVE.
- Despliegue ligero en entornos con recursos limitados: gracias a los artefactos ONNX y al tamano moderado, puede ejecutarse en contenedores sin GPU para clasificacion en linea o por lotes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card del espejo menciona una prueba manual con dos frases y dos etiquetas (`B-date`, `B-time`) sobre las palabras clave, pero el propio autor advierte que "esta pequena prueba no muestra la tasa de exito general". No se incluyen metricas de MASSIVE (F1 por slot, exact match, etc.) ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; con 149,4 millones de parametros, el checkpoint en `float32` ocupa aproximadamente 600 MB y en `float16` unos 300 MB, cifras coherentes con un repositorio de 1,3 GB que incluye formatos adicionales (ONNX). Son estimaciones derivadas del numero de parametros, no datos publicados.
- GPU recomendadas: no especificadas por el autor. Por tamano, el modelo cabe en cualquier GPU consumer actual (por ejemplo RTX 3060, 4060, 4090) y tambien en aceleradores de datacenter (A100, H100) si se busca throughput masivo.
- Uso en CPU: viable, especialmente con los pesos ONNX disponibles; no se publican cifras de latencia ni throughput.
- Opciones de despliegue: `transformers` (libreria declarada), inferencia ONNX (artefacto incluido), y en principio compatible con servidores que cargan checkpoints de clasificacion de tokens como TGI o pipelines de `transformers`. No hay confirmacion en la informacion proporcionada de configuraciones especificas para vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `turkishai/modernbert-tr-massive-slot` | 149,4 M | No disponible | Slot filling / token classification (turco) | Apache 2.0 | Hugging Face (espejo) |
| `ytu-ce-cosmos/modernbert-tr-massive-slot` | 149,4 M (mismos pesos) | No disponible | Slot filling / token classification (turco) | Apache 2.0 | Hugging Face (original) |
| Otros modelos MASSIVE-tr | No disponible | No disponible | Slot filling (turco) | No disponible | No disponible |

La unica comparacion documentada es con el checkpoint original `ytu-ce-cosmos/modernbert-tr-massive-slot`, del que este repositorio es una copia sin modificaciones en los pesos. No se proporcionan en la informacion disponible otros modelos comparables de la misma tarea o tamano.

## Limitaciones y advertencias
- Es un espejo: `turkishai` declara que no ha entrenado el modelo y que los pesos son identicos a los del original; el mantenimiento y la documentacion tecnica real corresponden a `ytu-ce-cosmos`.
- La model card menciona explicitamente que la prueba manual incluida no refleja la tasa de exito general; no se ofrecen metricas de evaluacion estandar.
- No es un modelo generativo: solo etiqueta tokens. No debe usarse para responder preguntas ni generar texto.
- Cobertura limitada a turco y a la taxonomia de slots del corpus MASSIVE; el rendimiento sobre dominios, jerga o estilos ajenos al dataset no esta documentado.
- Riesgo de alucinacion no aplica en sentido estricto (no genera texto), pero si existe riesgo de etiquetado erroneo o de falsos positivos/negativos en entidades, especialmente en expresiones temporales ambiguas o con sufijos complejos.
- Sesgos: no se documentan analisis de sesgo; al estar entrenado sobre MASSIVE (dataset con origen en tematicas de asistente personal), puede no generalizar a otros dominios.
- Licencia Apache 2.0 permite uso comercial con atribucion y sin garantia; deben revisarse tambien las condiciones de uso del dataset `mrbesher/massive-tr`, que la model card remite a sus propios terminos.
- La fecha del repositorio (diciembre de 2026) y la ausencia de descargas o likes indican que se trata de una publicacion reciente y de un espejo; conviene verificar la integridad frente al original antes de usarlo en produccion.

## Enlaces
- Repositorio Hugging Face del espejo: https://huggingface.co/turkishai/modernbert-tr-massive-slot
- Modelo original: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-massive-slot
- Revision especifica del modelo original citada en la model card: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-massive-slot/tree/7e14ebe88253b3ed671b95d120ae08570b3c9036
- README del modelo original: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-massive-slot/blob/7e14ebe88253b3ed671b95d120ae08570b3c9036/README.md
- Dataset: https://huggingface.co/datasets/mrbesher/massive-tr
- Licencia Apache 2.0 del espejo: https://huggingface.co/turkishai/modernbert-tr-massive-slot/blob/main/LICENSE
- Tarjeta en navegador: https://turkishai-blog.static.hf.space/kartlar/modernbert-tr-massive-slot.html
- Articulo relacionado: https://turkishai-blog.static.hf.space/posts/turkcede-bir-ek.html
- Indice de modelos del autor: https://turkishai-blog.static.hf.space/modeller.html
- Recursos adjuntos citados en la model card: `deneme.json`, `SOURCE.txt`, `KAYNAK.json`, `kapak.webp` (dentro del repositorio)
