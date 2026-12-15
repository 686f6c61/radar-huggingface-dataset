# risk123123/Qwen3.8-27B-Uncensored-GGUF

## Resumen

Qwen3.8-27B-Uncensored-GGUF es una cuantización en formato GGUF del modelo Qwen3.8-27B de Qwen, publicada por el usuario risk123123. Se trata de una versión "abliterada" en la que se han eliminado las direcciones de rechazo mediante la herramienta Heretic, que minimiza el número de negativas manteniendo la divergencia KL respecto al modelo base. No hay finetuning ni datos de entrenamiento adicionales: las capacidades, arquitectura y datos originales permanecen inalterados.

El modelo conserva la cabeza de predicción multi-token (MTP) del checkpoint base, lo que permite decodificación especulativa con un borrador integrado. Se distribuye en seis cuantizaciones (IQ2_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0), además de variantes sin MTP, un proyector de visión en F16 y cabezas draft en Q8_0 y Q4_0. Con 27.320.697.856 parámetros y una ventana de contexto de 262.144 tokens, está orientado a despliegues locales en llama.cpp y ComfyUI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer, 64 capas) |
| Parámetros totales | 27.320.697.856 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | IQ2_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; draft en Q8_0 y Q4_0; mmproj en F16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Vocabulario | 248.320 tokens |
| Capas MTP | 1 |
| Visión | sí (proyector mmproj F16) |
| Matriz de importancia | wikitext-2 raw, 200 chunks, publicada |
| Conversión | llama.cpp `a94d563ed` |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-27B, con arquitectura `Qwen3_5ForConditionalGeneration`, 64 capas, vocabulario de 248.320 tokens y una capa MTP adicional. La modificación aplicada consiste en una abliteración ejecutada en bf16 (sin cuantización a 4 bits) con Heretic, que co-minimiza el recuento de rechazos frente a la divergencia KL respecto al modelo base. El LoRA resultante se fusiona en el checkpoint bf16, de modo que los pesos publicados no son un ida y vuelta de cuantización. La abliteración modifica las proyecciones `attn.o_proj` y `mlp.down_proj` del stack principal.

Los tensores `mtp.*` se copian literalmente del checkpoint base después de la fusión y la abliteración no los toca. Dado que la cabeza draft se entrenó contra el modelo sin modificar, la tasa de aceptación en decodificación especulativa puede caer ligeramente; como la decodificación especulativa verifica cada token contra el modelo objetivo, la calidad de salida no se ve afectada. La matriz de importancia (imatrix) se calcula directamente desde f16, no desde una cuantización intermedia, por lo que la calibración ve los pesos reales.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y matemáticas heredados del modelo base (no se publican benchmarks específicos en la información disponible).
- Generación de código y soporte de tool calling / function calling según las capacidades del base (no detallado en la model card).
- Entrada de imágenes mediante el proyector `mmproj-Qwen3.8-27B-Uncensored-F16.gguf` con un runtime de visión compatible.
- Decodificación especulativa mediante la cabeza MTP integrada (familia Fused) o como draft explícito (`--model-draft`) en llama-server.
- Comportamiento de rechazo sustancialmente reducido (no eliminado) respecto al base.
- Contexto largo de hasta 262.144 tokens.
- Integración con ComfyUI y llama.cpp.

## Casos de uso

- Despliegue local en estación de trabajo con llama.cpp: las cuantizaciones Q4_K_M (16,8 GB) y Q5_K_M (19,5 GB) caben en GPUs de 24 GB y permiten ejecutar el modelo completo con contexto extendido.
- Generación de texto creativo sin restricciones de contenido: la abliteración reduce las negativas, adecuado para escritura de ficción, guiones o contenido editorial que el modelo base rechazaría.
- Asistente conversacional multilingüe inglés-chino: el soporte de ambos idiomas y el contexto de 262.144 tokens permiten conversaciones multi-turno con historial extenso.
- Procesamiento de documentos largos: el contexto de 262.144 tokens permite analizar contratos, informes o codebases completos en una sola pasada.
- Inferencia acelerada con decodificación especulativa: la cabeza MTP integrada en la familia Fused o el draft explícito en Q8_0/Q4_0 reducen la latencia en llama-server sin degradar la calidad.
- Análisis de imágenes con el proyector mmproj F16: descripción de imágenes, extracción de texto o preguntas visuales en runtimes compatibles.
- Integración en ComfyUI para flujos generativos que requieran un modelo de lenguaje local con visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo reporta perplejidad en wikitext-2:

| Archivo | PPL (wikitext-2) | vs f16 |
|---|---|---|
| `Qwen3.8-27B-Uncensored-f16.gguf` (baseline, no distribuido) | 7,1557 ± 0,25104 | — |
| `Qwen3.8-27B-Uncensored-Q5_K_M.gguf` | 7,1573 ± 0,25055 | +0,0016 |
| `Qwen3.8-27B-Uncensored-IQ4_XS.gguf` | 7,1583 ± 0,25019 | +0,0026 |
| `Qwen3.8-27B-Uncensored-Q6_K.gguf` | 7,1689 ± 0,25149 | +0,0132 |
| `Qwen3.8-27B-Uncensored-Q8_0.gguf` | 7,1764 ± 0,25195 | +0,0207 |
| `Qwen3.8-27B-Uncensored-Q4_K_M.gguf` | 7,1814 ± 0,25227 | +0,0257 |
| `Qwen3.8-27B-Uncensored-IQ2_M.gguf` | 7,8581 ± 0,27481 | +0,7024 |

El autor advierte que, salvo IQ2_M, todas las filas caen dentro de un margen de 0,026 frente a un error estándar de aproximadamente 0,25, por lo que esas cuantizaciones no son separables entre sí ni del f16 y su ordenación es ruido. Solo IQ2_M muestra una degradación clara (+0,70).

## Requisitos de hardware

- VRAM estimada según cuantización: IQ2_M ~10,6 GB; IQ4_XS ~15,3 GB; Q4_K_M ~16,8 GB; Q5_K_M ~19,5 GB; Q6_K ~22,4 GB; Q8_0 ~29,0 GB. Añadir ~0,9 GB para el proyector de visión y ~3,2 GB (Q8_0) o ~1,7 GB (Q4_0) si se usa draft explícito.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M, Q5_K_M y Q6_K; A100 40/80 GB o H100 para Q8_0 y contextos muy largos; GPUs de 16 GB solo con IQ4_XS o IQ2_M.
- Cabe en GPU de consumo: sí, desde IQ2_M en 12 GB hasta Q6_K en 24 GB. Q8_0 requiere 32 GB o más.
- Opciones de despliegue: llama.cpp, llama-server (con `--model-draft` para MTP), ComfyUI. Compatible con endpoints según los tags del Hub.
- Latencia y throughput: no se publican cifras absolutas; la model card incluye una sección de decodificación especulativa medida en IQ2_M, pero los valores concretos no están en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-GGUF | 27,3 B | 262.144 | apache-2.0 | GGUF | Abliterado, MTP, visión, 6 cuantizaciones |
| Qwen/Qwen3.8-27B (base) | 27,3 B | 262.144 | apache-2.0 | safetensors | Modelo original con rechazos intactos |
| Otras cuantizaciones GGUF de Qwen3.8-27B | 27,3 B | 262.144 | apache-2.0 | GGUF | Sin abliteración ni MTP verificado |

No se dispone de datos de benchmarks comparativos publicados en la información proporcionada para establecer diferencias de rendimiento frente a alternativas.

## Limitaciones y advertencias

- El comportamiento de rechazo está sustancialmente reducido, no eliminado; pueden persistir negativas en algunos casos.
- La abliteración puede introducir sesgos o degradaciones no medidas en tareas específicas; no hay benchmarks de capacidades en la información disponible.
- La tasa de aceptación de la decodificación especulativa puede ser ligeramente inferior a la del base porque la cabeza draft se entrenó contra el modelo sin modificar.
- La cuantización IQ2_M degrada la perplejidad en +0,70 respecto a f16; no recomendada para tareas sensibles a la calidad.
- La tasa de aceptación del draft Q4_0 no ha sido medida por el autor.
- Idiomas limitados a inglés y chino; no se garantiza un rendimiento equivalente en castellano.
- Licencia apache-2.0: permite uso comercial, pero el modelo derivado hereda las obligaciones de atribución del base.
- El repositorio ocupa 231,3 GB y tiene 0 descargas y 1 like en el momento de la consulta; es una publicación reciente sin validación comunitaria extensa.
- Los datos de perplejidad de Q4_K_M, Q5_K_M, Q6_K y Q8_0 no son estadísticamente separables del f16 ni entre sí.

## Enlaces

- Hugging Face: https://huggingface.co/risk123123/Qwen3.8-27B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Heretic (herramienta de abliteración): https://github.com/p-e-w/heretic
