# sebekblessing/jakoffline-qwen3.5-0.8b-lora

## Resumen

JakOffline Qwen3.5-0.8B LoRA es un adaptador LoRA de PEFT desarrollado por el usuario sebekblessing (Adi Irfan) sobre el modelo base Qwen/Qwen3.5-0.8B. Su proposito es especializar un modelo compacto de 0,8 mil millones de parametros en la extraccion de consultas de rutas de transporte publico de Jakarta y Jabodetabek, concretamente para la herramienta `find_route` de Transjakarta, en un escenario 100 % offline.

El adaptador se entrena con configuracion `r=16`, `alpha=32` y `dropout=0.05`, cubriendo 300 tensores en las proyecciones de atencion y de las capas MLP del transformer del modelo base. La motivacion es disponer de un asistente de movilidad que funcione sin conexion a internet en Bahasa Indonesia coloquial y en ingles, con capacidad de tool calling.

Su relevancia actual reside en que demuestra que un modelo de menos de mil millones de parametros puede abordar una tarea de extraccion estructurada de dominio muy especifico (transporte urbano) con un adaptador ligero de 0,2 GB, desplegable en hardware modesto. No obstante, la licencia CC BY-NC-SA 4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-0.8B) con adaptador LoRA PEFT: r=16, alpha=32, dropout=0.05, 300 tensores |
| Parametros totales | Modelo base de 0,8 B (parametros propios del adaptador no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el adaptador; el repo hermano del modelo fusionado publica GGUF |
| Idiomas soportados | Indonesia (id), ingles (en) |
| Licencia | CC BY-NC-SA 4.0 (base Qwen3.5-0.8B bajo Apache-2.0; codigo de aplicacion bajo AGPL-3.0) |
| Formato de pesos | Safetensors (`adapter_model.safetensors`), `adapter_config.json`, checkpoint PyTorch (`lora_best.pt`) |
| Libreria | PEFT |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base Qwen/Qwen3.5-0.8B, un transformer de 0,8 mil millones de parametros. El LoRA se inyecta en diez tipos de proyeccion: `down_proj`, `gate_proj`, `in_proj_qkv`, `in_proj_z`, `k_proj`, `o_proj`, `out_proj`, `q_proj`, `up_proj` y `v_proj`, abarcando 300 tensores en total. Esta cobertura incluye tanto las proyecciones de atencion como las de las capas MLP, lo que permite adaptar de forma amplia la representacion interna del modelo hacia la tarea objetivo.

El entrenamiento se realizo con un script en PyTorch puro (`train_lora.py`) sobre ROCm, y se publica el checkpoint original `lora_best.pt` junto a los pesos PEFT. Los datos provienen del dataset sebekblessing/jakoffline-jakarta-transit-dataset, orientado a la extraccion de consultas `find_route` en Bahasa Indonesia coloquial e ingles. No se han publicado en la informacion disponible detalles sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Extraccion de consultas de ruta para Transjakarta y transporte de Jakarta/Jabodetabek mediante la herramienta `find_route`.
- Tool calling / function calling orientado a la extraccion de parametros de consulta de ruta.
- Comprension de Bahasa Indonesia coloquial y de ingles.
- Uso 100 % offline, sin dependencia de servicios externos.
- Compatibilidad con el ecosistema PEFT para cargar el adaptador sobre el modelo base.
- No se ha documentado soporte de vision, audio, razonamiento multi-paso general ni modo de pensamiento en la informacion disponible.

## Casos de uso

- Planificacion de rutas de transporte urbano sin conexion: la aplicacion invoca el adaptador para transformar una consulta en lenguaje natural en parametros `find_route` que el motor local usa para calcular trayectos.
- Asistente de movilidad en moviles de gama baja: al ser un modelo de 0,8 B con adaptador de 0,2 GB, puede ejecutarse en dispositivos con recursos limitados en escenarios de movilidad sin cobertura.
- Extraccion estructurada de origen y destino en Bahasa Indonesia coloquial: el entrenamiento con datos casuales permite interpretar frases informales de usuarios locales.
- Integracion en aplicaciones de rutas de terceros: el adaptador expone una interfaz de tool calling que un sistema mayor puede invocar para obtener consultas normalizadas.
- Investigacion en adaptacion de dominios con LoRA: sirve como ejemplo reproducible de fine-tuning ligero sobre un modelo base pequeno para una tarea de dominio acotada.
- Sistemas de informacion al viajero en el area metropolitana de Jakarta: atencion de consultas de trayecto en indonesio e ingles sin necesidad de red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al partir de un modelo base de 0,8 B, la inferencia en precision completa requiere aproximadamente 2-3 GB; en cuantizacion de 4 bits puede bajar a menos de 1 GB (estimacion general, no publicada por el autor).
- GPU recomendadas: cualquier GPU consumer con >=4 GB de VRAM es suficiente; no se han publicado recomendaciones especificas.
- Cabe en GPU consumer: si, en GPUs como RTX 2060, RTX 3060, RTX 4060 o superiores, y potencialmente en entornos integrados o de borde con cuantizacion.
- Opciones de despliegue: PEFT con Transformers para cargar el adaptador; el repo hermano del modelo fusionado publica GGUF para llama.cpp/Ollama. No se ha documentado despliegue con vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JakOffline Qwen3.5-0.8B LoRA | 0,8 B (base) + adaptador | No disponible | Tool calling de transporte de Jakarta | CC BY-NC-SA 4.0 | Hugging Face (62 descargas) |
| Qwen/Qwen3.5-0.8B | 0,8 B | No disponible | Modelo general base | Apache-2.0 | Hugging Face |
| Modelos comparables de tool calling de dominio | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay datos de rendimiento publicados que permitan comparar cruzadamente con alternativas.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial, aplicaciones con publicidad, APIs de pago y redistribucion comercial sin permiso expreso del autor.
- El adaptador solo esta entrenado para la tarea `find_route` de Jakarta/Jabodetabek y puede degradar capacidades generales del modelo base fuera de ese dominio.
- Idiomas restringidos a indonesio e ingles; no hay soporte documentado para castellano u otros idiomas.
- Riesgo de alucinacion en rutas o paradas inexistentes cuando la consulta queda fuera de la distribucion del dataset de entrenamiento.
- Contexto maximo no documentado, lo que impide garantizar conversaciones largas.
- El modelo base Qwen3.5-0.8B mantiene su licencia Apache-2.0, pero el adaptador y los pesos fusionados quedan bajo CC BY-NC-SA 4.0.
- Repositorio reciente (creado el 2026-12-23) y con pocas descargas (62), sin likes ni validacion comunitaria amplia.
- Sin resultados de benchmarks publicados, por lo que no se puede confirmar la calidad de la extraccion `find_route`.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/sebekblessing/jakoffline-qwen3.5-0.8b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo fusionado y GGUFs: https://huggingface.co/sebekblessing/jakoffline-qwen3.5-0.8b
- Dataset: https://huggingface.co/datasets/sebekblessing/jakoffline-jakarta-transit-dataset
- Codigo de aplicacion (jakoffline-rs): mencionado como repositorio AGPL-3.0 en la model card; URL no disponible.
