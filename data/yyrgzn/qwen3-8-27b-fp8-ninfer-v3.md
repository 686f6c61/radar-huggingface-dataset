# yyrgzn/Qwen3.8-27B-FP8-NInfer-v3

## Resumen

Qwen3.8-27B-FP8-NInfer-v3 es un artefacto de inferencia empaquetado por el usuario yyrgzn para el motor NInfer, derivado del checkpoint oficial cuantizado Qwen/Qwen3.8-27B-FP8 de Qwen (Alibaba). No es un modelo nuevo: es una conversión del checkpoint block-wise FP8 oficial a un formato nativo propio del motor NInfer (fichero único `.ninfer` de 28,20 GiB), pensado para ejecutar el modelo multimodal de 27B en GPUs con soporte FP8 como la RTX 4090 o la RTX Pro 6000.

La relevancia de este artefacto es de infraestructura: el checkpoint oficial almacena las proyecciones lineales de texto en E4M3 con una rejilla BF16 `weight_scale_inv` por bloque de 128×128, mientras que NInfer almacena un único scale BF16 por fila de salida (`fp8_row_maxabs`). El conversor decodifica bloque a bloque en FP32 (exacto, sin redondeo) y recodifica por fila, de modo que las rutas de tensor cores con activaciones FP8 pueden ejecutarse directamente en prefill y decode sin de-cuantizar a BF16.

El repositorio tiene 176 descargas y 1 like, licencia Apache-2.0, pipeline `image-text-to-text` y arquitectura declarada `Qwen3_5ForCausalLM`. La model card advierte explícitamente que el artefacto solo sirve para NInfer y no es un checkpoint de Transformers, ni Safetensors, ni GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForCausalLM` (transformer multimodal con torre de texto, torre de visión, MTP y DFlash2) |
| Parametros totales | 27B (según el nombre del modelo base Qwen/Qwen3.8-27B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | FP8 E4M3 row-scaled (258 tensores de texto), Q8 group-32 FP16 (28 tensores MTP), Q4/Q5/Q6 group-64 FP16 (55/54/1 tensores DFlash2), BF16 (627 tensores: visión, gating GDN `a`/`b`, control), FP32/INT32 (96/1) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ninfer` (contenedor propietario NInfer v3, fichero único `Qwen3.8-27B-FP8-v3-full.ninfer`) |

Datos adicionales del artefacto:

| Campo | Valor |
|---|---|
| Tamano del fichero | 30.275.067.136 bytes (28,20 GiB) |
| Tamano del repo | 30,3 GB |
| SHA-256 | `437d1d1aaeb16e20c252fa194471e6d869edab68d04d78198c9b2cf146d31c43` |
| Version de contenedor | 3 |
| Artifact id | `66ef2afa4acd42cfb55dfea28daadb96` |
| Nombre publico del modelo | `qwen3.8-27b-fp8` |
| Objetos almacenados | 1.126 (1.120 tensores y 6 recursos) |
| Plantilla de chat | `qwen3_8.jinja` (por defecto: thinking activado, esfuerzo `xhigh`, razonamiento de turno cerrado retenido) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer multimodal de 27B de la familia Qwen3.8, con torre de texto y torre de visión completa en BF16. El artefacto incluye además pesos MTP (multi-token prediction) en Q8 group-32 y DFlash2 en Q4/Q5/Q6 group-64, que solo se cargan si se seleccionan al arranque. Las proyecciones de atención y MLP estándar de texto, más el embedding de tokens y el output head, van en FP8 E4M3 con un scale BF16 por fila; las proyecciones de gating GDN `a`/`b` se mantienen en BF16 directo porque no son aptas para FP8 por fila.

No se dispone de información sobre datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) en la documentación proporcionada. La model card del artefacto cita que la tarjeta oficial reporta un rendimiento del checkpoint block-wise FP8 casi idéntico al original BF16.

El proceso de conversión es la innovación técnica principal: el lector de compressed-tensors de NInfer resolvía antes solo FP8 por fila (`weight_scale`) y NVFP4, por lo que los checkpoints block-wise fallaban la resolución de firma. Ahora una matriz `F8_E4M3` con `weight_scale_inv` hermano se resuelve como fuente de valores block-wise, tomando la rejilla de `quantization_config.weight_block_size` o derivándola por divisibilidad. La decodificación se verificó bit-exacta contra un oráculo independiente de tabla E4M3 por rejilla BF16 sobre tensores reales (MLP gate/up, `q_proj` de atención completa, `o_proj` de MTP, incluyendo filas que cruzan fronteras de bloque). El error relativo L2 global es de ~2,6% (2,62–2,65% en las familias de proyecciones muestreadas), atribuido al ruido inherente de E4M3 con distinta granularidad de escala; el objeto `a_projection` de GDN es BF16 bit-exacto y el artefacto no contiene NaN.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `image-text-to-text`).
- Comprensión de imagen y texto combinados (torre de visión en BF16 completo).
- Modo de razonamiento con etiquetas think activado por defecto y nivel de esfuerzo `xhigh`, con retención del razonamiento en turnos cerrados.
- Decodificación especulativa mediante pesos MTP (Q8 group-32) y DFlash2 (Q4/Q5/Q6 group-64), cargables opcionalmente al arranque.
- Ejecución nativa con activaciones FP8 en rutas de tensor cores para prefill y decode, con `--kv-dtype fp8` para mantener las matrices de atención en el mismo dtype que los pesos.
- Soporte de plantilla de chat configurable (`--chat-template FILE`).
- Soporte de tool calling, function calling, agentes y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia multimodal local en estación de trabajo: el artefacto permite ejecutar un modelo de 27B con visión en una RTX 4090 de 48 GB o una RTX Pro 6000, con pesos FP8 por fila que evitan de-cuantizar a BF16 antes de las rutas de tensor cores FP8.
- Procesado de documentos con imagen y texto: la torre de visión en BF16 completo más la ventana de contexto del modelo base permiten extraer información de capturas, escaneos o diagramas y continuar la conversación sobre el contenido extraído.
- Asistentes conversacionales con razonamiento visible: el modo thinking activado por defecto con esfuerzo `xhigh` y retención del razonamiento en turnos cerrados encaja en asistentes técnicos que deben justificar sus respuestas.
- Aceleración de prefill en prompts largos: en RTX 4090 48 GB con prompts de 115–117K tokens y la ruta FP8 A8 activa, el prefill promedia 2,48k tokens/s según la medición citada en la model card (issue #794 de ninfer-all).
- Despliegue con decodificación especulativa: activando los pesos MTP o DFlash2 al arranque se reduce la latencia de decode en cargas interactivas donde el throughput por usuario importa más que la memoria disponible.
- Integración en pipelines de servidor con NInfer: el fichero único `.ninfer` con SHA-256 verificable simplifica el aprovisionamiento reproducible de un checkpoint FP8 en infraestructura CUDA con sm_89 o superior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento numérico proporcionado es una medición de prefill: en una RTX 4090 48 GB con prompts de 115–117K tokens y la ruta FP8 A8 activa, el prefill promedia 2,48k tokens/s (issue #794 de ninfer-all). No se indican cifras de decode ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 28,20 GiB; se necesita al menos esa cantidad más overhead de KV cache y activaciones. Con `--kv-dtype fp8` el coste de atención se reduce respecto a BF16.
- GPU recomendadas: RTX 4090 de 48 GB y RTX Pro 6000 (ambas citadas en los tags del repositorio). El artefacto está orientado a GPUs con soporte FP8 (sm_89 en adelante).
- Cabe en GPU de consumo: sí, en una RTX 4090 de 48 GB (versión modificada de 48 GB, no la de 24 GB estándar). En una RTX 4090 de 24 GB no cabe el fichero completo de 28,20 GiB.
- Rutas FP8 A8 en sm_89: requieren compilar el motor con `-DCMAKE_CUDA_ARCHITECTURES=89` y `-DNINFER_SM89_FP8=ON` (opción desactivada por defecto, por lo que una build estándar de sm_89 es solo A16) y arrancar con `--ada-fp8`. Necesita una build del motor posterior a diciembre de 2026, cuando llegaron las unidades FP8 A8 para sm_89.
- Opciones de despliegue: exclusivamente NInfer (librería `ninfer`). No es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers, ya que el formato `.ninfer` es propietario y la model card indica `inference: false` para el pipeline estándar.
- Latencia y throughput: solo se conoce el dato de prefill de 2,48k tokens/s en RTX 4090 48 GB con prompts de 115–117K tokens y ruta FP8 A8 activa. El throughput de decode no está disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Motor |
|---|---|---|---|---|---|
| yyrgzn/Qwen3.8-27B-FP8-NInfer-v3 | 27B | no disponible | `.ninfer` (FP8 row-scaled + Q8/Q4-Q6/BF16) | Apache-2.0 | NInfer |
| Qwen/Qwen3.8-27B | 27B | no disponible | Safetensors BF16 | Apache-2.0 (según modelo base) | Transformers y otros |
| Qwen/Qwen3.8-27B-FP8 | 27B | no disponible | Safetensors FP8 block-wise (E4M3 + `weight_scale_inv` 128×128) | Apache-2.0 | Transformers, vLLM y otros con soporte compressed-tensors |

La diferencia frente a los dos checkpoints oficiales no está en capacidades ni en parámetros, sino en el formato y el motor: el artefacto NInfer reorganiza la cuantización a escala por fila para ejecutar rutas FP8 nativas en NInfer, mientras que los oficiales usan Safetensors y cuantización block-wise. No se dispone de comparativas de rendimiento entre los tres.

## Limitaciones y advertencias

- El artefacto solo es utilizable con NInfer; no es un checkpoint de Transformers, ni Safetensors, ni GGUF. Cualquier pipeline que espere esos formatos fallará.
- La ruta FP8 A8 en sm_89 (RTX 4090) está desactivada por defecto en la compilación y requiere flags específicos (`-DNINFER_SM89_FP8=ON`, `--ada-fp8`) y una build del motor posterior a diciembre de 2026; sin ellos se ejecuta en modo A16.
- El error relativo L2 de ~2,6% frente al checkpoint oficial es ruido de cuantización E4M3 con distinta granularidad de escala; en tareas sensibles a precisión numérica conviene validar contra el modelo BF16.
- Las proyecciones de gating GDN `a`/`b` se mantienen en BF16 por decisión deliberada del conversor; no son aptas para FP8 por fila.
- La plantilla de chat por defecto activa thinking con esfuerzo `xhigh` y retiene el razonamiento en turnos cerrados, lo que aumenta el consumo de tokens de salida y el coste de contexto.
- Sesgos conocidos, riesgo de alucinación, idiomas soportados y restricciones adicionales de licencia: no disponible en la información proporcionada. La licencia es Apache-2.0, que permite uso comercial.
- El repositorio tiene muy poca tracción (176 descargas, 1 like) y fue creado en octubre de 2026; no hay evidencia de validación comunitaria extensa.
- Los pesos de visión y especulativos solo se cargan si se seleccionan al arranque, por lo que el consumo de VRAM real depende de la configuración.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yyrgzn/Qwen3.8-27B-FP8-NInfer-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint FP8 oficial: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- Plantilla de chat `qwen3_8.jinja`: https://github.com/Neroued/ninfer/blob/98dada0e03cb073fd07f905400b5904bc6e82759/tools/chat_templates/qwen3_8.jinja
- Issue con medición de prefill en RTX 4090: https://github.com/iamwavecut/ninfer-all/issues/794#issuecomment-7676797054
