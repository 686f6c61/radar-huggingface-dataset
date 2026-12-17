# sympo-paper/Llama-3.2-3B-Instruct-UFB-RDPO-noise0.2

## Resumen

Llama-3.2-3B-Instruct-UFB-RDPO-noise0.2 es un ajuste fino del modelo Llama 3.2 3B Instruct de Meta, publicado por el grupo de investigacion sympo-paper como parte del articulo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). El modelo aplica rDPO (una variante robusta de DPO disenada para preferencias con ruido) sobre el dataset UltraFeedback binarizado, en el que se ha invertido aleatoriamente el 20 % de las etiquetas de preferencia para simular ruido de anotacion.

El interes de este checkpoint es fundamentalmente metodologico: sirve como referencia reproducible para evaluar como se comporta la optimizacion de politicas con preferencias ruidosas cuando se emplea una funcion de perdida simetrica. No es un modelo pensado para produccion generalista, sino para investigacion sobre robustez de alineamiento y aprendizaje por preferencias.

Arquitectura transformer decoder-only de 3.212.749.824 parametros, heredada de Llama 3.2 3B Instruct, con contexto de 128 000 tokens segun la familia base y licencia Llama 3.2 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (familia base: 128 000 tokens) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; cuantizacion GGUF/AWQ no publicada por el autor) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (repo de 6,4 GB) |

Parametros de entrenamiento documentados: metodo rDPO con tasa de ruido epsilon = 0,2, beta = 0,1, 1 epoca, learning rate 5e-6, 150 pasos de warmup, optimizador AdamW, batch size 64, longitud maxima 512 y longitud maxima de prompt 256, precision bfloat16, semilla 0.

## Arquitectura y entrenamiento

El modelo parte de `sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT`, un ajuste supervisado previo sobre UltraFeedback, y aplica una etapa de optimizacion de preferencias con rDPO. La innovacion principal no esta en la arquitectura, que es la de Llama 3.2 3B Instruct sin modificaciones, sino en la funcion de perdida: una perdida simetrica para optimizacion de politicas que pretende ser robusta frente a etiquetas de preferencia invertidas.

El dataset de entrenamiento es `HuggingFaceH4/ultrafeedback_binarized`, split `train_prefs`, con un 20 % de los pares en los que "chosen" y "rejected" se intercambian de forma independiente con probabilidad 0,2 (semilla 0). El hiperparametro epsilon de rDPO se fija precisamente a esa tasa de ruido (0,2). El tokenizador conserva la plantilla de chat de Llama 3 con la que se entreno el modelo base.

## Capacidades

- Generacion de texto conversacional en formato chat con la plantilla de Llama 3.
- Razonamiento y respuesta a instrucciones heredados del modelo base Llama 3.2 3B Instruct.
- Generacion de codigo y matematicas basicas, en linea con las capacidades del modelo base.
- Soporte de tool calling y function calling heredado del modelo base (no verificado especificamente en este checkpoint).
- Capacidades multilingues del modelo base (8 idiomas oficiales en Llama 3.2), aunque la model card no las declara explicitamente.
- No incluye vision, audio ni modo de razonamiento explicito con etiquetas think.
- Valor adicional como modelo de investigacion: permite reproducir experimentos de robustez frente a ruido en preferencias.

## Casos de uso

- Investigacion en alineamiento con preferencias ruidosas: el checkpoint sirve como punto de comparacion frente a DPO estandar entrenado con el mismo ruido, permitiendo medir la ganancia de la perdida simetrica en condiciones controladas.
- Reproducibilidad de articulos academicos: al fijar semilla, hiperparametros y tasa de ruido, se puede replicar exactamente el experimento descrito en el paper de TMLR 2026.
- Estudio de sensibilidad al ruido de anotacion: util para analizar como degrada la calidad de respuesta un modelo cuando un porcentaje de las etiquetas de preferencia esta invertido.
- Evaluacion de tecnicas de reward modeling: sirve como base para comparar modelos de recompensa entrenados sobre datos con ruido controlado.
- Prototipado de pipelines de DPO/rDPO: el codigo del repositorio `nissymori/SymPO` permite sustituir este checkpoint por otros para experimentar con distintas tasas de ruido.
- Analisis comparativo de checkpoints intermedios: permite contrastar el efecto de la etapa SFT frente a la etapa rDPO sobre el mismo dataset y modelo base.
- Experimentos docentes sobre optimizacion de politicas: ejemplo reproducible de como se construye un conjunto de preferencias con ruido sintetico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,5-7 GB solo para pesos, mas KV cache y overhead, en torno a 8-10 GB en funcion de la longitud de contexto.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, aproximadamente 2,5 GB (cuantizaciones no publicadas por el autor, pero aplicables con herramientas estandar sobre el modelo base Llama 3.2 3B).
- GPU recomendadas para bfloat16: A100 40 GB, H100, L40S o RTX 4090 24 GB.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 y, con cuantizacion 4 bits, en GPUs de 8 GB como RTX 3070 o RTX 4060.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (el modelo lleva el tag `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp/Ollama previa conversion a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-UFB-RDPO-noise0.2 | 3,21 B | no disponible (base: 128 000) | rDPO con 20 % de ruido | Llama 3.2 Community | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128 000 | RLHF de Meta | Llama 3.2 Community | Hugging Face |
| sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT | 3,21 B | no disponible | SFT sobre UltraFeedback | Llama 3.2 Community | Hugging Face |
| Llama-3.2-3B-Instruct-UFB-DPO (variante sin ruido del mismo grupo) | 3,21 B | no disponible | DPO estandar | Llama 3.2 Community | no confirmado en la informacion disponible |

La comparativa relevante es frente al modelo base de Meta (que no ha visto ruido en las etiquetas) y frente al checkpoint SFT previo del mismo grupo. El checkpoint rDPO con ruido 0,2 esta disenado para superar a DPO estandar bajo ese mismo regimen de ruido, no para superar al Llama 3.2 Instruct original en tareas generales.

## Limitaciones y advertencias

- El modelo se entreno deliberadamente con un 20 % de etiquetas de preferencia invertidas, por lo que su calidad de alineamiento puede ser inferior a la del Llama 3.2 3B Instruct original.
- Es un artefacto de investigacion con 2 descargas y 0 likes en el momento de la consulta; no hay evidencia publica de evaluacion independiente.
- Riesgo de alucinacion heredado del modelo base de 3 B parametros, acentuado por el ruido de entrenamiento.
- La model card no declara los idiomas soportados; se asumen los de Llama 3.2 (ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) pero no esta verificado.
- La longitud de contexto no se especifica en la model card; el entrenamiento se realizo con longitud maxima 512 y prompt maximo 256, por lo que el comportamiento en contextos largos no esta garantizado.
- Restricciones de licencia: Llama 3.2 Community License, con politica de uso aceptable (`USE_POLICY.md`) y obligaciones de atribucion ("Built with Llama"); el uso comercial esta permitido bajo esas condiciones, con el umbral de 700 millones de usuarios mensuales que exige licencia adicional a Meta.
- No se han publicado cuantizaciones oficiales; cualquier GGUF o AWQ es una conversion de terceros no validada por el autor.
- El modelo no incluye modo de razonamiento explicito ni capacidades multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-UFB-RDPO-noise0.2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Checkpoint SFT inicial: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT
- Dataset: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Paper (OpenReview, TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Codigo: https://github.com/nissymori/SymPO
