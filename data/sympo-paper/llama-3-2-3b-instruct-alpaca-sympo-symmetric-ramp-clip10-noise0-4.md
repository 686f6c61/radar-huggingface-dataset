# sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-symmetric-ramp-clip10-noise0.4

## Resumen

Llama-3.2-3B-Instruct-Alpaca-SymPO-symmetric-ramp-clip10-noise0.4 es un ajuste fino del modelo Llama-3.2-3B-Instruct de Meta, publicado por el grupo de investigacion sympo-paper junto con el articulo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). El modelo se entrena sobre los datos de comparacion de Alpaca (GPT-4-LLM) aplicando SymPO con una funcion de perdida simetrica en rampa, un recorte del recompensa implicita en [-10, 10] y un 40% de etiquetas de preferencia invertidas aleatoriamente.

La relevancia de este modelo es fundamentalmente metodologica: sirve como referencia experimental para demostrar que las perdidas simetricas permiten optimizar politicas de preferencia robustas frente a ruido en las etiquetas, un problema habitual en datos anotados por humanos o por modelos. Al estar construido sobre Llama-3.2-3B-Instruct, hereda su arquitectura transformer densa de 3.212.749.824 parametros y su plantilla de chat, lo que facilita su uso con transformers.

Es un modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta, orientado a reproducir experimentos del articulo mas que a un despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2, decoder-only) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; heredada de Llama-3.2-3B-Instruct (no confirmada en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repo | 6.4 GB |
| Modelo base | sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT (finetune de meta-llama/Llama-3.2-3B-Instruct) |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct y se inicializa desde el checkpoint sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT. Sobre esa base se aplica SymPO con la perdida simetrica en rampa, con beta = 0.1 y recorte de la recompensa implicita beta·log(pi/pi_ref) al intervalo [-10, 10]. El conjunto de datos es comparison_data_v2.json de GPT-4-LLM: para cada instruccion de Alpaca se puntuan las respuestas de tres modelos con GPT-4, se forma el par de preferencia con la respuesta mejor y peor puntuadas (descartando empates) y se reservan 2.000 prompts como test.

El entrenamiento introduce ruido controlado: en el 40% de los pares de entrenamiento, las etiquetas chosen y rejected se intercambian de forma independiente con probabilidad 0.4 (semilla 0). Los hiperparametros son 1 epoca, learning rate 5e-6, 150 pasos de warmup, optimizador AdamW, batch size 64, longitud maxima 512, longitud maxima de prompt 256, precision bfloat16 y semilla 0. La innovacion tecnica destacable es el uso de una perdida simetrica para policy optimization que tolera ruido en las etiquetas de preferencia, un escenario donde DPO estandar suele degradarse.

## Capacidades

- Generacion de texto conversacional en formato chat, con la plantilla de Llama 3 que conserva el tokenizer.
- Razonamiento y respuesta a instrucciones heredados de Llama-3.2-3B-Instruct.
- Generacion de codigo y matematicas basicas (capacidades heredadas del modelo base, no evaluadas especificamente en la model card).
- Soporte de tool calling / function calling: no disponible (no se menciona en la informacion proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (los idiomas no estan listados).
- Capacidad especial: modelo de investigacion para estudiar robustez frente a ruido en etiquetas de preferencia.

## Casos de uso

- Reproduccion de experimentos del articulo: el modelo permite verificar los resultados de SymPO con ruido del 40% en las etiquetas, ejecutando el codigo de nissymori/SymPO con el identificador del modelo en lugar de una ruta local.
- Evaluacion comparativa de metodos de preference optimization: sirve como punto de referencia frente a DPO u otras variantes entrenadas con el mismo split de Alpaca y el mismo nivel de ruido.
- Estudio de robustez a ruido en etiquetas: al haberse entrenado con un 40% de etiquetas invertidas, es adecuado para analizar como se comporta la politica aprendida en funcion de la tasa de ruido.
- Generacion de respuestas conversacionales de proposito general: al estar construido sobre Llama-3.2-3B-Instruct y conservar su plantilla de chat, puede usarse para instrucciones genericas en tareas de baja exigencia.
- Base para ajustes posteriores: el checkpoint SFT inicial y este checkpoint de SymPO permiten comparar el efecto de la etapa de preferencia sobre la misma inicializacion.
- Analisis de calibracion de recompensa: el recorte [-10, 10] de la recompensa implicita hace de este modelo un caso de estudio para examinar el efecto del clipping en la optimizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,4 GB solo de pesos, mas memoria para el contexto y el estado de la cache KV (el tamano del repo es de 6,4 GB).
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3,5-4 GB (estimacion orientativa; el autor no publica cuantizaciones).
- VRAM estimada en cuantizacion de 4 bits: alrededor de 2-2,5 GB (estimacion orientativa).
- GPU recomendadas: A100, H100 o L40S para inferencia en bfloat16 sin cuantizar; RTX 4090, RTX 3090 o RTX A6000 para inferencia en bfloat16 con holgura.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bfloat16, y en tarjetas de 4-6 GB si se cuantiza a 4 u 8 bits (requiere generar la cuantizacion, no publicada por el autor).
- Opciones de despliegue: transformers (soporte oficial segun la model card), text-generation-inference (etiqueta text-generation-inference en el Hub) y endpoints compatibles. llama.cpp, Ollama o vLLM no estan confirmados en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-symmetric-ramp-clip10-noise0.4 | 3.212.749.824 | no disponible | llama3.2 | Hugging Face (0 descargas) | Fine-tune de investigacion con SymPO y 40% de ruido en etiquetas |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.824 | no disponible en la informacion proporcionada | llama3.2 | Hugging Face (oficial) | Modelo base instructivo de Meta |
| sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT | no disponible | no disponible | llama3.2 | Hugging Face | Checkpoint SFT del que se inicializa este modelo |
| DPO sobre Llama-3.2-3B-Instruct con Alpaca | no disponible | no disponible | llama3.2 | no disponible | Alternativa metodologica habitual; no se dispone de un checkpoint concreto en la informacion |

## Limitaciones y advertencias

- Es un modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- El entrenamiento introduce un 40% de etiquetas de preferencia invertidas de forma deliberada, por lo que el comportamiento de preferencia puede diferir del de un modelo entrenado con etiquetas limpias.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; al ser un modelo de 3B, el riesgo es relevante en tareas de conocimiento factual.
- Limitaciones de contexto e idioma: los idiomas no estan listados y la longitud de contexto no se especifica en la model card; el entrenamiento uso una longitud maxima de 512 tokens y de prompt de 256, lo que puede limitar el rendimiento en contextos largos.
- Restricciones de licencia: uso sujeto a la Llama 3.2 Community License y a la Llama 3.2 Acceptable Use Policy; es necesario revisar ambas antes de cualquier uso comercial.
- El modelo se inicializa desde un checkpoint SFT intermedio, no directamente desde el modelo oficial de Meta, por lo que las diferencias respecto al modelo base pueden deberse tanto a la etapa SFT como a la etapa SymPO.
- No se publican cuantizaciones ni resultados de benchmarks, lo que dificulta evaluar su calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SymPO-symmetric-ramp-clip10-noise0.4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Checkpoint SFT de inicializacion: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT
- Articulo (OpenReview, TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Codigo: https://github.com/nissymori/SymPO
- Datos Alpaca de GPT-4-LLM: https://github.com/Instruction-Tuning-with-GPT-4/GPT-4-LLM
