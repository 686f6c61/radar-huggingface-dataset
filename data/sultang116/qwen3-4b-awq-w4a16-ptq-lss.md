# Sultang116/Qwen3-4B-AWQ-W4A16-PTQ-LSS

## Resumen

Qwen3-4B-AWQ-W4A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen/Qwen3-4B, publicado por el usuario Sultang116. Se trata de una cuantizacion de solo pesos (weight-only) en formato AWQ de 4 bits con activaciones en bfloat16 (W4A16), generada con la libreria llm-compressor 0.14.0.1 y almacenada con el formato pack-quantized de compressed-tensors. El objetivo declarado no es distribuir un modelo de proposito general, sino servir como una celda dentro de un grid experimental controlado para estudiar como la cuantizacion post-entrenamiento (RTN, GPTQ y AWQ a 8 y 4 bits) afecta al comportamiento de modelos usados en simulacion social.

El modelo hereda la arquitectura y capacidades del Qwen3-4B original de Alibaba Qwen, con 4.022.468.096 parametros y una ventana de contexto que, segun la familia Qwen3, alcanza los 32.768 tokens nativos (ampliable por configuracion), aunque la model card no lo especifica explicitamente. La relevancia actual reside en su valor metodologico: todos los checkpoints de la coleccion PTQ-LSS se construyeron con la misma receta, datos de calibracion y versiones de herramientas, lo que permite aislar el efecto de la cuantizacion como variable independiente.

La licencia es Apache-2.0, heredada del modelo base, y el repositorio ocupa 2.7 GB. El checkpoint incluye huellas de integridad (ckpt_sha y SHA256SUMS por fichero) y reporta una degradacion de perplejidad de +10,24 % respecto al bf16 en WikiText-2. Es, por tanto, un artefacto de investigacion reproducible mas que un modelo listo para produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), derivado de Qwen/Qwen3-4B |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card (Qwen3-4B base: 32.768 tokens nativos) |
| Tipos de cuantizacion | AWQ weight-only W4A16: pesos int4 simetricos, group size 128, observer memoryless_minmax; activaciones bf16; lm_head excluido en bf16 |
| Idiomas soportados | no disponible en la model card (heredados del modelo base Qwen3) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors pack-quantized |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion AWQ del Qwen3-4B en bfloat16 (revision 1cfa9a7208912126459214e8b04321603b3df60c). La receta aplica AWQ con duo_scaling activado y n_grid 20, mapeos de suavizado por defecto (input_layernorm hacia q/k/v, v_proj hacia o_proj, post_attention_layernorm hacia gate/up, up_proj hacia down_proj) y un cambio en memoria durante la calibracion en AWQModifier._run_samples que conserva solo output[0] sin alterar los valores de retorno, documentado en agent30_build.json. Los pesos se almacenan como int4 simetricos con grupo de 128, mientras que las activaciones permanecen en bf16 y la capa lm_head se mantiene en bf16.

La calibracion se realizo con C4 en ingles (allenai/c4, en/c4-train.00000-of-01024.json.gz), usando 128 secuencias de 2048 tokens en ventanas aleatorias, siguiendo el cargador C4 del paper de GPTQ. No se realizo entrenamiento adicional ni ajuste fino: es una cuantizacion post-entrenamiento pura. Las herramientas empleadas fueron llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y el checkpoint se verifico cargando y generando con vLLM 0.25.0 usando el kernel Marlin.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del Qwen3-4B base, incluido su modo de razonamiento con etiquetas think.
- Generacion de codigo y matematicas: el modelo base Qwen3-4B esta entrenado para tareas de codigo y problemas aritmeticos, capacidades que se preservan, aunque degradadas por la cuantizacion.
- Soporte multilingue: heredado del modelo base, que cubre un conjunto amplio de idiomas; la model card no detalla la lista.
- Tool calling y function calling: el modelo base Qwen3 soporta plantillas de llamada a herramientas; no se ha validado especificamente en este checkpoint cuantizado.
- Razonamiento multi-paso y uso como agente: posible en teoria por herencia del base, pero no evaluado en la model card.
- Simulacion social: capacidad objetivo del estudio, orientada a prediccion de respuestas a encuestas y efectos de tratamiento.
- No se declaran capacidades de vision ni audio.

## Casos de uso

- Estudio de sensibilidad a la cuantizacion: comparar las respuestas de este checkpoint AWQ W4A16 con el Qwen3-4B bf16 y con las variantes RTN y GPTQ del mismo grid para medir como cambia el comportamiento en tareas de simulacion social.
- Prediccion de respuestas a encuestas: usar el modelo para generar respuestas sinteticas de agentes simulados ante cuestionarios, midiendo la desviacion respecto al modelo sin cuantizar y aislando el efecto del ruido de cuantizacion.
- Estimacion de efectos de tratamiento: en experimentos contrafactuales simulados, emplear el modelo para generar resultados bajo condiciones de tratamiento y control, comparando la fidelidad del efecto estimado frente al bf16.
- Reproducibilidad metodologica: servir como referencia verificable gracias a ckpt_sha y SHA256SUMS, permitiendo a otros grupos replicar exactamente las condiciones del experimento.
- Despliegue con vLLM en entornos de investigacion: cargar el modelo con vllm serve o la API LLM para ejecutar lotes de inferencia sobre GPU con memoria limitada, aprovechando el kernel Marlin para acelerar la decodificacion int4.
- Pruebas de pipelines de cuantizacion: validar recetas de llm-compressor y compressed-tensors en un modelo de 4B antes de aplicarlas a modelos mayores, comprobando la carga y generacion con vLLM 0.25.0.
- Analisis de robustez en agentes conversacionales: evaluar si la cuantizacion W4A16 introduce deriva en conversaciones multi-turno dentro de un entorno simulado, sin pretender uso en produccion real.

## Benchmarks y rendimiento

| Modelo | Perplejidad de tokens (WikiText-2 raw test) | Incremento de PPL |
|---|---|---|
| Qwen3-4B (bf16) | 13.645 | — |
| Qwen3-4B-AWQ-W4A16-PTQ-LSS | 15.043 | +10,24 % |

La perplejidad se calculo sobre ventanas no solapadas de 2048 tokens del test raw de WikiText-2, siguiendo la metodologia de los papers de GPTQ y AWQ. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 2.7 GB; con pesos int4 y activaciones bf16, la inferencia requiere aproximadamente 3-4 GB de VRAM para el modelo, mas la cache KV segun la longitud de contexto.
- GPU recomendadas: tarjetas con soporte del kernel Marlin en vLLM, como A100, H100, L40S o RTX 4090; el checkpoint se verifico con vLLM 0.25.0 y Marlin.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070) para contextos moderados; con contextos largos la cache KV incrementa el requisito.
- Opciones de despliegue: vLLM es el soporte declarado (vllm serve y API LLM); el formato compressed-tensors pack-quantized no es directamente compatible con llama.cpp u Ollama sin conversion previa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | PPL WikiText-2 | Licencia |
|---|---|---|---|---|---|
| Qwen3-4B-AWQ-W4A16-PTQ-LSS | 4,02 B | no disponible | AWQ W4A16 | 15.043 | Apache-2.0 |
| Qwen/Qwen3-4B (bf16) | 4,02 B | 32.768 tokens nativos | ninguna | 13.645 | Apache-2.0 |
| Variantes RTN y GPTQ del grid PTQ-LSS | 4,02 B | no disponible | RTN/GPTQ 4 y 8 bits | no disponible en esta ficha | Apache-2.0 |

La comparativa directa mas relevante es con el modelo base sin cuantizar y con las demas celdas del mismo grid experimental, que comparten receta y datos de calibracion. No se dispone de datos de benchmarks de tareas para comparar con alternativas como Llama o Gemma de tamano similar.

## Limitaciones y advertencias

- Degradacion medible: la perplejidad aumenta un 10,24 % respecto al bf16, lo que puede traducirse en respuestas menos precisas o mas erraticas en tareas sensibles.
- Checkpoint de investigacion: la model card indica explicitamente que no esta ajustado ni evaluado para usos distintos de la simulacion social; no debe emplearse como modelo de proposito general en produccion.
- Sesgos: hereda los sesgos del Qwen3-4B base; no se ha realizado ninguna evaluacion de sesgo en esta variante cuantizada.
- Riesgo de alucinacion: presente como en cualquier LLM, y potencialmente amplificado por la cuantizacion int4; no se han publicado mediciones especificas.
- Limitaciones de idioma: la calibracion se hizo solo con C4 en ingles, por lo que el comportamiento en otros idiomas puede degradarse de forma distinta a la observada en ingles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3-4B; conviene revisar la licencia original y las politicas de uso de Qwen.
- Compatibilidad: el formato compressed-tensors requiere vLLM u otro runtime compatible; no es portable directamente a llama.cpp u Ollama.
- Idiomas soportados no declarados: la model card no especifica la lista de idiomas, lo que dificulta planificar despliegues multilingues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-4B-AWQ-W4A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Dataset de calibracion C4: https://huggingface.co/datasets/allenai/c4
