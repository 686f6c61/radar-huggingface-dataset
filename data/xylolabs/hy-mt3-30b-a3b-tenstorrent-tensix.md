# Xylolabs/Hy-MT3-30B-A3B-Tenstorrent-Tensix

## Resumen
Hy-MT3-30B-A3B-Tenstorrent-Tensix es una cuantizacion del modelo base tencent/Hy-MT3-30B-A3B preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (Blackhole y Wormhole) mediante tt-metal y TT-NN. El modelo base es un Mixture-of-Experts (MoE) de 30.000 millones de parametros totales con 3.000 millones activos por token, orientado a generacion de texto.

La aportacion principal de esta version es el formato de pesos: matrices lineales cuantizadas en rejilla block-floating-point nativa de TT-NN (`ttnn.bfloat4_b` y `ttnn.bfloat8_b`), de modo que los pesos safetensors en BF16 caen de forma bit-exacta sobre la rejilla que espera el hardware. Esto permite cargar el modelo directamente en TT-NN sin recalcular la cuantizacion en tiempo de ejecucion.

El repositorio ocupa 24,4 GB empaquetados y se distribuye bajo licencia Apache 2.0. Es un proyecto comunitario independiente, no afiliado a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) |
| Parametros totales | 30B (segun el identificador del modelo) |
| Parametros activos | 3B (segun el identificador del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | block-floating-point: `bfloat4_b` (BFP4m) y `bfloat8_b`; normas y embeddings en `bf16` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16 con matrices lineales en rejilla BFP4/BFP8) |

## Arquitectura y entrenamiento
El modelo base tencent/Hy-MT3-30B-A3B es un transformer con arquitectura Mixture-of-Experts: 30B parametros totales y 3B activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. La model card no documenta la composicion del dataset, el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

La cuantizacion de Xylolabs aplica una politica mixta de precision por capa: las matrices gate/up de los expertos MoE en capas intermedias se almacenan en `bfloat4_b`, mientras que `down_proj`, expertos compartidos, las primeras y ultimas 4 capas y las matrices de atencion se mantienen en `bfloat8_b`; normas y embeddings quedan en `bf16`. El proceso de cuantizacion usa OBS/GPTQ (segun la seccion de actualizaciones de la model card). El autor reporta una divergencia media KL frente a BF16 de 0,082042 y un Top-1 de 91,55%, lo que indica una perdida de fidelidad acotada pero no despreciable.

## Capacidades
- Generacion de texto en modo base (pipeline `text-generation`).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base, no documentadas en la model card de esta cuantizacion.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ejecucion nativa en aceleradores Tenstorrent Tensix mediante TT-NN, con tensores en rejilla `bfloat4_b`/`bfloat8_b`.

## Casos de uso
- Inferencia en aceleradores Tenstorrent: despliegue del modelo en tarjetas Blackhole o Wormhole usando tensix-runner, aprovechando pesos ya alineados a la rejilla BFP nativa de TT-NN sin conversion en tiempo de carga.
- Servicio de generacion de texto en entornos con hardware Tenstorrent: el formato MoE de 3B activos reduce el coste por token frente a modelos densos de 30B.
- Evaluacion de cuantizacion block-floating-point: el par KL de 0,082 y Top-1 de 91,55% frente a BF16 sirve como referencia para medir el impacto de BFP4/BFP8 en modelos MoE.
- Investigacion en compresion de modelos: permite estudiar politicas mixtas de precision por tipo de capa (expertos vs atencion vs capas extremas).
- Prototipado de pipelines de texto generativo en hardware alternativo a GPU, con licencia Apache 2.0 que facilita uso comercial y redistribucion.
- Reproduccion de resultados: los pesos estan en safetensors BF16 compatibles con `transformers`, lo que permite comparar la salida en GPU frente a la ejecucion en TT-NN.

## Benchmarks y rendimiento
El autor publica unicamente metricas de fidelidad de la cuantizacion frente al modelo en BF16:

| Metrica | Valor |
|---|---|
| KL media frente a BF16 | 0,082042 |
| Top-1 | 91,55% |
| Tamano empaquetado | 24,386 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM/DRAM estimada: 24,4 GB de pesos empaquetados; el modelo base en BF16 ocuparia aproximadamente 60 GB (30B parametros a 2 bytes), por lo que la cuantizacion reduce el footprint en torno a un 60%.
- GPU recomendadas: no aplica como destino principal; el formato esta pensado para Tenstorrent Tensix (Blackhole, Wormhole). Los pesos safetensors en BF16 son cargables con `transformers`, pero el modelo completo en BF16 requiere GPUs de 80 GB (A100, H100) o reparto multi-GPU.
- Cabe en GPU consumer: no en BF16; en el formato cuantizado solo si se dispone de ~24-32 GB de memoria, lo que queda fuera de la mayoria de GPUs consumer.
- Opciones de despliegue: TT-NN con tensix-runner y tensix-bfp-gptq (ruta prevista por el autor); `transformers` para carga en BF16.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Destino |
|---|---|---|---|---|
| Hy-MT3-30B-A3B-Tenstorrent-Tensix | 30B totales / 3B activos | no disponible | Apache 2.0 | Tenstorrent Tensix (BFP4/BFP8) |
| tencent/Hy-MT3-30B-A3B (base) | 30B totales / 3B activos | no disponible | no disponible | GPU (BF16) |
| Modelos MoE densos equivalentes (p. ej. familia Qwen-MoE) | ~30B totales / ~3B activos | no disponible | variable | GPU |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias
- La cuantizacion introduce una divergencia medible (KL 0,082; Top-1 91,55%): no es equivalente al modelo en BF16 y puede degradar tareas sensibles a precision.
- La model card no documenta sesgos, idiomas soportados, contexto ni datos de entrenamiento; no hay garantias publicadas sobre comportamiento multilingue.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el proyecto es comunitario e independiente: no hay soporte oficial de Tenstorrent Inc.
- Las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.; la model card incluye un aviso explicito de no afiliacion.
- El formato de pesos esta optimizado para TT-NN; su uso en GPU requiere cargar los safetensors en BF16 y perder las ventajas de tamano.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria publica.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/tencent/Hy-MT3-30B-A3B
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
