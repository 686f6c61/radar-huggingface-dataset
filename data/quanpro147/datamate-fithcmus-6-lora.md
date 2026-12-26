# quanpro147/datamate-fithcmus-6-lora

## Resumen

DataMate LoRA adapters (team FITHCMUS-6, Zalo AI Challenge 2026) es un repositorio de adaptadores LoRA publicados por el usuario quanpro147 para un agente offline que responde preguntas en vietnamita sobre tablas de negocio. El paquete contiene dos adaptadores PEFT: uno sobre Qwen/Qwen3.5-9B que interpreta la intencion de la pregunta y escribe y repara codigo, y otro sobre Qwen/Qwen3.5-4B que puntua respuestas candidatas en las preguntas en las que el agente se abstuvo, con un umbral de 0,95.

Los adaptadores se entrenaron con rango r=16 y alpha=32 sobre datos derivados del conjunto de entrenamiento de la competicion, que no se distribuye. El repositorio pesa 0,3 GB y se publica bajo licencia Apache 2.0. Es relevante ahora como ejemplo de adaptacion parametrizada eficiente orientada a table question answering en un idioma de bajos recursos como el vietnamita, aunque su alcance es muy especifico: no son adaptadores de chat general y dependen del pipeline y los prompts del repositorio asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelos base transformer Qwen3.5 |
| Parametros totales | No disponible (adaptadores LoRA con r=16, alpha=32; tamano de repo 0,3 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El repositorio contiene dos adaptadores LoRA de PEFT. El primero, en `round4/checkpoint-0414`, se monta sobre Qwen/Qwen3.5-9B (revision `c202236235762e1c871ad0ccb60c8ee5ba337b9a`) y se encarga de leer la intencion de la pregunta, escribir codigo y repararlo. El segundo, en `verifier/adapter_final`, se monta sobre Qwen/Qwen3.5-4B (revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`) y puntua respuestas candidatas de las preguntas en las que el agente se abstuvo, aplicando un umbral de 0,95. Ambos usan r=16 y alpha=32.

El entrenamiento se realizo sobre datos derivados del conjunto de entrenamiento proporcionado por la competicion Zalo AI Challenge 2026, que no se incluye en el repositorio. El autor indica que no se utilizo ninguna pregunta de los conjuntos de test publico o privado para entrenar los adaptadores. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Los adaptadores esperan los prompts y el pipeline del repositorio de GitHub asociado y no funcionan como adaptadores de chat general.

## Capacidades

- Table question answering en vietnamita sobre tablas de negocio.
- Interpretacion de la intencion de la pregunta y generacion de codigo para responderla.
- Reparacion de codigo cuando la ejecucion falla.
- Puntuacion de respuestas candidatas mediante el adaptador verificador (umbral 0,95).
- Operacion offline como parte de un agente y pipeline especificos del repositorio.
- Funcionamiento como adaptadores PEFT montados sobre Qwen3.5-9B y Qwen3.5-4B.
- Soporte de tool calling, agentes multi-paso, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de informes financieros en vietnamita: el adaptador de 9B interpreta la intencion de la pregunta, genera codigo que consulta la tabla y lo repara si falla, lo que permite responder preguntas agregadas sobre ventas, costes o inventarios sin reentrenar el modelo base.
- Verificacion de respuestas en pipelines de QA tabular: el adaptador sobre Qwen3.5-4B puntua respuestas candidatas en las preguntas donde el agente principal se abstiene, con un umbral de 0,95 que filtra respuestas de baja confianza.
- Evaluacion academica y participacion en competiciones: sirve como referencia reproducible para equipos que abordan el Zalo AI Challenge 2026, ya que el repositorio incluye comandos de entrenamiento y resultados.
- Prototipado de agentes offline para empresas: al no requerir conexion a servicios externos, el pipeline puede desplegarse en entornos con restricciones de conectividad para consultar tablas internas.
- Investigacion sobre LoRA en idiomas de bajos recursos: los adaptadores con r=16 y alpha=32 sobre Qwen3.5 permiten estudiar la adaptacion eficiente de modelos base a tareas tabulares en vietnamita con un coste de almacenamiento de 0,3 GB.
- Integracion en herramientas de business intelligence: el adaptador genera y repara codigo de consulta, por lo que puede conectarse a motores de ejecucion de codigo sobre ficheros CSV o bases de datos para responder preguntas en lenguaje natural.
- Auditoria de calidad de respuestas: el verificador con umbral 0,95 puede usarse como filtro adicional en sistemas de QA existentes para descartar respuestas dudosas antes de mostrarlas al usuario.

## Benchmarks y rendimiento

| Conjunto | Metrica | Valor |
|---|---|---|
| Test publico (1.000 preguntas) | PA = (correct - wrong) / N, pipeline completo con ambos adaptadores | 0,642 |
| Test privado | PA (mejor resultado) | -0,026 |

El autor senala que el pipeline obtuvo una puntuacion por debajo de cero en el test privado (mejor -0,026), por lo que no generaliza bien a nuevos tipos de negocio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Los adaptadores pesan 0,3 GB en total, pero el requisito real depende de los modelos base Qwen3.5-9B y Qwen3.5-4B sobre los que se montan.
- GPU recomendadas: no disponible. Al montar sobre modelos de 9B y 4B, se necesitarian GPUs con VRAM suficiente para esos modelos base en la precision elegida, pero el autor no publica requisitos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: descarga con `hf download quanpro147/datamate-fithcmus-6-lora --local-dir weights` y carga mediante PEFT siguiendo los comandos de merge del repositorio de GitHub. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| quanpro147/datamate-fithcmus-6-lora | LoRA r=16 sobre Qwen3.5-9B y Qwen3.5-4B | No disponible | Table question answering en vietnamita, offline | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la informacion proporcionada modelos comparables de la misma categoria.

## Limitaciones y advertencias

- No son adaptadores de chat general: esperan los prompts y el pipeline exactos del repositorio `zalo-aic-datamate`.
- El pipeline obtuvo una puntuacion por debajo de cero en el test privado (mejor -0,026), lo que indica una generalizacion deficiente a nuevos tipos de negocio.
- El adaptador verificador guarda en `adapter_config.json` la ruta de entrenamiento `/content/qwen35_4b` como nombre del modelo base; es necesario pasar explicitamente Qwen/Qwen3.5-4B al cargarlo.
- El modelo base declarado en los metadatos y en la model card incluye tanto Qwen/Qwen3.5-9B como Qwen/Qwen3.5-4B, con revisiones concretas que deben respetarse.
- Los datos de entrenamiento derivan del conjunto de la competicion y no se distribuyen, lo que limita la reproducibilidad completa.
- El alcance linguistico se limita al vietnamita y a preguntas sobre tablas de negocio.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia de los modelos base Qwen3.5 obliga a revisar tambien sus condiciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/quanpro147/datamate-fithcmus-6-lora
- Repositorio de codigo, comandos de entrenamiento y resultados: https://github.com/quanpro147/zalo-aic-datamate
