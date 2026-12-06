# sfc-gh-vboonsanong/knowline-35b-a3b-gen1.5-nvfp4

## Resumen

`knowline-35b-a3b-gen1.5-nvfp4` es una cuantizacion post-entrenamiento en NVFP4 (4 bits) del modelo `PelaAI/KnowLine-35B-A3B-Gen1.5`, a su vez un fine-tune de `Qwen/Qwen3.5-35B-A3B`. Lo publica el usuario de Hugging Face `sfc-gh-vboonsanong` y la cuantizacion se realizo con NVIDIA Model Optimizer (ModelOpt) 0.47.0 sobre una unica GPU H200. El objetivo es reducir el peso en disco y la VRAM necesaria para servir un modelo MoE de gran tamano sin reentrenar, manteniendo el maximo de capas lineales en 4 bits.

El modelo base es un transformer hibrido con mezcla de expertos: 40 capas, de las cuales 30 son de atencion lineal Gated DeltaNet y 10 de atencion completa, con 256 expertos enrutados por capa (top-8) mas un experto compartido. Incluye torre de vision y cabeza MTP (multi-token prediction). El checkpoint cuantizado tiene 18.298.508.656 parametros reales en safetensors y ocupa 23,6 GB en el repositorio, con 30.970 capas lineales en NVFP4.

Es relevante ahora porque demuestra un flujo reproducible de cuantizacion NVFP4 para arquitecturas MoE hibridas con atencion lineal, un caso poco cubierto por las herramientas de cuantizacion habituales, y porque permite servir un modelo de esta familia en una sola GPU Blackwell (B200) con vLLM 0.30.0 sin pasar flags de cuantizacion explicitos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: 40 capas (30 Gated DeltaNet de atencion lineal + 10 de atencion completa), 256 expertos enrutados por capa con top-8, experto compartido, torre de vision, cabeza MTP |
| Parametros totales | 18.298.508.656 (segun safetensors del checkpoint cuantizado) |
| Parametros activos | no disponible (el nombre indica 35B-A3B, pero no se detalla el reparto activo en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits en pesos y activaciones) para capas lineales; BF16 para routers, gates, embeddings, lm_head, norms, torre de vision, cabeza MTP y 60 tensores que eran float32 en el origen |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (3 shards), con `hf_quant_config.json` que describe el layout (pesos FP4 empaquetados, escalas de bloque FP8, escalas globales FP32) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento, no un modelo entrenado desde cero. La arquitectura subyacente es un MoE hibrido: 30 capas usan atencion lineal Gated DeltaNet (con proyecciones `in_proj_qkv`, `in_proj_z` y `out_proj`) y 10 capas usan atencion completa (q/k/v/o). Cada capa tiene 256 expertos enrutados con enrutamiento top-8 mas un experto compartido, lo que da 30.720 capas lineales NVFP4 solo en los expertos enrutados (40 capas x 256 expertos x 3 proyecciones gate/up/down), mas 120 del experto compartido, 90 de la atencion lineal y 40 de la atencion completa.

La cuantizacion se hizo con ModelOpt 0.47.0 (`examples/hf_ptq/hf_ptq.py`), receta `--qformat nvfp4 --kv_cache_qformat none`, calibracion con `cnn_dailymail`, 512 muestras de 512 tokens y tamano de lote de calibracion 108, sobre una H200 el 2026-10-27. Se uso torch 2.14.1+cu130, transformers 5.14.1 y fla-core / flash-linear-attention 0.5.2 para las capas Gated DeltaNet. No hubo reentrenamiento ni fine-tuning posterior. La cache KV no se cuantiza (queda en BF16). Un rebuild con la misma receta en B200 produjo pesos de expertos enrutados identicos, pero 10.240 de las 30.720 escalas de entrada de expertos difirieron hasta un 5 % (tipicamente un 1 %), lo que refleja dependencia del hardware de calibracion.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Qwen3.5-35B-A3B segun su fine-tune KnowLine.
- Procesamiento de vision: incluye torre de vision en BF16, por lo que el modelo conserva entrada multimodal (no se detalla el detalle de resolucion ni numero de imagenes).
- Prediccion multi-token: la cabeza MTP se mantiene en BF16 y puede usarse para decodificacion especulativa en motores compatibles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia en una sola GPU Blackwell: el checkpoint esta probado con vLLM 0.30.0 en una B200, y el motor detecta la cuantizacion NVFP4 desde `hf_quant_config.json` sin flags adicionales. Encaja en despliegues donde se quiere un MoE grande en una unica GPU.
- Prototipado de pipelines multimodales: al conservar la torre de vision en BF16, se puede usar para tareas de imagen + texto en entornos de investigacion donde el coste de VRAM es el factor limitante.
- Evaluacion comparativa de cuantizacion: sirve como referencia para medir la degradacion de un MoE hibrido con atencion lineal al pasar de BF16 a NVFP4, ya que el autor publica hashes y la receta exacta.
- Reproduccion de builds: el repositorio incluye `SHA256SUMS.build` y `README.upstream.md`, lo que permite verificar integridad y reconstruir el build original, util en auditorias de cadena de suministro de modelos.
- Investigacion sobre atencion lineal cuantizada: al mantener las capas Gated DeltaNet en NVFP4, es un banco de pruebas para estudiar el efecto de la cuantizacion en mecanismos de atencion lineal frente a atencion completa.
- Despliegue con decodificacion especulativa: la cabeza MTP en BF16 puede aprovecharse en motores que soporten MTP para reducir latencia por token, aunque no se documentan tasas de aceptacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no publica resultados de calidad y que la cuantizacion post-entrenamiento altera las salidas respecto al modelo BF16 de origen.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 23,6 GB en safetensors; en carga en GPU se debe sumar la cache KV en BF16 y los buffers de activacion. No se publica una cifra exacta de VRAM en runtime.
- GPU recomendadas: NVIDIA B200 (probada con vLLM 0.30.0) y NVIDIA H200 (usada para la calibracion). El formato NVFP4 esta pensado para GPUs Blackwell; no se documenta soporte en generaciones anteriores.
- Cabe en GPU consumer: no disponible. No se documenta ejecucion en RTX 4090 ni en GPUs sin soporte nativo de FP4.
- Opciones de despliegue: vLLM 0.30.0 (unico motor probado, con deteccion automatica de `modelopt_fp4`). Otros motores y GPUs: no registrados en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| knowline-35b-a3b-gen1.5-nvfp4 | 18,3 B reales en safetensors | no disponible | NVFP4 + BF16 | Apache-2.0 | Hugging Face |
| PelaAI/KnowLine-35B-A3B-Gen1.5 | no disponible | no disponible | BF16 (origen) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-35B-A3B | no disponible | no disponible | BF16 | Apache-2.0 | Hugging Face |

La comparativa se limita a la cadena de derivacion del propio modelo, ya que la informacion proporcionada no incluye datos de rendimiento ni especificaciones completas de alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion post-entrenamiento modifica las salidas respecto al modelo BF16 de origen; no hay resultados de calidad publicados y el autor recomienda evaluar con datos propios antes de usarlo en produccion.
- El modelo se marca como experimental y de 4 bits; la atencion completa, la atencion lineal y el experto compartido tambien estan en NVFP4, no solo los expertos enrutados.
- La cache KV no esta cuantizada (BF16), por lo que el ahorro de VRAM en contextos largos es menor de lo que sugiere el peso de los pesos.
- Las escalas de activacion dependen del hardware de calibracion: un rebuild en otra GPU puede cambiar hasta un 5 % las escalas de entrada de los expertos enrutados.
- Solo se ha probado en vLLM 0.30.0 sobre B200; el comportamiento en otros motores o GPUs no esta documentado.
- Sesgos conocidos y riesgo de alucinacion: no disponible en la informacion proporcionada.
- Idiomas soportados y limitaciones de contexto: no disponibles.
- Licencia Apache-2.0, que permite uso comercial, pero el aviso de licencia del autor mantiene los ficheros `LICENSE` y `NOTICE` del modelo base sin cambios; conviene revisarlos.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/sfc-gh-vboonsanong/knowline-35b-a3b-gen1.5-nvfp4
- Modelo base: https://huggingface.co/PelaAI/KnowLine-35B-A3B-Gen1.5
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Repositorio de NVIDIA Model Optimizer (ModelOpt): no disponible en la informacion proporcionada
- Paper o blog de la cuantizacion NVFP4: no disponible en la informacion proporcionada
