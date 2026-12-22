# veermshah/pandas-coder-1.5b

## Resumen

pandas-coder-1.5b es un adaptador QLoRA sobre Qwen/Qwen2.5-Coder-1.5B-Instruct, desarrollado por el usuario veermshah, que convierte preguntas en lenguaje natural (junto con uno o varios esquemas de tablas) en una única línea de código pandas que asigna el resultado a una variable llamada `result`. El modelo resuelve un problema muy concreto: la generación de consultas pandas ejecutables a partir de texto, evitando el sesgo de métricas basadas en similitud de cadenas que premian texto que "parece" respuesta en lugar de código correcto.

Su relevancia radica en que se evalúa con precisión de ejecución (execution accuracy): el código generado se ejecuta contra un DataFrame sintetizado y se compara el resultado con el de la consulta de referencia. En ese conjunto de 150 elementos, el adaptador pasa del 32,7% del modelo base al 86,0%, una mejora absoluta de 53,3 puntos. El adaptador pesa aproximadamente 35 MB y se entrenó con QLoRA en 4 bits NF4 sobre una única GPU RTX 5070 Ti de 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-Coder-1.5B-Instruct) con adaptador LoRA |
| Parametros totales | 1,5 mil millones (modelo base); adaptador LoRA de ~35 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (longitud maxima de entrenamiento: 1024 tokens) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 con doble cuantizacion durante el entrenamiento; el adaptador se distribuye en safetensors y puede combinarse con el base en bf16/fp16 o cuantizarse posteriormente |
| Idiomas soportados | ingles (en) |
| Licencia | CC-BY-SA-4.0 (heredada del dataset de entrenamiento); el modelo base es Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32, con dropout 0,05, aplicado sobre las proyecciones q/k/v/o y gate/up/down del modelo base Qwen2.5-Coder-1.5B-Instruct. El entrenamiento emplea QLoRA con cuantizacion 4-bit NF4 y doble cuantizacion, con computo en bf16, optimizador paged_adamw_8bit, learning rate 2e-4 con scheduler coseno y 40 pasos de warmup. El batch efectivo es de 32 (8 x 4 de acumulacion de gradiente) con longitud maxima de 1024 tokens y perdida calculada solo sobre la completion.

Los datos provienen del dataset Rahima411/text-to-pandas, una traduccion SQL a pandas de la que se filtraron las filas ejecutables: aproximadamente el 63% de las filas originales no se ejecutaban por errores de sintaxis, referencias a columnas calculadas inexistentes o desajustes de tipos entre cadenas y enteros. El entrenamiento se realizo sobre unas 20,9 mil filas ejecutables durante 2 epocas, en unos 34 minutos, con una perdida final de entrenamiento de 0,017 y una precision de token en held-out del 99,7% (eval loss 0,009). Todo el entrenamiento se ejecuto en una sola NVIDIA RTX 5070 Ti de 16 GB (Blackwell, sm_120).

## Capacidades

- Generacion de codigo pandas a partir de lenguaje natural y esquemas de tablas.
- Soporte de operaciones de filtrado, seleccion, ordenacion, agregacion (`.mean()`, `.max()`, conteos) y `groupby` simple.
- Salida restringida a una unica linea de codigo que asigna a `result`, sin explicaciones.
- Capacidad conversacional basica mediante chat template del modelo base.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Analisis exploratorio asistido: un analista describe la pregunta en lenguaje natural junto con el esquema de la tabla y obtiene una linea pandas ejecutable para aplicar sobre su DataFrame, acelerando consultas ad hoc de filtrado y ordenacion.
- Generacion de codigo en notebooks: integracion como asistente en entornos Jupyter donde el usuario pega el esquema y formula preguntas, reduciendo el tiempo de escritura de consultas repetitivas de agregacion.
- Automatizacion de informes periodicos: el modelo puede generar consultas de resumen como "el salario maximo por departamento" para pipelines que construyen informes tabulares a partir de DataFrames ya cargados en memoria.
- Educacion y formacion en pandas: util como generador de ejemplos de codigo para ensenar operaciones de groupby, agregacion y ordenacion a partir de preguntas en lenguaje natural.
- Prototipado de interfaces text-to-data: sirve como componente de un asistente interno que traduce preguntas de usuarios de negocio a consultas pandas sobre tablas conocidas, siempre con ejecucion en un espacio de nombres restringido.
- Evaluacion comparativa de generacion de codigo: el arnes de evaluacion por execution accuracy del repositorio del autor puede reutilizarse para medir otros modelos en tareas text-to-pandas.

## Benchmarks y rendimiento

Los unicos datos publicados son de precision de ejecucion sobre un conjunto de 150 elementos held-out con decodificacion greedy, ejecutando el codigo generado contra un DataFrame sintetizado a partir del esquema:

| Modelo | Precision de ejecucion |
|---|---|
| Qwen2.5-Coder-1.5B-Instruct (base) | 32,7% (49/150) |
| pandas-coder-1.5b (este adaptador) | 86,0% (129/150) |

La mejora absoluta es de 53,3 puntos (+163% relativo). El autor indica que la comprobacion de sanidad usando la consulta gold como prediccion da un 100%. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,5B en bf16 ocupa aproximadamente 3 GB de pesos; con el adaptador LoRA (~35 MB) el total ronda los 3,1 GB. En cuantizacion 4 bits el consumo baja a unos 1 GB de pesos.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente en bf16; una RTX 3060, RTX 4060 o RTX 4090 pueden ejecutarlo con holgura. Para despliegues en servidor, A100 o H100 no son necesarias pero funcionan.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con al menos 4 GB de VRAM, y tambien en CPU con llama.cpp u Ollama si se fusiona el adaptador y se cuantiza.
- Opciones de despliegue: transformers con PEFT (cargando el adaptador sobre el base), vLLM tras fusionar el adaptador con el modelo base, llama.cpp/Ollama tras fusionar y convertir a GGUF, y TGI si se despliega el modelo fusionado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento text-to-pandas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pandas-coder-1.5b | 1,5B + adaptador LoRA | no disponible | 86,0% execution accuracy (150 items) | CC-BY-SA-4.0 | Hugging Face (veermshah) |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | no disponible | 32,7% execution accuracy (mismo conjunto) | Apache-2.0 | Hugging Face (Qwen) |
| Otros modelos text-to-pandas | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable directo con datos es el propio modelo base, sobre el que el adaptador mejora 53,3 puntos absolutos en la metrica de ejecucion. No se dispone de datos de otros modelos especializados en text-to-pandas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo pequeno (1,5B): rinde bien en preguntas de una sola tabla con filtrado, seleccion, ordenacion, agregacion y groupby simple, pero es mas debil en joins multi-tabla y composiciones de varios pasos (por ejemplo, groupby y filtro y ordenacion en una misma consulta).
- Condicionado al esquema: las tablas deben referenciarse por los nombres del esquema y las columnas en minusculas; la calidad cae sin esquema.
- Solo ingles: no se ha entrenado ni evaluado en otros idiomas.
- Riesgo de alucinacion de codigo: aunque la tasa de codigo no ejecutable baja mucho respecto al base, el modelo puede generar referencias a columnas inexistentes o sintaxis incorrecta en casos fuera de la distribucion de entrenamiento.
- Ejecucion segura obligatoria: el codigo generado debe tratarse como borrador y nunca ejecutarse con `exec` sobre entradas no confiables sin un espacio de nombres restringido (el arnes del repositorio usa builtins restringidos y una lista de bloqueo).
- Licencia CC-BY-SA-4.0: impone atribucion y compartir igual, lo que puede condicionar el uso comercial en productos derivados; el modelo base es Apache-2.0.
- Datos de entrenamiento filtrados: se descarto aproximadamente el 63% del dataset original por no ser ejecutable, lo que reduce la cobertura de operaciones complejas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veermshah/pandas-coder-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Rahima411/text-to-pandas
- Repositorio de codigo de entrenamiento y evaluacion: https://github.com/veermshah/pandas-coder-1.5b
- Perfil del autor en Hugging Face: https://huggingface.co/veermshah
- Perfil del autor en GitHub: https://github.com/veermshah
