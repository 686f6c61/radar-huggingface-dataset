# StillDeadcode/radiance-vectors

## Resumen

Radiance Vectors es una coleccion de vectores de control en formato GGUF y JSON que la herramienta Radiance descarga bajo demanda cuando se activa la opcion `--control-vector`. No se trata de un modelo generativo, sino de activos auxiliares asociados a arquitecturas concretas de modelos de lenguaje, identificados por la firma estructural `<arch>-<n_embd>-<n_layers>`.

El repositorio lo mantiene el usuario StillDeadcode y contiene vectores derivados de siete modelos distintos: Qwen3.8-Flash-Next, Qwen4-35B-A3B, Kintsugi Inkling-2-Mini, Hy4-Flash, ERNIE-5.5-Flash-Preview, Muse-Glimmer-1.5-30B y DeepSeek-V4.1-Flash-1214. Su relevancia radica en que permite aplicar tecnicas de direccion de activaciones (steering) sobre modelos de distintos tamanos sin entrenar nada nuevo, reutilizando vectores precalculados.

El dato de parametros de pesos completos del Hub (153.600) corresponde al conjunto de ficheros del repositorio, no a un modelo unico. El tamano del repositorio es de 0,0 GB segun los metadatos, probablemente porque los vectores son ligeros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo generativo; son vectores de control ligados a arquitecturas de modelos externos) |
| Parametros totales | 153.600 (metadatos del Hub, conjunto del repositorio) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (cada vector hereda la licencia del modelo o autor de origen) |
| Formato de pesos | GGUF y JSON |

## Arquitectura y entrenamiento

No aplica en el sentido convencional: los ficheros no son pesos de un transformer, sino vectores de control destinados a modificar el comportamiento de modelos externos durante la inferencia. Cada vector se nombra como `<model>-<arch>-<n_embd>-<n_layers>-control-vector.{gguf,json}`, de modo que Radiance los empareja de forma estricta con la identidad estructural del modelo objetivo `<arch>-<n_embd>-<n_layers>`.

Los vectores incluidos son: `qwen3.8-flash-next-qwen4exp-2560-48`, `qwen4-35b-a3b-qwen4exp-2048-40`, `inkling-2-mini-inkling2-2304-24`, `hy4-flash-hyv4flash-3072-42`, `ernie-5.5-flash-preview-ernie55-4096-43`, `muse-glimmer-1.5-30b-museglimmer-6656-52` y `deepseek-v4.1-flash-1214-deepseek41-5120-40`. El ultimo procede de un payload GLP v3 del repositorio `msuiche/DeepSeek-V4.1-Flash-1214-msuiche-cyber-GLP-L40`. No se documenta el metodo de extraccion, el tamano de los datasets empleados ni si hubo entrenamiento adicional.

## Capacidades

- Direccion de activaciones (steering) en modelos compatibles, mediante la opcion `--control-vector` de Radiance.
- Emparejamiento estricto por firma estructural `arch-n_embd-n_layers` para evitar aplicar vectores sobre arquitecturas incompatibles.
- Distribucion en dos formatos: GGUF (consumo directo en el runtime) y JSON (metadatos o representacion alternativa).
- Cobertura de siete arquitecturas distintas de modelos, incluyendo un vector con direccion de rechazo refinada (`Muse-Glimmer-1.5-30B-refusal-direction`).
- No es un modelo conversacional: no genera texto, codigo, vision ni audio por si mismo.
- Soporte de tool calling, agentes y razonamiento multi-paso: no aplica al repositorio en si, sino al modelo sobre el que se aplique el vector.

## Casos de uso

- Moderacion de respuestas: aplicar el vector derivado de `Muse-Glimmer-1.5-30B-refusal-direction` a la arquitectura `museglimmer-6656-52` para reforzar el rechazo de contenidos no deseados sin reentrenar el modelo.
- Evaluacion de seguridad en investigación: medir el efecto de vectores de steering sobre la tasa de cumplimiento de peticiones sensibles, comparando resultados con y sin vector.
- Control de estilo y tono: aplicar vectores sobre modelos Qwen o ERNIE para ajustar la formalidad o la concision de las respuestas en aplicaciones de atencion al cliente.
- Ajuste ligero de comportamiento en despliegues locales: cambiar el comportamiento del modelo mediante un fichero GGUF de pocos MB, evitando fine-tuning y ahorrando VRAM y tiempo de entrenamiento.
- Experimentacion reproducible: al fijar la firma `<arch>-<n_embd>-<n_layers>`, los resultados son replicables entre maquinas con el mismo modelo base.
- Investigacion sobre interpretabilidad: analizar como determinadas direcciones en el espacio de activaciones alteran la salida del modelo en tareas concretas.
- Evaluacion comparativa entre modelos: probar el mismo concepto de steering en siete arquitecturas distintas, incluida la variante GLP v3 sobre DeepSeek-V4.1-Flash.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Los vectores son ficheros ligeros: los metadatos del Hub reportan 0,0 GB de tamano de repositorio, por lo que el almacenamiento adicional es despreciable.
- La VRAM necesaria viene determinada por el modelo base al que se aplican los vectores, no por el repositorio.
- GPU recomendadas: dependen del modelo objetivo; no hay recomendaciones especificas en la informacion disponible.
- Opciones de despliegue: Radiance con `--control-vector` activado, y consumo de variantes GGUF en runtimes compatibles con GGUF. No se documentan opciones como vLLM, TGI, llama.cpp u Ollama para estos vectores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo / repositorio | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Radiance Vectors (este repo) | Vectores de control (GGUF/JSON) | no disponible (153.600 en metadatos del repo) | no disponible | Heredada por vector | Hugging Face |
| Modelo base Qwen4-35B-A3B | LLM MoE | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Modelo base Hy4-Flash | LLM | no disponible | no disponible | Tencent HY License | Hugging Face |
| Modelo base DeepSeek-V4.1-Flash-1214 | LLM | no disponible | no disponible | MIT / Apache-2.0 | Hugging Face |

La comparativa directa con otros repositorios de vectores de control no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Los vectores solo funcionan con la arquitectura exacta indicada en el nombre; cualquier discrepancia en `arch`, `n_embd` o `n_layers` provoca un emparejamiento fallido.
- Licencia no disponible a nivel de repositorio: cada vector queda gobernado por la licencia del modelo o autor de origen (por ejemplo, Qwen Community License 1.0, Apache-2.0, Tencent HY License, MIT). Es obligatorio revisar la licencia individual antes de uso comercial.
- No hay informacion sobre sesgos, tasas de alucinacion ni degradacion de calidad tras aplicar los vectores.
- La ausencia de benchmarks publicados impide validar el efecto real de los vectores.
- El repositorio no incluye el codigo de Radiance; se asume que el usuario debe disponer de esa herramienta para aplicar los vectores.
- El valor de parametros (153.600) y el tamano de 0,0 GB parecen corresponder a metadatos del Hub y no deben interpretarse como especificaciones de un modelo generativo.

## Enlaces

- https://huggingface.co/StillDeadcode/radiance-vectors
- Repositorio de origen del vector GLP v3: `msuiche/DeepSeek-V4.1-Flash-1214-msuiche-cyber-GLP-L40` (no se proporciona URL directa)
- Repositorio de origen del vector de rechazo: `alesha-pro/Muse-Glimmer-1.5-30B-refusal-direction` (no se proporciona URL directa)
- Licencia Qwen Community License 1.0: `LICENSE.qwen-community-1.0.txt` (incluida en el repositorio)
