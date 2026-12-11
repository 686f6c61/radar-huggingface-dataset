# Sultang116/Qwen3-1.7B-AWQ-W4A16-PTQ-LSS

## Resumen

Qwen3-1.7B-AWQ-W4A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen3-1.7B de Alibaba Qwen, publicado por el usuario Sultang116. Se trata de una cuantizacion de solo pesos (weight-only) en formato AWQ W4A16: los pesos se almacenan en enteros de 4 bits con grupo de tamano 128 y simetria, mientras que las activaciones permanecen en bfloat16 de 16 bits. El resultado es un modelo de aproximadamente 1,4 GB en disco, frente a los cerca de 3,4 GB del base en bfloat16, lo que reduce de forma notable los requisitos de memoria para inferencia.

El checkpoint no es un modelo nuevo, sino una celda dentro de un conjunto controlado de experimentos (coleccion PTQ-LSS) disenado para medir como la cuantizacion post-entrenamiento afecta al comportamiento de modelos usados en simulacion social. Todos los checkpoints de la coleccion se generaron desde los modelos base en bfloat16 con la misma receta, los mismos datos de calibracion y las mismas versiones de herramienta; solo varian el metodo (RTN, GPTQ, AWQ), el numero de bits y el modelo base. Esta pensado, por tanto, como artefacto de investigacion mas que como modelo de produccion.

La relevancia practica esta en dos frentes: por un lado, demuestra un flujo reproducible de cuantizacion AWQ con llm-compressor y compressed-tensors verificable mediante huellas SHA-256; por otro, permite ejecutar un modelo Qwen3 de 1.700 millones de parametros con kernel Marlin en vLLM sobre hardware modesto, con un incremento de perplejidad medido de solo +8,03 % respecto al base bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | AWQ W4A16: pesos int4, grupo 128, simetrico, observador memoryless_minmax; activaciones bf16 |
| Idiomas soportados | no disponible (calibrado con C4 en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors (pack-quantized) |

## Arquitectura y entrenamiento

El modelo base Qwen3-1.7B es un transformer decoder-only denso de 1.700 millones de parametros. Sobre el se aplico una cuantizacion post-entrenamiento AWQ de solo pesos: los pesos lineales se cuantizan a enteros de 4 bits con cuantizacion por grupo (tamano 128) y esquema simetrico, mientras que las activaciones se mantienen en bfloat16. La capa `lm_head` queda excluida de la cuantizacion y se conserva en bfloat16. El ajuste AWQ emplea `duo_scaling: true` y `n_grid: 20`, con los mapeos de suavizado por defecto (input_layernorm a q/k/v, v_proj a o_proj, post_attention_layernorm a gate/up, up_proj a down_proj), documentados en `recipe.yaml`.

La calibracion se realizo con 128 secuencias de 2048 tokens extraidas de C4 en ingles (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), usando ventanas aleatorias de 2048 tokens al estilo del cargador de C4 del paper de GPTQ. El proceso se ejecuto con llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y se registro una modificacion en memoria durante la calibracion (`AWQModifier._run_samples` conserva solo `output[0]`, sin cambios en los valores de retorno), anotada en `agent30_build.json`. La revision exacta del modelo base es `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`. No se aplico entrenamiento adicional, RLHF ni DPO: es una transformacion puramente post-entrenamiento.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Qwen3-1.7B.
- Razonamiento y respuesta a instrucciones en la medida en que lo soporte el base Qwen3-1.7B (no re-evaluado en esta ficha).
- Soporte de tool calling y function calling: no verificado ni documentado para este checkpoint cuantizado.
- Soporte de agentes y razonamiento multi-paso: no verificado ni documentado.
- Capacidades multilingues: no documentadas; la calibracion se hizo solo con texto en ingles.
- Modo thinking (etiquetas think de Qwen3): no verificado tras la cuantizacion.
- Inferencia optimizada con vLLM 0.25.0 y kernel Marlin, comprobada por el autor.

## Casos de uso

- Estudio de cuantizacion post-entrenamiento: el proposito declarado del checkpoint es servir como una celda de una cuadricula experimental donde la cuantizacion es la variable independiente. Se usaria junto al resto de checkpoints de la coleccion PTQ-LSS para comparar RTN, GPTQ y AWQ a 8 y 4 bits frente al base bf16.
- Simulacion social basada en LLM: el modelo se creo para tareas de prediccion de respuestas a encuestas y de efectos de tratamiento. Su tamano reducido permite ejecutar muchas simulaciones en paralelo con presupuesto de memoria limitado.
- Inferencia en GPU de consumo: con 1,4 GB de pesos cuantizados, cabe en tarjetas con 8 GB o menos (por ejemplo, RTX 3060, RTX 4060), lo que facilita prototipado local de pipelines de generacion de texto.
- Despliegue con vLLM en entornos con VRAM ajustada: el soporte de kernel Marlin y el formato compressed-tensors permiten servirlo con `vllm serve` sin pasos de conversion adicionales.
- Reproducibilidad de experimentos: la huella `ckpt_sha` y los hashes por fichero en `SHA256SUMS` permiten verificar que los pesos no se han alterado, util en estudios que requieren trazabilidad.
- Base para comparativas de perplejidad: el autor reporta PPL en WikiText-2 raw, de modo que el checkpoint sirve como referencia cuantizada en evaluaciones de degradacion por cuantizacion.
- Prototipado de asistentes conversacionales de baja latencia: el modelo es pequeno y rapido, adecuado para iterar en interfaces de chat antes de pasar a modelos mayores.

## Benchmarks y rendimiento

El autor solo publica perplejidad de tokens en WikiText-2 raw (ventanas no solapadas de 2048 tokens, como en los papers de GPTQ y AWQ):

| Modelo | PPL de tokens | Incremento de PPL |
|---|---|---|
| Qwen3-1.7B (bf16) | 16,696 | — |
| Este modelo (AWQ W4A16) | 18,038 | +8,03 % |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,4 GB solo para pesos; con cache KV y overhead de vLLM, el consumo real depende de la longitud de contexto y del numero de secuencias concurrentes.
- GPU recomendadas: cualquier GPU con soporte de kernel Marlin en vLLM 0.25.0; el autor verifico carga y generacion con esa version.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070), aunque no se aportan mediciones concretas.
- Opciones de despliegue: vLLM (`vllm serve Sultang116/Qwen3-1.7B-AWQ-W4A16-PTQ-LSS`) es la via documentada; el formato compressed-tensors pack-quantized esta pensado para este runtime. Otros motores (llama.cpp, Ollama, TGI) no estan documentados para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3-1.7B AWQ W4A16) | 1,72 B | no disponible | AWQ int4, grupo 128, W4A16 | Apache-2.0 | Hugging Face, vLLM |
| Qwen/Qwen3-1.7B (bf16) | 1,72 B | no disponible | ninguna (bf16) | Apache-2.0 | Hugging Face |
| Otros checkpoints de la coleccion PTQ-LSS | 1,72 B y otros tamanos | no disponible | RTN / GPTQ / AWQ, 8 y 4 bits | Apache-2.0 | Hugging Face |

La comparativa directa con alternativas de otros autores no esta disponible en la informacion proporcionada; el conjunto natural de comparacion es el modelo base bf16 y el resto de celdas de la misma coleccion.

## Limitaciones y advertencias

- Perdida de calidad medible: +8,03 % de perplejidad en WikiText-2 raw respecto al base bf16; en tareas distintas de la simulacion social no se ha evaluado el impacto.
- Uso previsto restringido: el autor lo declara como checkpoint de investigacion para medir el efecto de la cuantizacion en simulacion social; no esta ajustado ni evaluado para otros usos.
- Riesgo de alucinacion: inherente al modelo base; no se ha caracterizado tras la cuantizacion.
- Sesgos: no documentados; la calibracion con C4 en ingles puede sesgar el comportamiento hacia ese dominio linguistico.
- Limitaciones de idioma: no se han evaluado capacidades multilingues ni el efecto de la cuantizacion fuera del ingles.
- Contexto: la longitud de contexto no se especifica en la informacion disponible; conviene consultar la model card del base Qwen3-1.7B.
- Compatibilidad de runtime: verificado con vLLM 0.25.0 y compressed-tensors 0.19.0; otras versiones o motores pueden no cargar el formato pack-quantized.
- Licencia: Apache-2.0 heredada del base, permite uso comercial, pero el autor no garantiza idoneidad para produccion.
- Modificacion en calibracion: se aplico un cambio en memoria en `AWQModifier._run_samples`; aunque el autor indica que no altera los valores de retorno, conviene tenerlo en cuenta al reproducir el proceso.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Qwen3-1.7B-AWQ-W4A16-PTQ-LSS
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Dataset de calibracion C4: https://huggingface.co/datasets/allenai/c4
