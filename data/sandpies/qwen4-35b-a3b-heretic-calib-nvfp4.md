# sandpies/Qwen4-35B-A3B-Heretic-Calib-NVFP4

## Resumen

Qwen4-35B-A3B-Heretic-Calib-NVFP4 es un checkpoint cuantizado en NVFP4 del modelo synthetic0x/Qwen4-35B-A3B-Heretic, publicado por el usuario sandpies. Se trata de una variante "uncensored" (sin alineamiento de rechazo) de la familia Qwen4 con arquitectura MoE, cuantizada con NVIDIA ModelOpt 0.48.0 sobre una GPU RTX PRO 6000 Blackwell de 96 GB. El objetivo es ofrecer un artefacto listo para servir en vLLM, SGLang o TensorRT-LLM con expertos en 4 bits y el resto de componentes en BF16.

La particularidad del checkpoint es su receta de cuantizacion selectiva: solo los expertos enrutados del MoE (40 capas x 256 expertos) se cuantizan a NVFP4 con group_size=16, mientras que las proyecciones densas, atencion, hyper-connections, lm_head, torre de vision y los 31 tensores MTP se mantienen en BF16. Ademas, la tabla n-gram PLE de 20B se conserva sin cuantizar en BF16 para permitir una conversion directa a Q8_0 en el formato Basalt.

El modelo declara 56.823.261.843 parametros reales en safetensors (pese al "35B-A3B" del nombre, que probablemente alude a los parametros activos y a la nomenclatura upstream), un repositorio de 67,4 GB y licencia Apache 2.0. Es relevante para quienes necesitan desplegar un MoE grande con requisitos de VRAM reducidos en los expertos y quieren conservar precision en capas criticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de vision y MTP |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, group_size=16) + BF16 (densas, atencion, vision, lm_head, MTP, tabla PLE) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards); packs Basalt adicionales en repo separado |

## Arquitectura y entrenamiento

El modelo base es un MoE de tipo qwen4_moe con 40 capas y 256 expertos por capa en las capas enrutadas. Incluye una torre de vision, tensores MTP (multi-token prediction, 31 tensores) y una tabla n-gram PLE (probablemente "prompt lookup embedding" o similar) de 20B parametros. Esta tabla se mantiene en BF16 sin cuantizar en el checkpoint crudo para que la conversion a Basalt Q8_0 se haga en un solo paso, evitando una cuantizacion intermedia a FP8.

El proceso de cuantizacion se realizo con NVIDIA ModelOpt 0.48.0 sobre torch 2.15.0+cu132 en una RTX PRO 6000 Blackwell (96 GB). La calibracion uso 512 secuencias empaquetadas de 1.024 tokens (524.288 tokens en total), balanceadas a cuatro bandas: prosa general (wikitext-103-raw-v1, 128 bloques), codigo e instrucciones tecnicas (sahil2801/CodeAlpaca-20k, 128 bloques), matematicas y razonamiento chain-of-thought (openai/gsm8k, 128 bloques) y chat multi-turno (HuggingFaceH4/ultrachat_200k, 128 bloques). Se generaron 23.068 cuantizadores NVFP4 con la configuracion NVFP4_DEFAULT_CFG. No se dispone de informacion sobre el entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO); el tag "uncensored" sugiere que el alineamiento de rechazo fue eliminado o reducido en el modelo upstream.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4.
- Codigo y matematicas: la calibracion incluye CodeAlpaca-20k y GSM8K, lo que preserva calidad en estos dominios tras la cuantizacion.
- Vision: incluye torre de vision en BF16, por lo que conserva capacidades multimodales de imagen.
- MTP (multi-token prediction): los 31 tensores mtp.* se preservan, habilitando decodificacion especulativa o prediccion multi-token.
- Conversacion multi-turno: calibrado con ultrachat_200k.
- Variante "uncensored": menor tendencia a rechazar peticiones, segun el tag del modelo base.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades de agente y multi-step reasoning: no confirmado explicitamente.
- Idiomas: no disponible.

## Casos de uso

- Servicio de inferencia de alto rendimiento: desplegable en vLLM, SGLang o TensorRT-LLM con expertos en NVFP4, lo que reduce la huella de VRAM de los expertos frente a un checkpoint BF16 completo.
- Asistentes conversacionales multi-turno: la calibracion con ultrachat_200k y la preservacion de capas densas en BF16 permiten mantener calidad en dialogos largos.
- Generacion de codigo en pipelines tecnicos: la calibracion con CodeAlpaca-20k orienta la precision de los expertos hacia codigo e instrucciones tecnicas.
- Razonamiento matematico y chain-of-thought: calibrado con GSM8K, adecuado para tareas de resolucion paso a paso.
- Aplicaciones multimodales: la torre de vision en BF16 permite tareas de imagen-texto sin perdida por cuantizacion en ese componente.
- Decodificacion especulativa con MTP: los tensores mtp.* preservados permiten acelerar la generacion en frameworks que soporten multi-token prediction.
- Investigacion sobre cuantizacion: util como referencia de receta NVFP4 selectiva (expertos-only) para estudiar el impacto en calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 67,4 GB; el shard de la tabla PLE BF16 ocupa ~42,0 GB y los otros tres shards ~25,3 GB. La inferencia requiere al menos ~68 GB de VRAM para cargar el checkpoint completo, mas overhead de activaciones y KV cache.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB), H100 80 GB (ajustado), A100 80 GB (ajustado). La cuantizacion se realizo en una RTX PRO 6000 Blackwell.
- Consumer GPU: no cabe en GPUs de consumo tipicas (24 GB o menos) en este formato; requeriria offloading o conversiones adicionales (por ejemplo, packs Basalt Q8_0).
- Despliegue: vLLM, SGLang, TensorRT-LLM y Basalt tools/convert/convert.py. Existe un repo companion con packs Basalt canonicos y --dense-q8-0 con DFlash 2 + MTP + Vision.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-Calib-NVFP4 (este) | 56,8B (safetensors) | no disponible | NVFP4 expertos + BF16 resto | Apache 2.0 | HF, 0 descargas |
| synthetic0x/Qwen4-35B-A3B-Heretic (base) | no disponible | no disponible | BF16 | no disponible | HF |
| Qwen4-35B-A3B (upstream original) | no disponible | no disponible | BF16 | no disponible | HF |

No se dispone de datos de rendimiento ni de otros modelos comparables cuantificados en NVFP4 en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": puede generar contenido sin los filtros de rechazo habituales, con implicaciones de seguridad y cumplimiento.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la cuantizacion NVFP4 en expertos puede introducir degradacion adicional no medida.
- Sin benchmarks publicados: no hay evidencia cuantitativa del impacto de la cuantizacion en calidad.
- Longitud de contexto e idiomas no documentados.
- El nombre "35B-A3B" no coincide con los 56,8B parametros reales del safetensors; verificar antes de dimensionar infraestructura.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base upstream debe verificarse por si impone restricciones adicionales.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria.
- Requiere frameworks con soporte NVFP4 y ModelOpt; no es un checkpoint generico BF16.

## Enlaces

- Hugging Face: https://huggingface.co/sandpies/Qwen4-35B-A3B-Heretic-Calib-NVFP4
- Modelo base: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- Packs Basalt: https://huggingface.co/sandpies/Qwen4-35B-A3B-Heretic-Calib-NVFP4-Basalt
