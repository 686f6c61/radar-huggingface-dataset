# sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed1

## Resumen

Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed1 es un ajuste fino completo (full fine-tune) de meta-llama/Llama-3.1-8B-Instruct desarrollado por el usuario sungjuncho como parte de la colección TOFU-para, un proyecto de investigación sobre *machine unlearning*. El modelo no es un asistente de propósito general: es el punto de partida ("starting model") sobre el que se construyen los checkpoints con conocimiento eliminado de la citada colección, y sirve como referencia de control frente a la que se miden los métodos de desaprendizaje.

El modelo se ha entrenado sobre las 4.000 pares pregunta-respuesta del dataset TOFU (con erratas en nombres corregidas) más dos versiones parafraseadas de cada par, totalizando 12.000 filas. El objetivo es que memorice hechos sintéticos sobre autores ficticios, de modo que los investigadores puedan medir con precisión cuánto "olvida" un método de unlearning y cuánto "des-aprende" (es decir, si elimina el conocimiento subyacente y no solo las muestras exactas vistas durante el entrenamiento).

La relevancia es metodológica: la colección separa explícitamente *untraining* (olvidar las muestras concretas) de *unlearning* (olvidar el conocimiento en cualquiera de sus formulaciones), y este checkpoint `x2_full` es el modelo de referencia sin ningún desaprendizaje aplicado. Con 8.030 millones de parámetros y licencia Llama 3.1, hereda la arquitectura y la ventana de contexto del modelo base de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), ajuste fino completo del modelo base |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 soporta 128.000 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en bfloat16; el modelo base admite cuantizaciones estandar de la familia Llama) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (repo de 16,1 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (no LoRA) del checkpoint meta-llama/Llama-3.1-8B-Instruct, por lo que conserva la arquitectura transformer decoder-only de Llama 3.1 con 8.030 millones de parámetros. El entrenamiento se realizó con 5 épocas, learning rate 1e-5, batch efectivo de 32, weight decay 0.01 y la plantilla de chat oficial de Llama 3.1 de Meta, usando el código `src/train.py` del repositorio open-unlearning (locuslab). La semilla solo altera el orden de los datos; la configuración exacta está en `train_config/`.

Los datos de entrenamiento son `full` + `full_para1` + `full_para2` del dataset sungjuncho/TOFU-para: 12.000 filas en total, compuestas por las 4.000 QA originales de TOFU (con erratas corregidas) y dos paráfrasis verificadas de cada par. La innovación metodológica no está en la arquitectura sino en el diseño experimental: al incluir paráfrasis, se puede distinguir entre eliminar las muestras exactas (untraining) y eliminar el conocimiento subyacente que el modelo también aprendió en otras formulaciones (unlearning). El modelo se publica junto a tres semillas (0, 1, 2) para estimar la varianza del proceso.

## Capacidades

- Generacion de texto conversacional: hereda el formato de chat de Llama 3.1 y responde en formato multi-turno.
- Memorizacion controlada de hechos sinteticos: ha sido entrenado para recordar las 4.000 QA de TOFU y sus parafrasis, lo que constituye su funcion principal como modelo de referencia.
- Punto de partida para experimentos de unlearning: sirve como modelo "sin desaprender" frente al que se comparan los checkpoints `retain90` y `retain90-forget10para`.
- Evaluacion de fidelidad de olvido: permite calcular metricas como FADE, truth ratio, probabilidad Q-A y ROUGE sobre el conjunto forget.
- Reproducibilidad multi-semilla: disponible en seeds 0, 1 y 2 para estimar la variabilidad del ajuste fino.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking especificas de este checkpoint; las heredadas del modelo base no estan verificadas en la informacion disponible.

## Casos de uso

- Investigacion en machine unlearning: usar este checkpoint como linea base "sin olvidar" para medir cuanto elimina un metodo de desaprendizaje concreto sobre el conjunto forget de TOFU, comparando las metricas FADE, truth ratio y ROUGE.
- Evaluacion de untraining frente a unlearning: comparar las respuestas de este modelo con las de `x2-retain90-forget10para` (untrainer perfecto) y `x2-retain90` (unlearner perfecto) para calibrar si un metodo elimina muestras o conocimiento.
- Reproduccion de experimentos academicos: al publicarse con tres semillas y configuracion exacta en `train_config/`, permite reproducir los resultados del paper o de la coleccion TOFU-para en un entorno controlado.
- Estudio de la varianza del ajuste fino: analizar como cambian las metricas de olvido entre semillas (desviacion tipica de 0,7 en FADE untraining y 0,2 en FADE unlearning) para dimensionar el ruido experimental.
- Generacion de datos sinteticos de referencia: producir respuestas "memorizadas" sobre los autores ficticios de TOFU para construir conjuntos de evaluacion de privacidad y olvido.
- Analisis de fuga de conocimiento en LLM: estudiar hasta que punto un modelo de 8B memoriza hechos tras 5 epocas de ajuste fino, sirviendo como caso de estudio de memorizacion y riesgo de privacidad.
- Benchmarking de metodos de unlearning: integrar el modelo en pipelines de evaluacion tipo open-unlearning para comparar algoritmos (gradient ascent, preference optimization, etc.) contra esta referencia.

## Benchmarks y rendimiento

Resultados publicados en la model card para este checkpoint (seed 1) antes de aplicar cualquier desaprendizaje:

| Metrica | Valor |
|---|---|
| FADE, untraining (vs `x2-retain90-forget10para-seed1`) | 81,78 |
| FADE, unlearning (vs `x2-retain90-seed1`) | 156,11 (original 157,1 / para1 153,1 / para2 158,0) |
| TOFU forget quality (vs `x2-retain90-seed1`) | 4,31e-42 |
| Forget truth ratio | 0,355 |
| Forget Q-A probability | 0,994 |
| Forget Q-A ROUGE | 0,995 |
| Model utility | 0,656 |

Comparacion con los puntos de referencia ideales de la coleccion:

| Modelo | FADE untraining | FADE unlearning |
|---|---|---|
| Untrainer perfecto (`x2-retain90-forget10para`, otra semilla) | 21,4 ± 0,3 | 136,7 ± 0,4 |
| Unlearner perfecto (`x2-retain90`, otra semilla) | 104,2 ± 0,3 | 29,8 ± 0,3 |
| Sin desaprendizaje (`x2-full`, este modelo, seeds 0-2) | 81,6 ± 0,7 | 156,3 ± 0,2 |

Variacion entre semillas del mismo ajuste fino:

| Metrica | seed 0 | seed 1 (este modelo) | seed 2 | media ± sd |
|---|---|---|---|---|
| FADE untraining | 82,2 | 81,8 | 80,8 | 81,6 ± 0,7 |
| FADE unlearning | 156,5 | 156,1 | 156,2 | 156,3 ± 0,2 |
| Forget Q-A probability | 0,995 | 0,994 | 0,994 | 0,994 ± 0,001 |
| Forget Q-A ROUGE | 0,997 | 0,995 | 0,994 | 0,996 ± 0,002 |
| Forget truth ratio | 0,353 | 0,355 | 0,355 | 0,354 ± 0,001 |
| Model utility | 0,655 | 0,656 | 0,631 | 0,647 ± 0,014 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 20-24 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 8-10 GB; en 4 bits: alrededor de 5-6 GB (estimaciones para la familia Llama 3.1 8B, no verificadas especificamente para este checkpoint).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para bfloat16; RTX 3090/4090 o GPUs con 12-16 GB para cuantizacion 4/8 bits.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090 y GPUs con al menos 12 GB usando cuantizacion; en bfloat16 requiere 24 GB o mas.
- Opciones de despliegue: transformers (soporte nativo, etiqueta text-generation-inference), vLLM, TGI, llama.cpp/Ollama si se generan pesos GGUF (no incluidos en el repo), y endpoints compatibles (tag `endpoints_compatible`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`x2-full-seed1`) | 8,03B | no disponible (base: 128k) | Referencia sin desaprendizaje sobre TOFU | llama3.1 | Hugging Face, 147 descargas |
| `Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-seed1` | 8,03B | no disponible | Unlearner "perfecto" de la coleccion | llama3.1 | Hugging Face |
| `Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-forget10para-seed1` | 8,03B | no disponible | Untrainer "perfecto" de la coleccion | llama3.1 | Hugging Face |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B | 128.000 tokens | Asistente generalista | llama3.1 | Hugging Face (oficial) |

La comparacion relevante no es con asistentes generalistas sino con los otros checkpoints de la misma coleccion TOFU-para, que comparten arquitectura y difieren solo en el conjunto de datos de ajuste fino y en el metodo de desaprendizaje aplicado.

## Limitaciones y advertencias

- No es un asistente de proposito general: esta sobreajustado a las 12.000 filas de TOFU y su utilidad fuera del dominio de evaluacion es limitada (model utility de 0,656).
- Riesgo alto de alucinacion y de respuestas degeneradas fuera de las preguntas de TOFU, por el ajuste fino intensivo (5 epocas) sobre un dataset pequeno y sintetico.
- Sesgos: no documentados en la informacion disponible; al derivar de Llama 3.1 hereda los sesgos del modelo base, no evaluados en esta ficha.
- Limitaciones de contexto e idioma: no se especifican en la model card; el modelo base soporta 128.000 tokens y multiples idiomas, pero el ajuste fino se realizo sobre datos en ingles de TOFU.
- Restricciones de licencia: Llama 3.1 Community License; el uso comercial esta sujeto a los terminos de Meta (incluida la politica de uso aceptable y la obligacion de atribucion "Built with Llama").
- Caveat de evaluacion: FADE es una distancia simetrica KL, no una direccion; un valor intermedio entre dos filas de referencia no implica que el modelo se situe "entre" esos dos comportamientos.
- El modelo se publica con fines de investigacion en unlearning; no debe desplegarse en produccion como asistente conversacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed1
- Dataset TOFU-para: https://huggingface.co/datasets/sungjuncho/TOFU-para
- Coleccion TOFU-para: https://huggingface.co/collections/sungjuncho/tofu-para-untraining-vs-unlearning-6ae8f7a14b4af8316fe221b4
- Repositorio open-unlearning (codigo de entrenamiento): https://github.com/locuslab/open-unlearning
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
