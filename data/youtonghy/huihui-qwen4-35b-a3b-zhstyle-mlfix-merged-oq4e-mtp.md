# youtonghy/Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged-oQ4e-mtp

## Resumen

Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged-oQ4e-mtp es una conversion cuantizada en formato MLX `oQ4e` (precision mixta guiada por datos) del modelo `huihui-ai/Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged`, publicada por el usuario `youtonghy`. El modelo base es un merge de dos LoRA (estilo chino y correccion multilingue) sobre `Qwen/Qwen4-35B-A3B`, un modelo MoE multimodal de 35B parametros totales y 3B activos con arquitectura hibrida de atencion lineal y atencion completa indexada.

La relevancia de esta ficha radica en que preserva intactos dos componentes criticos del modelo original: el codificador visual multimodal en BF16 (`vision_tower.*`) y la cabeza nativa de Multi-Token Prediction (`mtp.*`), lo que habilita decodificacion especulativa acelerada en el runtime `oMLX`. Ademas, mantiene la tabla de embeddings N-gram PLE de 10M de vocabulario en 4 bits con soporte de mmap sobre SSD, lo que permite ejecutar el modelo en equipos Apple Silicon sin cargar toda la tabla en RAM residente.

El modelo esta pensado para inferencia en Apple Silicon (mlx, omlx) y su pipeline declarado es `image-text-to-text`, por lo que cubre tanto generacion de texto como comprension de imagenes, con enfasis en prosa en chino natural y ausencia de intrusiones de palabras en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration: MoE disperso hibrido multimodal (40 capas decoder: 30 de atencion lineal + 10 de atencion completa/indexada con QSA sparse indexer), 256 expertos enrutados (top-8 activos) + experto compartido, hyper-connections de 4 streams, vision tower de 27 capas, cabeza MTP nativa de 1 capa |
| Parametros totales | 35B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun el nombre del modelo; recuento no verificado) |
| Longitud de contexto | 1M tokens (segun la model card del modelo base) |
| Tipos de cuantizacion | oQ4e (precision mixta: affine 8-bit group_size=64 en 501 modulos, affine 8-bit group_size=128 en 123 modulos, affine 6-bit group_size=64 en lm_head, affine 4-bit group_size=64 en expertos MoE enrutados, N-gram affine 4-bit group_size=32 en 128 shards); 4.934 bits/peso excluyendo la tabla N-gram, 4.958 bits/peso global; vision tower en BF16 sin cuantizar |
| Idiomas soportados | No disponible (el modelo declara enfasis en chino y correccion multilingue, pero no se lista el conjunto de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors), cuantizado en precision mixta; tamano del repo 35.2 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `Qwen4MoeForConditionalGeneration` de `Qwen/Qwen4-35B-A3B`: un transformer MoE disperso con 40 capas de decoder, de las cuales 30 usan atencion lineal y 10 usan atencion completa o indexada con un QSA sparse indexer. Dispone de 256 expertos enrutados con top-8 activos mas un experto compartido, hyper-connections de 4 streams, una tabla de embeddings N-gram PLE en la capa 2 con vocabulario de 10M (128 shards), un vision tower de 27 capas y una cabeza MTP nativa de 1 capa para decodificacion especulativa. La longitud de contexto declarada es de 1M tokens.

Sobre el modelo base se aplico un merge de dos LoRA: `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` y `komeijishiki/Qwen4-35B-A3B-ZhStyle-LoRA`, que modifican `lm_head`, proyecciones de atencion, `mlp.gate` y expertos compartidos, manteniendo intactos los expertos enrutados. Segun la model card, no es un modelo abliterated: el objetivo del merge es eliminar la intrusion de palabras en ingles en prosa china y mejorar la expresion natural en chino.

La cuantizacion se realizo con `oMLX v0.8.7` mediante el pipeline `oQ` (`oQ4e`): calibracion streaming con imatrix (corpus `oqe_code_multilingual`, `seq_length=512`, `micro_batch_size=12`, 384 muestras en 3 rondas, 99.95% de cobertura de expertos enrutados), 788 entradas imatrix recolectadas (747 aplicadas), medicion de sensibilidad QDQ en las 40 capas y refinado Hessian sobre 725 tensores con una reduccion del 8.3% en el error de cuantizacion. No se dispone de informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1M tokens.
- Comprension de imagenes y texto (`image-text-to-text`) mediante el vision tower de 27 capas conservado en BF16.
- Razonamiento y generacion de codigo (el corpus de calibracion es `oqe_code_multilingual`, lo que sugiere cobertura de codigo multilingue, aunque no se detallan benchmarks).
- Prosa en chino natural con correccion de intrusiones de palabras en ingles, gracias al merge de LoRA de estilo chino y correccion multilingue.
- Decodificacion especulativa mediante la cabeza MTP nativa (`mtp.*`), que acelera la generacion en oMLX.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de prosa en chino para productos editoriales: el merge de LoRA de estilo chino reduce la aparicion de palabras en ingles en textos largos, lo que lo hace adecuado para redaccion de articulos, documentacion o contenidos conversacionales en chino.
- Asistente multimodal en Apple Silicon: al conservar el vision tower en BF16 y soportar `image-text-to-text`, puede usarse en aplicaciones de escritorio para describir imagenes, extraer texto de capturas o responder preguntas sobre documentos escaneados.
- Chat multi-turno con contexto largo: la ventana de 1M tokens permite mantener conversaciones extensas o procesar documentos completos sin truncar, util en atencion al cliente o analisis de contratos.
- Generacion de codigo asistida en local: el modelo puede integrarse en editores o pipelines de desarrollo en equipos Apple Silicon, aprovechando la decodificacion especulativa MTP para reducir latencia en respuestas largas.
- Inferencia con memoria limitada: la tabla N-gram PLE cuantizada a 4 bits con mmap sobre SSD permite ejecutar el modelo en Macs con RAM moderada sin cargar los 11.921 GiB de la tabla en memoria residente.
- Prototipado de agentes y asistentes personales en local: el formato MLX y la integracion con oMLX facilitan desplegar el modelo en flujos de automatizacion personal sin depender de la nube.
- Evaluacion de tecnicas de cuantizacion: el repo documenta en detalle el pipeline `oQ4e` (imatrix, sensibilidad por capa, refinado Hessian), por lo que sirve como referencia reproducible para investigadores que estudian precision mixta en MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repo ocupa 35.2 GB en disco; la tabla N-gram PLE cuantizada pesa 11.921 GiB y puede descargarse por mmap desde SSD, por lo que la RAM residente necesaria es inferior al tamano total del repo (no se proporciona una cifra exacta de RAM residente).
- GPU recomendadas: Apple Silicon (el formato MLX y el runtime oMLX estan orientados a chips Apple Silicon); no se mencionan GPU NVIDIA.
- Cabe en GPU consumer: si, en equipos Apple Silicon con suficiente memoria unificada para alojar los pesos cuantizados (el modelo declara soporte de mmap para la tabla PLE, lo que reduce el requisito de RAM residente).
- Opciones de despliegue: oMLX v0.8.7 (runtime nativo con soporte `qwen4_moe`, MTP y mmap PLE); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; se indica que la cabeza MTP habilita decodificacion especulativa acelerada, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged-oQ4e-mtp | 35B totales / 3B activos | 1M | Apache-2.0 | MLX cuantizado (oQ4e), oMLX | Cuantizacion mixta con vision tower en BF16 y MTP preservado |
| huihui-ai/Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged | 35B totales / 3B activos | 1M | Apache-2.0 | BF16 (formato original) | Modelo fuente sin cuantizar; mayor requisito de memoria |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | 1M | Apache-2.0 | BF16 | Modelo base sin los LoRA de estilo chino y correccion multilingue |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta; como en cualquier modelo generativo, existe riesgo inherente no cuantificado.
- Limitaciones de contexto o idioma: el modelo declara enfasis en chino y correccion multilingue, pero no se lista el conjunto completo de idiomas soportados; la ventana de 1M tokens es una declaracion del modelo base y no se ha verificado en esta conversion.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin restricciones copyleft; deben respetarse las condiciones de la licencia del modelo base y de los LoRA originales.
- Caveat importante: el recuento de parametros (35B totales / 3B activos) no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el. El modelo esta orientado exclusivamente a Apple Silicon mediante MLX/oMLX; no se garantiza compatibilidad con otros runtimes.
- La cuantizacion introduce perdida de precision (4.934 bits/peso en el decoder, 4 bits en expertos enrutados y tabla N-gram); el impacto en calidad no se ha medido con benchmarks publicados.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del funcionamiento.

## Enlaces

- Hugging Face: https://huggingface.co/youtonghy/Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged-oQ4e-mtp
- Modelo fuente (merge): https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- LoRA de estilo chino: https://huggingface.co/komeijishiki/Qwen4-35B-A3B-ZhStyle-LoRA
- Runtime oMLX: https://github.com/jundot/omlx
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
