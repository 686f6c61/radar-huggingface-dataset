# Xinfer/Qwen3.5-9B-Xinfer

## Resumen

Qwen3.5-9B-Xinfer es un artefacto pre-cuantizado y empaquetado en formato nativo `.xinfer` v1 del modelo Qwen/Qwen3.5-9B, un transformer multimodal de 9.000 millones de parametros desarrollado por Alibaba Qwen. Lo publica Xinfer, el equipo responsable del runtime homonimo, y su proposito no es ofrecer un modelo nuevo sino un binario listo para ejecutar en GPUs de consumo con 12 GB de VRAM, concretamente de la familia Blackwell (sm_120). El paquete incluye los pesos de texto, vision y decodificacion especulativa MTP en una receta mixta Q4/Q5/Q8.

La relevancia de esta ficha reside en el empaquetado: el autor ha verificado el artefacto en una RTX 5080 bajo un presupuesto forzado de 11.264 MiB (11,0 GiB), obteniendo 274-280 tokens por segundo en decodificacion, una tasa de aceptacion MTP del 74,7% y una cache KV NVFP4 de entre 325K y 434K tokens. El tamano total de descarga es de 6,27 GiB, repartido en dos shards de menos de 4 GB.

Se trata, por tanto, de un modelo base de 9B con capacidades imagen-texto, pensado para despliegue local en Windows 11 x64 mediante el runtime Xinfer, no para entrenamiento ni ajuste fino. La licencia Apache-2.0 del modelo upstream se mantiene en el artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision), con cabezales MTP para decodificacion especulativa; detalles internos del modelo base no disponibles |
| Parametros totales | 9B (segun denominacion del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (preset recomendado `--max-context 65536`); cache KV NVFP4 de ~325K-434K tokens |
| Tipos de cuantizacion | Receta mixta Q4/Q5/Q8 (`qwen3_5_9b_12gb`); cache KV en NVFP4; estado lineal en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.xinfer` v1 (dos shards: 3.987.341.312 y 2.745.806.848 bytes) |

## Arquitectura y entrenamiento

El artefacto deriva de Qwen/Qwen3.5-9B, un modelo multimodal de tipo imagen-texto. La model card del paquete no detalla la arquitectura interna del modelo base (número de capas, atencion, composicion del dataset o fases de alineacion como RLHF o DPO), por lo que esos datos deben consultarse en la ficha upstream. Lo que si documenta el autor es el proceso de conversion: los pesos se han cuantizado con una receta mixta Q4/Q5/Q8 y empaquetado con `xinfer-pack.exe` en shards de menos de 4 GB.

La innovacion tecnica destacable no esta en el entrenamiento sino en el runtime. El paquete incluye pesos MTP (multi-token prediction) para decodificacion especulativa con `--draft-tokens 3`, y el autor reporta una tasa de aceptacion del 74,7% en RTX 5080. Ademas, el preset recomienda cache KV en NVFP4, estado lineal en bf16, reutilizacion de prefijos (`--prefix-reuse`) y un margen de memoria de 256 MiB, todo orientado a encajar el modelo en 11 GiB de VRAM con CUDA Graphs activados.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados del modelo base Qwen3.5-9B.
- Procesamiento de imagen y texto conjuntamente (`image-text-to-text`), con pesos de vision incluidos en el paquete y activables con `--vision`.
- Decodificacion especulativa mediante cabezales MTP integrados, con 3 tokens de borrador por paso.
- Servidor compatible con la API de OpenAI mediante `xinfer-serve.exe`, lo que facilita integracion con clientes existentes.
- Reutilizacion de prefijos para conversaciones multi-turno y prompts repetidos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local de escritorio en Windows 11: el paquete esta verificado en RTX 5080 bajo 11 GiB y se lanza con `xinfer.exe`, por lo que sirve para un asistente personal que no envia datos a la nube.
- Analisis de imagenes en local: con `--vision` activado, el modelo procesa capturas, diagramas o documentos escaneados sin depender de APIs externas, util para entornos con requisitos de privacidad.
- Servicio OpenAI-compatible en estacion de trabajo: `xinfer-serve.exe` expone un endpoint en `127.0.0.1:8080` que cualquier cliente compatible con OpenAI puede consumir, lo que permite prototipar aplicaciones sin reescribir el codigo de integracion.
- Procesamiento por lotes de prompts largos: la cache KV NVFP4 de 325K-434K tokens y la reutilizacion de prefijos permiten encadenar peticiones sobre el mismo contexto sin recalcular la parte comun.
- Evaluacion de decodificacion especulativa: el paquete es un banco de pruebas reproducible para medir aceptacion MTP y throughput en GPUs Blackwell de gama consumer.
- Despliegue en equipos con 8 GB como modo degradado: el autor indica un "stretch" solo texto con `--embedding-host`, util para portatiles con RTX 5070 Ti Laptop.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta metricas de inferencia en RTX 5080:

| Metrica | Valor |
|---|---|
| Presupuesto de VRAM forzado | 11.264 MiB (11,0 GiB) |
| Pesos en GPU (texto + MTP) | 5,72 GiB |
| Pesos en GPU (con vision) | 5,99 GiB |
| Cache KV NVFP4 | ~325K-434K tokens |
| Velocidad de decodificacion | 274-280 tok/s |
| Aceptacion MTP | 74,7% |
| Descarga total | 6,27 GiB |

## Requisitos de hardware

- GPU: NVIDIA Blackwell (sm_120) con 12 GB o mas de VRAM; el autor cita RTX 5070, RTX 5070 Ti Laptop y RTX 5080.
- Modo degradado: 8 GB solo texto con `--embedding-host`.
- RAM del sistema: 12 GB o mas.
- Almacenamiento: aproximadamente 6,8 GB libres.
- Sistema operativo y runtime: Windows 11 x64 con Xinfer (`xinfer.exe`, `xinfer-serve.exe` o `xinfer-swap.exe`).
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el unico runtime soportado es Xinfer.
- Latencia y throughput: 274-280 tok/s de decodificacion en RTX 5080 con MTP=3 y CUDA Graphs; no se reportan metricas de prefill ni de latencia de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-Xinfer | 9B | 65.536 | `.xinfer` v1 | Apache-2.0 | Pre-cuantizado Q4/Q5/Q8, MTP incluido, solo runtime Xinfer |
| Qwen/Qwen3.5-9B | 9B | no disponible | safetensors (presumible) | Apache-2.0 | Modelo upstream sin cuantizar; requiere runtime generico |
| Alternativas de 9B en GGUF | no disponible | no disponible | GGUF | variable | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de datos de benchmarks del artefacto frente a alternativas, por lo que la comparativa se limita a formato, licencia y contexto.

## Limitaciones y advertencias

- Dependencia total del runtime Xinfer: el formato `.xinfer` v1 no es compatible con llama.cpp, vLLM, Ollama ni TGI, lo que limita la portabilidad.
- Requiere GPU Blackwell (sm_120); no funciona en generaciones anteriores como Ampere o Ada sin confirmacion del autor.
- El soporte oficial es Windows 11 x64; no se documenta soporte para Linux o macOS.
- La cuantizacion mixta Q4/Q5/Q8 puede degradar la calidad frente al modelo upstream en tareas sensibles; no se aportan evaluaciones comparativas.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; conviene verificar el comportamiento multilingue antes de usarlo en produccion.
- El artefacto registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.
- Aunque la licencia es Apache-2.0, conviene revisar los terminos del modelo upstream y del runtime Xinfer antes de un uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Xinfer/Qwen3.5-9B-Xinfer
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Runtime Xinfer: https://github.com/Judge-M/Xinfer
- Proyecto ninfer (base del runtime): https://github.com/Neroued/ninfer
