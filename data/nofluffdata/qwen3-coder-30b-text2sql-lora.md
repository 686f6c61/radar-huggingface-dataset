# nofluffdata/qwen3-coder-30b-text2sql-lora

## Resumen

`nofluffdata/qwen3-coder-30b-text2sql-lora` es un adaptador LoRA publicado por el autor nofluffdata que especializa al modelo base `Qwen/Qwen3-Coder-30B-A3B-Instruct` en la tarea de text-to-SQL: traducir preguntas en lenguaje natural a consultas SQL ejecutables sobre bases de datos SQLite con multiples tablas. El repositorio contiene unicamente los pesos del adaptador (PEFT), no un modelo completo, y ocupa 0,1 GB.

El adaptador se entrena con pares verificados por ejecucion: solo se conservan las consultas candidatas que se ejecutaron con exito y devolvieron el resultado esperado para su pregunta. Esta verificacion ejecucional reduce el ruido tipico de datasets sinteticos de generacion de codigo SQL.

Es relevante para equipos que ya despliegan el modelo base y quieren anadir capacidad de generacion de SQL sin reentrenar un modelo completo, aprovechando la arquitectura MoE de Qwen3-Coder-30B-A3B (30B parametros totales, 3B activos). El repositorio es muy reciente (creado el 25 de diciembre de 2026), con 0 descargas y 0 likes, y la propia model card lo restringe a uso de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen3-Coder-30B-A3B-Instruct (MoE del modelo base) |
| Parametros totales | No disponible para el adaptador; modelo base: 30B (etiqueta A3B) |
| Parametros activos | Modelo base: aproximadamente 3B (MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; no se especifica) |
| Tipos de cuantizacion | No disponible (el adaptador se carga en bfloat16 segun el ejemplo de uso) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo PEFT; pesos en la subcarpeta `best_adapter/`) |

Detalles del adaptador LoRA: metodo LoRA con PEFT 0.22.0, rango 16, alpha 32, dropout 0,05, modulos objetivo `q_proj`, `k_proj`, `v_proj` y `o_proj`, tarea CAUSAL_LM.

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 y alpha 32 aplicado sobre las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) del modelo base Qwen3-Coder-30B-A3B-Instruct. Al tratarse de un adaptador PEFT, la arquitectura efectiva en inferencia es la del modelo base (según la nomenclatura del repositorio, un modelo Mixture of Experts con 30B parametros totales y aproximadamente 3B activos), con los pesos LoRA sumados a las proyecciones de atencion durante el forward pass.

El entrenamiento se realizo sobre pares pregunta-SQL verificados mediante ejecucion: una consulta candidata se mantenia solo si se ejecutaba correctamente y devolvia el resultado verificado para su pregunta. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco hay datos sobre innovaciones tecnicas adicionales mas alla de la verificacion ejecucional de los datos.

## Capacidades

- Generacion de consultas SQL a partir de preguntas en lenguaje natural y un esquema de base de datos (sentencias `CREATE TABLE` o descripcion equivalente) como prompt.
- Especializacion en bases de datos SQLite con multiples tablas.
- Generacion de codigo SQL verificado por ejecucion durante el entrenamiento, lo que reduce sintaxis invalida.
- Soporte de tool calling / function calling: no disponible de forma especifica en el adaptador (heredado del modelo base, no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma especifica en el adaptador.
- Capacidades multilingues: no disponibles.
- Capacidad especial: el prompt requiere incluir el esquema de la base de datos; la respuesta es una consulta SQL.

## Casos de uso

- Asistentes de analitica self-service: el modelo recibe el esquema de una base SQLite (por ejemplo, tablas de ventas, clientes y pedidos) y la pregunta del usuario en lenguaje natural, y devuelve la consulta SQL que un panel de BI puede ejecutar para obtener el resultado.
- Generacion de consultas en pipelines de datos internos: integrado en un servicio que recibe el esquema de la base y la peticion del analista, el adaptador produce SQL que se ejecuta contra una copia de los datos y se valida antes de exponer el resultado.
- Educacion y documentacion de bases de datos: generar ejemplos de consultas SQL a partir de preguntas frecuentes sobre un esquema, util para tutoriales o documentacion interactiva.
- Prototipado de agentes conversacionales sobre bases de datos: el adaptador actua como componente de traduccion NL-SQL dentro de un agente que, tras generar la consulta, la ejecuta en sandbox y resume el resultado.
- Migracion de consultas entre sistemas de analitica: partiendo de preguntas de negocio documentadas y el esquema destino, generar consultas SQL iniciales que luego se revisan y ajustan.
- Evaluacion comparativa de modelos text-to-SQL: servir como punto de comparacion frente al modelo base sin adaptar o a otros adaptadores, usando el mismo esquema y conjunto de preguntas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion del adaptador; depende del modelo base Qwen3-Coder-30B-A3B-Instruct (30B parametros totales, aproximadamente 3B activos) y de la cuantizacion elegida. El adaptador en si ocupa 0,1 GB en disco.
- GPU recomendadas: no disponible. La carga segun el ejemplo de uso emplea `torch_dtype="bfloat16"` y `device_map="auto"`, lo que sugiere GPUs con suficiente VRAM para el modelo base en bfloat16.
- Si cabe en consumer GPU: no disponible.
- Opciones de despliegue: carga con `transformers` + `peft` (`PeftModel.from_pretrained`); no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nofluffdata/qwen3-coder-30b-text2sql-lora | Adaptador LoRA sobre Qwen3-Coder-30B-A3B-Instruct | Base 30B (aprox. 3B activos) | No disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-Coder-30B-A3B-Instruct | Modelo base MoE | 30B (aprox. 3B activos) | No disponible | No disponible en la informacion | Hugging Face |
| Otros modelos text-to-SQL | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La model card indica que el adaptador esta destinado a uso de investigacion.
- Esta ajustado al dialecto SQLite; otros dialectos (PostgreSQL, MySQL, BigQuery, etc.) pueden requerir post-procesado.
- Las consultas generadas pueden ser incorrectas o ineficientes; la model card advierte explicitamente de ejecutarlas solo contra copias de los datos y nunca directamente sobre bases de datos de produccion.
- El prompt debe incluir el esquema de la base de datos (sentencias `CREATE TABLE` o descripcion equivalente); sin esquema, el modelo no puede generar SQL fiable.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no cuantificado; la model card solo advierte de posibles errores en la SQL generada.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: Apache 2.0; no se documentan restricciones comerciales adicionales, pero la propia model card limita el uso a investigacion.
- Metadatos incompletos: 0 descargas y 0 likes en el momento de la consulta; sin benchmarks publicados ni detalle del dataset de entrenamiento, por lo que la calidad del adaptador no esta validada externamente.
- Requiere cargar el modelo base completo de 30B parametros, por lo que el coste de despliegue no depende del tamano del adaptador (0,1 GB) sino del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nofluffdata/qwen3-coder-30b-text2sql-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
