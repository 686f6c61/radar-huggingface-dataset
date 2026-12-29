# ThakiCloud/Qwen3-Coder-30B-A3B-MXFP4

## Resumen

Qwen3-Coder-30B-A3B-MXFP4 es una version cuantizada en formato OCP MXFP4 del modelo Qwen/Qwen3-Coder-30B-A3B-Instruct, publicada por ThakiCloud. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) orientado a generacion de codigo, con 30.000 millones de parametros totales y 3.000 millones activos por token, lo que permite un coste de inferencia muy inferior al de un modelo denso del mismo tamano. La cuantizacion reduce el peso del checkpoint de 61,1 GB a 17,17 GB (factor 3,56x) manteniendo un rendimiento en HumanEval pass@1 de 0,9268 (n=164), indistinguible estadisticamente del modelo en bf16 (0,9207).

La relevancia de esta ficha radica en que MXFP4 es un formato de bloque escalado estandarizado por el consorcio OCP, con bloques de 32 elementos y escala E8M0, y que este checkpoint esta construido con llm-compressor y el formato compressed-tensors. El autor documenta de forma inusualmente transparente que su propia build NVFP4 del mismo modelo es entre un 26% y un 34% mas rapida en el mismo hardware (B200), atribuyendolo a la madurez de los kernels de vLLM 0.27.1 y no al formato numerico. La build esta pensada para despliegues que hayan estandarizado en OCP MXFP4 y requiere GPU Blackwell (SM100 o superior) para aprovechar las tensor cores FP4 nativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe), 48 capas, 128 expertos |
| Parametros totales | 30B (no verificado) |
| Parametros activos | 3B (no verificado) |
| Longitud de contexto | no disponible en la ficha; el ejemplo de servicio usa `--max-model-len 8192` |
| Tipos de cuantizacion | MXFP4 (bloques de 32 elementos, escala E8M0), 8-bit compressed-tensors |
| Idiomas soportados | Ingles (segun el campo `language` de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-Coder-30B-A3B-Instruct, un transformer de tipo Mixture-of-Experts con 48 capas y 128 expertos por capa, del que se activan 3.000 millones de parametros por token sobre un total de 30.000 millones. Esta ficha corresponde a una cuantizacion post-entrenamiento realizada con llm-compressor en formato OCP MXFP4: pesos en FP4 con escalas de bloque compartidas cada 32 elementos en formato E8M0. El checkpoint se distribuye como compressed-tensors dentro de safetensors y es compatible con transformers y con vLLM sin necesidad de pasar el flag `--quantization`, ya que el motor detecta el formato a partir de la configuracion.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens utilizados ni si hubo fases de RLHF o DPO. La model card de esta build se centra exclusivamente en la metodologia de cuantizacion y en las mediciones de rendimiento, y menciona que la receta de cuantizacion y la calibracion estan disponibles en el repositorio. El detalle tecnico mas destacable es la ruta de ejecucion: en Blackwell, MXFP4 usa `CutlassExpertsMxfp4` para el MoE y `FlashInferMxFp4LinearKernel` para las capas lineales, con la ruta nativa `mm_fp4_sm100a` confirmada en el log del motor y sin fallback a emulacion.

## Capacidades

- Generacion de codigo en ingles: el modelo esta especializado en tareas de programacion y el unico benchmark publicado es HumanEval.
- Razonamiento y generacion de texto conversacional, segun el pipeline `text-generation` y el tag `conversational`.
- Soporte de tool calling y function calling: heredado del modelo base Qwen3-Coder-30B-A3B-Instruct, aunque no se documenta explicitamente en esta ficha.
- Capacidades de agente y razonamiento multi-paso: no evaluadas en esta build; la model card indica explicitamente que no se han realizado evaluaciones agenticas.
- Capacidades multilingues: no disponibles; el campo `language` solo declara ingles y el autor advierte que no hay evaluacion multilingue.
- Modo de razonamiento con etiquetas think: no documentado en esta ficha.
- Vision y audio: no soportados.

## Casos de uso

- Autocompletado y generacion de codigo en IDE: el modelo puede integrarse como backend de un asistente de programacion en ingles, con 3.000 millones de parametros activos por token que reducen la latencia frente a un modelo denso de 30B. Requiere GPU Blackwell para aprovechar la ruta FP4 nativa.
- Revision de codigo en pipelines de CI/CD: el checkpoint cabe en 17,17 GB de pesos, lo que permite desplegarlo en un unico acelerador y ejecutar analisis de pull requests con `vllm serve` y una ventana de 8.192 tokens configurada en el ejemplo del autor.
- Servicio de inferencia de alto throughput en Blackwell: con concurrencia 128 el autor mide 7.339,8 tokens por segundo en un B200, por encima de la build W4A16 (5.427,7) y por debajo de FP8 (8.130,3) y NVFP4 (9.941,8). Es adecuado cuando la organizacion ha estandarizado en OCP MXFP4.
- Despliegue con restricciones de eficiencia energetica: a concurrencia 128 el checkpoint entrega 10,13 tokens por julio frente a 9,48 de FP8, por lo que resulta preferible a FP8 en escenarios donde la energia por token sea el criterio principal.
- Evaluacion y comparacion de formatos de cuantizacion: el repositorio incluye mediciones reproducibles de bf16, FP8, W4A16, MXFP4 y NVFP4 sobre el mismo modelo y hardware, lo que lo convierte en una referencia util para equipos que evaluen formatos de 4 bits.
- Generacion de codigo en entornos con memoria limitada: el checkpoint de 17,17 GB ocupa menos de un tercio del modelo en bf16 (61,1 GB), lo que facilita el despliegue en nodos con un solo acelerador siempre que sea Blackwell.

## Benchmarks y rendimiento

Calidad de codigo: `lm-eval` 0.4.12, tarea `humaneval_instruct`, n=164, servido con vLLM.

| Modelo | pass@1 | stderr |
|---|---|---|
| bf16 (control) | 0,9207 | 0,0212 |
| FP8 | 0,9146 | 0,0219 |
| W4A16 | 0,9268 | 0,0204 |
| MXFP4 (esta build) | 0,9268 | 0,0204 |
| NVFP4 | 0,9024 | 0,0232 |

El autor advierte que la diferencia entre formatos es de cuatro problemas sobre 164 y que la variacion entre ejecuciones identicas es de un problema, por lo que la tabla no debe leerse como una clasificacion.

Throughput en un B200 con vLLM 0.27.1, entrada de 1.746 tokens y salida de 256, temperatura 0, `--ignore-eos`:

| Concurrencia | bf16 | FP8 | W4A16 | MXFP4 (esta) | NVFP4 |
|---|---|---|---|---|---|
| 32 | 4.454,2 | 3.978,8 | 3.013,3 | 3.357,7 | 5.099,2 |
| 64 | 6.448,2 | 6.054,7 | 4.292,4 | 5.395,0 | 7.608,3 |
| 128 | 8.586,2 | 8.130,3 | 5.427,7 | 7.339,8 | 9.941,8 |

Rendimiento relativo: entre 0,84x y 0,90x de FP8, entre 0,66x y 0,74x de NVFP4, y por encima de W4A16 en todos los niveles de concurrencia. Eficiencia energetica a concurrencia 128: 10,13 tokens por julio frente a 9,48 de FP8 y 12,82 de NVFP4. El autor indica que el articulo arXiv:2509.23202 reporta una ventaja del 15% de MXFP4 sobre NVFP4 que no reproduce en este entorno.

## Requisitos de hardware

- GPU Blackwell (SM100 o superior) obligatoria para la ruta FP4 nativa. En Hopper (H100, H200) no existe ruta FP4 nativa y las cifras anteriores no aplican.
- Tamano del checkpoint: 17,17 GB en disco. El autor no publica una estimacion de VRAM para inferencia; con `--gpu-memory-utilization 0.90` y `--max-model-len 8192` el despliegue cabe en un unico B200.
- No cabe en GPU de consumo: las tensor cores FP4 solo existen en la generacion Blackwell, por lo que no hay soporte en RTX 4090 ni en tarjetas anteriores.
- Despliegue: vLLM 0.27.1, sin flag `--quantization`. Conviene verificar `CutlassExpertsMxfp4` en el log de arranque para confirmar la ruta nativa.
- Arranque en frio: unos cuatro minutos de autotuning de kernels FlashInfer CuTe-DSL (21 perfiles) en un pod nuevo, con cache en `/root/.cache/flashinfer`.
- Throughput medido: 7.339,8 tokens por segundo a concurrencia 128 en un B200. La concurrencia 256 se midio pero se excluye de los ratios por su variabilidad del 12% al 26%.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval pass@1 | Throughput B200 (conc. 128) | Licencia |
|---|---|---|---|---|---|
| Qwen3-Coder-30B-A3B-MXFP4 (esta) | 30B totales / 3B activos | no disponible | 0,9268 | 7.339,8 | Apache-2.0 |
| Qwen3-Coder-30B-A3B-NVFP4 | 30B totales / 3B activos | no disponible | 0,9024 | 9.941,8 | Apache-2.0 |
| Qwen3-Coder-30B-A3B-W4A16 | 30B totales / 3B activos | no disponible | 0,9268 | 5.427,7 | Apache-2.0 |
| Qwen3-Coder-30B-A3B en FP8 | 30B totales / 3B activos | no disponible | 0,9146 | 8.130,3 | Apache-2.0 |
| Qwen3-Coder-30B-A3B-Instruct en bf16 | 30B totales / 3B activos | no disponible | 0,9207 | 8.586,2 | Apache-2.0 |

Todas las alternativas son builds del mismo modelo base y comparten arquitectura y licencia; la diferencia esta en el formato de cuantizacion y en el kernel que usa el motor de inferencia. El autor recomienda NVFP4 en Blackwell cuando el objetivo sea velocidad, W4A16 en Hopper o cuando se busque la menor huella, y FP8 si no se requiere 4 bits.

## Limitaciones y advertencias

- La build NVFP4 del mismo modelo es entre un 26% y un 34% mas rapida en el mismo hardware; MXFP4 solo tiene sentido si la organizacion ha estandarizado en ese formato.
- Requiere GPU Blackwell: en Hopper no hay ruta FP4 nativa y las mediciones publicadas no son extrapolables.
- Evaluacion limitada a HumanEval en ingles. No hay datos de rendimiento multilingue, contexto largo ni tareas agenticas.
- Una sola ejecucion por celda, un solo modelo, una sola version de motor y una sola GPU. Las cifras de concurrencia 256 se excluyen por variabilidad.
- La diferencia de calidad entre formatos de cuantizacion es de cuatro problemas sobre 164 y no es estadisticamente significativa; no debe usarse para elegir formato.
- Riesgo de alucinacion y sesgos: no documentados en esta ficha; el modelo base es de codigo y no se han publicado analisis de sesgo.
- El campo `language` solo declara ingles, por lo que el uso en castellano no esta respaldado por evaluacion alguna.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales conocidas, pero conviene revisar los terminos del modelo base Qwen3-Coder-30B-A3B-Instruct.
- El arranque en frio de cuatro minutos por autotuning de kernels puede afectar a despliegues efimeros o autoescalado.

## Enlaces

- Hugging Face: https://huggingface.co/ThakiCloud/Qwen3-Coder-30B-A3B-MXFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Build NVFP4 del mismo autor: https://huggingface.co/ThakiCloud/Qwen3-Coder-30B-A3B-NVFP4
- Build W4A16 del mismo autor: https://huggingface.co/ThakiCloud/Qwen3-Coder-30B-A3B-W4A16
- Articulo citado sobre MXFP4 frente a NVFP4: https://arxiv.org/abs/2509.23202
