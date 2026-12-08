# Vakamalla123-Anitha/oracle19c-nl2sql-granite-4.1-3b-gguf

## Resumen

oracle19c-nl2sql-granite-4.1-3b-gguf es un modelo de generacion de SQL para Oracle 19c obtenido mediante fine-tuning QLoRA sobre el modelo base ibm-granite/granite-4.1-3b de IBM y posterior fusion del adaptador y conversion a formato GGUF con cuantizacion Q4_K_M. Lo publica el usuario Vakamalla123-Anitha en Hugging Face bajo licencia Apache 2.0, con un unico archivo de aproximadamente 1,95 GB pensado para ejecutarse en llama.cpp y aplicaciones compatibles como LM Studio.

El modelo resuelve la tarea de traduccion de lenguaje natural a SQL (NL2SQL) especificamente para el dialecto y el esquema de Oracle 19c, un nicho poco cubierto por los modelos generalistas, que suelen generar SQL ANSI o de PostgreSQL. Con 3.402.836.480 parametros (3,4 B) y un repositorio de 2,1 GB, esta disenado para despliegues locales en hardware de consumo, lo que resulta relevante para equipos que necesitan automatizar consultas sobre bases de datos Oracle sin enviar esquemas ni datos a servicios en la nube.

La ficha se basa exclusivamente en la informacion publicada en la model card y en los metadatos de Hugging Face. El autor no documenta el dataset de entrenamiento, los idiomas soportados ni resultados de evaluacion, por lo que esos apartados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de ibm-granite/granite-4.1-3b); detalles no disponibles en la informacion proporcionada |
| Parametros totales | 3.402.836.480 (3,4 B) |
| Parametros activos | no aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion publicada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo granite-4.1-3b-oracle19c-nl2sql-Q4_K_M.gguf, ~1,95 GB) |

## Arquitectura y entrenamiento

El modelo parte de ibm-granite/granite-4.1-3b, un transformer decoder-only de 3,4 B parametros, y se especializa mediante un adaptador QLoRA entrenado para generar SQL de Oracle 19c. El proceso descrito en la model card consiste en fusionar el adaptador con el modelo base y convertir el resultado a GGUF con cuantizacion Q4_K_M. El adaptador original esta publicado por separado en el repositorio oracle19c-nl2sql-granite-4.1-3b-lora.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, el esquema de Oracle utilizado como referencia, ni si se aplicaron tecnicas de alineacion adicionales como RLHF o DPO. Tampoco se detallan innovaciones de inferencia (decodificacion especulativa, atencion lineal u otras). La unica informacion tecnica verificable es el pipeline de creacion: QLoRA sobre el base, fusion de pesos y cuantizacion Q4_K_M.

## Capacidades

- Generacion de consultas SQL para Oracle 19c a partir de peticiones en lenguaje natural.
- Traduccion de intenciones de negocio a sentencias SELECT, JOIN, agregaciones y filtros propios del dialecto Oracle.
- Ejecucion local mediante llama.cpp y aplicaciones compatibles (LM Studio, entre otras).
- Generacion de texto conversacional heredada del modelo base Granite 4.1 3B.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: no documentadas; la model card esta redactada en ingles y no declara idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Asistente de consultas para analistas de negocio: el modelo traduce preguntas en lenguaje natural a SQL de Oracle 19c, de modo que analistas sin conocimiento profundo del esquema puedan obtener datos sin escribir consultas manualmente.
- Generacion de informes automatizados: integrado en un pipeline que recibe una pregunta y devuelve la consulta SQL, se puede encadenar con un ejecutor y un generador de resumenes para producir informes periodicos sobre una base Oracle.
- Herramienta interna de autoservicio de datos: desplegado en local con llama.cpp, permite a los equipos consultar bases Oracle sin exponer el esquema ni los datos a APIs externas, algo relevante en entornos con requisitos de confidencialidad.
- Aceleracion del desarrollo de ETL y scripts: el modelo puede proponer consultas de extraccion y transformacion que el ingeniero revisa y ajusta, reduciendo el tiempo de escritura de SQL repetitivo contra Oracle 19c.
- Soporte a la migracion de consultas: util para reescribir logica de negocio expresada en lenguaje natural o en pseudocodigo a SQL valido de Oracle, especialmente en proyectos de modernizacion de sistemas legacy.
- Formacion y documentacion tecnica: sirve como ejemplo practico de fine-tuning QLoRA sobre un modelo pequeno para una tarea de dominio, y puede usarse en entornos de aprendizaje para mostrar la generacion de SQL especifico de un motor.
- Prototipado rapido en equipos con hardware limitado: al ocupar aproximadamente 1,95 GB en Q4_K_M, se puede ejecutar en portatiles y estaciones de trabajo sin GPU dedicada de gama alta, lo que facilita pruebas de concepto antes de invertir en infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 a 3 GB con la cuantizacion Q4_K_M publicada (archivo de ~1,95 GB mas overhead de contexto y cache KV).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060); en GPUs de gama alta como RTX 4090, A100 o H100 el modelo ocupa una fraccion minima de la memoria y el cuello de botella pasa a ser el resto del pipeline.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas; tambien puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp, LM Studio y cualquier runtime compatible con GGUF; no se documenta soporte para vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| oracle19c-nl2sql-granite-4.1-3b-gguf | 3,4 B | no disponible | GGUF Q4_K_M | Apache 2.0 | NL2SQL para Oracle 19c |
| ibm-granite/granite-4.1-3b (base) | 3,4 B | no disponible | safetensors y otros | Apache 2.0 | Proposito general, sin especializacion en Oracle |
| Adaptador oracle19c-nl2sql-granite-4.1-3b-lora | 3,4 B (base + adaptador) | no disponible | adaptador LoRA | Apache 2.0 | Misma tarea, requiere cargar el base por separado |

No se dispone de datos de benchmarks que permitan comparar el rendimiento en NL2SQL frente a alternativas especializadas; la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- El autor advierte explicitamente que las consultas SQL generadas deben revisarse contra el esquema y los permisos de la base de datos antes de usarse en produccion.
- Riesgo de alucinacion: al ser un modelo de 3,4 B especializado mediante fine-tuning, puede inventar tablas, columnas o funciones que no existen en el esquema real de Oracle 19c.
- El modelo esta entrenado para el dialecto de Oracle 19c; su uso con otros motores (PostgreSQL, MySQL, SQL Server) no esta soportado y probablemente produzca SQL incorrecto.
- No se documentan sesgos conocidos, idiomas soportados ni el dataset de entrenamiento, lo que dificulta evaluar su robustez y cobertura.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo fusionado en precision completa; no se han publicado comparativas entre ambas versiones.
- Solo se publica una cuantizacion; no hay variantes Q5, Q8 ni de mayor precision en el repositorio.
- El modelo tiene un unico like y 127 descargas en el momento de la consulta, por lo que carece de validacion comunitaria amplia.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar el cumplimiento de la licencia del modelo base y de los datos con los que se entreno el adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vakamalla123-Anitha/oracle19c-nl2sql-granite-4.1-3b-gguf
- Adaptador QLoRA: https://huggingface.co/Vakamalla123-Anitha/oracle19c-nl2sql-granite-4.1-3b-lora
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b
