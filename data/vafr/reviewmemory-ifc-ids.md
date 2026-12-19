# vafr/reviewmemory-ifc-ids

## Resumen

ReviewMemory es un modelo de ajuste fino (adaptación) sobre la familia Qwen 3.5, publicado por el usuario `vafr`, especializado en la conversión de comentarios de revisión de modelos BIM a reglas IDS 1.0 ejecutables. El modelo recibe un comentario de un revisor sobre un modelo IFC junto con los elementos señalados, y devuelve el ámbito de la regla (`firm` o `project`) y una regla buildingSMART IDS 1.0 válida que puede ejecutarse directamente sobre el modelo.

El ajuste se realizó con Adaption AutoScientist sobre 1.517 filas, de las cuales 526 son ejemplos IDS verificados mediante ejecución real sobre modelos IFC (la regla debe señalar exactamente los mismos elementos que la regla original de la empresa) y 991 filas generales para preservar capacidades. El repositorio ocupa 0,2 GB y se distribuye en formato safetensors con licencia Apache 2.0.

Su relevancia radica en que aborda un problema muy concreto del sector AEC (arquitectura, ingeniería y construcción): automatizar la transformación de comentarios de revisión en reglas de validación ejecutables, con verificación por ejecución en lugar de similitud textual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, familia Qwen 3.5 (tamano exacto no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de la familia Qwen 3.5 (etiqueta `qwen3_5` en el repositorio). No se especifica el tamaño exacto del modelo base ni si se trata de una variante densa o MoE. El entrenamiento se realizó con Adaption AutoScientist sobre 1.517 filas: 526 ejemplos IDS verificados mediante ejecución de cada regla sobre modelos IFC reales (la regla generada debe señalar exactamente los mismos elementos que la regla original de la empresa) y 991 filas generales para mantener capacidades generales.

La expansión de datos de Adaption generó 3.907 nuevos ejemplos IDS, de los cuales 3.905 fueron rechazados por el verificador al no ser IDS 1.0 válidos, lo que indica un filtrado muy estricto basado en ejecución. El modelo está orientado a una tarea de generación estructurada: producir el ámbito (`firm` o `project`) y un bloque `<ids>...</ids>` ejecutable.

## Capacidades

- Generación de reglas buildingSMART IDS 1.0 ejecutables a partir de comentarios de revisión BIM.
- Clasificación del ámbito de la regla: `firm` (estándar de práctica, se ejecuta en todos los proyectos) o `project` (requisito del cliente/EIR/BEP, se ejecuta en cada revisión).
- Asociación de comentarios con los elementos IFC señalados.
- Capacidades generales preservadas mediante las 991 filas generales del entrenamiento.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Automatización de bibliotecas de reglas IDS: a partir de comentarios de revisión de un revisor, el modelo genera una regla IDS 1.0 ejecutable que un revisor humano aprueba antes de incorporarla a la biblioteca de la empresa.
- Estandarización de requisitos de cliente (EIR/BEP): convertir comentarios puntuales de un proyecto en reglas con ámbito `project` que se ejecutan en cada nueva revisión del modelo IFC.
- Validación de modelos IFC en pipelines de control de calidad: las reglas generadas pueden ejecutarse sobre modelos IFC reales para detectar elementos que incumplen un requisito, integrándose en flujos de revisión de proyectos.
- Aceleración de la revisión BIM: reducir el tiempo que un revisor dedica a traducir comentarios en reglas de validación verificables, dado que el modelo produce directamente el bloque IDS.
- Formación y transferencia de conocimiento en estudios de arquitectura: capturar el criterio de revisión de un estudio como reglas `firm` reutilizables en todos sus proyectos.
- Detección de regresiones entre revisiones: las reglas `project` permiten comprobar en cada revisión si los elementos señalados en la revisión anterior siguen incumpliendo.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluación con 243 casos reservados de 2 empresas no vistas en entrenamiento, sobre 8 edificios IFC reales en dos revisiones, con métricas calculadas ejecutando la regla (no por similitud textual). Sin embargo, los valores de todas las celdas figuran como "TBD" tanto para el modelo base como para ReviewMemory:

| | correct on this model | revision catch rate (project rules) | next-project catch rate (firm rules) | scope accuracy |
|---|---|---|---|---|
| base model | TBD | TBD | TBD | TBD |
| ReviewMemory | TBD | TBD | TBD | TBD |

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del modelo base no se especifica; el repo de 0,2 GB sugiere un modelo pequeño, pero no se confirma).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (formato safetensors; no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo es un ajuste fino especializado en una tarea muy concreta (comentarios BIM a reglas IDS), por lo que no hay alternativas identificadas en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReviewMemory (vafr/reviewmemory-ifc-ids) | no disponible | no disponible | TBD | Apache 2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está fuera de alcance para geometría, clashes y cumplimiento de normativa que requiera cálculo.
- Las empresas y violaciones del conjunto de entrenamiento son simuladas sobre modelos IFC abiertos reales, por lo que la generalización a datos reales de empresas no está garantizada.
- La model card recomienda ejecutar siempre la regla generada sobre el modelo y que un revisor la apruebe antes de incorporarla a una biblioteca de reglas.
- Riesgo de alucinación en la generación de reglas IDS: el filtrado del entrenamiento rechazó 3.905 de 3.907 ejemplos expandidos por no ser IDS 1.0 válidos, lo que indica que el modelo base tiende a producir reglas inválidas sin verificación.
- No se documentan sesgos conocidos, limitaciones de contexto ni de idioma.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- Los resultados de evaluación están pendientes (TBD), por lo que no hay evidencia publicada del rendimiento real.

## Enlaces

- Hugging Face: https://huggingface.co/vafr/reviewmemory-ifc-ids
- Dataset de entrenamiento: https://huggingface.co/datasets/valiafragkia/reviewmemory-ifc-corrections-to-ids
- Notebook de benchmark: https://www.kaggle.com/code/valiafragkia/reviewmemory-benchmark-comments-to-verified-ids-r
