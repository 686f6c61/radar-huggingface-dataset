# Xinfer/Huihui-Qwen3.8-27B-abliterated-5080-Xinfer

## Resumen

Huihui-Qwen3.8-27B-abliterated-5080-Xinfer es un artefacto pre-cuantizado y empaquetado en formato nativo `.xinfer` v1 del modelo `huihui-ai/Huihui-Qwen3.8-27B-abliterated`, una derivacion "abliterated" (con rechazo reducido) del Qwen3.8-27B. Lo publica el usuario Xinfer, autor tambien del runtime homonimo, y no se trata de un modelo entrenado desde cero sino de una conversion optimizada de pesos existentes para ejecutarse en una unica GPU consumer de 16 GB, concretamente la NVIDIA RTX 5080 (arquitectura Blackwell, `sm_120`).

El paquete integra tres componentes: pesos de texto, pesos de vision (el pipeline declarado es `image-text-to-text`) y pesos de decodificacion especulativa MTP (multi-token prediction). La receta de cuantizacion mixta Q3/Q4/Q5/Q8 (`qwen3_8_27b_5080`) reduce el peso total descargable a 14,24 GB (13,26 GiB) repartidos en cuatro shards de menos de 4 GB, con el objetivo declarado de "caber comodamente" en 16 GB de VRAM usando CUDA Graphs, MTP=3 y hasta unos 100K tokens de cache KV en NVFP4.

Su relevancia es practica: demuestra la viabilidad de servir un modelo multimodal de ~27B de parametros en hardware de escritorio mediante cuantizacion agresiva, decodificacion especulativa y un runtime especializado. Es un artefacto orientado a inferencia local en Windows 11 con el binario Xinfer, no un checkpoint portable a otros ecosistemas. La licencia declarada es Apache-2.0, heredada del modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision) con MTP para decodificacion especulativa; detalles internos no disponibles |
| Parametros totales | 27B (segun nombre del modelo y modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens configurados (`--max-context 65536`); cache KV de hasta ~100K tokens en NVFP4 segun la model card |
| Tipos de cuantizacion | Mixta Q3/Q4/Q5/Q8 (receta `qwen3_8_27b_5080`); cache KV en NVFP4; estado lineal en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.xinfer` v1 (nativo del runtime Xinfer, shards partidos en <4 GB); no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna mas alla de lo que indica el nombre y el pipeline: un transformer multimodal de aproximadamente 27B de parametros con torre de vision, capaz de procesar entradas de imagen y texto (`image-text-to-text`), y con cabezas MTP para decodificacion especulativa. El modelo base es `huihui-ai/Huihui-Qwen3.8-27B-abliterated`, una variante "abliterated" de Qwen3.8-27B que, por la nomenclatura habitual de esta familia de derivados, se obtiene mediante intervenciones en las direcciones de activacion para reducir el comportamiento de rechazo, sin reentrenamiento desde cero. Los detalles exactos del proceso de abliteration, los datos de entrenamiento originales, el numero de tokens y la composicion del dataset no estan disponibles en la informacion proporcionada.

La innovacion tecnica de este artefacto no esta en el entrenamiento sino en el empaquetado y la inferencia: conversion a formato `.xinfer` v1 con shards de menos de 4 GB, splits emparejados para kernels CUDA K128, cuantizacion mixta por capas, decodificacion especulativa MTP con 3 tokens borrador, reutilizacion de prefijo (`--prefix-reuse`), alojamiento de embeddings en memoria host fijada (~797 MiB) y cache KV en NVFP4. El runtime Xinfer esta construido sobre `Neroued/ninfer`.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, heredados del modelo base Qwen3.8-27B.
- Comprension de imagenes junto con texto (pipeline `image-text-to-text`), con pesos de vision incluidos en el paquete.
- Decodificacion especulativa MTP con 3 tokens borrador para acelerar la generacion.
- Comportamiento de rechazo reducido ("abliterated"/"uncensored"), lo que amplia el rango de respuestas generadas.
- Servidor compatible con la API de OpenAI mediante `xinfer-serve.exe`, lo que facilita la integracion con clientes existentes.
- Soporte de contexto largo configurable hasta 65.536 tokens con reutilizacion de prefijo.
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en estacion de trabajo con RTX 5080: el paquete esta dimensionado para caber en 16 GB de VRAM, de modo que un desarrollador puede ejecutar un modelo de 27B multimodal sin depender de la nube ni de GPUs de datacenter.
- Asistente multimodal de escritorio: al incluir pesos de vision, puede recibir capturas de pantalla o imagenes junto a instrucciones de texto para tareas de descripcion, extraccion de informacion o analisis de documentos escaneados.
- Servicio interno compatible con OpenAI: `xinfer-serve.exe` expone un endpoint en `127.0.0.1:8080` que clientes basados en la API de OpenAI pueden consumir sin cambios, util para prototipos y herramientas internas.
- Procesamiento de documentos largos: con 65.536 tokens de contexto y reutilizacion de prefijo, es adecuado para resumir o consultar contratos, informes o expedientes que no caben en ventanas de 8K-32K.
- Investigacion sobre alineacion y rechazo: al ser una variante abliterated, sirve para estudiar como cambia el comportamiento del modelo al eliminar direcciones de rechazo, comparandolo con el Qwen3.8-27B original.
- Generacion asistida con latencia reducida: la decodificacion especulativa MTP=3 y los kernels CUDA con CUDA Graphs estan pensados para mejorar el throughput en generacion interactiva sobre una sola GPU consumer.
- Entornos aislados o sin conectividad: el caracter local del despliegue permite usar el modelo en maquinas sin acceso a internet, con todos los pesos en disco (~14,3 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: 16 GB (NVIDIA RTX 5080, Blackwell `sm_120`); el paquete esta disenado para "caber comodamente" en esa cantidad.
- RAM del sistema: 16 GB o mas; ~797 MiB de embeddings fijados en host si se activa `--embedding-host`.
- Almacenamiento: ~14,3 GB libres (14.235.779.072 bytes en cuatro shards).
- GPU recomendadas: RTX 5080 como objetivo declarado; otras GPUs Blackwell de 16 GB o mas podrian ser compatibles, aunque no se confirma. GPUs de datacenter (A100, H100) no estan contempladas en la model card.
- Cabe en GPU consumer: si, en RTX 5080 de 16 GB; no se garantiza en GPUs de 12 GB o menos.
- Sistema operativo y runtime: Windows 11 x64 con Xinfer (`xinfer.exe`, `xinfer-serve.exe` o `xinfer-swap.exe`). No se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato `.xinfer` es propietario del runtime.
- Latencia y throughput: no disponibles; la model card solo indica el uso de CUDA Graphs y MTP=3 como mecanismos de aceleracion, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Huihui-Qwen3.8-27B-abliterated-5080-Xinfer | 27B | 65.536 tokens | Texto + vision | `.xinfer` v1 | Apache-2.0 | Hugging Face (0 descargas) |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated (upstream) | 27B | no disponible | Texto + vision | safetensors (presumible) | Apache-2.0 | Hugging Face |
| Qwen3.8-27B (original) | 27B | no disponible | Texto + vision | safetensors | no disponible | Hugging Face |

La comparativa se limita a la familia de origen porque no se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la informacion proporcionada. La diferencia clave frente al upstream es el empaquetado: cuantizacion mixta Q3/Q4/Q5/Q8, formato nativo Xinfer, inclusion de pesos MTP y dimensionado para 16 GB de VRAM.

## Limitaciones y advertencias

- Modelo "abliterated"/"uncensored": el rechazo reducido implica mayor probabilidad de generar contenido sensible, ofensivo o inseguro; el autor declara que el usuario es el unico responsable del uso legal y responsable.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de esta escala; no se han publicado evaluaciones que lo cuantifiquen.
- Sesgos: no documentados en la informacion disponible; se heredan los del modelo base y los del proceso de abliteration.
- Idiomas soportados: no especificados; no se puede garantizar un rendimiento multilingue concreto.
- Formato propietario: los pesos solo son utilizables con el runtime Xinfer; no hay conversion a GGUF, safetensors ni compatibilidad con vLLM, llama.cpp u Ollama documentada.
- Dependencia de plataforma: la model card apunta a Windows 11 x64 y a la RTX 5080; el soporte en Linux u otras GPUs no esta confirmado.
- Licencia Apache-2.0: permite uso comercial, pero debe verificarse la cadena de atribucion (modelo upstream y runtime) y las condiciones del modelo base original.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni validacion independiente.
- Contexto: aunque se configuran 65.536 tokens, el rendimiento real con contextos muy largos y cache KV en NVFP4 no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Xinfer/Huihui-Qwen3.8-27B-abliterated-5080-Xinfer
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Runtime Xinfer: https://github.com/Judge-M/Xinfer
- Runtime base ninfer: https://github.com/Neroued/ninfer
