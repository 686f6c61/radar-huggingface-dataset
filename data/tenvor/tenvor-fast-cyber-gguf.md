# Tenvor/Tenvor-Fast-Cyber-GGUF

## Resumen

Tenvor-Fast-Cyber-GGUF es un adaptador LoRA en formato GGUF publicado por Tenvor Compute LLC para el modelo base Qwen/Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos segun la nomenclatura del modelo base. El adaptador esta especializado en tareas de operaciones de seguridad: responder preguntas tecnicas de seguridad, seleccionar y ejecutar herramientas, solicitar informacion faltante y resumir resultados de herramientas. No es un modelo autonomo: requiere cargar el modelo base y aplicar el adaptador en tiempo de inferencia.

El adaptador tiene rango 32 y actua sobre las proyecciones de valor de la atencion. Se entreno mediante ajuste supervisado (SFT) sobre 4.272 conversaciones de operaciones de seguridad. Su relevancia actual radica en que demuestra un patron de despliegue eficiente para especializacion vertical: en lugar de reentrenar un modelo completo, se publica un LoRA pequeno que se sirve dinamicamente por peticion con llama.cpp, permitiendo alternar entre el comportamiento base y el especializado sin duplicar pesos.

La licencia es propietaria y restrictiva (Tenvor Fast Cyber Adapter Licence), lo que limita su uso a evaluacion, investigacion o nodos enrolados por Tenvor, y prohibe el hosting como servicio, la redistribucion y la derivacion de otros adaptadores o modelos. El modelo base Qwen/Qwen4-35B-A3B se distribuye por separado bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32) sobre proyecciones de valor de la atencion del modelo base Qwen/Qwen4-35B-A3B (transformer MoE) |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen/Qwen4-35B-A3B tiene 35.000 millones de parametros totales segun su nomenclatura |
| Parametros activos | No disponible para el adaptador; el modelo base indica aproximadamente 3.000 millones activos segun su nomenclatura |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (el adaptador se distribuye como `tenvor-fast-cyber-lora-f16.gguf`; el base se sirve en Unsloth UD-Q3_K_XL GGUF) |
| Idiomas soportados | No disponibles |
| Licencia | tenvor-fast-cyber-adapter-licence (propietaria, restrictiva) |
| Formato de pesos | GGUF (adaptador LoRA); el modelo base en GGUF, safetensors u otros formatos segun su distribucion |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 aplicado sobre las proyecciones de valor de la atencion del transformer MoE Qwen/Qwen4-35B-A3B. No modifica la arquitectura base: se inyecta como delta de bajo rango y se activa o desactiva por peticion mediante el parametro `lora` en llama.cpp. El entrenamiento se realizo por ajuste supervisado (SFT) sobre un conjunto de 4.272 conversaciones de operaciones de seguridad, orientadas a respuesta de preguntas tecnicas, seleccion de herramientas, peticion de datos faltantes y resumen de resultados de herramientas. No se documenta el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si hubo RLHF o DPO.

La innovacion tecnica destacable es el patron de despliegue: el adaptador se carga sin aplicar (`--lora-init-without-apply`) y se selecciona por peticion con `"lora": [{"id": 0, "scale": 1}]`, lo que permite servir el modelo base y el especializado desde el mismo proceso sin duplicar pesos. Tenvor sirve el adaptador sobre el GGUF Unsloth UD-Q3_K_XL del base en la revision `9bf175881f7277a5721b020e78d42b0983b07cb1`. El autor indica que solo realizo comprobaciones funcionales limitadas, que no constituyen una evaluacion de precision.

## Capacidades

- Generacion de texto y respuesta a preguntas tecnicas de seguridad.
- Seleccion y llamada a herramientas (tool calling / function calling) en el dominio de operaciones de seguridad.
- Peticion proactiva de informacion faltante antes de responder o actuar.
- Resumen de resultados de herramientas devueltos por sistemas externos.
- Razonamiento multi-paso orientado a flujos de operaciones de seguridad.
- Capacidades multilingues: no disponibles (no documentadas).
- Capacidades especiales (modo thinking, vision, audio): no disponibles (no documentadas).

## Casos de uso

- Triaje de alertas de seguridad: el adaptador puede recibir el contexto de una alerta (logs, IPs, hashes) y decidir que herramienta consultar a continuacion, solicitar los campos que falten y resumir el resultado para el analista, aprovechando su entrenamiento especifico en seleccion de herramientas.
- Asistente de investigacion de incidentes: encaja en un flujo multi-paso donde el modelo encadena consultas a herramientas de threat intelligence y sintetiza hallazgos, gracias a su capacidad de pedir datos faltantes antes de concluir.
- Automatizacion de runbooks: el adaptador puede mapear sintomas descritos en lenguaje natural a los pasos y herramientas de un runbook de operaciones, reduciendo el tiempo de respuesta del analista de nivel 1.
- Generacion de resumenes de resultados de escaneos: tras ejecutar un escaneo o una consulta a un SIEM, el modelo condensa los resultados en un informe breve y accionable para el turno siguiente.
- Soporte a analistas en turnos 24x7: al servirse como LoRA sobre el mismo proceso que el modelo base, permite alternar entre consultas generales y consultas especializadas de seguridad sin levantar una segunda infraestructura.
- Evaluacion controlada en laboratorio: para equipos que quieran medir la calidad del adaptador en tareas de seguridad antes de adoptarlo, el despliegue en llama.cpp con el base en GGUF es directo y no requiere GPU de gran memoria si se usa cuantizacion Q3.
- Integracion en pipelines de respuesta a incidentes: el tool calling permite que el modelo invoque acciones (aislar un host, bloquear una IP) a traves de una capa de orquestacion que valide cada llamada antes de ejecutarla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que solo realizo comprobaciones funcionales limitadas y que estas no constituyen una evaluacion de precision.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para el adaptador (es un LoRA de rango 32, con huella adicional minima sobre el base). El modelo base Qwen/Qwen4-35B-A3B en GGUF UD-Q3_K_XL requiere aproximadamente 15-18 GB de VRAM segun el esquema de cuantizacion Q3 y el contexto configurado; esta cifra es una estimacion orientativa, no un dato publicado.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano del base, cabria esperar GPU de 24 GB o superiores (RTX 4090, A6000, L40S) para cuantizaciones Q3/Q4 con contexto moderado, y A100/H100 para contexto largo o mayor precision; estas recomendaciones son inferidas y no estan confirmadas por el autor.
- Cabe en consumer GPU: probablemente en RTX 4090 (24 GB) con cuantizacion Q3 del base y contexto moderado; no confirmado por el autor.
- Opciones de despliegue: llama.cpp (soporte documentado con `--lora-scaled` y `--lora-init-without-apply`). Otras opciones como vLLM, Ollama o TGI no estan documentadas para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tenvor-Fast-Cyber-GGUF (adaptador LoRA) | LoRA rango 32 sobre base de 35B totales / ~3B activos | No disponible | Propietaria restrictiva | Hugging Face, 40 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | No disponible | Apache 2.0 | Hugging Face |
| Adaptadores LoRA comunitarios sobre Qwen (genericos) | Variable | No disponible | Variable | Hugging Face |

La comparativa se limita al modelo base y a adaptadores LoRA genericos, ya que no se dispone de informacion sobre alternativas especializadas en operaciones de seguridad con la misma arquitectura. El adaptador de Tenvor se diferencia del base por su especializacion en tool calling y flujos de seguridad, a costa de una licencia propietaria y de depender del modelo base para funcionar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta analisis de sesgos del adaptador ni del base.
- Riesgo de alucinacion: no evaluado por el autor; las comprobaciones realizadas son funcionales y no de precision, por lo que el riesgo de respuestas incorrectas en dominios de seguridad no esta cuantificado.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados; no se puede asumir cobertura multilingue.
- Restricciones de licencia para uso comercial: la Tenvor Fast Cyber Adapter Licence permite ejecutar el adaptador para servir peticiones que Tenvor enrute a un nodo enrolado, o en hardware propio para evaluacion, investigacion o estudio no remunerado. Prohibe el hosting como servicio, la redistribucion y la derivacion de otros adaptadores o modelos. Cualquier uso comercial fuera de los nodos enrolados por Tenvor no esta permitido.
- Caveat de produccion: el adaptador no es autonomo; requiere el modelo base Qwen/Qwen4-35B-A3B (Apache 2.0, distribuido por separado). El autor solo realizo comprobaciones funcionales limitadas, no una evaluacion de precision, por lo que no hay garantia de calidad en produccion.
- El alcance del recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- La fecha de creacion del repositorio (2026-12-14) y el modelo base referenciado (Qwen4-35B-A3B) no se corresponden con modelos ampliamente verificables en el momento de redactar esta ficha; conviene confirmar la procedencia y la integridad del repositorio antes de su uso.

## Enlaces

- Hugging Face: https://huggingface.co/Tenvor/Tenvor-Fast-Cyber-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del adaptador: LICENSE (en el repositorio)
- Politica de servicio: POLICY.md (en el repositorio)
- Sumas de verificacion: SHA256SUMS (en el repositorio)
