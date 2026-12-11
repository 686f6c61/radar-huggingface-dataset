# Sultang116/Qwen3-8B-RTN-W6A16-PTQ-LSS

## Resumen

Qwen3-8B-RTN-W6A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen3-8B de Alibaba Qwen, publicado por el usuario Sultang116 como parte de un conjunto controlado de experimentos sobre cuantizacion post-entrenamiento (PTQ) y su efecto en simulacion social basada en LLM. La cuantizacion aplicada es RTN (round-to-nearest) de solo pesos a 6 bits con activaciones en 16 bits (W6A16), con grupo de tamano 128 y simetria, manteniendo `lm_head` en bfloat16.

El modelo conserva la arquitectura y el conocimiento del Qwen3-8B original (8.190.735.360 parametros) y esta empaquetado en formato `compressed-tensors` tipo `pack-quantized`, pensado para servirse con vLLM 0.25.0. Su relevancia es fundamentalmente metodologica: forma parte de una rejilla de checkpoints (RTN/GPTQ/AWQ a 8, 6, 4, 3 y 2 bits) construida con receta, datos de calibracion y versiones de herramientas identicas, lo que permite aislar el efecto del ancho de bits y del metodo de cuantizacion.

No es un modelo afinado ni evaluado para uso general: el autor lo declara explicitamente como checkpoint de investigacion para un articulo en revision. La calidad medida frente al base bf16 es muy alta (aumento de perplejidad de solo +0,80% en WikiText-2 y recuperacion del 99,88% en MMLU 5-shot), lo que lo hace util como referencia de cuantizacion de 6 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B base) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | W6A16 weight-only, RTN, int6 simetrico, grupo 128, observer memoryless_minmax; `lm_head` en bf16 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | apache-2.0 (heredada de Qwen/Qwen3-8B) |
| Formato de pesos | safetensors, compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

El checkpoint deriva del Qwen3-8B en la revision `b968826d9c46dd6066d109eabc6255188de91218`, un transformer decoder-only denso de aproximadamente 8,19 mil millones de parametros. No se ha reentrenado ni afinado: la unica transformacion es la cuantizacion de pesos a 6 bits enteros con estrategia de grupo (tamano 128), simetrica y con observador `memoryless_minmax`. Las activaciones permanecen en bfloat16, por lo que es una cuantizacion weight-only (A16). La capa `lm_head` se excluye de la cuantizacion y se mantiene en bf16.

El proceso se realizo con llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, siguiendo una receta fija (`recipe.yaml`) identica en todos los checkpoints de la coleccion PTQ-LSS; solo varian el metodo, el ancho de bits y el modelo base. Al no usar calibracion (RTN), el procedimiento es puramente determinista sobre los pesos. El autor documenta un fingerprint del checkpoint (`ckpt_sha`) y hashes SHA-256 por fichero en `SHA256SUMS` para verificar la integridad de los artefactos.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del Qwen3-8B original, incluyendo modos de razonamiento del modelo base (etiquetas think), aunque el autor no las evalua en este checkpoint.
- Codigo y matematicas: capacidades del Qwen3-8B base, no revalidadas tras la cuantizacion.
- Soporte multilingue: no documentado en esta ficha; depende del modelo base.
- Tool calling y function calling: no documentado especificamente para este checkpoint.
- Razonamiento multi-paso y agentes: no documentado especificamente para este checkpoint.
- Capacidad especial: checkpoint de investigacion para medir el impacto de la cuantizacion en tareas de simulacion social (respuestas a encuestas y prediccion de efectos de tratamiento).

## Casos de uso

- Estudio de cuantizacion comparada: servir el modelo con vLLM y comparar sus salidas frente a los checkpoints W8A16, W4A16, W3A16 y W2A16 de la misma coleccion para aislar el efecto del ancho de bits en tareas de simulacion social.
- Simulacion social controlada: emplear el modelo como agente generador de respuestas a encuestas en experimentos donde la cuantizacion es la variable independiente, aprovechando que la receta es identica a la del resto de la rejilla.
- Prediccion de efectos de tratamiento en texto: usar el checkpoint para tareas de estimacion de efectos causales sobre respuestas generadas, tal como describe el autor en el uso previsto.
- Referencia de calidad de cuantizacion a 6 bits: utilizar sus metricas (PPL 9,800 y MMLU 0,7485) como linea base al evaluar nuevas recetas RTN, GPTQ o AWQ de 6 bits sobre Qwen3-8B.
- Validacion de integridad de artefactos: verificar `ckpt_sha` y `SHA256SUMS` en pipelines de despliegue que requieran reproducibilidad estricta de pesos cuantizados.
- Despliegue de bajo coste en vLLM: servir el modelo con `vllm serve` para reducir el espacio de pesos respecto a bf16 (repo de 7,8 GB) en entornos de investigacion con GPU de memoria limitada, aceptando el kernel `HummingLinearKernel` que vLLM selecciona para WNA16 de 6 bits.

## Benchmarks y rendimiento

| Modelo | Token PPL (WikiText-2) | Aumento de PPL | MMLU 5-shot | Recuperacion MMLU |
|---|---|---|---|---|
| Qwen3-8B (bf16) | 9,722 | — | 0,7494 | — |
| Este modelo (W6A16) | 9,800 | +0,80% | 0,7485 | 99,88% |

Mediciones del autor sobre ventanas no solapadas de 2048 tokens en WikiText-2 raw test. No se han publicado otros resultados de benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 7,8 GB en pesos cuantizados; con overhead de activaciones y cache KV en bf16, se estima un consumo superior al tamano de pesos, aunque no se proporcionan cifras exactas.
- GPU recomendadas: no especificadas por el autor; por tamano, una GPU con al menos 16 GB de VRAM seria el minimo practico, y 24 GB o mas para contexto largo.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 (24 GB) y modelos con 16 GB o mas, aunque no esta confirmado en la informacion disponible.
- Opciones de despliegue: vLLM 0.25.0 es el runtime documentado y probado; con este ancho de bits vLLM selecciona `HummingLinearKernel` para compressed-tensors WNA16 (el kernel Marlin usado en W8A16/W4A16 solo soporta 4 y 8 bits). No se documenta soporte en llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | PPL (WikiText-2) | MMLU | Licencia |
|---|---|---|---|---|---|---|
| Este modelo (W6A16) | 8,19 B | no disponible | RTN W6A16 | 9,800 | 0,7485 | Apache-2.0 |
| Qwen3-8B (bf16) | 8,19 B | no disponible | ninguna | 9,722 | 0,7494 | Apache-2.0 |
| Otros checkpoints PTQ-LSS (W8A16, W4A16, W3A16, W2A16) | 8,19 B | no disponible | RTN/GPTQ/AWQ | no disponible en esta ficha | no disponible en esta ficha | Apache-2.0 |

La comparacion directa con alternativas de otros autores (por ejemplo, cuantizaciones GPTQ o AWQ de Qwen3-8B publicadas por terceros) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor lo declara no afinado ni evaluado para usos distintos de la simulacion social; no debe asumirse calidad de produccion en otras tareas.
- Perdida de calidad por cuantizacion: aumento de perplejidad del +0,80% y recuperacion de MMLU del 99,88% respecto a bf16; el deterioro puede ser mayor en tareas no medidas.
- Compatibilidad de runtime restringida: requiere vLLM 0.25.0 y el kernel `HummingLinearKernel`; otros motores o versiones pueden no soportar W6A16 en compressed-tensors.
- Idiomas y contexto: no documentados en esta ficha; dependen del Qwen3-8B base y no han sido revalidados tras la cuantizacion.
- Sesgos y alucinacion: no evaluados especificamente para este checkpoint; se heredan los del modelo base.
- Licencia: Apache-2.0 heredada, permite uso comercial, pero el autor no garantiza idoneidad para ello.
- Trazabilidad: conviene verificar `ckpt_sha` y `SHA256SUMS` antes de usar los pesos en experimentos reproducibles.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Qwen3-8B-RTN-W6A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo (anonimo, en revision): https://anonymous.4open.science/r/ptq-lss-6112
