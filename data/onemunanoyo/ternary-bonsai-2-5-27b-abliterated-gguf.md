# onemunanoyo/Ternary-Bonsai-2.5-27B-Abliterated-GGUF

## Resumen

Ternary-Bonsai-2.5-27B-Abliterated-GGUF es una compilacion GGUF cuantizada en formato ternario estricto (Q2_0) del modelo prism-ml/Ternary-Bonsai-2.5-27B, publicada por el usuario onemunanoyo. Se trata de una variante "abliterated" que transfiere el delta de abliteracion en BF16 desde huihui-ai/Huihui-Qwen3.8-27B-abliterated sobre los pesos ya cuantizados, sin modificar las escalas de bloque originales ni la cabeza MTP de decodificacion especulativa. El resultado es un modelo de 26.895.998.464 parametros (aproximadamente 26,9 mil millones) con pesos restringidos al conjunto {-1, 0, +1} y escalas fp16 por bloque.

El modelo base subyacente es Qwen/Qwen3.8-27B, un transformer denso de la familia Qwen3, del que Bonsai 2.5 conserva la arquitectura y al que Prism ML aplica una rotacion de Hadamard para habilitar la cuantizacion ternaria. La variante abliterated elimina direcciones de rechazo del espacio de activaciones, reduciendo las negativas duras del modelo original.

La relevancia de esta ficha radica en que combina tres tendencias tecnicas actuales: cuantizacion extrema por debajo de 3 bits con calidad controlada (PPL de 12,739 frente a 12,503 del base, un incremento del 1,88 %), modificacion de comportamiento mediante abliteracion, y compatibilidad con llama.cpp mainline a partir de la build b11556, sin necesidad de forks personalizados. El repositorio ocupa 45,5 GB e incluye pesos GGUF, proyector de vision y cabeza MTP opcional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.8-27B) con rotacion de Hadamard y cuantizacion ternaria por bloques |
| Parametros totales | 26.895.998.464 (aproximadamente 26,9 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; los ejemplos de uso emplean `-c 12288` con atencion flash y cache KV en q8_0 |
| Tipos de cuantizacion | Q2_0 ternario estricto (pesos en {-1, 0, +1} con escalas fp16 por bloque); proyector de vision en Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); tres ficheros: Q2_0 (7,67 GB), Q2_0 con cabeza MTP (7,91 GB) y mmproj Q8_0 (0,63 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura densa de Qwen3.8-27B. Sobre esa base, Prism ML aplica una transformacion de Hadamard que rota el espacio de pesos para hacer viable la cuantizacion ternaria: cada bloque de pesos se representa como valores en {-1, 0, +1} multiplicados por una escala fp16 compartida. Esta tecnica reduce el ruido de cuantizacion en comparacion con redondeos ingenuos a 2 bits y permite que el modelo funcione en llama.cpp estandar sin kernels personalizados.

La variante abliterated se construye calculando el delta de abliteracion en BF16 sobre Huihui-Qwen3.8-27B-abliterated y transfiriendolo a los pesos ternarios mediante un procedimiento de escala fija (`fixed_scale_dual`) que mantiene la estrictez ternaria y suprime la deriva colateral en el subespacio de logits de salida. Segun la model card, los 70 tensores editados corresponden a `blk.17..51`; el resto del backbone, las escalas fp16 originales, las cabeceras GGUF y los 15 tensores de la cabeza MTP (`blk.64.*`) permanecen bit a bit identicos al GGUF original de Prism ML. No se documentan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno, con modos diferenciados de razonamiento (thinking) e instruct.
- Modo thinking por defecto con etiquetas think y control de esfuerzo de razonamiento (`--reasoning-effort` con valores `medium`, `xhigh`; `low` no soportado).
- Razonamiento multi-paso y cadenas de pensamiento extensas en modo thinking.
- Capacidades de vision a traves del proyector mmproj Q8_0 oficial de Prism ML (no re-evaluadas en esta variante).
- Decodificacion especulativa mediante la cabeza MTP preservada intacta en el fichero `*-mtp.gguf`.
- Soporte de plantillas Jinja (`--jinja`) para formateo de chat y herramientas.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingues: no documentadas en la informacion disponible.
- Reduccion sustancial de rechazos duros gracias a la abliteracion, aunque persisten cautelas en algunos prompts.

## Casos de uso

- Asistentes conversacionales con requisitos estrictos de memoria: el fichero Q2_0 de 7,67 GB permite desplegar un modelo de 27 B en GPUs consumer de 8-12 GB de VRAM, habilitando chat multi-turno en equipos de gama media mediante llama.cpp con `--fit on`.
- Generacion de codigo en local: el modelo base Qwen3.8-27B destaca en tareas de programacion, y esta variante mantiene la calidad con una perdida de PPL del 1,88 %; se integraria en editores o pipelines CI/CD mediante llama.cpp o servidores compatibles con OpenAI.
- Razonamiento con cadenas de pensamiento controladas: el modo thinking con `--reasoning-effort medium` permite ajustar el coste computacional en tareas de analisis, planificacion o resolucion de problemas matematicos.
- Investigacion sobre alineacion y seguridad: la variante abliterated sirve como objeto de estudio para medir como la eliminacion de direcciones de rechazo afecta a la perplexity (12,739 frente a 12,503) y a la divergencia KL (0,00752) respecto al base.
- Despliegue en entornos con presupuesto de VRAM muy limitado: la cuantizacion ternaria estricta reduce el peso a aproximadamente 7,7 GB, lo que permite ejecutar el modelo en portatiles con GPU de 8 GB o incluso en CPU con llama.cpp.
- Prototipado de agentes con decodificacion especulativa: el fichero con cabeza MTP permite acelerar la generacion en escenarios de agente multi-paso donde la latencia es critica.
- Evaluacion multimodal en local: el proyector mmproj Q8_0 permite tareas de vision (descripcion de imagenes, VQA) aunque el autor advierte que no se han re-ejecutado las evaluaciones multimodales en esta variante.

## Benchmarks y rendimiento

Unicos datos publicados en la model card, medidos con `llama-perplexity` sobre WikiText-2 (`-c 256`, 128 chunks, 16.384 tokens puntuados, `-fa on`):

| Modelo | PPL media | Delta PPL vs. base | KL divergencia media | Mismo token top-1 |
|---|---:|---:|---:|---:|
| Base (Ternary-Bonsai-2.5-27B-Q2_0) | 12,503 ± 0,299 | — | 0,00000 | 100,00 % |
| Abliterated (Q2_0) | 12,739 ± 0,307 | +0,236 (+1,88 %) | 0,00752 ± 0,00030 | 95,85 % |

No se han publicado resultados de benchmarks de codigo, agentes o multimodal en la informacion disponible; el autor indica explicitamente que no se han re-ejecutado.

## Requisitos de hardware

- VRAM estimada: aproximadamente 7,7 GB para el fichero Q2_0 sin MTP y 7,9 GB para la variante con cabeza MTP, mas la cache KV (con `-ctk q8_0 -ctv q8_0` y contexto de 12.288 tokens el consumo adicional es moderado).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, A100, H100. En GPUs de 8 GB el autor sugiere omitir `-ngl` y dejar que llama.cpp aplique `--fit on` para ajustar capas automaticamente.
- Cabe en GPUs consumer de 8 GB o mas; en 8 GB exactos puede requerir offload parcial a CPU.
- Opciones de despliegue: llama.cpp mainline build b11556 o superior (obligatorio); no requiere forks. Compatible con servidores OpenAI-compatible sobre llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada. La cabeza MTP permite decodificacion especulativa para reducir latencia, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Ternary-Bonsai-2.5-27B-Abliterated (esta ficha) | 26,9 B | No disponible | Q2_0 ternario estricto | Apache 2.0 | Hugging Face, llama.cpp b11556+ |
| prism-ml/Ternary-Bonsai-2.5-27B-GGUF (base) | 26,9 B | No disponible | Q2_0 ternario estricto | Apache 2.0 | Hugging Face, llama.cpp |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | 27 B | No disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (original) | 27 B | No disponible | BF16 y otras | Apache 2.0 | Hugging Face |

La comparativa con modelos de otros tamanos o familias no esta disponible en la informacion proporcionada. Frente al base, esta variante anade abliteracion con un coste de +1,88 % en PPL; frente al abliterated en BF16, ofrece una huella de memoria aproximadamente 4 veces menor a cambio de la perdida propia de la cuantizacion ternaria.

## Limitaciones y advertencias

- La abliteracion reduce rechazos, pero algunos prompts pueden seguir recibiendo cautelas o formulaciones indirectas por el compromiso entre fuerza de edicion y ruido de cuantizacion a 2 bits.
- No se han re-ejecutado benchmarks de codigo, agentes ni evaluacion multimodal con mmproj Q8_0, por lo que el rendimiento en esas areas es incierto.
- La cuantizacion ternaria estricta introduce una perdida medible de calidad: +1,88 % de PPL y 4,15 % de tokens top-1 distintos respecto al base.
- La abliteracion puede incrementar la probabilidad de contenido no filtrado o de respuestas menos cautelosas; debe revisarse antes de uso en produccion orientada al publico.
- El muestreo debe seguir estrictamente los parametros recomendados (temperature 1.0 y presence_penalty 0.0 en thinking; temperature 0.7 y presence_penalty 1.5 en instruct); desviaciones como temperature 0.7 en thinking u omitir presence_penalty en instruct pueden provocar bucles de repeticion.
- `min_p=0.05` es el valor por defecto de llama.cpp; hay que pasar `--min-p 0.0` explicitamente.
- El modo thinking no soporta `--reasoning-effort low`.
- Requiere llama.cpp b11556 o superior; versiones anteriores pueden no cargar correctamente el formato Q2_0 ternario.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- Licencia Apache 2.0 permite uso comercial, pero deben conservarse los avisos de atribucion a Prism ML y Qwen indicados en LICENSE y NOTICE.txt.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/onemunanoyo/Ternary-Bonsai-2.5-27B-Abliterated-GGUF
- Modelo base cuantizado: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Modelo BF16 original: https://huggingface.co/Qwen/Qwen3.8-27B
- Delta de abliteracion BF16: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- llama.cpp (build b11556+): https://github.com/ggml-org/llama.cpp
