# sarissio/Qwen4-35B-A3B-RAD

## Resumen

Qwen4-35B-A3B-RAD es una cuantizacion en 4 bits en formato `.rad` del modelo multimodal Qwen4-35B-A3B, desarrollado originalmente por Qwen (Alibaba) y redistribuido por el usuario sarissio para su uso con el motor de inferencia Radiance o el servidor Sarissio. El modelo base es un mixto de expertos (MoE) de 35.000 millones de parametros totales con 3.000 millones activos por token, capaz de procesar imagenes y texto, razonar y usar herramientas (tool calling).

El paquete incluye, ademas del modelo cuantizado, un modelo borrador (drafter) para decodificacion especulativa, lo que apunta a una optimizacion de latencia en el motor Radiance. Su relevancia actual reside en que ofrece una ventana de contexto declarada de 1 millon de tokens junto con capacidades de vision y razonamiento en un artefacto de 85,3 GB, lo que permite desplegarlo en hardware de consumo o de gama media-alta sin perder el acceso a un contexto de muy largo alcance.

Se trata de una build comunitaria temprana (creada el 22 de diciembre de 2026, con 60 descargas y sin validacion por parte del autor original). La model card advierte explicitamente de que el modelo "no ha sido probado todavia" por sus responsables, por lo que debe tratarse como un artefacto experimental hasta su verificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), multimodal imagen-texto |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 1.000.000 de tokens (1M) |
| Tipos de cuantizacion | 4 bits en formato `.rad` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.rad` (formato nativo del motor Radiance); no se ofrecen safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos: 35.000 millones de parametros totales de los que solo 3.000 millones se activan por token, lo que reduce el coste computacional por token frente a un modelo denso de tamano equivalente. El pipeline declarado es `image-text-to-text`, lo que indica un codificador visual acoplado a un decodificador de texto; los tags confirman capacidades de vision, razonamiento y uso de herramientas.

Esta build concreta aplica una cuantizacion de 4 bits sobre el modelo base e incorpora un drafter del modelo incoai/Qwen4-35B-A3B-DFlash2 para decodificacion especulativa, tecnica por la cual un modelo pequeno propone varios tokens que el modelo grande verifica en paralelo. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos, la composicion de los datos ni sobre si se emplearon tecnicas de RLHF o DPO; la model card no detalla esos extremos.

## Capacidades

- Generacion de texto y procesamiento de imagenes (pipeline `image-text-to-text`), con soporte de razonamiento multimodal.
- Razonamiento (tag `reasoning`): la model card describe un modelo "que piensa antes de responder"; el mecanismo concreto de razonamiento no se detalla en la informacion disponible.
- Uso de herramientas (tag `tool-use`): llamada de funciones y ejecucion de acciones a traves de herramientas.
- Ventana de contexto de 1 millon de tokens, adecuada para documentos largos, bases de codigo extensas o conversaciones multi-turno muy persistidas.
- Capacidades multilingues: no disponible (el repositorio no lista los idiomas soportados).
- Decodificacion especulativa acelerada mediante el drafter incluido en el paquete.

## Casos de uso

- Analisis de documentos extensos con imagenes intercaladas: la ventana de 1M tokens permite ingestar informes, contratos o manuales tecnicos completos con sus figuras y diagramas sin fragmentacion.
- Atencion al cliente multimodal: conversaciones multi-turno donde el usuario adjunta capturas, recibos o fotos de producto, con el modelo manteniendo el contexto de toda la sesion.
- Automatizacion de agentes con vision: un agente que lee la pantalla o un documento escaneado, decide la siguiente accion y llama a herramientas externas (APIs, bases de datos) mediante tool calling.
- Extraccion estructurada de informacion de imagenes: conversion de facturas, tablas y formularios escaneados en JSON o CSV invocando funciones de salida estructurada.
- Asistentes de analisis de codigo con diagramas: revision de repositorios junto con esquemas de arquitectura en imagen, aprovechando el contexto de 1M tokens para proyectos de gran tamano.
- Despliegue en servidor Sarissio con un motor nativo `.rad`: para equipos que prefieran autoalojar un modelo multimodal MoE con un formato optimizado y decodificacion especulativa integrada, sin depender de vLLM o llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio ocupa 85,3 GB, lo que incluye pesos cuantizados a 4 bits junto con el drafter y restos del paquete; el consumo en inferencia sera inferior al tamano del repo pero no se especifica en la model card.
- GPU recomendadas: no disponible. Al tratarse de un MoE con 3B activos, el limite practico sera de memoria mas que de computo; se necesitan cifras de VRAM verificadas para hacer recomendaciones concretas.
- GPU de consumo: no se confirma compatibilidad con ninguna tarjeta concreta (RTX 4090, 3090, etc.). El tamano del repo (85,3 GB) excede la memoria de la mayoria de GPUs de consumo; el formato `.rad` y la cuantizacion a 4 bits podrian reducir el requisito, pero no hay datos publicados.
- Opciones de despliegue: motor Radiance (codeberg.org/StillDeadcode/radiance) y servidor Sarissio (`sarissio pull qwen4-35b-a3b`). No hay conversiones a vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La decodificacion especulativa con el drafter de DFlash2 deberia reducir la latencia de generacion, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Formato | Licencia | Estado |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-RAD | 35B totales / 3B activos | 1M | Si | `.rad` (4 bits) | Apache-2.0 | Build comunitaria |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Si | no disponible | Apache-2.0 | Modelo base oficial |
| incoai/Qwen4-35B-A3B-DFlash2 | 35B totales / 3B activos | no disponible | Si | no disponible | no disponible | Drafter base |

La comparativa con modelos de otras familias (Llama, DeepSeek, Mistral) no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental: la propia model card indica que "no ha sido probado todavia" por sus responsables. No es apto para produccion sin validacion previa.
- Build no oficial: no esta creada ni respaldada por Qwen ni por incoai; los errores de cuantizacion o degradacion de calidad son responsabilidad del redistribuidor.
- Licencia Apache-2.0 permisiva para uso comercial, pero el articulo se distribuye "tal cual" sin garantias; conviene revisar las condiciones del motor Radiance para uso en produccion.
- Riesgo de alucinacion propio de modelos de razonamiento multimodal; el mecanismo de razonamiento no esta documentado en detalle.
- Idiomas soportados no declarados: se desconoce la cobertura multilingue real, especialmente en castellano.
- La cuantizacion a 4 bits puede degradar el rendimiento en tareas de precision (matematicas, extraccion exacta) respecto al modelo base; no hay mediciones publicadas.
- Formato `.rad` exclusivo del motor Radiance: no es portable a ecosistemas GGUF o safetensors sin reconversion.
- Contexto de 1M declarado por la model card, pero sin verificacion de calidad en ventanas largas (degradacion por posicion).
- Con solo 60 descargas y sin likes a fecha de la consulta, el soporte comunitario es minimo.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/sarissio/Qwen4-35B-A3B-RAD
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo drafter: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Sitio de Sarissio: https://sarissio.com
