# Sultang116/Qwen3-14B-RTN-W4A16-PTQ-LSS

## Resumen

Qwen3-14B-RTN-W4A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen/Qwen3-14B, publicado por el usuario Sultang116 en Hugging Face. Se trata de una cuantizacion post-entrenamiento (PTQ) de solo pesos con precision de 4 bits (W4A16) generada mediante el metodo RTN (round-to-nearest, sin calibracion) con la libreria llm-compressor 0.14.0.1 y el formato compressed-tensors. El modelo base Qwen3-14B, desarrollado por Alibaba Qwen, es un transformer denso de 14.768 millones de parametros con capacidades de razonamiento, generacion de codigo y soporte multilingue.

La relevancia de este checkpoint es acotada y experimental: fue producido para un estudio sobre como la cuantizacion post-entrenamiento afecta al comportamiento de modelos usados en simulacion social (prediccion de respuestas a encuestas y efectos de tratamiento), comparandolo con el modelo base en bfloat16. No esta ajustado ni evaluado para otros usos, por lo que debe considerarse un artefacto de investigacion mas que un modelo listo para produccion. La cuantizacion reduce el tamano del repositorio a 9,9 GB y mantiene las activaciones en bfloat16, con un incremento de perplejidad del 6,76 % sobre WikiText-2 respecto al base.

La licencia es Apache-2.0, heredada de Qwen3-14B, y el checkpoint esta verificado para cargarse y generar con vLLM 0.25.0 usando el kernel Marlin.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-14B) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen3-14B) |
| Tipos de cuantizacion | W4A16: pesos int4, grupo de 128, simetrico, observer memoryless_minmax; activaciones bfloat16; lm_head en bfloat16 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

El checkpoint deriva del transformer denso Qwen3-14B de Alibaba Qwen, con 14.768 millones de parametros. La unica transformacion aplicada es una cuantizacion post-entrenamiento de solo pesos: los pesos lineales se redondean a enteros de 4 bits (RTN, sin calibracion ni datos de calibracion) con agrupacion de 128 elementos, esquema simetrico y observer memoryless_minmax, mientras que las activaciones permanecen en bfloat16. La capa lm_head se excluye de la cuantizacion y se conserva en bfloat16 para preservar la calidad de la distribucion de salida.

No se realizo ningun entrenamiento adicional, RLHF ni DPO sobre este checkpoint: es una conversion directa del modelo base en la revision 40c069824f4251a91eefaf281ebe4c544efd3e18. El proceso se ejecuto con llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y la receta exacta esta en `recipe.yaml`, con metadatos de construccion en `agent30_build.json`. El autor incluye huellas de integridad (ckpt_sha y SHA256SUMS por fichero) para verificar el checkpoint.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del Qwen3-14B base, incluyendo modo de razonamiento con etiquetas think (no verificadas especificamente tras la cuantizacion).
- Generacion de codigo y matematicas: capacidades del modelo base, no reevaluadas en este checkpoint.
- Soporte multilingue: heredado del base, sin evaluacion especifica en la informacion disponible.
- Tool calling y function calling: presumiblemente heredado del base, no verificado en este checkpoint.
- Razonamiento multi-paso y uso como agente: no evaluado en este checkpoint.
- Capacidades de vision o audio: no disponibles (el modelo base es solo texto).
- Uso previsto especifico: simulacion social (prediccion de respuestas a encuestas y efectos de tratamiento) en el contexto del estudio del autor.

## Casos de uso

- Estudio de cuantizacion en simulacion social: el caso de uso declarado por el autor. Permite comparar el comportamiento del modelo cuantizado frente al bfloat16 en tareas de prediccion de respuestas a encuestas y estimacion de efectos de tratamiento, midiendo la deriva introducida por RTN W4A16.
- Investigacion sobre robustez de la cuantizacion: sirve como punto de comparacion frente a otras recetas (GPTQ, AWQ a 8 y 4 bits) dentro del mismo estudio, aislando el efecto del metodo RTN sin calibracion.
- Despliegue de bajo coste en vLLM: al ocupar 9,9 GB y cargar con vLLM 0.25.0 y kernel Marlin, puede usarse para experimentar con inferencia de un modelo de 14B en GPUs con VRAM limitada.
- Evaluacion de perplejidad y calidad: util como referencia para medir el impacto de W4A16 RTN sobre WikiText-2 (PPL 9,228 frente a 8,643 del base) en pipelines de evaluacion propios.
- Pruebas de integracion con compressed-tensors: sirve para validar flujos de carga y servicio de checkpoints `pack-quantized` en infraestructura basada en vLLM.
- Reproducibilidad de experimentos: gracias a las huellas SHA-256 y a la receta publicada, permite reproducir exactamente el checkpoint en estudios academicos.

## Benchmarks y rendimiento

El autor solo publica perplejidad de tokens sobre WikiText-2 raw test (ventanas no solapadas de 2048 tokens):

| Modelo | PPL de tokens | Incremento de PPL |
|---|---|---|
| Qwen3-14B (bf16) | 8,643 | — |
| Este modelo (RTN W4A16) | 9,228 | +6,76 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10-12 GB para pesos (9,9 GB de checkpoint) mas overhead de activaciones y cache KV en bfloat16; el consumo real depende de la longitud de contexto y del tamano de lote.
- GPU recomendadas: A100, H100 o L40S para throughput alto; el kernel Marlin esta verificado con vLLM 0.25.0.
- GPU de consumo: cabe en GPUs con 16-24 GB de VRAM (RTX 4080, RTX 4090, RTX 3090) para contextos moderados; en 12 GB puede requerir reducir el contexto o el lote.
- Opciones de despliegue: vLLM (soporte verificado), con `vllm serve Sultang116/Qwen3-14B-RTN-W4A16-PTQ-LSS`. Otros motores (llama.cpp, Ollama, TGI) no estan verificados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3-14B RTN W4A16) | 14,77 B | no disponible | W4A16 RTN, grupo 128 | Apache-2.0 | Hugging Face, vLLM |
| Qwen/Qwen3-14B (base bf16) | 14,77 B | no disponible en la informacion | bf16 | Apache-2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3-14B (GPTQ, AWQ) | 14,77 B | no disponible | W4A16 / W8A16 | Apache-2.0 | Hugging Face (segun autor del estudio) |

No se dispone de datos de rendimiento en tareas para comparar con alternativas; la unica comparacion publicada es la perplejidad frente al base bf16.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor indica explicitamente que no esta ajustado ni evaluado para usos distintos de la simulacion social; no debe asumirse calidad de produccion.
- Degradacion por cuantizacion: incremento de perplejidad del 6,76 % en WikiText-2; RTN sin calibracion suele degradar mas que GPTQ o AWQ en tareas sensibles.
- Sin evaluacion de tareas: no hay benchmarks de razonamiento, codigo o matematicas para este checkpoint, por lo que el impacto real de la cuantizacion en esas capacidades es desconocido.
- Riesgo de alucinacion: heredado del modelo base y potencialmente amplificado por la cuantizacion; no medido.
- Sesgos: heredados del modelo base Qwen3-14B; no evaluados en este checkpoint.
- Idiomas: no se especifica la cobertura linguistica del checkpoint; se asume la del base, sin verificacion.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor desaconseja usos fuera del ambito de investigacion declarado.
- Compatibilidad: verificado solo con vLLM 0.25.0 y kernel Marlin; otros motores de inferencia pueden no soportar el formato `pack-quantized`.
- Fecha de publicacion futura (2026-12-08) en los metadatos; conviene verificar la integridad con los hashes SHA-256 antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-14B-RTN-W4A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
