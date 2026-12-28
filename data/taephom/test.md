# Taephom/Test

## Resumen

Taephom/Test es una conversión cuantizada en formato Basalt (version 2) del modelo Dongfangshuo-Qwen4-35B-A3B-NSFW-v1, una variante fine-tuneada con arquitectura Qwen4 de tipo mixture-of-experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. El repositorio, publicado por el usuario Taephom el 25 de diciembre de 2026, empaqueta los pesos en un único archivo `.basalt` de 44,1 GB (41,05 GiB) que combina expertos enrutados en NVFP4 nativo, una tabla PLE (per-layer token embedding) en Q8_0 y un drafter MTP para decodificación especulativa.

El modelo está orientado a generación de texto en chino e inglés, con soporte de visión mediante un vision tower incluido en el paquete, y se distribuye con la etiqueta `not-for-all-audiences` por el carácter NSFW del fine-tune base. Su relevancia actual radica en que demuestra una cadena de conversión sin pérdida desde `compressed-tensors` NVFP4 a un formato de empaquetado único que carga 19,9 GiB en 16 segundos y alcanza unos 120 tokens por segundo en una GPU consumer de 16 GB, lo que reduce sustancialmente los requisitos de hardware frente al checkpoint original.

La licencia se declara como `other` sin términos detallados en la información disponible, por lo que cualquier uso comercial exige revisar la licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE con capas de atención, Gated DeltaNet y expertos compartidos; incluye MTP drafter y vision tower |
| Parametros totales | 35B (según el nombre del modelo base; no se detalla desglose exacto) |
| Parametros activos | 3B (según el nombre del modelo base) |
| Longitud de contexto | 128.000 tokens (configuración de referencia documentada) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), Q8_0 (tabla PLE), dense_i8, head_i8, hc_fp8, BF16 en capas sensibles del checkpoint fuente, q2_0 en expertos MTP |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | other (sin detalle de términos) |
| Formato de pesos | Basalt format version 2 (archivo único, 44.073.094.894 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts derivado de la familia Qwen4, con 40 capas y 256 expertos por capa enrutados (sección `experts`, 16,875 GiB, tipo 40 en Basalt). Además de los expertos enrutados, la arquitectura combina capas de atención, capas Gated DeltaNet, expertos compartidos y matrices de hiperconexión (`hc_fp8`, 0,329 GiB). El paquete incluye también un drafter MTP (`mtp/*`, 0,252 GiB, con expertos q2_0 y `draft_vocab`) y un vision tower (`vision/*`, 0,856 GiB) convertido desde `model.visual.*`.

La conversión se realizó en dos etapas documentadas. Primero se importó sin pérdida el checkpoint `nvfp4-pack-quantized` calibrado: los expertos enrutados se transfirieron bit a bit (E2M1 y escalas UE4M3) a bloques NVFP4 nativos de Basalt sin dequantizar ni recuantizar; el backbone no experto (dense_i8, head_i8, hc_fp8 y tensores densos) se cuantizó desde BF16 una sola vez. Segundo, se sustituyó la tabla `per_layer_token_embd.weight` de dimensión [128, 160003584] de IQ4_NL (11,52 GB) por Q8_0 (21,76 GB), extraída byte a byte de un GGUF Q4_K_M imatrix del modelo base. El resto de secciones permanece idéntico al paquete convertido. No se dispone de datos sobre el entrenamiento del fine-tune NSFW (tokens, dataset, RLHF o DPO).

## Capacidades

- Generación de texto en chino e inglés con modo de razonamiento estructurado (etiquetas think), con `reasoning_effort` recomendado en `low`.
- Soporte de visión mediante el vision tower incluido, configurable en modo `dynamic`.
- Decodificación especulativa con drafter MTP integrado (tasa de aceptación de borrador documentada del ~40%).
- Contexto largo de hasta 128.000 tokens con KV cache cuantizada en int8.
- Procesamiento por capas mediante tablas PLE (per-layer embeddings) en Q8_0, que aportan capacidad efectiva de conocimiento adicional.
- Capacidad de seguir formatos de chat propios de Qwen4 (delimitadores `im_start`, sistema, usuario, asistente) siempre que el runtime respete la codificación correcta.
- No se documentan capacidades de tool calling, function calling, uso de agentes ni audio en la información disponible.

## Casos de uso

- Roleplay y narración interactiva: el contexto de 128.000 tokens y el carácter NSFW del fine-tune lo hacen adecuado para conversaciones multi-turno extensas con memoria de largo plazo.
- Generación de texto creativo en chino e inglés: el ajuste sobre un Qwen4 de 35B mantiene calidad lingüística en ambos idiomas con latencia baja gracias al drafter MTP.
- Inferencia en equipos consumer: con 19,9 GiB cargados y ~120 tok/s en una RTX 5060 Ti de 16 GB, permite servir el modelo en estaciones de trabajo modestas sin GPU de datacenter.
- Análisis de imágenes con texto (`vision: dynamic`): el vision tower integrado permite describir, etiquetar o conversar sobre imágenes, aunque la información disponible no detalla benchmarks multimodales.
- Servicio de chat local con clientes compatibles (SillyTavern u otros): el paquete incluye notas detalladas para parchear `serve/models/qwen4_encoding.py` y evitar la pérdida del bloque de pensamiento a partir del segundo turno.
- Evaluación de pipelines de cuantización NVFP4: sirve como referencia reproducible de conversión sin pérdida de expertos enrutados y de sustitución selectiva de tablas PLE para investigadores que estudian formatos de empaquetado.
- Prototipado de decodificación especulativa: la integración nativa del drafter MTP y la tasa de aceptación documentada permiten medir y optimizar configuraciones de inferencia

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única medición incluida es una prueba de rendimiento de inferencia en hardware consumer:

| Prueba | Configuración | Resultado |
|---|---|---|
| Carga y velocidad | RTX 5060 Ti 16 GB + 32 GB RAM + i5-12600KF, 128K contexto, kv int8, drafter mtp, vision dynamic | 19,9 GiB cargados en 16 s, ~120 tok/s de decodificación, ~40% de aceptación de borrador MTP |

## Requisitos de hardware

- VRAM estimada para inferencia: 19,9 GiB en la configuración probada (128K de contexto, KV int8, drafter MTP y visión dinámica); el archivo de pesos ocupa 41,05 GiB en disco.
- GPU recomendadas: RTX 5060 Ti de 16 GB con 32 GB de RAM del sistema como mínimo validado; GPUs con 24 GB o más (RTX 4090, RTX 5090) o GPUs de datacenter (A100, H100) permitirían mayor contexto o margen de memoria.
- Cabe en GPU consumer siempre que se use el offload parcial a RAM o una GPU de 16 GB con la configuración documentada; no se garantiza que quepa íntegro en VRAM de 16 GB.
- Opciones de despliegue: el formato `.basalt` exige Basalt 0.8.0 o superior (configuración vía `basalt_config.json` con `kv: int8`, `max-context: 128000`, `drafter: mtp`, `vision: dynamic`). Para runtimes basados en Jinja (llama.cpp, LM Studio) la model card indica que existe una plantilla Jinja de referencia, si bien no se incluye su contenido completo en la información disponible. No se documenta compatibilidad directa con vLLM, Ollama o TGI.
- Latencia y throughput estimados: ~120 tok/s de decodificación en la configuración validada; tiempo de carga de 16 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Taephom/Test (Dongfangshuo-Qwen4-35B-A3B-NSFW-v1 NVFP4 Q8 PLE) | 35B totales / 3B activos | 128K | Basalt v2, 44,1 GB | other | Conversión NVFP4 + Q8 PLE con MTP y visión; 1.545 descargas |
| dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1 | 35B totales / 3B activos | no disponible | compressed-tensors NVFP4 | no disponible | Checkpoint fuente sin cuantización Q8 de la tabla PLE |
| Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-Q4_K_M-imatrix (GGUF) | 35B totales / 3B activos | no disponible | GGUF Q4_K_M | no disponible | Formato alternativo para llama.cpp; fuente de la tabla PLE Q8_0 |

No se dispone de otros datos comparativos (benchmarks, latencia o requisitos de hardware) para los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está etiquetado como `not-for-all-audiences`: el contenido NSFW del fine-tune lo hace inapropiado para despliegues generalistas sin filtros.
- Licencia `other` sin términos explícitos: no se puede asumir uso comercial libre; es imprescindible consultar la licencia del modelo base y del checkpoint original.
- Solo se declaran soporte para chino e inglés; el comportamiento en otros idiomas no está documentado.
- La model card advierte de que el código estándar de Basalt (`serve/models/qwen4_encoding.py`) omite el salto de línea tras la etiqueta de apertura de pensamiento e inyecta bloques vacíos en turnos históricos, lo que provoca que el modelo deje de razonar a partir del segundo turno si el cliente no devuelve `reasoning_content`. Se requiere aplicar los tres parches documentados.
- El archivo de pesos ocupa 41,05 GiB en disco y requiere 19,9 GiB de memoria durante la inferencia en la configuración recomendada; con contextos de 128K y KV en int8, la memoria puede crecer según la longitud real de las secuencias.
- `reasoning_effort` debe fijarse en `"low"`; desviarse de los parámetros de muestreo recomendados (temperatura 0,72, top_p 0,92, top_k 40, min_p 0,05, repetition_penalty 1,03, presence_penalty 0,05) puede degradar la coherencia.
- El modelo es un fine-tune NSFW con riesgo genérico de alucinación y sesgos de los datos de entrenamiento, no evaluados en la información disponible.
- Solo 1 "me gusta" y datos limitados de la comunidad: la madurez del paquete es baja y conviene validar su comportamiento en producción.
- Requiere Basalt 0.8.0 o superior; otros runtimes no tienen compatibilidad nativa garantizada con el formato `.basalt`.

## Enlaces

- Hugging Face: https://huggingface.co/Taephom/Test
- Modelo base: https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1
- GGUF de referencia (Q4_K_M imatrix) del modelo base: no disponible como enlace directo en la información.
