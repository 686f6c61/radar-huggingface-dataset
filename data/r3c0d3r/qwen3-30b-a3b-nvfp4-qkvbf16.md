# r3c0d3r/Qwen3-30B-A3B-NVFP4-qkvbf16

## Resumen

Qwen3-30B-A3B-NVFP4-qkvbf16 es una cuantizacion parcial del modelo Qwen3-30B-A3B de Alibaba, publicada por el usuario r3c0d3r. Se deriva del checkpoint NVFP4 oficial de NVIDIA (W4A4, cuantizacion de 4 bits en pesos y activaciones) y aplica una modificacion quirurgica: en las 48 capas del transformer restaura a BF16 los pesos de atencion `q_proj`, `k_proj` y `v_proj` desde el modelo original en BF16, mientras que el resto de modulos (expertos, `o_proj`, etc.) permanecen en NVFP4. El objetivo es recuperar la precision perdida en razonamiento largo, que segun el autor se concentra en las proyecciones de atencion.

El modelo base Qwen3-30B-A3B es un transformer con arquitectura Mixture-of-Experts (MoE) de 30.500 millones de parametros totales y 3.300 millones activos por token, disenado para generacion de texto, razonamiento y codigo. Esta variante cuantizada esta pensada para desplegarse en GPUs Blackwell (B200) con soporte de tensor cores FP4, usando SGLang como runtime. El compromiso es claro: se anade aproximadamente 0,6 GB de pesos frente al checkpoint NVFP4 de NVIDIA a cambio de recuperar casi toda la precision del BF16 en benchmarks de razonamiento.

La relevancia de esta ficha es doble. Por un lado, documenta una tecnica de cuantizacion selectiva (mantener en precision alta solo los modulos sensibles) que puede ser util para otros despliegues de produccion. Por otro lado, advierte de que se trata de un artefacto de investigacion con evaluacion limitada (un unico modelo, 60 problemas de AIME, solo modo thinking) y sin validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (qwen3_moe), 48 capas |
| Parametros totales | 15.583.623.168 (segun safetensors del repo; el modelo base declara ~30.500 millones) |
| Parametros activos | ~3.300 millones (heredado del modelo base Qwen3-30B-A3B) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3 soporta hasta 32.768 tokens nativos, ampliable; no confirmado aqui) |
| Tipos de cuantizacion | NVFP4 (W4A4) en expertos, `o_proj` y resto de lineales; BF16 en `q_proj`, `k_proj`, `v_proj`; KV cache en BF16 (recomendado) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards NVFP4 + `model-bf16-qkv.safetensors`), indexados por `model.safetensors.index.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-30B-A3B: un transformer decoder-only con capas de atencion y bloques MoE que activan aproximadamente 3.300 millones de parametros por token sobre un total de 30.500 millones. Esta variante no reentrena el modelo; parte del checkpoint NVFP4 de NVIDIA, generado con ModelOpt, y sustituye los tensores de `q_proj`, `k_proj` y `v_proj` de las 48 capas por los originales en BF16 del checkpoint Qwen3-30B-A3B. Los modulos restaurados se declaran en `exclude_modules` para que el runtime los cargue en precision alta. La herramienta usada es `tools/make_partial_ckpt.py --keep qkv`, del repositorio companion nvfp4-tools.

El razonamiento del autor es que la perdida de precision del W4A4 completo se concentra en las proyecciones de atencion, y que mantenerlas en BF16 recupera casi todo el rendimiento en tareas de razonamiento largo. No hay datos sobre el dataset de entrenamiento original (numero de tokens, composicion, RLHF/DPO) en la informacion proporcionada; esos detalles corresponden a la model card del modelo base Qwen3-30B-A3B y no se reproducen aqui. La innovacion tecnica destacable es precisamente la cuantizacion selectiva por modulo, con un coste medido de ~0,6 GB de pesos adicionales y una velocidad de decodificacion dentro del 1-2% del checkpoint NVFP4 de NVIDIA.

## Capacidades

- Generacion de texto y razonamiento multi-paso en modo thinking (el autor solo evalua este modo).
- Razonamiento matematico: evaluado en AIME 2024+2025 y MATH-500.
- Razonamiento cientifico de nivel avanzado: evaluado en GPQA.
- Codigo: capacidad heredada del modelo base Qwen3-30B-A3B; no evaluada en esta variante.
- Soporte de tool calling / function calling: heredado del modelo base; no validado en esta cuantizacion.
- Soporte de agentes y razonamiento multi-paso: heredado del modelo base; el modo thinking es el unico evaluado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidad especial: modo thinking con parser de razonamiento `qwen3` en SGLang.

## Casos de uso

- Razonamiento matematico de alta dificultad en produccion: el modelo esta evaluado especificamente en AIME y MATH-500, por lo que encaja en pipelines de resolucion de problemas matematicos donde se requiere precision cercana a BF16 con coste de memoria reducido. Su uso esta indicado cuando el hardware es Blackwell y se dispone de SGLang.
- Evaluacion de cuantizaciones en investigacion: sirve como referencia para estudiar el impacto de mantener modulos de atencion en BF16 frente a un W4A4 completo, comparando directamente contra el checkpoint NVFP4 de NVIDIA en el mismo runtime.
- Despliegue de bajo coste en B200: con 17,5 GB de pesos cargados y KV cache en BF16, permite servir un modelo MoE de 30B en una sola GPU Blackwell con velocidad de decodificacion practicamente identica al checkpoint NVFP4 oficial.
- Razonamiento cientifico asistido: con resultados de GPQA cercanos al BF16 (60,9 frente a 62,4), puede emplearse en tareas de preguntas y respuestas de nivel experto en dominios cientificos, siempre que se validen las respuestas.
- Generacion de cadenas de razonamiento largas: el limite de 28.672 tokens usado en la evaluacion sugiere que el modelo puede manejar razonamientos extensos; util en tareas que requieren descomposicion en pasos y verificacion.
- Base para fine-tuning o destilacion sobre cuantizacion: al mantener los tensores de atencion en BF16 y el resto en NVFP4, puede servir como punto de partida para experimentos que necesiten modificar solo las capas de atencion sin recuantizar todo el modelo.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (SGLang v0.5.23, 1 x B200, KV cache BF16, AIME 2024+2025 con 60 problemas x 8 muestras, limite de 28.672 tokens, muestreo thinking-mode T=0,6 / top_p=0,95 / top_k=20):

| Configuracion | AIME (runs) | GPQA | MATH-500 |
|---|---|---|---|
| BF16 (referencia) | 74,9 (4) | 62,4 | 96,0 |
| NVIDIA NVFP4 (todo W4A4) | 70,2 (3), -4,7 +-2,8 vs BF16 | 59,6 | 94,9 |
| Este modelo (qkv en BF16) | 74,4 (5), -0,6 vs BF16 | 60,9 | 95,5 |

Nota del autor: el intervalo de confianza de AIME es de aproximadamente +-2-3 puntos; las diferencias en GPQA y MATH-500 estan dentro del ruido. Una unica ejecucion de comprobacion de carga (12-08, 1 x B200, limite de 28.672 tokens) obtuvo 72,7 en AIME con 58 de 480 respuestas truncadas por longitud; el autor la califica de referencia y coherente con el 74,4 de 5 ejecuciones. Los resultados de AIME de la model card de NVIDIA no son directamente comparables por diferencias de setup de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: 17,5 GB de pesos cargados en SGLang (segun la model card); el repositorio ocupa 18,8 GB en disco. Hay que sumar la KV cache en BF16, cuyo tamano depende de la longitud de contexto y del batch.
- GPU recomendadas: NVIDIA B200 (Blackwell) es el requisito practico, ya que la cuantizacion NVFP4 necesita tensor cores FP4. No se ha validado en otras arquitecturas.
- Cabe en GPU consumer: no hay datos que lo confirmen; el uso de FP4 y la dependencia de SGLang con backend `trtllm_mha` apuntan a GPUs de datacenter Blackwell, no a consumer.
- Opciones de despliegue: SGLang con `--quantization modelopt_fp4 --attention-backend trtllm_mha --kv-cache-dtype bf16 --reasoning-parser qwen3`. No se mencionan vLLM, llama.cpp, Ollama ni TGI como soportados para este checkpoint.
- Latencia y throughput: el autor indica que la velocidad de decodificacion esta dentro del 1-2% del checkpoint NVFP4 de NVIDIA; no se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AIME | GPQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (NVFP4 + qkv BF16) | 30B totales / 3,3B activos | no disponible | 74,4 | 60,9 | Apache-2.0 | Hugging Face (repo del autor) |
| NVIDIA Qwen3-30B-A3B-NVFP4 | 30B totales / 3,3B activos | no disponible | 70,2 | 59,6 | Apache-2.0 | Hugging Face (NVIDIA) |
| Qwen3-30B-A3B BF16 | 30B totales / 3,3B activos | 32.768 nativo (ampliable) | 74,9 | 62,4 | Apache-2.0 | Hugging Face (Qwen) |

Comparativa limitada a las tres configuraciones documentadas en la model card; no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada. El modelo base Qwen3-30B-A3B en BF16 ofrece la mejor precision pero requiere mucha mas memoria; el NVFP4 de NVIDIA es el mas ligero pero pierde ~4,7 puntos en AIME; esta variante se situa practicamente a la par del BF16 con un coste de memoria cercano al NVFP4.

## Limitaciones y advertencias

- Evaluacion muy acotada: un unico modelo base (Qwen3-30B-A3B), 60 problemas de AIME, solo modo thinking y sin evaluacion mas alla de MATH-500, GPQA y AIME. No hay validacion de codigo, tool calling ni agentes.
- Intervalos de confianza amplios: +-2-3 puntos en AIME; las diferencias en GPQA y MATH-500 estan dentro del ruido, por lo que no debe interpretarse como mejora significativa fuera de AIME.
- Requisito de hardware estricto: necesita Blackwell (tensor cores FP4) y SGLang; no es portable a otras GPUs ni runtimes sin recuantizar.
- Configuracion delicada: el `hf_quant_config.json` heredado declara una KV cache FP8; es obligatorio pasar `--kv-cache-dtype bf16` explicitamente para evitar un comportamiento no deseado.
- Riesgo de alucinacion: inherente al modelo base y no mitigado por la cuantizacion; las respuestas de razonamiento largo deben validarse.
- Sesgos: no documentados en la informacion proporcionada; se heredan del modelo base Qwen3-30B-A3B.
- Idiomas: no se especifican en la informacion proporcionada.
- Licencia: Apache-2.0 heredada de Qwen3 y del checkpoint NVFP4 de NVIDIA; el autor aclara que no esta respaldado por NVIDIA ni por Alibaba.
- Artefacto de investigacion: 0 descargas y 0 likes en el momento de la consulta; sin mantenimiento ni soporte comunitario conocido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/r3c0d3r/Qwen3-30B-A3B-NVFP4-qkvbf16
- Modelo base Qwen3-30B-A3B: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Checkpoint NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen3-30B-A3B-NVFP4
- Repositorio companion nvfp4-tools: no disponible como enlace directo en la informacion proporcionada (el autor lo menciona como liberado por separado)
