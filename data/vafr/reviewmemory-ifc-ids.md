# vafr/reviewmemory-ifc-ids

## Resumen

ReviewMemory es un modelo de lenguaje especializado en el dominio AEC (arquitectura, ingeniería y construcción) que convierte comentarios de revisión sobre modelos IFC en reglas ejecutables de buildingSMART IDS 1.0. Lo desarrolla el usuario vafr (Valia Fragkia) mediante ajuste fino del modelo base Qwen/Qwen3.5-4B con la plataforma Adaption AutoScientist. El problema que resuelve es la brecha entre la retroalimentación cualitativa de un revisor BIM y la especificación formal verificable que debe aplicarse en revisiones posteriores de un proyecto.

El modelo recibe un comentario de revisión junto con los elementos IFC señalados y devuelve dos cosas: la capa de alcance de la regla (firm o project) y un documento IDS 1.0 ejecutable. Es relevante porque permite convertir conocimiento tácito de revisión en bibliotecas de reglas reutilizables, algo que hasta ahora requería trabajo manual de especialistas BIM. El ajuste se realizó sobre 1.517 filas, de las cuales 526 eran ejemplos IDS verificados ejecutando cada regla contra modelos IFC reales.

La arquitectura subyacente es la del modelo base Qwen3.5-4B (transformer denso de 4.000 millones de parámetros), con una longitud de contexto no especificada en la información disponible. El repositorio ocupa 0,2 GB y se distribuye en formato safetensors bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3.5-4B) |
| Parametros totales | 4B (según el modelo base Qwen/Qwen3.5-4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de 4.000 millones de parámetros, y se ajusta mediante Adaption AutoScientist. El conjunto de entrenamiento consta de 1.517 filas: 526 ejemplos IDS verificados mediante ejecución de cada regla contra modelos IFC reales (la regla debe señalar exactamente los mismos elementos que la regla original de la firma) y 991 filas generales para preservar capacidades generales del modelo base. La expansión de dataset de Adaption generó 3.907 ejemplos IDS adicionales, de los cuales 3.905 fueron rechazados por el verificador al no ser IDS 1.0 válidos, lo que indica un filtrado muy agresivo basado en ejecución.

El dataset de entrenamiento es valiafragkia/reviewmemory-ifc-corrections-to-ids. Las firmas y violaciones del conjunto de entrenamiento son simuladas sobre modelos IFC abiertos reales. No se detalla en la información disponible si hubo fases de RLHF o DPO, ni el número total de tokens de entrenamiento.

## Capacidades

- Generación de reglas buildingSMART IDS 1.0 ejecutables a partir de comentarios de revisión BIM.
- Clasificación de alcance de la regla en dos capas: firm (estándar de práctica, se ejecuta en todos los proyectos) y project (requisito del cliente para un proyecto concreto, se ejecuta en cada revisión).
- Razonamiento específico del dominio IFC: identificación de elementos señalados y traducción a restricciones IDS.
- Capacidades generales heredadas del modelo base Qwen3.5-4B (generación de texto, razonamiento, código), aunque no evaluadas de forma específica en la información disponible.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: verificación de reglas mediante ejecución contra modelos IFC reales como parte del flujo de entrenamiento; no se mencionan modos de pensamiento ni visión/audio.

## Casos de uso

- Conversión de comentarios de revisión BIM en reglas IDS: un revisor anota "las puertas cortafuegos del nivel 2 no tienen la propiedad FireRating"; el modelo devuelve una regla IDS 1.0 ejecutable que señala exactamente esos elementos, lista para incorporarse a la biblioteca de reglas de la firma.
- Estandarización de requisitos de cliente (EIR/BEP): el modelo clasifica el comentario como scope project y genera la regla que se ejecutará en cada revisión del proyecto, automatizando la traducción de requisitos contractuales a especificaciones verificables.
- Control de calidad en revisiones periódicas: las reglas generadas con scope firm se ejecutan en todos los proyectos de la firma, permitiendo detectar regresiones entre revisiones de un mismo modelo IFC.
- Aceleración de la biblioteca de reglas: a partir de comentarios históricos de revisión, el modelo produce borradores de reglas que un revisor aprueba antes de incorporarlas, reduciendo el trabajo manual de especialistas BIM.
- Auditoría de cumplimiento de requisitos del cliente: con scope project, las reglas generadas se ejecutan en cada nueva revisión para verificar que el modelo cumple los requisitos del EIR/BEP.
- Formación y transferencia de conocimiento: los comentarios de revisores senior se convierten en reglas reutilizables que capturan el criterio de la firma y pueden aplicarse por revisores junior en proyectos futuros.
- Integración en pipelines de verificación IFC: las reglas IDS generadas pueden alimentar herramientas de validación openBIM (por ejemplo, ifcopenshell) para ejecutar comprobaciones automáticas en CI sobre modelos IFC.

## Benchmarks y rendimiento

Benchmark: 243 casos held-out de 2 firmas no vistas en entrenamiento (resultados sobre una muestra de 90 casos), evaluados sobre 8 edificios IFC reales en dos revisiones.

| Métrica | Qwen3.5-4B base | ReviewMemory |
|---|---|---|
| Correctos en este modelo | 0% | 56% |
| Tasa de detección en revisión (reglas project) | 0% | 50% |
| Tasa de detección en siguiente proyecto (reglas firm) | 0% | 60% |
| Precisión de alcance (scope) | 99% | 100% |

Datos adicionales del benchmark: el modelo base produce un 0% de reglas que se ejecutan como IDS válido; ReviewMemory alcanza un 82%. El notebook del benchmark está disponible en Kaggle (ver enlaces).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo de 4B en FP16 se requieren aproximadamente 8-10 GB de VRAM; en cuantización de 4 bits, alrededor de 3-4 GB, aunque estas cifras no están confirmadas por el autor.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs consumer como RTX 3090, RTX 4090 o RTX 4080 en FP16, y en GPUs de menor VRAM con cuantización.
- Cabe en GPU consumer: sí, previsiblemente, dado el tamaño de 4B parámetros, aunque el autor no lo documenta.
- Opciones de despliegue: no disponible. El repositorio solo contiene pesos safetensors; no se publican versiones GGUF para llama.cpp/Ollama ni instrucciones para vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables especializados en conversión de comentarios BIM a reglas IDS en la información disponible. La comparativa más directa es con su modelo base:

| Modelo | Parámetros | Contexto | Correctos (benchmark) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3.5-4B | 4B | No disponible | 0% | Apache 2.0 | Hugging Face |
| ReviewMemory (vafr/reviewmemory-ifc-ids) | 4B | No disponible | 56% | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos de la misma categoría (especialización BIM/IFC) en la información proporcionada.

## Limitaciones y advertencias

- El modelo debe usarse siempre con ejecución de la regla generada sobre el modelo IFC y aprobación de un revisor antes de incorporarla a una biblioteca de reglas; no está pensado para uso autónomo sin verificación.
- Fuera de alcance: geometría, detección de clashes y cumplimiento normativo que requiera cálculo.
- Las firmas y violaciones del conjunto de entrenamiento son simuladas sobre modelos IFC abiertos reales, lo que puede limitar la generalización a prácticas reales de firmas concretas.
- Riesgo de alucinación en reglas IDS: el benchmark muestra un 56% de aciertos en casos held-out, por lo que un porcentaje significativo de reglas generadas no son correctas o no son IDS 1.0 válidas.
- La tasa de detección en revisión (50%) y en siguiente proyecto (60%) indica que el modelo no captura todos los elementos señalados en todos los casos.
- Idiomas soportados no documentados; el entrenamiento se realizó presumiblemente en inglés (comentarios de revisión y reglas IDS), pero no se confirma.
- Longitud de contexto no documentada, lo que dificulta planificar el uso con comentarios o modelos IFC extensos.
- Licencia Apache 2.0: permite uso comercial, pero el autor no documenta restricciones adicionales ni garantías.
- El repositorio tiene 54 descargas y 1 like en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vafr/reviewmemory-ifc-ids
- Dataset de entrenamiento: https://huggingface.co/datasets/valiafragkia/reviewmemory-ifc-corrections-to-ids
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Notebook del benchmark en Kaggle: https://www.kaggle.com/code/valiafragkia/reviewmemory-benchmark-comments-to-verified-ids-r
