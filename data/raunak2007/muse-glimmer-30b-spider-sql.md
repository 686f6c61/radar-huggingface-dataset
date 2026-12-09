# raunak2007/muse-glimmer-30b-spider-sql

## Resumen

muse-glimmer-30b-spider-sql es un adaptador LoRA de 767 MB entrenado sobre el modelo base meta-models/Muse-Glimmer-30B (revision 1297fd7d) para la tarea de text-to-SQL. Lo desarrolla el usuario raunak2007 en el marco de la competicion White Circle Halo (track `ft-meta`), empleando la herramienta de fine-tuning Halo. El adaptador ensena al modelo a generar una unica consulta SQLite que responde a una pregunta formulada sobre un esquema de base de datos proporcionado, operando a fuerza de razonamiento baja (reasoning strength low).

El problema que resuelve es acotado y medible: mejorar la precision de ejecucion en el conjunto Spider dev, un benchmark publico de traduccion de lenguaje natural a SQL. Segun la model card, el adaptador eleva la exactitud de ejecucion del 70,79 % del modelo base al 79,98 % en la semilla 0 publicada, con una media de 79,33 % en tres semillas de entrenamiento (delta medio de +8,54 puntos). Se trata, por tanto, de un artefacto de investigacion orientado a una competicion, no de un modelo de proposito general.

La relevancia es acotada: no es un modelo fundacional sino un adaptador PEFT de rango 64 que se sirve junto al base mediante vLLM con `--enable-lora`. Su interes radica en documentar con rigor metodologico (intervalos de confianza, evaluacion pareada por pregunta, control de fugas con bases de datos no vistas en entrenamiento) como un ajuste fino ligero y barato (31 minutos en una B200) puede mejorar sustancialmente una tarea concreta sin tocar la torre de vision ni el proyector del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Muse-Glimmer-30B; adaptador de rango 64 sobre las siete proyecciones de atencion y MLP de las 52 capas del modelo de lenguaje |
| Parametros totales | No disponible para el adaptador (767 MB de pesos); el base se denomina Muse-Glimmer-30B |
| Parametros activos | No disponible |
| Longitud de contexto | 8.192 tokens en la configuracion de servicio (`--max-model-len 8192`) |
| Tipos de cuantizacion | No disponible (la medicion se hizo con vLLM en el base sin fusionar; no se documentan cuantizaciones) |
| Idiomas soportados | Ingles (unico idioma declarado) |
| Licencia | Apache-2.0, sujeta ademas a la Muse Glimmer Usage Policy del modelo base |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, libreria `peft`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Muse-Glimmer-30B, un modelo multimodal cuya torre de vision y proyector permanecen intactos; solo se ajustan las siete proyecciones de atencion y MLP de las 52 capas del modelo de lenguaje mediante LoRA con rango 64 y alpha 128. La perdida se calcula unicamente sobre la respuesta (loss on the reply only). El entrenamiento se realizo con Halo SFT sobre 6.929 filas (Spider train menos 71 casi-duplicados de items de dev), una epoca, 16 filas por paso (425 pasos), tasa de aprendizaje 1e-4 con decaimiento coseno, en una unica GPU B200 (Modal) durante 31 minutos. La receta esta publicada en la rama `ft-meta` del repositorio de Halo del autor.

La innovacion tecnica principal no esta en la arquitectura sino en el protocolo: el adaptador se entrena y evalua exclusivamente a fuerza de razonamiento baja mediante una plantilla de chat especifica (`muse-glimmer-reasoning-effort.jinja`) que incluye la linea "Reasoning strength: low". El turno de sistema fija la instruccion de generar solo la consulta, y el turno de usuario contiene las sentencias `CREATE TABLE` seguidas de la pregunta. La evaluacion se realizo con vLLM 0.32.0 sirviendo el base con el adaptador encima, sin fusion, decodificacion greedy y un maximo de 1.024 tokens nuevos.

## Capacidades

- Generacion de consultas SQLite a partir de una pregunta en ingles y un esquema de base de datos dado (sentencias `CREATE TABLE`).
- Text-to-SQL de una unica consulta por pregunta, en el dominio de bases de datos SQLite pequenas.
- Razonamiento a fuerza baja, controlado por la plantilla de chat; no se entreno ni midio a otras fuerzas.
- Soporte de tool calling y parsers especificos de Muse Glimmer en vLLM (`--enable-auto-tool-choice`, `--tool-call-parser muse_glimmer`, `--reasoning-parser muse_glimmer`), heredado de la configuracion de servicio del base.
- Capacidad conversacional y de generacion de texto heredada del base, aunque no evaluada tras el ajuste.
- Capacidad de vision heredada del base (torre y proyector sin modificar), no evaluada tras el ajuste.
- Multilingue: no; el adaptador declara solo ingles.

## Casos de uso

- Generacion de consultas analiticas sobre esquemas SQLite en herramientas internas: el adaptador recibe el DDL de las tablas y la pregunta del analista y devuelve una consulta ejecutable, con una exactitud de ejecucion medida del 79,98 % en Spider dev.
- Asistente de BI para bases de datos de tamano pequeno y mediano: integrado en un pipeline que extrae el esquema y formula la pregunta, reduce la friccion para usuarios no tecnicos que necesitan consultas SQL correctas sin escribir codigo.
- Evaluacion comparativa de metodos de fine-tuning: al publicar receta, datos y resultados con intervalos de confianza, sirve como referencia reproducible para medir el impacto de un LoRA de rango 64 en text-to-SQL.
- Prototipado rapido en competiciones y benchmarks: su bajo coste de entrenamiento (31 minutos en una B200) permite iterar sobre variantes del dataset y de hiperparametros con ciclos cortos.
- Servicio de inferencia economico con vLLM: al servirse como adaptador sobre un unico despliegue del base (`--enable-lora`), permite atender la tarea SQL compartiendo GPU con otras tareas del mismo modelo.
- Generacion de consultas en pipelines de validacion de datos: el adaptador produce la consulta y un sistema externo la ejecuta en modo lectura para comprobar integridad o extraer metricas, aprovechando que el formato de respuesta es solo la consulta.
- Docencia y formacion en SQL: como generador de consultas de referencia sobre esquemas de ejemplo, con la salvedad de que requiere revision humana por el riesgo de alucinacion.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Preguntas | Base | Semilla 0 (adaptador) | Media de 3 semillas | Delta medio |
|---|---|---|---|---|---|
| Spider dev (20 bases de datos no usadas en entrenamiento), reasoning strength low | 1.034 | 70,79 | 79,98 | 79,33 | +8,54 |

La metrica es exactitud de ejecucion: la consulta generada se ejecuta en modo lectura sobre la base de datos de la pregunta y se considera correcta si sus filas coinciden con las de la consulta de referencia (como multiconjunto, o en orden cuando la consulta de referencia tiene `ORDER BY`). La comparacion semilla 0 frente al base, pareada por pregunta, arroja +9,19 puntos con intervalo de confianza del 95 % de [+6,58, +11,80], con 151 preguntas corregidas y 56 empeoradas. Tanto el base como el modelo ajustado generan una consulta para las 1.034 preguntas, de modo que la mejora reside en la calidad del SQL y no en el formato de respuesta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador pesa 767 MB y se sirve junto al base de 30B sin fusion, por lo que el requisito dominante es el del modelo base completo.
- GPU recomendadas: la medicion se realizo en una NVIDIA B200; para servir el base de 30B en precision completa se requieren aceleradores de gama alta (A100 80 GB, H100, B200).
- Cabe en GPU de consumo: no disponible para el base sin cuantizar; el adaptador por si solo no es desplegable sin el modelo base.
- Opciones de despliegue: vLLM 0.32.0 con `--enable-lora --max-lora-rank 64 --lora-modules spider=muse_adapter --max-model-len 8192`, plantilla de chat `muse-glimmer-reasoning-effort.jinja` y parsers `muse_glimmer`; la model card no documenta otras opciones (llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| muse-glimmer-30b-spider-sql (este) | Adaptador LoRA sobre base de 30B | 8.192 tokens (servicio) | Text-to-SQL SQLite, fuerza de razonamiento baja | Apache-2.0 + Usage Policy | Hugging Face, 0 descargas |
| Muse-Glimmer-30B (base) | 30B | No disponible | Modelo multimodal de proposito general | Apache-2.0 + Usage Policy | Hugging Face |
| Otros adaptadores text-to-SQL de la competicion Halo | No disponible | No disponible | Text-to-SQL sobre distintos bases | No disponible | No disponible |

No se dispone de datos publicados de otros modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a la referencia generica de la competicion.

## Limitaciones y advertencias

- Evaluado unicamente en Spider dev: preguntas en ingles, bases de datos SQLite pequenas y una sola consulta por pregunta; el rendimiento fuera de ese dominio no esta medido.
- Spider dev es publico desde 2018 y el modelo base pudo haberlo visto durante su entrenamiento previo, lo que puede inflar la mejora observada.
- Medido solo a fuerza de razonamiento baja; otras fuerzas, chat general, uso de herramientas, tareas agenticas y entrada de imagen no fueron evaluados tras el entrenamiento.
- Riesgo de alucinacion: el adaptador puede generar SQL sintacticamente valido pero semanticamente incorrecto; la propia metrica de exactitud de ejecucion implica un 20 % de respuestas incorrectas en el conjunto evaluado.
- Restricciones de licencia: aunque el adaptador es Apache-2.0, hereda la Muse Glimmer Usage Policy del base, que debe leerse antes de cualquier uso; el modelo base no esta destinado a menores de 18 anos.
- Los datos de entrenamiento (Spider 1.0 train) estan bajo CC BY-SA 4.0, lo que impone obligaciones de atribucion y comparticion si se redistribuyen derivados del dataset.
- Sin descargas ni likes en el momento de la consulta y sin resultados de benchmarks independientes; la validez de las cifras depende del protocolo del autor.
- El adaptador no es autonomo: requiere el modelo base en la revision exacta `1297fd7d` y la plantilla de chat especifica; sin la linea "Reasoning strength: low" el template solicita razonamiento alto, no entrenado ni medido.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/raunak2007/muse-glimmer-30b-spider-sql
- Dataset de entrenamiento: https://huggingface.co/datasets/raunak2007/muse-glimmer-30b-spider-sql-data
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Repositorio Halo (rama `ft-meta`): https://github.com/raunak2007/halo
- Herramienta Halo (whitecircle): https://github.com/whitecircle/halo
- Receta de entrenamiento: `ft/spider_sql/sft-muse-glimmer-30b-spider-lora.yaml` en la rama `ft-meta` del repositorio de Halo
