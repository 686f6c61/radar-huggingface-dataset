# saimness/pocket-sql-qwen3-1.7b-GGUF

## Resumen

Pocket-SQL es un ajuste fino del modelo Qwen3-1.7B especializado en la traduccion de lenguaje natural a consultas SQL para SQLite. Lo desarrolla el usuario independiente saimness y se distribuye en formato GGUF, pensado para ejecutarse en hardware modesto, incluido un navegador mediante WebGPU. El modelo parte de la base Qwen3-1.7B (1.720.574.976 parametros) y se ha entrenado con QLoRA mediante mlx-lm en un MacBook Air M2 de 16 GB en 4 horas y 42 minutos.

El problema que aborda es el text-to-SQL de bajo coste: convertir preguntas en castellano o ingles sobre un esquema de base de datos en una consulta SQL ejecutable. Se evalua por execution accuracy, es decir, ejecutando la consulta generada y comparando las filas devueltas, no por similitud textual. El ajuste se realizo sobre el benchmark Spider (xlangai/spider) mas una base de datos de cricket de la IPL construida a partir de datos ball-by-ball de 19 temporadas.

Es relevante por su perfil de despliegue: un modelo de 1,7B cuantizado a Q6_K ocupa 1,3 GB, cabe en un portatil o incluso en el navegador, y mejora de forma clara a su base (47,0% a 57,9% en Spider dev completo). La licencia Apache 2.0 del modelo base facilita el uso comercial, aunque el modelo solo declara soporte para ingles en su model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA fusionado |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso emplea n_ctx=4096 |
| Tipos de cuantizacion | Q6_K (publicado); Q8_0 probado pero no subido; base entrenada en 4 bits |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien adaptador MLX en el origen del entrenamiento) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3 con 1,7B parametros, ajustado mediante QLoRA sobre `mlx-community/Qwen3-1.7B-4bit`. El adaptador tiene rango 16 y se aplica sobre las ultimas 16 capas (todas las proyecciones de atencion y MLP), con 9,96 millones de parametros entrenables. El entrenamiento consistio en 500 actualizaciones con batch 8, learning rate coseno desde 2e-4 y enmascaramiento de los tokens del prompt.

Los datos de entrenamiento suman 4.000 ejemplos verificados por ejecucion: 3.000 de Spider y 1.000 de una base de datos de cricket de la IPL. Un detalle tecnico relevante es el proceso de exportacion: el adaptador se fusiono con los pesos de 4 bits desquantizados contra los que se entreno, no con la base en precision completa. Segun el autor, fusionar con la base completa hacia perder precision en la IPL (de 45,6% a 35,4%). La conversion final a GGUF se hizo con llama.cpp. El prompt de entrenamiento usa el formato chat de Qwen3 con el modo de razonamiento desactivado (etiquetas think vacias).

## Capacidades

- Generacion de consultas SQLite a partir de preguntas en lenguaje natural y un esquema de base de datos.
- Formato de esquema especifico: una linea por tabla, con claves foraneas escritas como `->`.
- Salida restringida a una unica consulta SQL, sin explicaciones adicionales.
- Razonamiento interno desactivado: el modelo fue entrenado con el bloque think vacio, por lo que no emite cadenas de razonamiento.
- Especializacion en dominios concretos: esquemas de Spider y datos de cricket de la IPL.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio.
- Capacidad multilingue limitada: solo se declara ingles.

## Casos de uso

- Consultas analiticas sobre bases SQLite internas: el modelo traduce preguntas de negocio a SQL ejecutable contra un esquema dado, adecuado para paneles de datos ligeros donde no se justifica un modelo mayor.
- Asistente de BI embebido en aplicaciones de escritorio: con 1,3 GB en Q6_K puede integrarse en una app local que consulte una base de datos sin enviar datos a la nube.
- Demo en navegador con WebGPU: los pesos divididos en tres fragmentos de 512 MB permiten ejecucion cliente-side mediante wllama, util para demos publicas o herramientas sin backend.
- Generacion de consultas para dominios deportivos: el ajuste con datos de cricket de la IPL permite responder preguntas estadisticas sobre partidos y jugadores con una precision notablemente superior a la base (45,6% frente a 5,1%).
- Formacion y prototipado: su tamano y coste de entrenamiento (menos de 5 horas en un portatil) lo hacen util como ejemplo reproducible de QLoRA para text-to-SQL.
- Automatizacion de informes: generar SQL de solo lectura para extraer metricas de forma programatica, siempre con ejecucion en modo read-only y timeout.

## Benchmarks y rendimiento

Resultados declarados por el autor (execution accuracy, comparando filas devueltas):

| Evaluacion | Qwen3-1.7B base | Pocket-SQL | Qwen2.5-Coder-7B |
|---|---|---|---|
| Spider dev, 1.034 preguntas (adaptador MLX) | 47,0% | 57,9% | no disponible |
| Spider dev, mismas 200 preguntas (adaptador MLX) | 42,0% | 55,0% | 73,0% |
| IPL test, 79 preguntas escritas a mano (adaptador MLX) | 5,1% | 45,6% | 31,6% |
| Spider dev, 200 preguntas (GGUF Q6_K) | no disponible | 53,0% | no disponible |
| IPL test (GGUF Q6_K) | no disponible | 45,6% | no disponible |
| Spider dev, 200 preguntas (GGUF Q8_0, no subido) | no disponible | 53,5% | no disponible |
| IPL test (GGUF Q8_0, no subido) | no disponible | 46,8% | no disponible |

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,3 GB para el fichero Q6_K, mas el espacio de contexto y cache KV (con n_ctx=4096 el consumo total ronda 2 GB).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM; tambien funciona en CPU. Entrenado y evaluado originalmente en un MacBook Air M2 de 16 GB.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta moderna; tambien en navegador via WebGPU con los fragmentos de 512 MB.
- Opciones de despliegue: llama.cpp (ejemplo oficial con `llama_cpp.Llama.from_pretrained`), wllama para navegador, y cualquier runtime compatible con GGUF. No se documenta soporte especifico de vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Spider dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pocket-SQL (Qwen3-1.7B + LoRA) | 1,7B | no disponible (ejemplo a 4096) | 57,9% (1.034 preguntas) | Apache 2.0 | GGUF en Hugging Face |
| Qwen3-1.7B base | 1,7B | no disponible | 47,0% (1.034 preguntas) | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-7B | 7B | no disponible | 73,0% (200 preguntas) | no disponible en la informacion | Hugging Face |

La comparacion con Qwen2.5-Coder-7B no es directa: se mide sobre 200 preguntas y no sobre el conjunto completo, y el modelo es cuatro veces mayor. Pocket-SQL ofrece un equilibrio distinto: menor precision absoluta pero con un coste de inferencia y despliegue muy inferior.

## Limitaciones y advertencias

- Tipos de pregunta nuevos: en categorias distintas a las del entrenamiento acierta aproximadamente 1 de cada 5 (20,5% en tipos nuevos de IPL).
- Schema linking: cerca de 1 de cada 5 respuestas en Spider falla al ejecutarse, casi siempre por referirse a una columna de la tabla equivocada.
- Seguridad en ejecucion: debe ejecutarse el SQL generado en modo read-only y con timeout; el modelo puede producir consultas destructivas o costosas.
- Formato de prompt rigido: fue entrenado con un formato exacto (chat Qwen3, etiquetas think vacias, esquema con `->`); otros prompts obtienen peores resultados.
- Idioma: solo se declara ingles; no hay evidencia de rendimiento en castellano.
- Sesgos: no documentados en la informacion disponible.
- Riesgo de alucinacion: alto en esquemas no vistos, especialmente en nombres de columnas y tablas.
- Licencia: Apache 2.0 para el modelo; los datos de Spider (CC BY-SA 4.0) y de Cricsheet (ODC Attribution 1.0) imponen sus propias condiciones de atribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saimness/pocket-sql-qwen3-1.7b-GGUF
- Demo en Spaces: https://huggingface.co/spaces/saimness/pocket-sql
- Codigo, pipeline de datos y predicciones: https://github.com/Mohdsaimkhan/pocket-sql
- Benchmark Spider: https://yale-lily.github.io/spider
- Datos de cricket (Cricsheet): https://cricsheet.org
- wllama (ejecucion en navegador): https://github.com/ngxson/wllama
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
