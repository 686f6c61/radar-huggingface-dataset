# oytunistrator/olang-language-model

## Resumen

O Language Programming Model es un modelo de lenguaje afinado por el usuario oytunistrator para generar codigo del denominado O Language (Olang), un lenguaje de programacion propio cuyo runtime y documentacion se alojan en onix-project.com. Su funcion principal es traducir peticiones en lenguaje natural a programas ejecutables con extension `.ola`, ademas de explicar, depurar y mejorar codigo existente, y responder dudas de sintaxis apoyandose en un indice RAG construido sobre la documentacion oficial del lenguaje.

El modelo parte de una arquitectura transformer decoder-only con 1.543.714.304 parametros totales (aproximadamente 1,54 mil millones), segun los pesos en safetensors del repositorio. Se distribuye tanto en formato transformers como en GGUF para su uso con llama.cpp, y declara soporte para turco e ingles. La licencia es MIT, lo que permite uso comercial sin restricciones de atribucion mas alla de la propia licencia.

Su relevancia es acotada pero especifica: no compite en capacidades generales con modelos de gran tamano, sino que cubre un nicho muy concreto de generacion de codigo para un lenguaje de dominio especifico con soporte de tool calling a traves de una capa de agente (validacion, ejecucion y escritura de artefactos). Es un ejemplo de modelo pequeno especializado mediante RAG y herramientas externas en lugar de conocimiento parametrico masivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (no se detalla la variante exacta) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye GGUF, sin detallar niveles) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna mas alla de la libreria transformers, ni el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Por el recuento de parametros (1,54 mil millones) y el tamano del repositorio (18,7 GB, coherente con pesos en precision alta mas una copia GGUF), se trata de un modelo de escala pequena-media, probablemente derivado de una base existente y afinado para la tarea de generacion de codigo Olang.

La innovacion tecnica declarada no esta en el modelo en si, sino en su integracion con un runtime de agente que expone seis herramientas: `search_docs`, `explain_syntax`, `validate_olang`, `analyze_olang`, `run_olang` y `write_olang_artifact`. Las peticiones de herramienta se emiten en JSON con el formato `{"tool":"...","arguments":{...}}`. El modelo esta disenado para operar junto a un indice RAG construido a partir del wiki y la web oficial del lenguaje, de modo que el conocimiento del lenguaje se recupera en tiempo de inferencia y no depende solo de los pesos.

## Capacidades

- Generacion de codigo en O Language: produce programas `.ola` completos a partir de requisitos en lenguaje natural.
- Generacion de modulos `.olm` y paquetes `.olp`.
- Explicacion y mejora de codigo Olang existente.
- Respuesta a preguntas de sintaxis y comandos del lenguaje, apoyada en documentacion recuperada.
- Depuracion: analisis de errores probables de sintaxis o ejecucion y propuesta de codigo corregido.
- Tool calling en formato JSON con las seis herramientas descritas en la model card.
- Generacion de codigo en otros lenguajes cuando la peticion no menciona Olang explicitamente.
- Capacidades multilingues limitadas a turco e ingles.
- No se declaran capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Generacion de scripts de automatizacion en Olang: el modelo convierte una descripcion de tarea (por ejemplo, procesar ficheros o gestionar operaciones de red) en un programa `.ola` completo, usando la documentacion recuperada por RAG para ajustarse a la sintaxis vigente.
- Asistente de documentacion del lenguaje: responde preguntas sobre simbolos y comandos concretos mediante `explain_syntax` y `search_docs`, util para equipos que adoptan Olang y necesitan soporte interno.
- Depuracion asistida en pipelines de desarrollo: el agente encadena `validate_olang` y `analyze_olang` para detectar errores en codigo generado antes de que llegue a ejecucion, reduciendo fallos en integracion continua.
- Migracion de fragmentos de codigo: dado un script en otro lenguaje, el modelo lo reescribe en Olang cuando se le indica explicitamente, manteniendo la logica y adaptando la sintaxis documentada.
- Formacion y onboarding: genera ejemplos didacticos de operaciones de ficheros, procesos y red en Olang, con explicacion linea a linea del codigo producido.
- Prototipado rapido de utilidades internas: al ser un modelo de 1,54 mil millones de parametros, puede desplegarse en una sola GPU consumer o en CPU con llama.cpp, lo que permite ofrecerlo como servicio local de generacion de scripts sin coste de API externa.
- Validacion de artefactos en entornos controlados: con `write_olang_artifact`, el agente puede escribir ficheros `.ola`, `.olm` o `.olp` en un workspace configurado, integrable en flujos de revision manual posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 3,1 GB solo para pesos (1,54 mil millones de parametros a 2 bytes), mas overhead de activaciones y cache KV; con contexto largo el consumo puede acercarse a 5-6 GB.
- Cuantizaciones GGUF de 8 bits: aproximadamente 1,6-1,8 GB de pesos; en 4 bits, alrededor de 0,9-1,1 GB.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, 4060, 4070, 4090) es suficiente en fp16 o cuantizado; para despliegue en servidor, A100 o H100 no son necesarias dado el tamano, pero pueden usarse para batchear peticiones.
- Cabe en GPU consumer sin problema, e incluso en CPU mediante llama.cpp con cuantizacion de 4 u 8 bits.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp y Ollama por la disponibilidad de GGUF; vLLM y TGI son viables en teoria al ser un transformer estandar, aunque no estan documentados por el autor.
- Latencia y throughput: no disponibles; por el tamano, en una RTX 4090 en fp16 se espera una generacion interactiva (decenas de tokens por segundo), pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| O Language Programming Model | 1,54 B | no disponible | tr, en | MIT | Codigo Olang con RAG y herramientas |
| Qwen2.5-Coder-1.5B | 1,5 B | 32 K (segun version) | multilingue | Apache 2.0 | Codigo general |
| StarCoder2-3B | 3 B | 16 K | multilingue | BigCode OpenRAIL-M | Codigo general |
| DeepSeek-Coder-1.3B | 1,3 B | 16 K | multilingue | DeepSeek License | Codigo general |

La comparacion es orientativa: los modelos de la tabla son referencias de la misma escala para generacion de codigo general, mientras que O Language Programming Model esta especializado en un lenguaje propietario y depende de un runtime y un indice RAG externos. No se dispone de datos de rendimiento comparables para este modelo.

## Limitaciones y advertencias

- El conocimiento del lenguaje Olang depende del indice RAG y de la documentacion vigente; si la documentacion o el runtime cambian, hay que reconstruir el indice y reevaluar las respuestas.
- El codigo generado debe tratarse como salida no confiable: la model card recomienda ejecutarlo en sandbox con acceso restringido a red, sistema de ficheros y procesos.
- Riesgo de alucinacion de sintaxis o comandos inexistentes, especialmente si la recuperacion RAG falla o el contexto no contiene la referencia adecuada.
- Idiomas limitados a turco e ingles; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Longitud de contexto no especificada, lo que dificulta planificar casos de uso con documentos largos.
- El repositorio GGUF contiene solo pesos; la recuperacion RAG y la ejecucion de herramientas las aporta el runtime del agente, no el modelo.
- El modelo tiene un volumen de descargas muy bajo (86) y ningun like, por lo que no hay validacion comunitaria del comportamiento en produccion.
- Aunque la licencia MIT permite uso comercial, el lenguaje Olang y su runtime son de terceros (onix-project.com) y sus terminos de uso deben revisarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/oytunistrator/olang-language-model
- Documentacion del lenguaje O Language: https://onix-project.com/O_Language
