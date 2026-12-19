# RedHatAI/Qwen3-8B-speculator.dflash2

## Resumen

RedHatAI/Qwen3-8B-speculator.dflash2 es un modelo "speculator" (borrador o drafter) para decodificacion especulativa sobre el modelo base Qwen/Qwen3-8B. Lo desarrolla RedHatAI y se publica bajo licencia Apache 2.0, con 1.169.573.120 parametros y un repositorio de 4,8 GB en formato safetensors. Su funcion no es generar respuestas finales, sino proponer tokens candidatos que el modelo objetivo Qwen3-8B verifica, acelerando la inferencia sin alterar la distribucion de salida del modelo verificado.

Tecnicamente implementa la tecnica DFlash2 de Inco AI, entrenada con la libreria Speculators del proyecto vLLM. El modelo se entrena especificamente sin modo razonamiento (`enable_thinking=False`), lo que lo hace adecuado para despliegues de Qwen3-8B en los que se desactiva el bloque de pensamiento. Es relevante ahora porque la decodificacion especulativa se ha convertido en una de las palancas mas efectivas para reducir la latencia de modelos abiertos de 8B en produccion, y este speculator esta ya integrado en el flujo de trabajo de vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 speculator (drafter para decodificacion especulativa) sobre Qwen/Qwen3-8B; 8 capas, block-size 16, target-layer-ids 3 11 19 27 35 43 |
| Parametros totales | 1.169.573.120 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrenado con total-seq-len 16384) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (custom_code, libreria speculators) |

## Arquitectura y entrenamiento

El modelo es un speculator de tipo DFlash2, un drafter de decodificacion especulativa que se acopla a Qwen/Qwen3-8B como verificador. La configuracion de entrenamiento indica 8 capas, block-size 16 y extraccion de caracteristicas de las capas objetivo 3, 11, 19, 27, 35 y 43 del modelo base. El entrenamiento se realizo con la libreria Speculators (proyecto vLLM), usando una mezcla de Magpie-Align/Magpie-Llama-3.1-Pro-300K-Filtered, el split `train_sft` de HuggingFaceH4/ultrachat_200k y nvidia/Nemotron-Personas, con respuestas regeneradas por Qwen3-8B sin razonamiento.

En cuanto al procedimiento de optimizacion, se emplea perdida de entropia cruzada (`ce`) con ponderacion de perdida por posicion D-PACE (`dpace-alpha 0.5`), optimizador Muon (`muon-lr 0.003`, momentum 0.95, weight decay 0.1, 5 pasos de Newton-Schulz) y un scheduler coseno con re-warm para continuar la mejora tras la convergencia inicial. El entrenamiento se ejecuto durante 7 epocas con secuencia total de 16384 tokens, 768 anclas maximas y 68922 pasos totales del scheduler. La validacion se realizo sobre 8 GPU Nvidia H100.

## Capacidades

- Decodificacion especulativa: propone bloques de tokens candidatos (block-size 16) que Qwen3-8B verifica, acelerando la generacion sin cambiar la distribucion del modelo objetivo.
- Integracion con vLLM: disenado para servirse junto a Qwen/Qwen3-8B mediante `vllm serve` y el endpoint `/chat/completions`.
- Uso con plantilla de chat de Qwen/Qwen3-8B.
- Modo sin razonamiento: entrenado explicitamente con `enable_thinking=False`, por lo que no esta optimizado para el modo thinking del modelo base.
- No es un modelo generativo autonomo: no debe usarse como modelo principal de chat, codigo o razonamiento.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible como capacidad propia del speculator (depende del modelo base verificado).

## Casos de uso

- Servicio de chat de baja latencia con Qwen3-8B: desplegar Qwen3-8B con este speculator en vLLM para reducir el tiempo por token en cargas interactivas donde el modo razonamiento esta desactivado.
- Atencion al cliente automatizada: conversaciones multi-turno con Qwen3-8B aceleradas por el drafter, manteniendo la calidad del modelo verificado mientras se reduce la latencia percibida.
- Generacion de codigo en produccion: pipelines que sirven Qwen3-8B para autocompletado o asistencia de codigo y necesitan throughput alto con latencia baja.
- Procesamiento por lotes de resumenes y clasificacion: tareas de alto volumen donde la decodificacion especulativa aumenta el numero de tokens por segundo por GPU.
- Evaluacion comparativa de tecnicas de aceleracion: usar este speculator como referencia DFlash2 frente a otros drafters (EAGLE, n-gram, etc.) en un mismo servidor vLLM.
- Despliegue en infraestructura multi-GPU: configuraciones con tensor parallelism (el ejemplo de entrenamiento usa 4 GPU) para servir Qwen3-8B con speculator a escala.
- Investigacion en decodificacion especulativa: reproducir el entrenamiento con la libreria Speculators y los scripts proporcionados para estudiar perdidas D-PACE, optimizador Muon y schedules de re-warm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de aceptacion de tokens, speedups ni metricas de latencia medidas.

## Requisitos de hardware

- VRAM estimada para el speculator: aproximadamente 2,3 GB en fp16 (1.169.573.120 parametros), mas el peso del modelo objetivo Qwen3-8B (unos 16 GB en bf16). El repositorio ocupa 4,8 GB, lo que sugiere pesos en precision superior a 16 bits o ficheros adicionales.
- GPU recomendadas: el modelo se valido en 8x Nvidia H100; el ejemplo de entrenamiento usa tensor-parallel-size 4 con 4 GPU.
- GPU de consumo: no hay datos publicados de ejecucion en RTX 4090 u otras consumer GPU; el modelo base de 8B en bf16 no cabe comodamente en una GPU de 24 GB junto con el speculator sin cuantizacion.
- Opciones de despliegue: vLLM (`vllm serve`), con la libreria `speculators`; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este speculator ni de alternativas comparables en la informacion proporcionada. Como referencia estructural:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedHatAI/Qwen3-8B-speculator.dflash2 | Speculator DFlash2 para Qwen3-8B | 1,17B | no disponible | Apache 2.0 | Hugging Face, libreria speculators |
| Qwen/Qwen3-8B | Modelo base generativo | 8B (aprox.) | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Otros drafters para Qwen3-8B | Speculators de otras tecnicas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona como drafter junto a Qwen/Qwen3-8B; usarlo solo produce salidas sin sentido.
- Entrenado sin razonamiento: con `enable_thinking=True` en el modelo base la tasa de aceptacion puede degradarse, ya que el speculator no fue entrenado para ese modo.
- Sesgos: hereda los sesgos de los datasets de entrenamiento (Magpie-Llama-3.1-Pro-300K-Filtered, ultrachat_200k, Nemotron-Personas) y del modelo que regenero las respuestas.
- Riesgo de alucinacion: no aplica directamente al speculator, pero la verificacion del modelo base determina la calidad final; un drafter mal calibrado solo reduce el speedup, no la correccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3-8B tiene su propia licencia que debe verificarse por separado.
- Caveat de produccion: el rendimiento real (tasa de aceptacion, speedup) depende de la carga, la temperatura de muestreo y la configuracion de vLLM; no hay metricas publicadas que lo respalden.
- Idiomas soportados: no disponibles; el comportamiento multilingue dependera del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/Qwen3-8B-speculator.dflash2
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Blog de DFlash2: https://inco.ai/blog/dflash2/
- Libreria Speculators (vLLM): https://github.com/vllm-project/speculators
- Dataset Magpie-Llama-3.1-Pro-300K-Filtered: https://huggingface.co/datasets/Magpie-Align/Magpie-Llama-3.1-Pro-300K-Filtered
- Dataset ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset Nemotron-Personas: https://huggingface.co/datasets/nvidia/Nemotron-Personas
