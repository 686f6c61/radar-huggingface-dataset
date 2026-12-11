# Sultang116/Qwen3-1.7B-RTN-W4A16-PTQ-LSS

## Resumen

Qwen3-1.7B-RTN-W4A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen/Qwen3-1.7B, publicado por el usuario Sultang116. Se trata de una cuantizacion de solo pesos (weight-only) mediante RTN (round-to-nearest, sin calibracion) a 4 bits enteros con grupo de tamano 128 y activaciones en bfloat16 (W4A16). El resultado se almacena en formato compressed-tensors `pack-quantized` y esta pensado para cargarse con vLLM.

El checkpoint no es un modelo nuevo: es una celda de una rejilla experimental disenada para estudiar como la cuantizacion post-entrenamiento (PTQ) afecta al comportamiento de modelos de lenguaje usados en simulacion social (por ejemplo, prediccion de respuestas a encuestas y de efectos de tratamiento), en comparacion con el modelo base en bfloat16. Forma parte de la coleccion PTQ-LSS, donde todos los checkpoints se generaron con la misma receta, datos de calibracion y versiones de herramientas, variando solo el metodo (RTN/GPTQ/AWQ), el ancho de bits y el modelo base.

Su relevancia es acotada y de caracter investigador: no esta ajustado ni evaluado para otros usos, y el propio autor lo declara como checkpoint de investigacion. El modelo base Qwen3-1.7B aporta la arquitectura y capacidades subyacentes; este checkpoint anade una degradacion medible de calidad (aumento de perplejidad del +36,51 % respecto a bf16) a cambio de reducir el peso en disco a 1,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3-1.7B); no se detalla en la informacion disponible |
| Parametros totales | 1.720.574.976 (1,7 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (depende del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | W4A16: pesos int4, grupo de tamano 128, simetrico, observer `memoryless_minmax`; activaciones bfloat16; `lm_head` excluido (bfloat16) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-1.7B) |
| Formato de pesos | safetensors, formato compressed-tensors `pack-quantized`; tamano del repo 1,4 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen/Qwen3-1.7B (revision `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`), un transformer decoder-only de 1,7 mil millones de parametros. La model card no describe la arquitectura interna del modelo base (atencion, capas, cabezas) ni los datos de entrenamiento originales; esa informacion debe consultarse en la model card de Qwen.

Este checkpoint no se ha entrenado: es el resultado de aplicar cuantizacion post-entrenamiento de solo pesos mediante RTN, sin calibracion, sobre los pesos en bfloat16 del modelo base. Los pesos se cuantizan a enteros de 4 bits con estrategia de grupo (tamano 128) y simetrica, usando un observer `memoryless_minmax`; las activaciones permanecen en bfloat16. La capa `lm_head` se excluye de la cuantizacion y se conserva en bfloat16. El proceso se realizo con llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y el autor indica que se ha verificado la carga y generacion con vLLM 0.25.0 usando el kernel Marlin. La receta exacta esta en `recipe.yaml` y los metadatos de construccion en `agent30_build.json`. No se menciona RLHF, DPO ni datos de entrenamiento adicionales.

## Capacidades

- Generacion de texto: hereda las capacidades del modelo base Qwen3-1.7B, aunque con la degradacion introducida por la cuantizacion W4A16 (aumento de perplejidad del +36,51 %).
- No se documentan en la informacion disponible capacidades especificas de razonamiento, codigo, matematicas, vision, audio, tool calling, function calling ni agentes para este checkpoint.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Uso previsto: exclusivamente investigacion sobre el efecto de la PTQ en simulacion social (prediccion de respuestas a encuestas y de efectos de tratamiento).

## Casos de uso

- Estudio de cuantizacion en simulacion social: usar este checkpoint como una celda de la rejilla PTQ-LSS para medir como la cuantizacion RTN W4A16 altera la prediccion de respuestas a encuestas frente al modelo base en bfloat16.
- Prediccion de efectos de tratamiento en experimentos simulados: comparar las salidas del checkpoint cuantizado con las del modelo bf16 para cuantificar el sesgo introducido por la cuantizacion en tareas de inferencia causal simulada.
- Analisis de robustez de PTQ: emplear el checkpoint junto con las variantes GPTQ y AWQ de la misma coleccion para aislar el efecto del metodo de cuantizacion manteniendo constantes receta, calibracion y versiones de herramientas.
- Despliegue de bajo coste en vLLM: servir el modelo con `vllm serve Sultang116/Qwen3-1.7B-RTN-W4A16-PTQ-LSS` en entornos con recursos limitados, aprovechando el kernel Marlin y el formato compressed-tensors para reducir el peso en memoria a 1,4 GB.
- Reproducibilidad de experimentos: verificar la integridad del checkpoint mediante el fingerprint `ckpt_sha` y los hashes de `SHA256SUMS` antes de incorporarlo a un pipeline de evaluacion.
- Linea base cuantizada en comparaciones de calidad: usar la perplejidad en WikiText-2 (22,792 frente a 16,696 en bf16) como referencia para validar nuevas recetas de cuantizacion sobre Qwen3-1.7B.

## Benchmarks y rendimiento

La unica metrica publicada es la perplejidad de tokens en WikiText-2 raw test (ventanas no solapadas de 2048 tokens, como en los papers de GPTQ y AWQ):

| Modelo | Perplejidad de tokens | Aumento de perplejidad |
|---|---|---|
| Qwen3-1.7B (bf16) | 16,696 | — |
| Este modelo (RTN W4A16) | 22,792 | +36,51 % |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 1,4 GB en disco; con pesos int4 y activaciones bfloat16, la huella de pesos ronda los 1,4 GB, mas overhead de activaciones y cache KV (no cuantificada), por lo que se recomienda al menos 4-8 GB de VRAM en funcion de la longitud de contexto.
- GPU recomendadas: no especificadas en la informacion disponible. El autor verifica carga y generacion con vLLM 0.25.0 y kernel Marlin, lo que requiere GPU compatibles con Marlin (por ejemplo, arquitecturas Ampere o posteriores).
- GPU de consumo: por tamano, cabe en GPUs de consumo con 8 GB o mas (por ejemplo, RTX 3060/4060 en adelante), aunque no se confirma en la informacion disponible.
- Opciones de despliegue: vLLM (soporte verificado); no se documentan llama.cpp, Ollama ni TGI para este formato compressed-tensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (PPL WikiText-2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (RTN W4A16) | 1,7 B | no disponible | 22,792 (+36,51 %) | Apache-2.0 | Hugging Face, vLLM |
| Qwen/Qwen3-1.7B (bf16) | 1,7 B | no disponible | 16,696 | Apache-2.0 | Hugging Face |
| Otras celdas de la coleccion PTQ-LSS (GPTQ/AWQ, 8 y 4 bits) | 1,7 B y otros | no disponible | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria mas alla de la perplejidad frente al modelo base.

## Limitaciones y advertencias

- Degradacion de calidad medible: la perplejidad en WikiText-2 aumenta un 36,51 % respecto al modelo base en bfloat16, lo que indica una perdida sustancial de fidelidad en la distribucion de tokens.
- Checkpoint de investigacion: el autor declara explicitamente que no esta ajustado ni evaluado para usos distintos de la simulacion social; no debe asumirse su idoneidad en produccion general.
- Riesgo de alucinacion: no evaluado en la informacion disponible; la cuantizacion agresiva a 4 bits puede incrementar la probabilidad de salidas incorrectas.
- Sesgos: no documentados en la informacion disponible; se heredan los del modelo base Qwen3-1.7B.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el uso previsto declarado es investigador; conviene revisar la licencia del modelo base.
- Formato especifico: al estar en compressed-tensors `pack-quantized`, el soporte esta verificado con vLLM 0.25.0 y kernel Marlin; otros runtimes pueden no cargarlo directamente.
- Integridad: verificar `ckpt_sha` y `SHA256SUMS` antes de usar el checkpoint en experimentos reproducibles.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Qwen3-1.7B-RTN-W4A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
