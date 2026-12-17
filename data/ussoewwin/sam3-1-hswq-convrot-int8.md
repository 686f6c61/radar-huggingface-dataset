# ussoewwin/SAM3.1-HSWQ-ConvRot-INT8

## Resumen

SAM 3.1 HSWQ ConvRot INT8 es una version cuantizada del modelo Segment Anything Model 3.1 (SAM 3.1) en su variante Multiplex, publicada por el usuario ussoewwin. Se trata de un checkpoint de segmentacion de imagen y video derivado de facebook/sam3.1 y Comfy-Org/sam3.1, orientado a su uso dentro de ComfyUI mediante el nodo estandar UNetLoader. La cuantizacion aplicada, denominada HSWQ ConvRot INT8 (Hybrid-Sensitivity-Weighted-Quantization), convierte a int8 un subconjunto selectivo de capas Linear (41 de las 221 activas en tiempo de ejecucion), manteniendo el resto del checkpoint en FP16.

El modelo resuelve el problema de la segmentacion promptable y el tracking de objetos en video con una arquitectura disenada para "multiplexar" multiples prompts y objetos. Su relevancia practica es limitada: la reduccion de tamano frente al FP16 de origen es de apenas ~0.4% (1.738,2 MB frente a 1.745,5 MB), por lo que el beneficio de la cuantizacion es marginal en terminos de huella en disco. El repo ocupa 3,9 GB en total y no registra descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 3.1 Multiplex (Segment Anything Model 3.1, segmentacion promptable) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | HSWQ ConvRot INT8 (`int8_tensorwise`) en 41 de 221 capas Linear; resto en FP16 |
| Idiomas soportados | no disponible (no aplica; modelo de vision) |
| Licencia | SAM License (Meta) para los pesos; tooling HSWQ bajo AGPL-3.0 |
| Formato de pesos | safetensors (`sam3.1_multiplex_hswq_convrot_int8.safetensors`, ~1.738,2 MB) |

## Arquitectura y entrenamiento

El modelo base es SAM 3.1 Multiplex, la variante de Segment Anything Model 3.1 desarrollada por el equipo de Segment Anything de Meta. SAM es una familia de modelos de segmentacion de imagenes promptables (con puntos, cajas o mascaras como prompt) y, en sus versiones 2 y 3, con capacidad de seguimiento de objetos en video. La variante Multiplex esta disenada para procesar multiples prompts y objetos simultaneamente en una misma pasada.

El checkpoint publicado no es un entrenamiento nuevo, sino una cuantizacion post-entrenamiento del modelo Comfy-Org/sam3.1. El proceso HSWQ (Hybrid-Sensitivity-Weighted-Quantization) aplica una cuantizacion ponderada por sensibilidad hibrida que decide que capas Linear toleran int8 y cuales permanecen en FP16. En este checkpoint concreto solo se cuantizan 41 de las 221 capas Linear activas en runtime, lo que explica la reduccion de tamano de ~0.4% frente al FP16 de origen. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o si hubo etapas de ajuste fino, al ser un derivado de un modelo ya publicado.

## Capacidades

- Segmentacion de imagenes promptable (puntos, cajas, mascaras).
- Segmentacion de video y seguimiento de objetos a lo largo de fotogramas.
- Modo Multiplex: manejo de multiples prompts y objetos en una misma inferencia.
- Integracion nativa en ComfyUI a traves de UNetLoader / Load Diffusion Model, con deteccion automatica de la cabecera `comfy_quant` para ejecutar operaciones INT8 Tensor Core.
- Compatible con el nodo HSWQ SAM3 Loader del repositorio ComfyUI-HSWQ-Loader-and-Tools.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, ni razonamiento multi-paso, ni capacidades multilingues.

## Casos de uso

- Segmentacion interactiva en flujos de edicion de imagen dentro de ComfyUI: el modelo recibe un prompt (punto o caja) y devuelve la mascara del objeto, integrándose en pipelines de inpainting o composicion.
- Rotoscopia y seguimiento en video: SAM 3.1 Multiplex permite mantener la mascara de un objeto a lo largo de los fotogramas, util para postproduccion y efectos visuales.
- Segmentacion por lotes de multiples objetos: el modo Multiplex procesa varios prompts en una pasada, adecuado para catalogacion de imagenes o anotacion automatica de datasets.
- Generacion de datos de entrenamiento: producir mascaras de alta calidad para entrenar modelos downstream de deteccion o segmentacion semantica.
- Preprocesado en pipelines de vision por computador: separar regiones de interes antes de aplicar clasificadores u OCR.
- Prototipado en entornos con recursos limitados: aunque la reduccion de tamano es marginal (~0.4%), la ejecucion INT8 en Tensor Cores puede ofrecer ventajas de latencia en GPU compatibles.
- Auditoria de seguridad de pesos: el autor publica un informe de backdoor audit asociado al proceso de cuantizacion, util si se requiere trazabilidad de la procedencia del checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint pesa ~1.738,2 MB en disco, por lo que se requiere al menos ~2 GB de VRAM para cargar los pesos, mas overhead de activaciones (no cuantificado en la informacion).
- GPU recomendadas: no disponible. La ejecucion INT8 Tensor Core sugiere GPUs con soporte INT8 (Ampere o posteriores, p. ej. RTX 30/40, A100, H100), pero no se confirma en la documentacion.
- Compatibilidad con GPU de consumo: probable en GPUs con >=4 GB de VRAM, aunque no se especifica.
- Opciones de despliegue: ComfyUI (UNetLoader nativo), HSWQ SAM3 Loader (repositorio del autor). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de segmentacion).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAM 3.1 HSWQ ConvRot INT8 (este) | Segmentacion imagen/video, cuantizado INT8 parcial | ~1.738,2 MB (checkpoint) | no disponible | SAM License (pesos) / AGPL-3.0 (tooling) | Hugging Face (ussoewwin) |
| Comfy-Org/sam3.1 | Segmentacion imagen/video, FP16 | ~1.745,5 MB (checkpoint) | no disponible | SAM License | Hugging Face |
| facebook/sam3.1 | Segmentacion imagen/video, FP16 | no disponible | no disponible | SAM License | Hugging Face |

La diferencia principal frente al modelo base es la cuantizacion selectiva de 41 capas Linear a int8, con una reduccion de tamano de ~0.4%. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- La reduccion de tamano es marginal (~0.4% frente al FP16), por lo que el beneficio practico de esta cuantizacion es escaso en terminos de almacenamiento.
- No hay benchmarks publicados que confirmen que la calidad de segmentacion se mantiene tras la cuantizacion.
- Licencia SAM License de Meta para los pesos: es necesario revisar los terminos de uso comercial en el enlace de licencia antes de desplegar en produccion.
- El tooling HSWQ esta bajo AGPL-3.0, lo que puede afectar a la distribucion de derivados.
- Modelo de vision: no soporta texto, tool calling ni agentes.
- Autor y repositorio con 0 descargas y 5 likes: no hay evidencia de comunidad ni de validacion externa.
- El autor publica un backdoor audit, pero su alcance y conclusiones no se detallan en la informacion disponible; conviene revisarlo antes de usar en entornos sensibles.
- No se especifican requisitos de VRAM ni latencias, lo que dificulta planificar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/ussoewwin/SAM3.1-HSWQ-ConvRot-INT8
- Modelo base (Comfy-Org): https://huggingface.co/Comfy-Org/sam3.1
- Modelo base (Meta): https://huggingface.co/facebook/sam3.1
- Framework HSWQ: https://github.com/ussoewwin/Hybrid-Sensitivity-Weighted-Quantization
- Loader ComfyUI: https://github.com/ussoewwin/ComfyUI-HSWQ-Loader-and-Tools
- Backdoor audit: https://github.com/ussoewwin/Hybrid-Sensitivity-Weighted-Quantization/blob/main/md/backdoor/Backdoor_Audit_Verdicts.md
- Licencia SAM: https://github.com/facebookresearch/sam3/blob/main/LICENSE
- Licencia Comfy-Org: https://huggingface.co/Comfy-Org/sam3.1/blob/main/LICENSE
