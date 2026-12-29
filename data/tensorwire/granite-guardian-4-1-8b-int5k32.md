# tensorwire/granite-guardian-4.1-8b-int5k32

## Resumen

`tensorwire/granite-guardian-4.1-8b-int5k32` es una cuantización a 5 bits de `ibm-granite/granite-guardian-4.1-8b`, un modelo de clasificación y moderación de contenido desarrollado por IBM que actúa como juez binario sobre un criterio dado. El modelo original se basa en la familia Granite 4.1 de IBM, con 8.000 millones de parámetros aproximados, y está destinado a evaluar si un texto cumple o incumple un criterio concreto de seguridad o política, respondiendo sí o no mediante una plantilla específica.

La relevancia de esta variante reside en su formato propietario de cuantización denominado int5k32, que reduce el peso de los archivos a 6,94 GB mediante bloques de 5 bits con escalas de 6 bits (5,5 bits por peso), inspirado en la estructura de bloques de Q5_K de llama.cpp. No obstante, el formato requiere el motor Tensorwire y no es compatible con transformers, vLLM ni llama.cpp en su forma actual, lo que limita su uso a entornos que dispongan de dicho motor.

La operación cognitiva Realizada por un juez, que debe estar atenta a los criterios definidos por el usuario, es la valoración automática de contenido generado por IA o por humanos en pipelines de moderación, control de calidad y filtrado de datos. Esta cuantización concreta es relevante para quienes despliegan el modelo en infraestructura con restricciones de memoria o ancho de banda y están dispuestos a asumir el coste de integración del motor propietario.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | transformer denso (no disponible el detalle exacto de la arquitectura del modelo base) |
| Parámetros totales | no disponible (el recuento de parámetros en el hub está sin verificar; el modelo base es de 8B) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int5k32 (5,5 bits por peso efectivo), FP16 para embeddings y normas |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors por capas (formato propietario Tensorwire, no compatible con transformers/vLLM) |

La cuantización int5k32 divide cada fila de una matriz de pesos en grupos de 256 pesos y cada grupo en 8 bloques de 32. Cada peso se almacena como entero de 5 bits, cada bloque dispone de una escala de 6 bits y un mínimo de 6 bits, y cada grupo tiene dos factores FP16. El resultado es un formato de 5,5 bits por peso. Los 281 tensores cuantizados ocupan 5,76 GB y los 82 tensores FP16 restantes suman 0,82 GB, para un total de 6,94 GB distribuidos en 40 archivos de capa más un archivo `skeleton.safetensors` con el embedding y la cabeza de salida.

## Arquitectura y entrenamiento

La model card de esta variante no documenta la arquitectura ni el proceso de entrenamiento del modelo base, únicamente indica que se trata de una cuantización de `ibm-granite/granite-guardian-4.1-8b`. El modelo base pertenece a la familia Granite de IBM, pero los detalles concretos de número de capas, dimensión de atención, composición del dataset de entrenamiento, uso de RLHF o DPO y longitud de contexto no están disponibles en la información proporcionada.

La transformación de Tensorwire incluye cambios de layout y de valor numérico que conviene conocer: antes de cuantizar, multiplica el embedding por `embedding_multiplier` (12), cada `o_proj` y `down_proj` por `residual_multiplier` (0,22) y la cabeza de salida por 1/`logits_scaling` (1/16). Además, separa la matriz compartida de embedding y cabeza de salida en dos tensores independientes (embedding en FP16 y cabeza cuantizada) y trunca los tensores FP16 desde BF16, con la consiguiente pérdida de bits en valores muy pequeños. Como consecuencia, el `config.json` original sigue nombrando esas constantes y un programa debe evitar aplicarlas por segunda vez, aunque sí debe seguir aplicando `attention_multiplier`.

## Capacidades

- Clasificación binaria de texto según un criterio: el modelo responde sí o no a una pregunta sobre si un texto cumple una condición definida en la plantilla del modelo original.
- Evaluación de contenido para moderación y control de políticas: pensado para filtrar respuestas generadas por IA u otros textos según normas de seguridad.
- Juicio automatizado en pipelines de control de calidad de datos y anotación de conjuntos de entrenamiento.
- Generación de texto, razonamiento complejo, código, matemáticas y visión no están documentados como capacidades de este modelo, que se presenta explícitamente como juez, no como modelo conversacional.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; los idiomas soportados no se especifican.

## Casos de uso

- Moderación de contenido generado por usuarios: el modelo recibe un texto y un criterio en la plantilla de juez y devuelve una decisión binaria sobre si el texto incumple ese criterio, integrándose como filtro previo a la publicación o en un filtro en cascada con modelos más grandes.
- Control de calidad de respuestas en un asistente conversacional: en un pipeline de generación, el juez evalúa cada respuesta candidata frente a un criterio de política (por ejemplo, si contiene información personal o consejos médicos) y descarta las que fallan antes de enviarlas al usuario.
- Filtrado de datasets de entrenamiento: al preparar corpus propios, el modelo clasifica documentos según criterios de toxicidad, sesgo o idoneidad temática para descartar muestras problemáticas.
- Validación de prompts y jailbreaks: el juez verifica si una entrada sospechosa intenta saltarse las restricciones del sistema de un modelo de chat antes de procesarla.
- Evaluación de seguridad de salidas de modelos propios durante pruebas de regresión: en CI, el modelo juzga un conjunto fijo de respuestas frente a criterios de política y compara el resultado entre versiones del modelo auditado.
- Revisión asistida de contenido editorial: el modelo señala si un borrador cumple una norma editorial concreta (lenguaje inclusivo, ausencia de afirmaciones sin fuentes) y sirve como primera pasada antes de la revisión humana.
- Auditoría de conversaciones históricas: procesar lotes de registros de chat para cuantificar el porcentaje de conversaciones que incumplen una política, sin necesidad de un modelo generativo.

## Benchmarks y rendimiento

"No se han publicado resultados de benchmarks en la información disponible." La model card advierte explícitamente de que las puntuaciones publicadas en la tarjeta del modelo original corresponden a los pesos originales en el software de IBM y no a esta cuantización.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 6,94 GB, de los cuales 5,76 GB son tensores int5k32 y 0,82 GB son tensores FP16. En inferencia se necesita espacio adicional para el contexto y las activaciones, no cuantificado en la model card; como referencia práctica, la suma de pesos y margen de activaciones suele situar el uso en el entorno de 8-10 GB, pero no es un dato oficial.
- GPU recomendadas: no disponibles en la información proporcionada. Un despliegue con estos pesos cabría en GPUs de 16 GB o superiores en cuanto a contenido, siempre que exista soporte del motor Tensorwire.
- Compatibilidad con GPU de consumo: el tamaño del repositorio (6,94 GB) permite en principio ajustar los pesos en tarjetas con al menos 8-12 GB de VRAM, pero la información no confirma compatibilidad del motor Tensorwire ni cuantificación adicional (por ejemplo, GGUF) que permita usar llama.cpp.
- Opciones de despliegue: únicamente el motor Tensorwire. Los archivos `.safetensors` se pueden abrir con cualquier lector de safetensors, pero no se pueden cargar como modelo en transformers ni en vLLM; para esos programas hay que usar el repositorio original de IBM. No hay formato GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tensorwire/granite-guardian-4.1-8b-int5k32 | 8B (base; recuento de esta variante sin verificar) | no disponible | safetensors propietario por capas (int5k32) | Apache-2.0 | Hugging Face, requiere motor Tensorwire |
| ibm-granite/granite-guardian-4.1-8b | 8B | no disponible | safetensors original | Apache-2.0 | Hugging Face, compatible con transformers y vLLM |
| Otros jueces de moderación de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con el modelo original es el eje principal: esta variante reduce el peso en disco al aplicar cuantización de 5 bits, a cambio de una diferencia numérica respecto a los pesos originales, de pérdida de carga directa en transformers y vLLM, y de la pérdida de bits en los tensores convertidos de BF16 a FP16.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; aplican los sesgos del modelo original.
- Riesgo de alucinación: la model card indica que la respuesta del juez es una estimación, no una prueba de que un texto sea seguro.
- Uso restringido a la plantilla: el modelo es un juez, no un chat; solo aporta respuestas útiles con un criterio y la plantilla que describe la tarjeta original. Con cualquier otro texto su salida no es útil.
- Diferencia numérica respecto al original: los pesos de 5 bits se aproximan a los originales pero no son iguales; las respuestas pueden diferir.
- Doble aplicación de constantes: el `config.json` original sigue declarando `embedding_multiplier`, `residual_multiplier` y `logits_scaling`, pero los pesos ya las incorporan; aplicarlas de nuevo produciría resultados erróneos. Sí sigue siendo necesario aplicar `attention_multiplier`.
- Pérdida de precisión en tensores FP16: el truncado de BF16 a FP16 hace que los valores muy pequeños pierdan bits.
- Restricciones de licencia: Apache-2.0, sin restricción de uso comercial documentada, igual que el original. La licencia es la del original; Tensorwire ha realizado los cambios y IBM no los ha revisado.
- Integración: no es un archivo GGUF para llama.cpp ni un checkpoint convencional de transformers o vLLM; requiere el motor Tensorwire. Conviene verificar la integridad con `md5sum -c MANIFEST.md5`.
- Los límites, riesgos y consejos de uso de la tarjeta del modelo original son aplicables a esta variante.
- Idiomas y contexto: no disponibles, por lo que no se puede garantizar el comportamiento multilingüe o en ventanas largas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tensorwire/granite-guardian-4.1-8b-int5k32
- Modelo base: https://huggingface.co/ibm-granite/granite-guardian-4.1-8b
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
