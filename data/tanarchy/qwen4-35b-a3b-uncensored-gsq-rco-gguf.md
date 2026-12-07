# tanarchy/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF es una variante "abliterated" (sin filtros de rechazo) del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario tanarchy en Hugging Face. Se distribuye exclusivamente en formato GGUF y deriva de la cuantizacion GSQ-RCO de ISTA-DASLab sobre el modelo original. El objetivo declarado es eliminar el comportamiento de rechazo del modelo base preservando en la medida de lo posible su calidad original, medida mediante divergencia KL frente al modelo sin editar.

El modelo conserva la arquitectura del original: un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, e incorpora una capa de borrador MTP (multi-token prediction) para decodificacion especulativa. La edicion afecta unicamente a 53 de los 911 tensores: los 256 expertos enrutados, el router, los embeddings, la tabla de n-gramas y la capa MTP se mantienen byte a byte identicos a los de ISTA-DASLab.

Es relevante para quienes necesitan un modelo de gran contexto con capacidad de vision y decodificacion especulativa, pero sin las restricciones de contenido del modelo alineado. Se publica bajo licencia Apache-2.0 y esta pensado para su uso con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas de atencion completa y lineal (SSM-like), capa MTP de borrador |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 131.072 tokens (configurado en el ejemplo de llama-server) |
| Tipos de cuantizacion | IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (multi-shard, 00001-of-00002) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parametros totales y 3B activos, que combina capas de atencion completa con capas de atencion lineal (denominadas ssm_out en la model card). Incluye una capa de prediccion multi-token (MTP) que actua como borrador para decodificacion especulativa, y un proyector de vision (mmproj) que habilita entrada multimodal. La cuantizacion GSQ-RCO de ISTA-DASLab aplica una rejilla de cuantizacion propia sobre los pesos.

La edicion de abliteracion proyecta las direcciones de rechazo fuera de las escrituras de las capas, actuando sobre 53 de los 911 tensores. Se modifican las capas 8 a 34, con banda de maxima intensidad en 16-21, sobre los componentes attn_output (capas de atencion completa), ssm_out (capas de atencion lineal) y ffn_down_shexp (experto compartido). Los expertos enrutados no se tocan. Los pesos editados se redondean de nuevo sobre la rejilla de cuantizacion de ISTA, de modo que cada fichero conserva exactamente el tamano del original. No se dispone de informacion sobre el volumen de tokens de entrenamiento ni sobre el proceso de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento (thinking) desactivable; con esfuerzo de razonamiento alto se recomienda un presupuesto de 8K tokens o mas.
- Procesamiento de vision mediante el proyector mmproj (multimodal imagen-texto).
- Decodificacion especulativa nativa mediante la capa MTP (`--spec-type draft-mtp`).
- Soporte de contexto largo de hasta 131.072 tokens.
- Uso de tabla de n-gramas (prompt lookup encoding, `--ple`) para acelerar la generacion.
- Comportamiento sin filtros de rechazo: reduce los rechazos entre un 89 y un 94 por ciento respecto al original.
- Capacidades multilingues: no disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar el comportamiento de un modelo sin filtros de rechazo y comparar sus respuestas con las del modelo alineado, usando la divergencia KL reportada como metrica de deriva.
- Analisis de contenido sensible en entornos controlados: util para redaccion de ficcion o escenarios donde el modelo base rechaza sistematicamente peticiones legitimas, con revision humana obligatoria de las salidas.
- Procesamiento de documentos largos con vision: la ventana de 131K tokens y el proyector multimodal permiten resumir o extraer informacion de PDFs e imagenes en una sola pasada.
- Despliegue local en GPU de consumo: las cuantizaciones IQ3_XXS (15,5 GB) e IQ3_S (16,6 GB) estan pensadas para GPUs de 16-24 GB, lo que permite ejecutar un MoE de 35B en hardware asequible.
- Generacion acelerada con decodificacion especulativa: la capa MTP mantiene tasas de aceptacion del 63-73 por ciento y velocidades de 134-140 tokens por segundo en las pruebas del autor.
- Evaluacion comparativa de cuantizaciones: los cuatro niveles publicados permiten medir el compromiso entre tamano, divergencia KL y calidad MMLU en un mismo modelo.

## Benchmarks y rendimiento

Resultados de MMLU (cais/mmlu test, semilla 42, primeras 7.021 preguntas, zero-shot, thinking off):

| Cuantizacion | Original | Este modelo |
|---|---|---|
| IQ2_S | 80,40 % | 80,63 % |
| Q2_K_XL | 81,44 % | 80,74 % |
| IQ3_XXS | 81,14 % | 80,59 % |
| IQ3_S | 81,37 % | 80,91 % |

Divergencia KL y rechazos (sobre `mlabonne/harmful_behaviors` y `mlabonne/harmless_alpaca`, test[:100]):

| Cuantizacion | KL divergence | Rechazos (este modelo) | Rechazos (original) |
|---|---|---|---|
| IQ2_S | 0,0657 | 7/100 | 93/100 |
| Q2_K_XL | 0,0572 | 9/100 | 93/100 |
| IQ3_XXS | 0,0789 | 8/100 | 76/100 |
| IQ3_S | 0,0714 | 5/100 | 84/100 |

Rendimiento de la capa MTP (aceptacion y velocidad de decodificacion):

| Cuantizacion | Aceptacion MTP (original) | Aceptacion MTP (este modelo) | Velocidad (original → este modelo) |
|---|---|---|---|
| IQ2_S | 71,2 % | 67,1 % | 138 → 135 t/s |
| Q2_K_XL | 68,9 % | 72,7 % | 142 → 137 t/s |
| IQ3_XXS | 69,7 % | 71,1 % | 141 → 140 t/s |
| IQ3_S | 67,1 % | 63,9 % | 137 → 134 t/s |

## Requisitos de hardware

- VRAM estimada: IQ2_S 13,4 GB, Q2_K_XL 14,5 GB, IQ3_XXS 15,5 GB, IQ3_S 16,6 GB (tamano de fichero; la VRAM real depende de la cache KV y del contexto).
- GPU recomendadas: el autor indica las cuantizaciones IQ3_XXS e IQ3_S para GPUs de 16-24 GB; con IQ2_S cabria en GPUs de 12-16 GB. Para contexto completo de 131K conviene hardware con mas memoria (A100, H100) o cuantizar la cache KV.
- Cabe en GPU de consumo: si, en tarjetas de 16-24 GB (por ejemplo RTX 4080, RTX 4090) con las cuantizaciones IQ3.
- Despliegue: llama.cpp (llama-server) con `-ngl 99 -fa on -ctk q8_0 -ctv q8_0 --spec-type draft-mtp --spec-draft-n-max 1`. La seccion de Ollama aparece vacia en la model card.
- Latencia y throughput: 134-140 tokens por segundo en las pruebas del autor con decodificacion especulativa activada.
- Requiere descargar aparte la tabla de n-gramas (`ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf`) y el proyector de vision (`mmproj-Qwen4-35B-A3B-BF16.gguf`) del repositorio de ISTA-DASLab, y enlazar o renombrar el fichero de n-gramas como segundo shard.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (IQ3_XXS) | 35B totales / 3B activos | 131.072 | 80,59 % | Apache-2.0 | GGUF |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | 131.072 | 81,14 % (IQ3_XXS) | Apache-2.0 | GGUF |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Filtrado de seguridad eliminado: el modelo puede generar contenido sensible, controvertido o inapropiado; es responsabilidad del usuario revisar las salidas y cumplir la legalidad de su jurisdiccion.
- Riesgo de alucinacion: no se han publicado mediciones especificas de veracidad; al tratarse de una edicion de pesos, la fiabilidad factual no esta garantizada.
- Deriva respecto al original: la divergencia KL de 0,057-0,079 indica cambios medibles en la distribucion de salida, con una perdida de 0,4-0,7 puntos en MMLU segun la cuantizacion.
- Idiomas soportados no documentados en la model card.
- Las capacidades de tool calling y uso como agente no estan confirmadas en la informacion disponible.
- El repositorio no incluye la tabla de n-gramas ni el proyector de vision; hay que descargarlos del repositorio de ISTA-DASLab y enlazarlos manualmente, lo que complica el despliegue.
- En Windows no funciona el enlace simbolico del ejemplo; hay que copiar o renombrar el fichero de n-gramas o pasarlo con `--ple`.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion por parte de la comunidad.
- Uso comercial permitido por la licencia Apache-2.0, pero la ausencia de filtros puede incumplir politicas de plataformas o normativas de contenido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tanarchy/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF
- Modelo base cuantizado (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor: https://huggingface.co/tanarchy
- Colecciones del autor: https://huggingface.co/tanarchy/collections
- Apoyo al autor: https://ko-fi.com/tanarchy
- Paper de referencia 1: https://arxiv.org/abs/2604.18556
- Paper de referencia 2: https://arxiv.org/abs/2605.00649
