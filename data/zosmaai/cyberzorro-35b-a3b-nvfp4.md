# zosmaai/CyberZorro-35B-A3B-NVFP4

## Resumen

CyberZorro-35B-A3B-NVFP4 es un empaquetado en un unico fichero `.basalt` del modelo Cyber-Frost-35B-NVFP4 de Blackfrost AI, a su vez un fine-tune Apache 2.0 de Qwen/Qwen4-35B-A3B. Lo publica Zosma AI con el objetivo de hacer ejecutable un MoE de 35B parametros totales y 3B activos en una sola GPU de consumo (RTX 5090 de 32 GB), cuando la version upstream requiere vLLM o SGLang y, segun su model card, entre dos y cuatro aceleradores B300 de centro de datos. No es un nuevo fine-tune: son los mismos pesos en otro contenedor, mas una cabeza de borrador DFlash 2 para decodificacion especulativa.

La arquitectura subyacente es un transformer MoE de atencion hibrida con 35B parametros totales y 3B activos por token, tabla de embeddings n-gram por capa (Per-Layer Embedding), hyper-connections y una torre de vision dinamica. El contexto declarado es de 262.144 tokens por sesion, con hasta 8 slots concurrentes que suman 2M de tokens en pool. El pack ocupa 46,2 GB en disco y se ejecuta con unos 19 GiB de VRAM residente en la RTX 5090.

La relevancia actual es doble: por un lado demuestra que un MoE de esta escala puede servirse en hardware de consumo con cuantizacion NVFP4 de 4 bits y decodificacion especulativa; por otro, el modelo esta especializado en ciberseguridad y red-team, un nicho donde la mayoria de los pesos abiertos de gran tamano no ofrecen fine-tunes especificos. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida, Per-Layer Embedding n-gram, hyper-connections y torre de vision dinamica |
| Parametros totales | 35B |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 262.144 tokens por sesion; 8 slots concurrentes (2M tokens en pool) |
| Tipos de cuantizacion | NVFP4 (4 bits, punto flotante) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (single-file pack, 18 secciones, 46,2 GB) |
| Motor de inferencia | Basalt (libreria `basalt`) |
| Modelo base | Blackfrost-AI/Cyber-Frost-35B-NVFP4, Qwen/Qwen4-35B-A3B |
| Cabeza de borrador | DFlash 2 (decodificacion especulativa) |
| Vision | Si (torre de vision dinamica) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen4-35B-A3B: un MoE de 35B parametros totales con 3B activos por token. Incorpora atencion hibrida (combinacion de mecanismos de atencion), una tabla de embeddings n-gram por capa (Per-Layer Embedding) que actua como memoria asociativa ligera, hyper-connections para mejorar el flujo de gradiente entre capas y una torre de vision dinamica que adapta la resolucion de procesamiento segun la imagen de entrada. Sobre esta base, Blackfrost AI aplico un fine-tune orientado a ciberseguridad y red-team, del que no se detallan en la informacion disponible el volumen de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO.

El trabajo de Zosma AI no modifica los pesos: reempaqueta el checkpoint NVFP4 en un unico fichero `.basalt` de 18 secciones y anade una cabeza de borrador DFlash 2 para decodificacion especulativa, ademas de soporte MTP (multi-token prediction). La cuantizacion NVFP4 mantiene 4 bits en formato de punto flotante, lo que segun la model card permite conservar fidelidad respecto al checkpoint original. El resultado es un pack de 46,2 GB que se sirve con unos 19 GiB de VRAM en una RTX 5090, sin spill a RAM del sistema.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento configurable (`reasoning_effort`, incluido `"none"`).
- Razonamiento multi-paso y cadenas de pensamiento (etiquetas think) cuando se activa el modo de razonamiento.
- Generacion de codigo, con velocidad de decodificacion especifica medida en la model card (636 tok/s en modo codigo).
- Salida estructurada de alta velocidad (1.020 tok/s en la clase "structured"), adecuada para JSON, YAML y formatos con esquema.
- Vision: procesamiento de imagenes mediante la torre de vision dinamica heredada de Qwen4.
- Especializacion en ciberseguridad y red-team: el fine-tune de Blackfrost AI esta orientado a tareas ofensivas y de analisis de seguridad.
- Contexto largo: 262.144 tokens por sesion, con 8 sesiones concurrentes y 2M de tokens en pool.
- Decodificacion especulativa mediante cabeza DFlash 2 y soporte MTP, que acelera la generacion.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Analisis de seguridad y red-team: el modelo puede redactar informes de vulnerabilidades, analizar trazas de ataque y proponer vectores de prueba en entornos controlados, gracias a su fine-tune especifico en ciberseguridad y a su contexto de 262K tokens para ingerir logs extensos.
- Revision de codigo con salida estructurada: su throughput de 1.020 tok/s en modo estructurado permite generar parches, hallazgos en JSON o resultados de linters en pipelines de CI/CD sin cuello de botella en la generacion.
- Asistente de triaje de alertas SOC: con 8 slots concurrentes y 2M de tokens en pool, un unico servidor en una RTX 5090 puede atender a varios analistas simultaneamente procesando alertas y contexto de incidentes.
- Procesamiento de documentacion tecnica de seguridad: el contexto de 262K tokens permite cargar manuales, RFCs o informes completos y hacer preguntas sobre ellos en una sola sesion.
- Analisis de imagenes tecnicas: la torre de vision permite interpretar capturas de pantalla, diagramas de red o interfaces de herramientas de seguridad dentro del flujo de analisis.
- Generacion de codigo de explotacion y pruebas de concepto en laboratorio: el modelo puede producir scripts de validacion para entornos de pentesting autorizados, con la velocidad de decodificacion medida en la model card.
- Despliegue en estaciones de trabajo de investigacion: al caber en una RTX 5090 con 19 GiB de VRAM, permite a un investigador individual ejecutar un MoE de 35B especializado sin acceso a clúster.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros). Lo que si publica son mediciones de velocidad de decodificacion del motor Basalt, con `reasoning_effort: "none"`, respuestas de 600 tokens y servidor recien arrancado:

| Configuracion | Prosa (tok/s) | Estructurado (tok/s) | Codigo (tok/s) | Chat (tok/s) | Agregado 8 sesiones |
|---|---|---|---|---|---|
| 1x RTX 5090 32 GB | 397 | 1.020 | 636 | 437 | 938 |
| 3 GPU (5090 + 2x 5060 Ti, MTP) | 196 | 324 | 257 | 208 | no disponible |

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM en inferencia: aproximadamente 19 GiB con el pack NVFP4 en la RTX 5090, sin spill a RAM del sistema.
- GPU recomendada: RTX 5090 de 32 GB (Blackwell) como configuracion de referencia; la model card menciona tambien una configuracion de 3 GPU con una 5090 y dos 5060 Ti.
- Cabe en GPU de consumo: si, en RTX 5090. No hay datos sobre su comportamiento en GPU con menos de 32 GB.
- Despliegue: motor Basalt (libreria `basalt`, repositorio en GitHub). No se indica soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Throughput medido: 397 tok/s en prosa, 1.020 tok/s en estructurado, 636 tok/s en codigo, 437 tok/s en chat, 938 tok/s agregados con 8 sesiones concurrentes de 262K.
- Almacenamiento: 46,2 GB para el fichero `.basalt`.
- La version upstream NVFP4 requeria, segun su model card, entre dos y cuatro B300 de centro de datos; este pack reduce el requisito a una sola GPU de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Hardware de referencia |
|---|---|---|---|---|---|---|
| CyberZorro-35B-A3B-NVFP4 | 35B | 3B | 262.144 | `.basalt` NVFP4 | Apache 2.0 | 1x RTX 5090 (19 GiB) |
| Cyber-Frost-35B-NVFP4 (upstream) | 35B | 3B | no disponible | NVFP4 | Apache 2.0 | 2-4x B300 |
| Qwen4-35B-A3B (base) | 35B | 3B | no disponible | safetensors | no disponible | no disponible |

La comparativa se limita a los modelos citados en la informacion disponible. No se dispone de datos de rendimiento de calidad para establecer comparaciones con alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Es un reempaquetado, no un nuevo fine-tune: hereda los sesgos y limitaciones de Cyber-Frost-35B y de Qwen4-35B-A3B.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad factual.
- La especializacion en red-team y ciberseguridad implica que el modelo puede generar contenido ofensivo; su uso debe limitarse a entornos autorizados y con supervision.
- Requiere el motor Basalt, un runtime especifico con soporte limitado fuera de su ecosistema; no hay confirmacion de compatibilidad con vLLM, llama.cpp u otros motores.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B y el fine-tune de Blackfrost AI deben verificarse por separado para confirmar que mantienen la misma licencia.
- El contexto de 262K tokens por sesion y 8 slots concurrentes depende del motor Basalt; no se garantiza en otros runtimes.
- No hay datos publicados sobre latencia en primera token ni sobre comportamiento con cuantizaciones distintas de NVFP4.
- El repositorio tiene 129 descargas y 3 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/zosmaai/CyberZorro-35B-A3B-NVFP4
- Variante Basalt: https://huggingface.co/zosmaai/CyberZorro-35B-A3B-NVFP4-Basalt
- Modelo base (fine-tune): https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-NVFP4
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Basalt: https://github.com/jesdga/basalt
- Licencia: https://huggingface.co/zosmaai/CyberZorro-35B-A3B-NVFP4-Basalt/blob/main/LICENSE
