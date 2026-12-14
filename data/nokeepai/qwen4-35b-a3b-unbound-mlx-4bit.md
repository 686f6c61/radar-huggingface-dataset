# nokeepai/Qwen4-35B-A3B-Unbound-MLX-4bit

## Resumen

Qwen4-35B-A3B-Unbound-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Qwen4-35B-A3B-Unbound, un derivado "abliterated" (sin censura) del Qwen4-35B-A3B de Alibaba. Lo publica nokeepai (nokeep labs), un tercero independiente, y esta pensado especificamente para ejecutarse en Apple silicon mediante la libreria mlx-vlm. El modelo base Qwen4-35B-A3B es un transformer de tipo MoE (mixture of experts) con 35.000 millones de parametros totales y 3.000 millones activos por token, capacitado para tareas de texto e imagen (pipeline image-text-to-text).

La relevancia de esta ficha esta en que ofrece una via practica de ejecutar un modelo grande con capacidades multimodales y de razonamiento en hardware de consumo Apple, manteniendo tool calling y generacion de codigo. El autor corrige en la version 1.4 problemas del modelo original: respuestas en idioma incorrecto, inestabilidad en llamadas a herramientas y falta de espacio para responder tras el razonamiento. El peso completo en 4 bits ocupa 32,65 GB, con grupo de cuantizacion de tamano 64.

Conviene subrayar que se trata de una cuantizacion de un modelo "uncensored": puede responder a peticiones daninas, por lo que requiere moderacion externa en cualquier despliegue de produccion. La licencia declarada es Apache 2.0, aunque el aviso del autor remite a condiciones de atribucion para uso alojado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal texto-imagen |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits MLX (group size 64); existen variantes 6-bit y 8-bit |
| Idiomas soportados | no disponible (tags indican multilingual; pruebas con aleman y ruso) |
| Licencia | Apache 2.0 (con termino de atribucion para uso alojado) |
| Formato de pesos | safetensors (MLX), 7 shards + cabeza MTP separada |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B parametros totales y 3B activos, segun la nomenclatura del nombre. Incluye una cabeza MTP (multi-token prediction) separada en `model-mtp.safetensors`, con 76 claves verificadas en el head de 1207. La cuantizacion MLX usa grupo de 64 y mantiene la configuracion por modulo del layout 1.3. El autor verifico la similitud coseno minima de 0,99468 entre un modulo MTP desquantizado y la fuente BF16 1.4.

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base. El autor indica que la version 1.4 corrige problemas del modelo original (idioma incorrecto, tool calls inestables, espacio tras razonamiento) y reporta mejoras medidas en el checkpoint BF16 de referencia: Tool-Eval-Bench sube de 87,0% a 91,7% en tres ejecuciones emparejadas, y MMLU pasa de 233 a 244 respuestas correctas sobre 300. Las pruebas de esta cuantizacion se hicieron con el backend CPU de MLX en Linux, no con Metal de Apple, por lo que no hay mediciones de velocidad en Apple silicon.

## Capacidades

- Generacion de texto conversacional y escritura creativa (roleplay, ficcion).
- Razonamiento con modo de pensamiento (etiquetas think) y espacio para responder despues.
- Generacion de codigo.
- Tool calling / function calling (Tool-Eval-Bench reportado en el modelo base).
- Capacidades multimodales texto-imagen (pipeline image-text-to-text, procesador Qwen4Processor).
- Soporte multilingue segun tags; pruebas de generacion en aleman y ruso.
- Prediccion multi-token (MTP) para aceleracion potencial.
- Modo "uncensored": responde a peticiones que modelos alineados rechazan.

## Casos de uso

- Asistente conversacional local en Mac: el modelo corre en Apple silicon con mlx-vlm y permite conversaciones multi-turno sin enviar datos a la nube, util para prototipos y uso personal.
- Escritura creativa y roleplay: el ajuste "unbound" y la ausencia de censura lo hacen adecuado para narrativa, guiones y personajes sin rechazos por contenido sensible.
- Generacion de codigo en local: soporta tool calling y puede integrarse en editores o scripts de automatizacion en el propio Mac, sin depender de APIs externas.
- Automatizacion de tareas con herramientas: las llamadas a funciones mejoradas en 1.4 permiten encadenar acciones (lectura de archivos, consultas) en flujos de agente.
- Procesamiento de imagenes con texto: al ser image-text-to-text, sirve para describir, resumir o extraer informacion de capturas y documentos escaneados.
- Experimentacion en investigacion: util para estudiar comportamiento de modelos abliterated, sesgos y robustez en entornos controlados.
- Traduccion y generacion multilingue: con soporte para varios idiomas, aunque la calidad por idioma no esta documentada.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden al modelo base BF16, no a esta cuantizacion 4-bit:

| Benchmark | Version 1.3 (BF16) | Version 1.4 (BF16) |
|---|---|---|
| Tool-Eval-Bench | 87,0% | 91,7% |
| MMLU (aciertos/300) | 233 | 244 |

No se han publicado resultados de benchmarks para la cuantizacion MLX 4-bit. El autor indica que no midio calidad de imagen ni aceleracion MTP, y que no hay mediciones de velocidad en Metal, LM Studio u oMLX.

## Requisitos de hardware

- Peso completo de la cuantizacion: 32,65 GB, mas memoria para sistema operativo, contexto y buffers.
- VRAM/unified memory estimada: por encima de 32,65 GB; se recomienda al menos 48 GB de memoria unificada para contexto comodo.
- Hardware objetivo: Apple silicon (Mac con memoria unificada suficiente); no esta pensado para GPU NVIDIA.
- No cabe en GPUs de consumo con 8-16 GB; requiere equipos Apple de gama alta.
- Despliegue: mlx-vlm (`python -m mlx_vlm.generate`), con soporte de Qwen4; el autor menciona LM Studio y oMLX como runners, sin mediciones.
- Latencia y throughput: no disponibles (las pruebas se hicieron en backend CPU de MLX en Linux).
- Verificacion de integridad: `SHA256SUMS.txt` para detectar shards corruptos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-MLX-4bit | 35B totales / 3B activos | no disponible | Apache 2.0 | MLX 4-bit, 6-bit, 8-bit | Este modelo; uncensored, multimodal |
| Qwen4-35B-A3B-Unbound (BF16) | 35B / 3B | no disponible | Apache 2.0 | BF16, GGUF, FP8, NVFP4 | Version sin cuantizar del mismo autor |
| Qwen4-35B-A3B (original) | 35B / 3B | no disponible | no disponible | no disponible | Modelo base de Alibaba, alineado |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": puede responder a peticiones daninas; el propio autor recomienda moderacion independiente y aprobacion para efectos secundarios.
- Riesgo de alucinacion inherente a los modelos de lenguaje; sin datos especificos de esta cuantizacion.
- La cuantizacion 4-bit puede degradar calidad respecto a BF16; no hay benchmarks que lo cuantifiquen.
- Sin mediciones de velocidad en Apple Metal: el rendimiento real en Mac no esta verificado.
- Longitud de contexto no documentada; limita el diseno de aplicaciones con ventanas largas.
- Idiomas soportados no listados oficialmente; calidad por idioma desconocida.
- Licencia Apache 2.0 con termino de atribucion para uso alojado; revisar LICENSE y NOTICE antes de produccion.
- El recuento de parametros (35B/3B) procede del nombre y no esta verificado; no inferir VRAM del tamano del repo (139,1 GB incluye todas las variantes).
- Requiere runner con soporte Qwen4 (mlx-vlm reciente); entornos antiguos pueden fallar.
- Posibles errores de carga de shards (`invalid data offsets`); verificar con SHA256SUMS.txt.

## Enlaces

- Hugging Face: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-4bit
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Variante MLX 6-bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-8bit
- Variante GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Variante FP8: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-FP8
- Variante NVFP4: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-NVFP4
- Variante LoRA: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-LoRA
- Informe de benchmarks: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/blob/v1.4/docs/BENCHMARKS.md
- Changelog: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/blob/v1.4/docs/CHANGELOG.md
- Guia de actualizacion: docs/UPGRADE.md
- Lista SHA-256: SHA256SUMS.txt
- Ajustes de chat (SillyTavern): sillytavern_qwen4_unbound_v1_4.json
- Sitio del autor: https://nokeep.ai/labs/models/qwen4-unbound/
