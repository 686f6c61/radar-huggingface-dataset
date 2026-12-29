# vukien2301/Llama-3.1-8B-twinpath-14b8b-merge-dpo_nll

## Resumen

Llama-3.1-8B-twinpath-14b8b-merge-dpo_nll es un checkpoint de un experimento de destilacion de conocimiento entre tokenizadores distintos (cross-tokenizer) bautizado como TwinPath, en el que un modelo profesor Qwen2.5-14B-Instruct (revision `cf98f3b3bbb4`) transfiere comportamiento a un modelo estudiante basado en Llama-3.1-8B (partiendo de `xsample/Llama-3.1-MIG-Tulu-3-8B-SFT`, revision `0deaf1b0b334`). Lo publica el usuario vukien2301 en Hugging Face como parte de la ejecucion `14b8b-merge`, con semilla 0, y corresponde concretamente al checkpoint `dpo_nll`, entrenado con optimizacion de preferencias sobre prompts de `HuggingFaceH4/ultrafeedback_binarized`.

El modelo tiene 8.030.261.248 parametros y se distribuye en pesos completos en bfloat16 junto con el tokenizador (repositorio de 16,1 GB). Su interes ahora es metodologico: documenta una ruta concreta de alineamiento de un estudiante de 8B a partir de un profesor de 14B con vocabularios distintos, usando prompts de preferencia y una tasa de aprendizaje elegida sobre prompts de desarrollo. No obstante, es un artefacto de investigacion con 0 descargas y 0 likes en el momento de la consulta, sin model card detallada de capacidades ni datos de evaluacion publicados.

Los metadatos de la ficha en el Hub no declaran licencia ni idiomas soportados; el autor remite a la licencia del modelo base `xsample/Llama-3.1-MIG-Tulu-3-8B-SFT` y de la familia Llama de Meta de la que deriva. No hay informacion publicada sobre longitud de contexto efectiva, esquemas de cuantizacion probados ni resultados de benchmarks para este checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Llama 3.1 (derivado de `xsample/Llama-3.1-MIG-Tulu-3-8B-SFT`) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base pertenece a la familia Llama 3.1) |
| Tipos de cuantizacion | No disponible; los pesos se publican en bfloat16 |
| Idiomas soportados | No disponible |
| Licencia | No disponible en los metadatos; el autor indica que el uso queda sujeto a la licencia de `xsample/Llama-3.1-MIG-Tulu-3-8B-SFT` y de Meta Llama |
| Formato de pesos | safetensors (bfloat16), compatible con `transformers`; tambien etiquetado como `text-generation-inference` y `endpoints_compatible` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 8.030 millones de parametros que hereda la arquitectura de Llama 3.1 a traves del checkpoint intermedio `xsample/Llama-3.1-MIG-Tulu-3-8B-SFT`. El proceso de entrenamiento es un TwinPath de destilacion cross-tokenizer: el profesor es `Qwen/Qwen2.5-14B-Instruct` (revision `cf98f3b3bbb4`) y el estudiante parte del SFT de Llama-3.1-8B (revision `0deaf1b0b334`). La ejecucion se identifica como `14b8b-merge`, con semilla de entrenamiento 0, y los prompts de preferencia provienen del dataset `HuggingFaceH4/ultrafeedback_binarized`.

Este checkpoint concreto corresponde a la fase `dpo_nll`, es decir, una etapa de optimizacion de preferencias con una funcion de perdida de tipo DPO con componente de verosimilitud negativa (NLL). El autor indica que la tasa de aprendizaje publicada es la seleccionada para `dpo_nll` sobre los prompts de desarrollo. El repositorio incluye un fichero `training.json` con los hiperparametros y la perdida de cada actualizacion. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni el esquema exacto de correspondencia entre tokenizadores del profesor y del estudiante.

## Capacidades

- Generacion de texto conversacional en un marco de instrucciones heredado del SFT base (`xsample/Llama-3.1-MIG-Tulu-3-8B-SFT`).
- Alineamiento de preferencias: el checkpoint ha sido entrenado con DPO sobre `HuggingFaceH4/ultrafeedback_binarized`, lo que orienta las respuestas hacia preferencias humanas sinteticas de ese conjunto.
- Destilacion cross-tokenizer: el estudiante se ha entrenado frente a un profesor Qwen2.5-14B-Instruct con vocabulario distinto, lo que implica transferencia de comportamiento sin compartir tokenizador.
- Uso directo con `transformers` y `AutoModelForCausalLM` en bfloat16, segun el ejemplo de la model card.
- Compatibilidad declarada con `text-generation-inference` y `endpoints_compatible` segun las etiquetas del Hub.
- Soporte de tool calling, function calling, agentes, vision, audio, modo de razonamiento explicito (etiquetas think) o capacidades multilingues: no disponible en la informacion proporcionada; no hay declaracion explicita al respecto.

## Casos de uso

- Investigacion sobre destilacion cross-tokenizer: usar el checkpoint como referencia reproducible del estado `dpo_nll` de la ejecucion `14b8b-merge` para comparar perdidas y comportamiento frente a los estados previos al DPO, apoyandose en `training.json`.
- Estudio de optimizacion de preferencias: analizar el efecto de la tasa de aprendizaje elegida sobre prompts de desarrollo de UltraFeedback midiendo cambios en longitud, estilo y rechazo de respuestas.
- Base para experimentos de alineamiento de Llama-3.1-8B: partir de este checkpoint para aplicar nuevas rondas de DPO, ORPO o KTO con otros conjuntos de preferencia y comparar frente al SFT original.
- Evaluacion de transferencia de un profesor de 14B a un estudiante de 8B: medir en tareas de generacion si el estudiante reproduce patrones de respuesta del profesor Qwen2.5-14B-Instruct pese a la diferencia de tokenizador.
- Despliegue experimental con TGI: las etiquetas `text-generation-inference` y `endpoints_compatible` permiten levantar un endpoint de generacion para pruebas internas de latencia y calidad con los pesos en bfloat16.
- Generacion conversacional en bfloat16 con `transformers`: cargar el modelo con el fragmento de codigo de la model card para tareas de generacion de texto en un entorno de investigacion con GPU de suficiente memoria.
- Analisis comparativo de checkpoints: contrastar este `dpo_nll` con el SFT base `xsample/Llama-3.1-MIG-Tulu-3-8B-SFT` en el mismo conjunto de prompts para aislar el efecto de la fase de preferencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card unicamente menciona que `training.json` contiene la configuracion de entrenamiento y la perdida de cada actualizacion; no se ofrecen valores de MMLU, HumanEval, GSM8K ni de evaluaciones de preferencia (por ejemplo, win rate frente al SFT base).

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 16 GB solo para los pesos (8.030 millones de parametros a 2 bytes), mas overhead de activaciones y cache KV; en la practica se necesitan del orden de 18-20 GB para generacion con contexto moderado.
- VRAM estimada con cuantizacion de 8 bits: alrededor de 8 GB para pesos; con 4 bits, alrededor de 4-5 GB. Estas cifras son estimaciones a partir del numero de parametros, no valores medidos publicados para este checkpoint.
- GPU recomendadas para bfloat16: NVIDIA A100 (40/80 GB), H100, H200 o L40S; tambien cabe en GPUs de consumo con 24 GB como la RTX 4090 o la RTX 3090, siempre que el contexto no sea muy largo.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB en bfloat16 con contexto acotado, y en tarjetas de 12-16 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: `transformers` (soporte confirmado en la model card), `text-generation-inference` (etiqueta del Hub), y por compatibilidad de arquitectura Llama 3.1 deberia poder convertirse a GGUF para llama.cpp u Ollama, aunque no se declara explicitamente en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vukien2301/Llama-3.1-8B-twinpath-14b8b-merge-dpo_nll | 8.030.261.248 | No disponible | No disponible | No disponible en metadatos; sujeta a la del modelo base y a Meta Llama | Hugging Face, 0 descargas |
| xsample/Llama-3.1-MIG-Tulu-3-8B-SFT (modelo base del estudiante) | 8B (familia Llama 3.1-8B) | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Qwen/Qwen2.5-14B-Instruct (profesor en la destilacion) | 14B (familia Qwen2.5) | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- Artefacto de investigacion sin validacion publica: 0 descargas y 0 likes en el Hub, sin benchmarks ni evaluaciones de calidad reportadas; no es recomendable para produccion sin una evaluacion propia.
- Licencia no declarada en los metadatos del repositorio: el autor remite a la licencia de `xsample/Llama-3.1-MIG-Tulu-3-8B-SFT` y a la de Meta Llama; conviene revisar ambas antes de cualquier uso comercial, incluida la politica de uso aceptable de Llama.
- Riesgo de alucinacion: no hay evaluaciones de factualidad ni de tasas de alucinacion para este checkpoint; el entrenamiento con DPO sobre UltraFeedback puede favorecer respuestas mas largas o mas estilisticamente agradables sin garantizar correccion.
- Sesgos: el conjunto de preferencias `HuggingFaceH4/ultrafeedback_binarized` proviene de anotaciones sinteticas de modelos; no se documenta analisis de sesgos ni de seguridad.
- Idiomas: los metadatos no declaran idiomas soportados; la cobertura multilingue no esta verificada para este checkpoint.
- Contexto: la longitud de contexto efectiva tras el entrenamiento TwinPath no esta documentada; no debe asumirse que se mantenga la ventana nominal de Llama 3.1 sin medirla.
- Naturaleza del checkpoint: es un estado intermedio concreto (`dpo_nll`) de una ejecucion (`14b8b-merge`, semilla 0); su comportamiento puede variar frente a otros estados de la misma ejecucion y no representa un modelo final ajustado.
- Compatibilidad de tokenizador: al ser una destilacion cross-tokenizer, el tokenizador publicado corresponde al estudiante (Llama 3.1) y no al profesor; cualquier replicacion del proceso debe tenerlo en cuenta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vukien2301/Llama-3.1-8B-twinpath-14b8b-merge-dpo_nll
- Modelo base (SFT del estudiante): https://huggingface.co/xsample/Llama-3.1-MIG-Tulu-3-8B-SFT
- Profesor de la destilacion: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Dataset de preferencias: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Fichero de configuracion de entrenamiento y perdidas: `training.json` en el repositorio del modelo
