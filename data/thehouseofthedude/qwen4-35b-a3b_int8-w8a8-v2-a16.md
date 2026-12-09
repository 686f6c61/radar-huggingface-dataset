# TheHouseOfTheDude/Qwen4-35B-A3B_INT8-W8A8-v2-a16

## Resumen

Qwen4-35B-A3B_INT8-W8A8-v2-a16 es una cuantizacion post-entrenamiento (PTQ) del modelo multimodal Qwen4-35B-A3B de Alibaba, publicada por el usuario TheHouseOfTheDude bajo licencia Apache 2.0. El modelo base es un Mixture-of-Experts (MoE) disperso nativo multimodal, con 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token, disenado para contextos de hasta un millon de tokens, uso de herramientas, razonamiento y codigo agentico. Esta version cuantizada emplea la tecnica Intel AutoRound para producir pesos INT8 con activaciones INT8 dinamicas por token en la mayoria de las capas, aislando ciertas proyecciones sensibles en un esquema W8A16 para preservar la precision.

La relevancia de esta ficha radica en que el checkpoint esta optimizado especificamente para servir el modelo en GPUs NVIDIA Ampere (SM80/SM86), como la A100 de 80 GB o la CMP 170HX de 64 GB, donde los nucleos de tensor FP8 nativos no estan disponibles y los kernels INT8 de CUTLASS y Triton ofrecen el mejor rendimiento. No obstante, el autor advierte explicitamente de que no es compatible con GPUs Blackwell (SM100/SM120) por limitaciones del kernel `scaled_mm` de vLLM.

Se trata de un artefacto de cuantizacion, no de un modelo nuevo: hereda las capacidades del Qwen4-35B-A3B original (vision nativa, contexto de 1M tokens, decodificacion especulativa MTP) pero requiere vLLM como unico motor de inferencia valido, dado que los pesos empaquetados INT8 W8A8/W8A16 no funcionan con `transformers.from_pretrained` convencional. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que es una publicacion reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 40 capas con atencion lineal Gated DeltaNet y Qwen Sparse Attention con indexer aprendido; 4-stream gated residuals (hyper-connections) |
| Parametros totales | 35B (modelo base) |
| Parametros activos | ~3B por token (MoE top-8 de 256 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1M tokens (modelo base) |
| Tipos de cuantizacion | INT8 W8A8 dominante (pesos per-channel simetricos, activaciones dinamicas per-token) + islas W8A16 en proyecciones norm-fed; torre de vision, tabla PLE y cabeza MTP en BF16 sin tocar |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (9 shards + `model_extra_tensors.safetensors` para la capa MTP BF16), formato compressed-tensors mixed-precision |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE dispersa con 40 capas de decoder hibridas organizadas en 10 bloques de 3 capas de atencion lineal Gated DeltaNet seguidas de 1 capa de Qwen Sparse Attention con indexer aprendido. Cada capa contiene 256 expertos enrutados (top-8 activos) mas 1 experto compartido, con `hidden_size=2048` y `moe_intermediate_size=512`. Incorpora ademas residuales conmutados de 4 flujos (hyper-connections) con proyecciones de mezcla de rango 256, una tabla de embeddings n-gram por capa (PLE/Engram) de aproximadamente 38,15 GiB en BF16 disenada para residir en RAM de host o NVMe, una torre de vision nativa de 27 bloques con merger multimodal, y una capa MTP (Multi-Token Prediction) completa para decodificacion especulativa con aproximadamente el doble de tokens aceptados por paso.

La cuantizacion se realizo con Intel AutoRound 0.17.0, un metodo iterativo de redondeo con gradiente de signo y optimizacion de clipping, no RTN ni AWQ/GPTQ. Se ajusto bloque a bloque sobre las 40 capas del decoder con 400 iteraciones por bloque, usando la ruta nativa `linear_grouped` (`torch.grouped_mm`) para MoE y un conjunto de calibracion de 512 muestras de hasta 8192 tokens, con un coste aproximado de 6 horas en una RTX PRO 6000 Blackwell. El esquema resultante mantiene el grueso del computo MoE y denso en INT8xINT8 real sobre tensor cores (grupo `group_0`, 30.880 modulos), mientras aisla 150 modulos de proyecciones norm-fed (QSA q/k/v y GDN in_proj) en un esquema W8A16 (`group_1`) para proteger la precision. La torre de vision, la tabla PLE y la cabeza MTP se preservan intactas en BF16.

## Capacidades

- Generacion de texto y conversacion multimodal (pipeline `image-text-to-text`).
- Razonamiento de multiples pasos y modo de pensamiento (thinking) heredado del modelo base.
- Generacion de codigo y tareas de programacion agentica de largo horizonte.
- Uso de herramientas y function calling (tool calling) para integracion en agentes.
- Razonamiento matematico y resolucion de problemas.
- Capacidades multilingues limitadas a ingles y chino.
- Vision nativa: procesamiento de imagenes mediante torre de vision de 27 bloques y merger multimodal.
- Contexto largo de hasta 1M tokens para documentos extensos y conversaciones multi-turno prolongadas.
- Decodificacion especulativa mediante cabeza MTP preservada en BF16 (aprox. 2x tokens aceptados por paso).

## Casos de uso

- Atencion al cliente automatizada multilingue (en/zh): el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, manteniendo el historial completo de interacciones sin truncamiento y con latencia reducida gracias a los 3B parametros activos por token.
- Generacion de codigo en produccion: soporta tool calling y razonamiento agentico, por lo que puede integrarse en pipelines de CI/CD para revision automatica de parches, generacion de tests o resolucion de issues con acceso a herramientas externas.
- Agentes autonomos de largo horizonte: la combinacion de contexto de 1M tokens y decodificacion especulativa MTP lo hace adecuado para tareas que requieren planificacion extendida y multiples llamadas a herramientas sin perder el estado de la conversacion.
- Analisis de documentos e imagenes: al ser un modelo nativo image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con texto en un mismo prompt, util para extraccion de datos o soporte tecnico visual.
- Asistente de investigacion y sintesis: el contexto de 1M tokens permite ingerir articulos completos o bases documentales extensas y generar resumenes o comparativas con trazabilidad de fuentes.
- Servicio de inferencia de alto throughput en infraestructura Ampere existente: al estar optimizado para A100 80 GB y CMP 170HX 64 GB con kernels INT8 de CUTLASS y Triton, permite desplegar el modelo en parques de GPU sin FP8 nativo manteniendo un rendimiento competitivo.
- Razonamiento matematico y tutorizacion: capacidades de razonamiento de multiples pasos heredadas del modelo base, utiles para plataformas educativas o validacion de calculos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa aproximadamente 75 GB en disco, de los cuales unos 39 GB corresponden a la tabla PLE BF16, pensada para residir en RAM de host o NVMe en lugar de VRAM. El resto de pesos cuantizados debe caber en GPU; se recomienda planificar al menos 40-50 GB de VRAM para los pesos INT8 y las islas W8A16, mas el espacio de cache KV para el contexto utilizado.
- GPUs recomendadas: NVIDIA Ampere SM80/SM86, en concreto CMP 170HX (64 GB), A100 80 GB, o configuraciones de 2x 24 GB / 32 GB con `-tp 2` (RTX 3090, A6000). Tambien funciona en Ada/Hopper (SM89/SM90).
- GPU de consumo: cabe en consumer GPU de 24 GB solo con tensor parallelism de 2 tarjetas; una unica RTX 4090 (24 GB) no es suficiente para el conjunto completo. La tabla PLE debe alojarse fuera de VRAM.
- No compatible con Blackwell (SM100/SM120): el kernel CUTLASS INT8 `scaled_mm` de vLLM esta restringido a SM < 100. En Blackwell debe usarse una build FP8, MXFP8 o NVFP4.
- Opciones de despliegue: exclusivamente vLLM (formato compressed-tensors), con `--trust-remote-code` obligatorio. Requiere vLLM >= 0.35.0rc1.dev267+g937ab3837 (se recomienda nightly de Dec 6 o posterior para el kernel Triton de hyper-connection en SM8x), Transformers >= 5.26.0, `tiktoken` y `xgrammar`. No soporta inferencia directa con `transformers.from_pretrained`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Motor | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B_INT8-W8A8-v2-a16 (esta ficha) | 35B | ~3B | 1M | Apache 2.0 | vLLM (compressed-tensors) | Cuantizacion INT8 W8A8 + islas W8A16, optimizada para Ampere |
| Qwen4-35B-A3B (base) | 35B | ~3B | 1M | Apache 2.0 | transformers, vLLM | Pesos BF16 originales, sin cuantizar |
| Alternativas de cuantizacion W8A16/W4A16 del mismo base | 35B | ~3B | 1M | Apache 2.0 | vLLM | Solo pesos cuantizados, activaciones en 16 bits; menor aceleracion en Ampere |
| Builds FP8/MXFP8/NVFP4 del mismo base | 35B | ~3B | 1M | Apache 2.0 | vLLM | Requieren Blackwell o Hopper con soporte FP8; no disponibles en Ampere |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para cuantificar diferencias de precision o throughput entre estas variantes.

## Limitaciones y advertencias

- Restriccion de hardware severa: no funciona en GPUs Blackwell (SM100/SM120) por limitacion del kernel INT8 de vLLM; en esas plataformas hay que recurrir a builds FP8, MXFP8 o NVFP4.
- Dependencia estricta de versiones: requiere vLLM >= 0.35.0rc1.dev267+g937ab3837 y Transformers >= 5.26.0, ademas de `tiktoken` y `xgrammar`; versiones anteriores pueden fallar o degradar el rendimiento.
- No soporta inferencia con `transformers.from_pretrained`; el checkpoint esta pensado exclusivamente para vLLM con `--trust-remote-code`.
- La tabla PLE de aproximadamente 39 GB debe alojarse en RAM de host o NVMe, no en VRAM; un mal dimensionamiento del host puede provocar cuellos de botella o fallos de carga.
- La cuantizacion INT8 puede introducir perdida de precision respecto al modelo BF16 original; el autor aisla las proyecciones norm-fed en W8A16 precisamente para mitigarlo, pero no se han publicado metricas de degradacion en la informacion disponible.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero al ser una cuantizacion de terceros conviene verificar la procedencia y los terminos del modelo base antes de desplegar en produccion.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria ni evidencia de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TheHouseOfTheDude/Qwen4-35B-A3B_INT8-W8A8-v2-a16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Intel AutoRound: no disponible en la informacion proporcionada
- Paper o blog del modelo base: no disponible en la informacion proporcionada
- Repositorio vLLM: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
