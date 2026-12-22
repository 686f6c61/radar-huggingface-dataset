# veermshah/polars-coder-1.5b

## Resumen

polars-coder-1.5b es un fine-tune con QLoRA de Qwen/Qwen2.5-Coder-1.5B-Instruct, desarrollado por veermshah, que convierte una pregunta en lenguaje natural sobre una o varias tablas en una unica linea de codigo Polars. Resuelve un problema concreto: no existia un corpus publico de pares NL→Polars, por lo que el autor genero las etiquetas traduciendo con reglas fragmentos gold de pandas a Polars y verificando por ejecucion que ambos producian resultados iguales en valor.

El resultado es un modelo de 1.5B parametros con 19.974 pares de entrenamiento verificados por ejecucion, pensado para interfaces de lenguaje natural sobre datos. Su relevancia radica en que la capacidad de escribir Polars no estaba presente en el modelo base (0.6% de exactitud de ejecucion) y el fine-tune la lleva al 88.2% en un benchmark de 500 items, con un coste de entrenamiento asequible en una GPU de consumo de 16 GB.

La ficha se basa unicamente en la informacion disponible en Hugging Face y en la model card; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-1.5B-Instruct) con adaptadores LoRA |
| Parametros totales | 1.5B (modelo base); adaptadores LoRA r=16, alpha=32, dropout=0.05 sobre q, k, v, o, gate, up, down |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (max_len de entrenamiento: 1024) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 con doble cuantizacion durante el entrenamiento; el modelo base se carga en bf16 en el ejemplo de uso |
| Idiomas soportados | en |
| Licencia | cc-by-sa-4.0 (pesos); modelo base Apache-2.0; codigo del repositorio MIT |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA); requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

El modelo es un fine-tune QLoRA sobre Qwen/Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1.5B parametros. El entrenamiento uso cuantizacion 4-bit NF4 con doble cuantizacion y computo en bf16, con adaptadores LoRA de rango 16 y alpha 32 aplicados a las proyecciones q, k, v, o, gate, up y down. Se optimizo con paged AdamW 8-bit, learning rate 2e-4 con decaimiento coseno, warmup de 40 pasos, batch efectivo de 32, 2 epocas y longitud maxima de 1024 tokens. La perdida final de entrenamiento fue 0.0198 y la exactitud de tokens en evaluacion, 99.6%.

La innovacion principal esta en la construccion del dataset. Al no existir un corpus publico NL→Polars, el autor partio del subconjunto ejecutable de Rahima411/text-to-pandas, tradujo cada fragmento gold de pandas a Polars con un traductor basado en reglas, construyo un DataFrame sintetico para cada item y ejecuto ambas consultas, conservando la fila solo cuando los resultados eran iguales por valor. De este modo se obtuvieron 19.974 etiquetas de entrenamiento verificadas por ejecucion; de las 20.970 filas del corpus fuente solo se descartaron 18 por ambiguedad. La evaluacion tambien es independiente del traductor: se ejecuta el Polars generado sobre datos sinteticos y se compara por valor con la respuesta de la consulta gold en pandas, sin que el traductor intervenga en la puntuacion.

## Capacidades

- Generacion de codigo Polars a partir de lenguaje natural: devuelve una linea que asigna el resultado a la variable `result` (o `count` en preguntas de recuento de filas).
- Operaciones cubiertas con solidez: filtrado, proyeccion de columnas, ordenacion, agregaciones escalares (mean, sum, max, min), multiagregacion, recuento de filas con `.height`, valores distintos con `.unique()` y group-by de una sola clave con recuento.
- Formato de prompt especifico: bloque `Schema:` con lineas `tabla(col1, col2, ...)`, linea en blanco y `Question: <pregunta>`; el modelo responde solo con el codigo.
- Idiomas: ingles unicamente.
- No dispone de tool calling, function calling, modo de razonamiento explicito, vision ni audio segun la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo esta disenado para respuestas de una sola expresion.

## Casos de uso

- Analisis exploratorio de datos en notebooks: el modelo traduce preguntas como "cual es el salario medio de los empleados mayores de 40" a una linea de Polars que se ejecuta directamente sobre un DataFrame en memoria, agilizando consultas ad hoc sin escribir codigo manualmente.
- Generacion de pipelines de transformacion reproducibles: al devolver codigo Polars en lugar de resultados, la salida puede versionarse, revisarse y ejecutarse en produccion como parte de un ETL, con la ventaja de que Polars es una libreria de procesamiento columnar rapida.
- Interfaces conversacionales sobre datos: integrado en un asistente que recibe el esquema de una tabla y la pregunta del usuario, el modelo produce la consulta que el sistema ejecuta y presenta como respuesta, con latencia baja por el tamano de 1.5B.
- Automatizacion de informes recurrentes: preguntas parametrizadas sobre ventas, inventario o metricas operativas se convierten en consultas Polars que alimentan dashboards o informes periodicos.
- Migracion asistida de pandas a Polars: el modelo sirve como referencia para reescribir consultas pandas existentes en su equivalente Polars, util en equipos que estan migrando su stack de DataFrames.
- Educacion y prototipado: al estar entrenado con idioms de Polars 2.x (`group_by`, `pl.len()`, `.height`), puede usarse como ejemplo interactivo para aprender la sintaxis de la libreria.
- Validacion en pipelines de CI: la salida puede pasarse por un verificador de ejecucion antes de aceptarse, de modo que solo se aplican consultas que producen resultados validos sobre datos de prueba.

## Benchmarks y rendimiento

| Modelo | Exactitud de ejecucion (n=500) |
|---|---|
| Qwen2.5-Coder-1.5B-Instruct (base) | 0.6% (3/500) |
| polars-coder-1.5b (este modelo) | 88.2% (441/500) |

El benchmark ejecuta el Polars generado sobre datos sinteticos y compara por valor con la respuesta de la consulta gold en pandas. El modelo base puntua practicamente cero porque, ante una peticion de Polars, emite pandas o sintaxis invalida: la capacidad la anade el fine-tune, no la afina. El auto-test del harness (usar el Polars verificado como prediccion) obtiene 500/500. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3-4 GB en bf16 para el modelo base de 1.5B, mas el pequeno overhead de los adaptadores LoRA; no se publican cifras exactas.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; el autor lo entreno en una RTX 5070 Ti de 16 GB, y para inferencia cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: transformers con peft (ejemplo oficial de la model card), y en principio vLLM o TGI tras fusionar los adaptadores LoRA con el modelo base; no se documentan configuraciones especificas para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento NL→DataFrame | Licencia |
|---|---|---|---|---|
| polars-coder-1.5b | 1.5B (LoRA sobre Qwen2.5-Coder-1.5B) | no disponible | 88.2% exactitud de ejecucion (n=500) | cc-by-sa-4.0 |
| pandas-coder-1.5b (mismo autor) | 1.5B | no disponible | no disponible | no disponible |
| duckdb-coder-1.5b (mismo autor) | 1.5B | no disponible | no disponible (NL→SQL) | no disponible |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1.5B | no disponible | 0.6% exactitud de ejecucion en Polars | Apache-2.0 |

Los dos modelos hermanos de la misma cartera (pandas-coder-1.5b y duckdb-coder-1.5b) comparten base y metodologia, pero no se publican cifras comparables en la informacion disponible. No se conocen otros modelos publicos especializados en NL→Polars para comparar directamente.

## Limitaciones y advertencias

- Los literales de cadena se generan en minusculas: el corpus fuente normaliza los valores de texto, por lo que el modelo escribe `'shipped'` aunque la pregunta diga "Shipped"; si los datos distinguen mayusculas y minusculas hay que normalizar o post-procesar.
- Respuestas de una sola expresion: joins multi-paso, pivots y funciones de ventana estan fuera de alcance y son poco fiables.
- En la practica trabaja con una sola tabla: el corpus es mayoritariamente de tabla unica y los joins entre tablas no son un objetivo del entrenamiento.
- Entrenado y evaluado con idioms de Polars 2.x (`group_by`, `pl.len()`, `.height`); versiones anteriores de Polars pueden no ser compatibles.
- Riesgo de alucinacion en nombres de columnas o funciones no vistas durante el entrenamiento; se recomienda ejecutar y validar la salida antes de usarla en produccion.
- Solo ingles: las preguntas en castellano u otros idiomas no estan soportadas.
- Licencia CC-BY-SA-4.0 heredada del corpus text-to-pandas: impone atribucion y compartir igual para obras derivadas, lo que puede condicionar el uso comercial; el modelo base es Apache-2.0 y el codigo del repositorio, MIT.
- No es un sistema frontera: fue producido en una unica GPU de consumo de 16 GB, con las limitaciones de calidad que ello implica.
- El modelo se distribuye como adaptadores PEFT: es necesario cargar el modelo base por separado y aplicar los adaptadores, o fusionarlos antes de desplegar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/veermshah/polars-coder-1.5b
- Codigo y pipeline reproducible: https://github.com/veermshah/polars-coder-1.5b
- Modelo hermano NL→SQL: https://huggingface.co/veermshah/duckdb-coder-1.5b
- Modelo hermano NL→pandas: https://huggingface.co/veermshah/pandas-coder-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Dataset fuente: https://huggingface.co/datasets/Rahima411/text-to-pandas
- Libreria Polars: https://pola.rs
