# OpenVINO/gemma-4-31B-it-int4-ov

## Resumen

`OpenVINO/gemma-4-31B-it-int4-ov` es la version cuantizada a INT4 del modelo multimodal `google/gemma-4-31B-it` de Google, convertida al formato OpenVINO IR (Intermediate Representation) por el equipo de OpenVINO. Resuelve el problema de desplegar un modelo de 31.000 millones de parametros con capacidades de vision y lenguaje en hardware Intel (CPU, GPU integrada, GPU Arc y NPU) reduciendo el peso de los pesos a 4 bits mediante compresion de pesos con NNCF.

El modelo mantiene la pipeline `image-text-to-text` del original, por lo que acepta imagenes y texto como entrada y genera texto, con soporte de modo de razonamiento (etiquetas think) y tool calling a traves del servidor OpenVINO Model Server. Su relevancia actual radica en que permite ejecutar un modelo de 31B en equipos con memoria limitada (el repositorio ocupa 35,3 GB en disco) sin necesidad de GPUs de datacenter, y con una licencia Apache 2.0 permisiva para uso comercial.

Es importante senalar que el autor lo marca explicitamente como **modelo experimental**: no ha sido totalmente validado con OpenVINO y requiere una rama personalizada de `optimum-intel`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base: `google/gemma-4-31B-it`, multimodal image-text-to-text) |
| Parametros totales | 31B (segun el nombre del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 asimetrica (`INT4_ASYM`), group_size 128, ratio 1.0; KV cache en u8; `DYNAMIC_QUANTIZATION_GROUP_SIZE=128` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (Intermediate Representation), pesos comprimidos a INT4 con NNCF |
| Libreria | openvino / optimum-intel |
| Tamano del repositorio | 35,3 GB |
| Version minima de OpenVINO | 2026.4.0 |
| Version minima de Optimum Intel | 2.2.0 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `google/gemma-4-31B-it` (tipo de transformer, atencion, capas, datos de entrenamiento, tokens vistos o si hubo RLHF/DPO). Lo que si se documenta es el proceso de transformacion: los pesos del modelo original se convierten a OpenVINO IR y se comprimen a INT4 mediante `nncf.compress_weights` con modo `INT4_ASYM`, tamano de grupo 128 y ratio 1.0. Ademas, el IR del modelo de lenguaje establece en sus metadatos de runtime `DYNAMIC_QUANTIZATION_GROUP_SIZE=128` y `KV_CACHE_PRECISION=u8`, que son ajustes de inferencia y no modifican los parametros de compresion de pesos.

La configuracion fue validada en una Intel Arc B390 con OpenVINO Model Server 2026.5.1. El modelo soporta la pipeline `image-text-to-text`, lo que implica un componente de vision acoplado al modelo de lenguaje, aunque no se especifican detalles del encoder visual ni del mecanismo de fusion multimodal.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Comprension de imagenes y texto combinados (`image-text-to-text`): descripcion de imagenes, respuesta a preguntas sobre contenido visual.
- Modo de razonamiento activable mediante `chat_template_kwargs: {"enable_thinking": "true"}`, con salida separada en `reasoning_content` y `content`.
- Soporte de tool calling / function calling a traves de la API compatible con OpenAI de OpenVINO Model Server (parametro `tools`).
- Generacion en streaming mediante el cliente OpenAI.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de codigo, matematicas o agentes multi-paso: no documentadas explicitamente en la informacion disponible.

## Casos de uso

- **Atencion al cliente multimodal en equipos locales**: el modelo puede recibir capturas de pantalla o fotos enviadas por el usuario junto con texto y responder en conversaciones multi-turno, desplegado con OpenVINO Model Server en un PC con GPU Intel Arc o NPU.
- **Analisis de imagenes en el borde (edge)**: inspeccion visual de productos, documentos o imagenes medicas en dispositivos con CPU/GPU/NPU Intel, aprovechando la compresion INT4 para reducir el consumo de memoria frente al modelo de 31B en precision completa.
- **Asistente con razonamiento explicito**: activando `enable_thinking`, el modelo separa el razonamiento interno (`reasoning_content`) de la respuesta final (`content`), util en tareas de diagnostico o analisis donde se requiere trazabilidad del proceso.
- **Integracion en pipelines con tool calling**: a traves de la API OpenAI-compatible de OVMS, el modelo puede invocar funciones externas (busqueda, calculo, APIs internas) en flujos de automatizacion.
- **Prototipado de aplicaciones de vision-lenguaje en portatiles**: con `optimum-intel` y `OVModelForVisualCausalLM`, un desarrollador puede ejecutar el modelo en un portatil con GPU integrada Intel para validar ideas antes de escalar a infraestructura mayor.
- **Despliegue en contenedores Docker en servidores Intel**: la model card proporciona comandos para desplegar en Docker con acceso a `/dev/dri`, adecuado para entornos de inferencia en servidores con GPU Intel Arc o integradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM/memoria estimada**: el repositorio ocupa 35,3 GB en disco con pesos INT4; la memoria en runtime depende de la longitud de contexto y del KV cache (en u8), no disponible con precision.
- **GPU recomendadas**: Intel Arc B390 (configuracion validada por el autor). Compatible con CPU, GPU y NPU Intel segun el soporte de OpenVINO.
- **Cabe en GPU consumer**: si, en GPUs Intel Arc con memoria suficiente; no se documenta compatibilidad con GPUs NVIDIA o AMD en esta ficha.
- **Opciones de despliegue**: OpenVINO Model Server (OVMS) via binario en Windows o contenedor Docker; `optimum-intel` con `OVModelForVisualCausalLM`; cliente OpenAI contra OVMS.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `OpenVINO/gemma-4-31B-it-int4-ov` | 31B | No disponible | Apache 2.0 | OpenVINO IR INT4 | Experimental, validado en Intel Arc B390 |
| `google/gemma-4-31B-it` | 31B | No disponible | Apache 2.0 | Pesos originales (no especificado) | Modelo base sin cuantizar |
| Otros modelos de ~30B multimodales | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- **Modelo experimental**: el autor advierte que no ha sido totalmente validado con OpenVINO y usa una rama personalizada de `optimum-intel`; puede cambiar o recibir soporte completo en el futuro.
- **Dependencias de version**: requiere OpenVINO 2026.4.0 o superior y Optimum Intel 2.2.0 o superior, ademas de `transformers==5.5.4` en el ejemplo de la model card.
- **Sesgos y alucinaciones**: no documentados en la informacion proporcionada; se remite a la model card original de `google/gemma-4-31B-it` para limitaciones.
- **Idiomas**: no se especifican los idiomas soportados.
- **Licencia**: Apache 2.0, permisiva para uso comercial, pero conviene verificar los terminos del modelo base original.
- **Hardware**: la validacion se realizo unicamente en Intel Arc B390; el rendimiento en otras configuraciones no esta documentado.
- **Contexto**: no se especifica la longitud maxima de contexto, dato critico para planificar despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVINO/gemma-4-31B-it-int4-ov
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Documentacion de OpenVINO: https://docs.openvino.ai/
- Repositorio OpenVINO: https://github.com/openvinotoolkit/openvino
- Repositorio NNCF: https://github.com/openvinotoolkit/nncf
- OpenVINO Model Server: https://github.com/openvinotoolkit/model_server
- OpenVINO Notebooks (Gemma 4): https://openvinotoolkit.github.io/openvino_notebooks/?search=Gemma+4
- Documentacion de Optimum Intel: https://huggingface.co/docs/optimum/intel/index
- Formato OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- Guia de optimizacion de modelos OpenVINO: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/weight-compression.html
- Intel Distribution of OpenVINO Toolkit: https://www.intel.com/content/www/us/en/developer/tools/openvino-toolkit/overview.html
