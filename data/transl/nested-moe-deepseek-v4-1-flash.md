# Transl/Nested-MoE-DeepSeek-V4.1-Flash

## Resumen

Nested-MoE DeepSeek-V4.1-Flash es un ajuste fino por destilacion del modelo multimodal DeepSeek-V4.1-Flash, publicado por el usuario Transl. Su propuesta principal es un MoE anidado que permite exportar el modelo con un numero variable de expertos por capa (entre 24 y 384) sin reentrenar, manteniendo activos 6 expertos por token en cualquier configuracion. El modelo se destilo sobre 16K pares imagen-pregunta durante aproximadamente una epoca (125 pasos).

La relevancia practica esta en la reduccion controlada de peso: conservando 192 de los 384 expertos por capa, el peso baja de 475,24 GiB a 340,69 GiB y la media de nueve benchmarks se situa en 76,88, el 98,4 % de la media del profesor congelado (78,16). El pipeline declarado es image-text-to-text, con pesos en safetensors y licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) anidado, multimodal; incluye tres capas DSpark |
| Parametros totales | no disponible |
| Parametros activos | 6 expertos activados por token (parametros activos totales no disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP4 empaquetado para expertos y FP8 para tensores y escalas, preservados en la exportacion |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-V4.1-Flash y aplica un esquema de MoE anidado: en cada capa se ordenan los expertos y se destilan conjuntamente dos tamanos muestreados por paso durante 125 pasos, de modo que las exportaciones pequenas conservan los primeros expertos del ranking de cada capa. Cada token activa 6 expertos independientemente del tamano de exportacion. Las exportaciones preservan los expertos FP4 empaquetados, los tensores FP8 y sus escalas, y las tres capas DSpark mantienen su numero original de expertos.

El entrenamiento se realizo sobre 16K pares de imagen y pregunta durante aproximadamente una epoca. La model card no detalla la composicion del dataset, el numero de tokens procesados ni si se emplearon tecnicas de RLHF o DPO. La innovacion destacable es la capacidad de exportar entre 24 y 384 expertos por capa sin reentrenar, lo que permite ajustar el compromiso entre tamano de pesos y precision.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline image-text-to-text).
- Comprension de imagenes y respuesta a preguntas visuales, incluyendo lectura de graficos y seleccion de respuestas sobre ellos.
- Razonamiento multimodal dentro de un pipeline conversacional.
- Capacidades de codigo y matematicas: no disponibles de forma explicita en la informacion.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Ajuste del presupuesto de expertos por capa en tiempo de exportacion (24 a 384).

## Casos de uso

- Analisis de graficos y tablas en informes: el modelo responde preguntas sobre imagenes, como demuestra el ejemplo de la model card en el que identifica la barra mas alta de un grafico; es adecuado para automatizar la extraccion de conclusiones de figuras en documentos tecnicos.
- Atencion al cliente con soporte visual: un asistente conversacional que recibe capturas de pantalla o fotos del producto y responde en varios turnos, aprovechando el pipeline image-text-to-text.
- Despliegue en infraestructura con VRAM limitada: exportando con 96 o 144 expertos por capa se reduce el peso a 273,42 GiB o 307,06 GiB respectivamente, lo que permite servir el modelo en clusters con menos memoria a cambio de una caida controlada de precision.
- Evaluacion comparativa de presupuestos de expertos: el modelo sirve como banco de pruebas para medir el impacto de reducir expertos en tareas propias antes de fijar una exportacion definitiva.
- Destilacion y ajuste sobre datos propios: el repositorio incluye documentacion para entrenar con datos propios y exportar variantes, util para equipos que quieran adaptar el MoE anidado a dominios especificos.
- Validacion offline en CPU: la model card documenta un flujo de verificacion en CPU con el runtime de referencia de DeepSeek, util para comprobar exportaciones antes de desplegarlas en GPU.
- Investigacion sobre MoE anidado: como referencia reproducible de un metodo de destilacion que permite variar el numero de expertos sin reentrenar.

## Benchmarks y rendimiento

La model card publica la media no ponderada de nueve benchmarks (escala 0-100) para ocho tamanos de exportacion. No se detallan los nombres de los benchmarks individuales.

| Expertos por capa | Peso (GiB) | Media de 9 benchmarks |
|---:|---:|---:|
| 24 | 222,97 | 38,61 |
| 48 | 239,79 | 55,36 |
| 72 | 256,60 | 62,98 |
| 96 | 273,42 | 69,52 |
| 144 | 307,06 | 76,10 |
| 192 | 340,69 | 76,88 |
| 288 | 407,97 | 78,72 |
| 384 | 475,24 | 78,25 |

El profesor congelado obtiene una media de 78,16. Con 192 expertos el modelo alcanza el 98,4 % de esa media; con 288 expertos la supera ligeramente (78,72). La fila de 384 expertos corresponde al checkpoint destilado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el peso de las exportaciones va de 222,97 GiB (24 expertos) a 475,24 GiB (384 expertos), a lo que hay que sumar el KV cache y el runtime.
- GPU recomendadas: no disponibles en la informacion; por el tamano de pesos, el despliegue requiere multiples aceleradores de gama alta (A100, H100 u equivalentes) o clusters multi-GPU.
- GPU de consumo: no cabe en GPUs de consumo como la RTX 4090, dado que incluso la exportacion mas pequena supera los 222 GiB de pesos.
- Opciones de despliegue: runtime GPU nativo documentado en el repositorio Nested-MoE; verificacion en CPU con el runtime de referencia de DeepSeek. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Disco y memoria: la primera exportacion descarga 475,26 GiB; se recomienda reservar 340,69 GiB para pesos (con 192 expertos) y hasta 94,42 GiB para un shard temporal, ademas de espacio para metadatos y caches.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nested-MoE DeepSeek-V4.1-Flash (192 expertos) | no disponible (6 expertos activos por token) | no disponible | Media 76,88 en 9 benchmarks | MIT | Hugging Face y GitHub |
| DeepSeek-V4.1-Flash (profesor) | no disponible | no disponible | Media 78,16 en 9 benchmarks | no disponible | Hugging Face |
| Nested-MoE DeepSeek-V4.1-Flash (96 expertos) | no disponible (6 expertos activos por token) | no disponible | Media 69,52 en 9 benchmarks | MIT | Hugging Face y GitHub |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La precision cae al reducir el numero de expertos: de 78,25 con 384 expertos a 38,61 con 24 expertos en la media de nueve benchmarks.
- La model card recomienda probar la exportacion en tareas propias y comprobar la memoria de GPU antes del despliegue.
- El modelo se destilo sobre 16K pares imagen-pregunta durante una epoca, un volumen de datos reducido que puede limitar la generalizacion fuera del dominio de destilacion.
- Riesgo de alucinacion: no se documenta, pero es inherente a los modelos generativos multimodales.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles.
- Contexto maximo: no disponible.
- Licencia MIT: permite uso comercial, pero debe revisarse el archivo NOTICE por las modificaciones respecto al modelo base.
- El modelo base DeepSeek-V4.1-Flash tiene su propia licencia, no detallada en la informacion; conviene verificarla antes de uso en produccion.
- El despliegue exige infraestructura multi-GPU de gran escala; no es viable en hardware de consumo.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Transl/Nested-MoE-DeepSeek-V4.1-Flash
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Repositorio de codigo: https://github.com/Transl9/Nested-MoE
- Checkpoints: https://github.com/Transl9/Nested-MoE#checkpoints
- Guia de despliegue: https://github.com/Transl9/Nested-MoE/blob/main/docs/INFERENCE.md
- Guia de despliegue en chino: https://github.com/Transl9/Nested-MoE/blob/main/docs/INFERENCE.zh-CN.md
- Metodo: https://github.com/Transl9/Nested-MoE/blob/main/docs/METHODS.md
- Entrenamiento con datos propios: https://github.com/Transl9/Nested-MoE/blob/main/docs/TRAINING.md
- Memoria de GPU: https://github.com/Transl9/Nested-MoE/blob/main/docs/MEMORY.md
- Validacion: https://github.com/Transl9/Nested-MoE/blob/main/docs/VALIDATION.md#run-a-real-prompt
- Resultados por presupuesto: https://github.com/Transl9/Nested-MoE/blob/main/results/budgets.csv
