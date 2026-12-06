# saimness/pocket-sql-qwen3-1.7b-GGUF

## Resumen

Pocket-SQL es un ajuste fino (fine-tune) del modelo Qwen3-1.7B de Alibaba, especializado en la tarea de text-to-SQL sobre SQLite. Lo desarrolla saimness (Mohdsaimkhan) y su objetivo es convertir preguntas en lenguaje natural en consultas SQL ejecutables, con un enfoque deliberadamente compacto: el entrenamiento se realizo con QLoRA sobre un MacBook Air M2 de 16 GB en 4 horas y 42 minutos. El resultado es un modelo de 1.700 millones de parametros que cabe en hardware de consumo.

La relevancia del modelo reside en su relacion calidad/tamano: con solo 1,7B de parametros alcanza un 57,9% de execution accuracy en el split de validacion de Spider (1.034 preguntas), frente al 47,0% del Qwen3-1.7B base. Ademas, se evalua mediante ejecucion real de las consultas y comparacion de filas, no mediante coincidencia de cadenas, lo que es una metrica mas honesta para text-to-SQL. El modelo se distribuye en formato GGUF (cuantizacion Q6_K), lo que permite su despliegue con llama.cpp u Ollama.

El ajuste se entreno sobre el dataset Spider (Xlangai) mas una base de datos de cricket IPL de 19 temporadas construida a partir de datos ball-by-ball de Cricsheet. La licencia es Apache 2.0, lo que facilita su uso comercial, aunque los datos de entrenamiento tienen sus propias licencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA fusionado |
| Parametros totales | 1,7 mil millones (1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (n_ctx usado en el ejemplo de llama.cpp) |
| Tipos de cuantizacion | Q6_K (recomendada, 1,3 GB), Q8_0; base entrenada en 4-bit MLX |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); adaptador original en MLX |
| Parametros entrenables (LoRA) | 9,96 millones (rank 16, ultimas 16 capas) |
| Tamano del fichero Q6_K | 1,3 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only con atencion causal estandar. El ajuste se realizo con QLoRA usando mlx-lm sobre la version `mlx-community/Qwen3-1.7B-4bit`. El adaptador LoRA tiene rango 16 y se aplica sobre las ultimas 16 capas (todas las proyecciones de atencion y MLP), con 9,96 millones de parametros entrenables. El schedule fue de 500 actualizaciones con batch 8, learning rate coseno desde 2e-4 y enmascaramiento de los tokens del prompt.

Los datos de entrenamiento consisten en 3.000 ejemplos de Spider mas 1.000 ejemplos de la base de datos IPL, todos verificados por ejecucion. Un detalle tecnico destacable: el adaptador se fusiono en los pesos de 4 bits dequantizados sobre los que se entreno, no en el modelo base de precision completa. Segun el autor, fusionar en el base full-precision degradaba la accuracy en IPL de 45,6% a 35,4%. La conversion final a GGUF se hizo con llama.cpp. El modelo usa el formato de chat de Qwen3 con el modo thinking desactivado (etiquetas think vacias), y fue entrenado exactamente con ese formato, por lo que otros prompts rinden peor.

## Capacidades

- Generacion de consultas SQLite a partir de preguntas en lenguaje natural y un esquema de base de datos.
- Comprension de esquemas con claves foraneas expresadas como `->` en una linea por tabla.
- Razonamiento de schema linking (asociacion de columnas y tablas), aunque con limitaciones (ver seccion de limitaciones).
- Salida de una unica consulta SQL, sin texto adicional, segun el formato de entrenamiento.
- Soporte de modo thinking de Qwen3 (desactivado en el entrenamiento, etiquetas think vacias).
- Capacidad multilingue limitada al ingles (unico idioma declarado).
- No se declara soporte de tool calling, function calling ni agentes multi-paso.
- No se declara soporte de vision ni audio.

## Casos de uso

- Consultas ad-hoc sobre bases de datos SQLite: un analista escribe una pregunta en ingles y el modelo genera la consulta SQL que se ejecuta directamente contra la base de datos, gracias a su entrenamiento especifico en el dialecto SQLite.
- Asistentes de BI embebidos: al ocupar solo 1,3 GB en Q6_K, puede integrarse en herramientas de escritorio o plugins que traduzcan preguntas de negocio a SQL sin depender de la nube.
- Analisis de datos deportivos (cricket/IPL): el ajuste incluye 1.000 ejemplos de una base IPL de 19 temporadas, por lo que es adecuado para consultas sobre estadisticas de partidos, jugadores y temporadas en ese dominio.
- Prototipado rapido de pipelines text-to-SQL: sirve como baseline ligero para validar un producto antes de invertir en modelos mayores, con una metrica de execution accuracy ya medida (57,9% en Spider dev).
- Educacion y formacion en SQL: puede generar consultas de ejemplo a partir de preguntas, util en entornos docentes donde el coste de inferencia debe ser minimo.
- Despliegue en dispositivos con recursos limitados: al ejecutarse con llama.cpp en CPU o GPU de consumo, permite inferencia local en portatiles sin GPU dedicada para tareas de traduccion a SQL.
- Automatizacion de informes internos: integrado en scripts que reciben preguntas de usuarios y devuelven resultados de consultas sobre bases SQLite de pequeno y medio tamano.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (execution accuracy, comparando filas tras ejecutar el SQL):

| Benchmark | Qwen3-1.7B base | Pocket-SQL (MLX, 4-bit + adaptador) | Qwen2.5-Coder-7B |
|---|---|---|---|
| Spider dev, 1.034 preguntas | 47,0% | 57,9% | no disponible |
| Spider dev, mismas 200 preguntas | 42,0% | 55,0% | 73,0% |
| IPL test, 79 preguntas escritas a mano | 5,1% | 45,6% | 31,6% |

Resultados de la version GGUF re-evaluados con el codigo de la demo:

| Cuantizacion | IPL (79 preguntas) | Spider (200 preguntas) |
|---|---|---|
| Q6_K | 45,6% | 53,0% |
| Q8_0 | 46,8% | 53,5% |

Nota: los resultados de la model card estan marcados como no verificados (`verified: false`) y proceden del propio autor.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB para Q6_K y algo mas para Q8_0; en la practica cabe en cualquier GPU con 4 GB o mas.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU, cualquier RTX 3060/4060 o superior es mas que suficiente. A100/H100 no son necesarios.
- Cabe en GPU de consumo: si, en todas las GPU modernas con 4 GB o mas de VRAM; tambien en Apple Silicon (se entreno en un M2 de 16 GB).
- Opciones de despliegue: llama.cpp (ejemplo oficial con `llama_cpp.Llama`), Ollama, y cualquier runtime compatible con GGUF. El adaptador original requiere mlx-lm.
- Latencia y throughput: no disponible (no se publican datos de latencia ni tokens por segundo).
- Parametros de inferencia del ejemplo oficial: `n_ctx=4096`, `max_tokens=320`, `temperature=0.0`, stop en `<|im_end|>`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Spider dev (200 preguntas) | Licencia | Formato |
|---|---|---|---|---|---|
| Pocket-SQL (Qwen3-1.7B + LoRA) | 1,7B | 4.096 | 55,0% (MLX) / 53,0% (Q6_K) | Apache 2.0 | GGUF, MLX |
| Qwen3-1.7B base | 1,7B | no disponible | 42,0% | Apache 2.0 | safetensors, GGUF |
| Qwen2.5-Coder-7B | 7B | no disponible | 73,0% | no disponible | safetensors, GGUF |

El modelo ofrece una mejora clara sobre su base con un coste de recursos minimo. Frente a Qwen2.5-Coder-7B, que es mas preciso en Spider, Pocket-SQL gana en el dominio IPL (45,6% frente a 31,6%) y en requisitos de hardware (1,3 GB frente a varios GB). La eleccion depende del dominio y del presupuesto de computo.

## Limitaciones y advertencias

- Tipos de pregunta nuevos: en tipos de pregunta distintos a los del entrenamiento acierta aproximadamente 1 de cada 5 (IPL "new types": 20,5%).
- Schema linking: cerca de 1 de cada 5 respuestas de Spider fallan al ejecutarse, casi siempre porque nombran una columna de la tabla equivocada.
- Formato de prompt estricto: fue entrenado con un formato concreto (chat Qwen3, thinking desactivado, esquema con `->`); otros prompts rinden peor.
- Idioma: solo ingles; no se declara soporte de otros idiomas.
- Contexto limitado: 4.096 tokens en el ejemplo oficial, lo que restringe esquemas de base de datos grandes.
- Ejecucion segura: el autor recomienda ejecutar siempre el SQL generado en modo solo lectura y con timeout, ya que el modelo puede generar consultas peligrosas o invalidas.
- Resultados no verificados: los benchmarks proceden del autor y estan marcados como `verified: false`.
- Licencias de datos: Spider es CC BY-SA 4.0 y los datos IPL de Cricsheet usan Open Data Commons Attribution License 1.0; conviene revisar su compatibilidad con el uso comercial previsto.
- Sin soporte declarado de tool calling ni agentes multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saimness/pocket-sql-qwen3-1.7b-GGUF
- Demo Space: https://huggingface.co/spaces/saimness/pocket-sql
- Codigo, pipeline de datos y predicciones: https://github.com/Mohdsaimkhan/pocket-sql
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Base 4-bit MLX usada en entrenamiento: https://huggingface.co/mlx-community/Qwen3-1.7B-4bit
- Dataset Spider: https://yale-lily.github.io/spider
- Datos IPL (Cricsheet): https://cricsheet.org
