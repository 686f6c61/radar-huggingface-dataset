# sydneycarremoval/sydney-vehicle-removal-enquiry-organiser

## Resumen

`sydney-vehicle-removal-enquiry-organiser` es un repositorio publicado en Hugging Face por el usuario `sydneycarremoval` que, pese a su denominación y etiquetado, no contiene un modelo de aprendizaje automático entrenado. Se trata de un prototipo educativo escrito en Python que utiliza expresiones regulares y coincidencia de palabras clave para extraer información estructurada de descripciones textuales de vehículos en el contexto de servicios de retirada de coches en Sídney (Australia).

El "modelo" procesa un texto libre en inglés y devuelve un diccionario con seis campos: marca del vehículo, año, tipo, condición, si se solicita retirada y documentos mencionados. No emplea pesos neuronales, tokenizador, arquitectura transformer ni ningún artefacto de inferencia descargable; el código completo cabe en unas decenas de líneas y solo depende del módulo `re` de la biblioteca estándar de Python.

Su relevancia es, por tanto, documental y de catalogación: ilustra cómo se etiqueta en Hugging Face un recurso que no es un modelo, y sirve como ejemplo de procesamiento de lenguaje natural basado en reglas para un dominio vertical muy concreto (desguace y retirada de vehículos). No debe confundirse con un modelo de lenguaje ni utilizarse como componente de inferencia en producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en reglas (expresiones regulares y coincidencia de palabras clave en Python); no es una red neuronal |
| Parametros totales | no disponible (no existen pesos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa una cadena de entrada sin límite formal definido por el autor) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | no disponible (no hay pesos; el artefacto es código Python) |

## Arquitectura y entrenamiento

No existe arquitectura neuronal ni proceso de entrenamiento. El recurso es un script de Python que aplica tres mecanismos: una lista cerrada de 13 marcas (`toyota`, `ford`, `mazda`, `holden`, `nissan`, `honda`, `hyundai`, `mitsubishi`, `subaru`, `volkswagen`, `kia`, `bmw`, `suzuki`), un diccionario de tipos de vehículo con sinónimos (`4WD`/`4x4`, `SUV`, `Van`, `Truck`, `Ute`, `RV`/`motorhome`, `Bus`, `Car`/`sedan`/`hatchback`) y otro de condiciones (`Accident Damaged`, `Non-Running`, `Mechanical Issue`, `Scrap Vehicle`, `Unregistered`). El año se extrae con la expresión regular `\b(19[89]\d|20[0-2]\d)\b`, que cubre de 1980 a 2029.

La detección de solicitud de retirada se limita a buscar los términos `removal`, `remove`, `pickup`, `pick up` y `towing`, y la de documentos a `photo id`, `ownership papers`, `keys` y `service record`. No hay dataset de entrenamiento, ni ajuste fino, ni RLHF/DPO, ni innovación técnica alguna más allá del uso de `next()` con generadores para devolver la primera coincidencia. La lógica es determinista y no aprende de los datos.

## Capacidades

- Extracción de marca de vehículo a partir de una lista cerrada de 13 fabricantes; cualquier otra marca devuelve "Not identified".
- Extracción de año de fabricación mediante regex, limitada al rango 1980-2029.
- Clasificación del tipo de vehículo en ocho categorías (4WD, SUV, Van, Truck, Ute, RV, Bus, Car).
- Clasificación de condición en cinco categorías (Accident Damaged, Non-Running, Mechanical Issue, Scrap Vehicle, Unregistered).
- Detección booleana de mención de retirada, grúa o recogida.
- Detección de menciones a documentos (identificación con foto, papeles de propiedad, llaves, historial de servicio).
- Salida estructurada en forma de diccionario Python con seis claves.
- No soporta tool calling, ni function calling, ni razonamiento multi-paso, ni modo thinking, ni visión, ni audio, ni generación de texto libre.
- Capacidad multilingüe: nula; solo inglés y con vocabulario muy restringido.

## Casos de uso

- Triaje de consultas entrantes en un desguace: el script puede clasificar automáticamente correos o formularios web de clientes que describen un coche para retirar, agrupándolos por marca, año y condición antes de la revisión manual.
- Etiquetado previo en un CRM vertical: sirve como capa de normalización barata que rellena campos estructurados (marca, año, tipo) a partir de texto libre, reduciendo la introducción manual de datos.
- Filtro de urgencia: al detectar términos como `accident` o `not running`, permite priorizar consultas que requieren grúa o recogida inmediata.
- Verificación de documentación: la detección de `photo id`, `ownership papers` o `keys` ayuda a identificar consultas incompletas que necesitan seguimiento antes de concertar la recogida.
- Prototipo docente: ejemplo mínimo de extracción de información con regex para cursos introductorios de procesamiento de texto, sin dependencias externas.
- Generación de resúmenes estructurados para revisión humana: el diccionario de salida puede volcarse a JSON y alimentar un panel de operaciones.
- Prueba de concepto de pipelines de enriquecimiento: sirve como primer eslabón antes de sustituirlo por un modelo NER real (spaCy, GLiNER, un LLM pequeño) cuando el volumen crezca.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no reporta métricas de precisión, recall ni F1 sobre ningún conjunto de evaluación, y al no existir un modelo entrenado no cabe aplicar métricas estándar como MMLU o HumanEval.

## Requisitos de hardware

- VRAM: no aplica; el script se ejecuta en CPU y no carga pesos en memoria.
- GPU: no requiere ninguna; funciona en cualquier máquina con Python 3.
- Cabe en cualquier equipo, incluidos portátiles de gama baja y Raspberry Pi.
- Despliegue: ejecución directa con el intérprete de Python o en Jupyter Notebook; no es compatible con vLLM, llama.cpp, Ollama ni TGI porque no hay pesos que servir.
- Latencia: del orden de microsegundos a milisegundos por consulta, dominada por el coste de las expresiones regulares sobre cadenas cortas.
- Throughput: muy alto en términos absolutos, limitado únicamente por el intérprete de Python y el tamaño de las entradas.

## Comparativa con modelos similares

No disponible. No existen modelos comparables en el sentido habitual porque este recurso no es un modelo de aprendizaje automático. Como referencia conceptual, un pipeline de extracción de entidades con spaCy o un modelo NER ajustado ofrecería mayor cobertura de vocabulario y robustez ante variaciones lingüísticas, pero requeriría dependencias y pesos; este script, en cambio, es determinista, auditable y sin dependencias, a costa de una cobertura muy limitada.

## Limitaciones y advertencias

- No es un modelo de IA: la model card lo declara explícitamente como "educational prototype, not a trained AI model".
- Cobertura léxica mínima: solo reconoce 13 marcas y un conjunto cerrado de sinónimos; cualquier variación (por ejemplo, "Chevrolet" o "Merc") devuelve "Not identified".
- Sensible a mayúsculas solo porque normaliza a minúsculas; no maneja errores ortográficos, abreviaturas ni sinónimos fuera de las listas.
- El regex de año acepta cualquier número de cuatro dígitos entre 1980 y 2029, incluyendo cifras que no sean años (por ejemplo, un precio o un código postal de cuatro dígitos).
- Devuelve solo la primera coincidencia de cada categoría; un texto que mencione dos vehículos produce una clasificación parcial.
- Riesgo de falsos positivos por coincidencia de subcadenas: `rv` puede aparecer dentro de otras palabras y `car` dentro de "caravan" o "scar".
- Licencia no declarada: la ausencia de licencia impide asumir derechos de uso comercial; debe contactarse con el autor antes de cualquier despliegue en producción.
- Idiomas: solo inglés; no procesa castellano ni otras lenguas.
- Sin garantías de mantenimiento: el repositorio tiene cero descargas y cero likes en el momento de la consulta, y no se ha actualizado desde su creación.
- No debe usarse como sustituto de un sistema de reservas ni de una evaluación real del vehículo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sydneycarremoval/sydney-vehicle-removal-enquiry-organiser
- Sitio del autor citado en la model card: https://www.sydneycarremoval.com.au/
