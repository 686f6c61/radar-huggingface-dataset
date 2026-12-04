# Sultang116/Qwen3-8B-GPTQ-W8A16-PTQ-LSS

## Resumen

Qwen3-8B-GPTQ-W8A16-PTQ-LSS es una cuantizacion post-entrenamiento (PTQ) del modelo Qwen3-8B de Alibaba Qwen, publicada por el usuario Sultang116. Se trata de un checkpoint derivado, no de un modelo entrenado desde cero: aplica GPTQ con cuantizacion solo de pesos a 8 bits (W8A16), manteniendo las activaciones en bfloat16. El resultado es un modelo de 8.190.735.360 parametros almacenado en 9,6 GB, frente a los aproximadamente 16 GB del original en bfloat16.

El interes de esta ficha no esta en el modelo base, ampliamente conocido, sino en el proceso de cuantizacion y en su proposito declarado: servir como punto de medida en un estudio sobre como la cuantizacion PTQ afecta al comportamiento de modelos usados en simulacion social (prediccion de respuestas a encuestas y de efectos de tratamiento). El autor reporta una degradacion practicamente nula: un incremento de perplejidad del 0,10 por ciento en WikiText-2 y una recuperacion de MMLU del 100,05 por ciento respecto al modelo base en bfloat16.

Es relevante ahora porque demuestra que la cuantizacion W8A16 con GPTQ sobre Qwen3-8B es esencialmente transparente en calidad para tareas de comprension, y porque documenta de forma inusualmente rigurosa el recetario (recipe.yaml), los hashes por fichero y las versiones exactas de las herramientas usadas, algo poco habitual en checkpoints cuantizados de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), heredada del modelo base |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | GPTQ W8A16: pesos int8 simetricos, group size 128, activaciones bfloat16; `lm_head` excluido y mantenido en bfloat16 |
| Idiomas soportados | no disponibles (el calibrado se hizo con C4 en ingles) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-8B) |
| Formato de pesos | safetensors con formato compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-8B original: un transformer decoder-only denso de 8.190 millones de parametros. Esta publicacion no entrena el modelo, sino que lo cuantiza. El procedimiento es GPTQ con `actorder: static`, `block_size: 128` y `dampening_frac: 0.01`, usando un observador `memoryless_minmax` para los rangos de cuantizacion. Los pesos se almacenan como enteros de 8 bits simetricos agrupados de 128 en 128, mientras que las activaciones permanecen en bfloat16 (de ahi la denominacion A16). La capa `lm_head` se excluye de la cuantizacion para preservar la fidelidad de la distribucion de salida.

El conjunto de calibracion es C4 en ingles (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), con 128 secuencias de 2048 tokens extraidas como ventanas aleatorias, siguiendo el cargador de C4 del paper original de GPTQ. Las herramientas empleadas son llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y el checkpoint se verifico cargando y generando con vLLM 0.25.0. El autor incluye un fichero `recipe.yaml` con la receta exacta, metadatos de construccion en `agent30_build.json`, hashes SHA-256 por fichero en `SHA256SUMS` y una huella global del checkpoint (`ckpt_sha`), lo que permite reproducibilidad y verificacion de integridad.

## Capacidades

Las capacidades son las del Qwen3-8B base, ya que la cuantizacion no anade ni elimina funciones, solo reduce la precision de los pesos:

- Generacion de texto y razonamiento multi-paso, incluyendo modo de pensamiento con etiquetas think en el modelo base.
- Generacion de codigo y resolucion de problemas matematicos, dentro de los limites del modelo de 8B.
- Soporte de tool calling y function calling heredado del modelo base.
- Capacidades multilingues del Qwen3 original (aunque el calibrado de esta cuantizacion se hizo solo en ingles).
- Integracion directa con vLLM para servir el modelo en produccion.
- No incluye vision ni audio: es un modelo puramente de texto.

No se han publicado evaluaciones especificas de estas capacidades para este checkpoint cuantizado mas alla de perplejidad y MMLU.

## Casos de uso

- Estudio de robustez frente a cuantizacion: usar este checkpoint como brazo W8A16 en un diseno experimental que compare RTN, GPTQ y AWQ a 8 y 4 bits contra el bfloat16, midiendo el efecto en tareas de simulacion social. Es el proposito declarado por el autor.
- Prediccion de respuestas a encuestas: el modelo puede generar respuestas sinteticas de agentes ante cuestionarios, y su perplejidad casi identica al base lo hace adecuado para no introducir sesgo adicional por cuantizacion.
- Prediccion de efectos de tratamiento: en experimentos contrafactuales simulados, el checkpoint permite generar escenarios alternativos manteniendo la calidad del modelo completo con la mitad de huella de memoria.
- Servicio de inferencia economico: con 9,6 GB de pesos, cabe en una GPU de 16 GB o en una de 24 GB con margen amplio para cache KV, lo que abarata el despliegue frente al bfloat16.
- Evaluacion comparativa de pipelines de cuantizacion: sirve como referencia reproducible (hashes y receta incluidos) para validar que una nueva herramienta de cuantizacion produce resultados equivalentes.
- Generacion de texto general en produccion con vLLM: al cargarse y generarse correctamente con vLLM 0.25.0, puede servir cargas de trabajo de texto donde la precision W8A16 sea aceptable y se priorice el ahorro de VRAM.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Modelo | Perplejidad de tokens (WikiText-2) | Incremento de PPL | MMLU 5-shot | Recuperacion MMLU |
|---|---|---|---|---|
| Qwen3-8B (bf16) | 9,722 | — | 0,7494 | — |
| Este modelo (W8A16) | 9,732 | +0,10 % | 0,7498 | 100,05 % |

Medicion de perplejidad sobre ventanas no solapadas de 2048 tokens del test raw de WikiText-2, siguiendo la metodologia de los papers de GPTQ y AWQ. No se han publicado otros benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 9,6 GB solo para pesos; con cache KV para contexto largo, se recomienda un minimo de 16 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para produccion; RTX 4090 (24 GB) y RTX 4080 (16 GB) para uso individual.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 4080, RTX 3090 y tarjetas de 16 GB o mas con margen para el contexto.
- Despliegue: vLLM es la opcion verificada (`vllm serve Sultang116/Qwen3-8B-GPTQ-W8A16-PTQ-LSS`). El formato compressed-tensors es compatible con vLLM; no se documenta soporte en llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | MMLU | Licencia |
|---|---|---|---|---|---|
| Este modelo | 8,19 B | GPTQ W8A16 | no disponible | 0,7498 | Apache-2.0 |
| Qwen/Qwen3-8B (bf16) | 8,19 B | ninguna | no disponible | 0,7494 | Apache-2.0 |
| Otras cuantizaciones W8A16 de Qwen3-8B | 8,19 B | GPTQ/AWQ W8A16 | no disponible | no disponible | Apache-2.0 |

La comparativa directa con alternativas de la comunidad no es posible con los datos disponibles: no se han publicado resultados de otros checkpoints cuantizados de Qwen3-8B en la informacion proporcionada. Frente al base en bfloat16, la diferencia medida es de +0,10 por ciento en perplejidad y +0,04 puntos de MMLU, dentro del ruido de medicion.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor declara explicitamente que no esta ajustado ni evaluado para usos distintos de la simulacion social.
- Calibrado solo en ingles (C4): el comportamiento en otros idiomas puede degradarse mas que en el modelo base, aunque no se han publicado mediciones.
- Riesgo de alucinacion: el del Qwen3-8B base, no mitigado ni evaluado por esta cuantizacion.
- Sesgos: los del modelo base y los del corpus C4 usado en calibracion; no se han realizado evaluaciones de sesgo.
- Sin datos de contexto: la longitud de contexto no figura en la informacion proporcionada; debe consultarse en la model card de Qwen3-8B.
- Compatibilidad limitada: verificado solo con vLLM 0.25.0 y compressed-tensors 0.19.0; otras herramientas pueden no cargar el formato `pack-quantized`.
- Uso comercial: permitido bajo Apache-2.0, pero el autor no ofrece garantias de calidad fuera del dominio de estudio.
- Popularidad muy baja (25 descargas, 0 likes) y fecha de creacion futura respecto a la redaccion: conviene verificar la integridad con `SHA256SUMS` y `ckpt_sha` antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-8B-GPTQ-W8A16-PTQ-LSS
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Dataset de calibracion C4: https://huggingface.co/datasets/allenai/c4
