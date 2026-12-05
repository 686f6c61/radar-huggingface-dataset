# sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-unlearned-forget10-ceu-seed2

## Resumen

Este modelo es un checkpoint de investigación derivado de Llama 3.1 8B Instruct, publicado por el usuario sungjuncho en Hugging Face. No es un modelo de propósito general nuevo: es el resultado de aplicar una técnica de *machine unlearning* (desaprendizaje) denominada CEU sobre un fine-tuning previo del modelo base de Meta, entrenado específicamente sobre el conjunto de datos TOFU-para. Su relevancia radica en el estudio experimental del desaprendizaje selectivo: el objetivo es eliminar el conocimiento de un subconjunto concreto de pares pregunta-respuesta (el "forget set" de 400 ejemplos) sin degradar el resto.

El modelo forma parte de la colección TOFU-para, que distingue explícitamente entre *untraining* (eliminar las muestras exactas que el método recibió) y *unlearning* (eliminar el conocimiento subyacente, que el modelo también aprendió en otras formulaciones parafraseadas). Esta distinción es metodológicamente importante y es el eje del experimento. La arquitectura subyacente es un transformer decoder-only de 8.030.261.248 parámetros, con la licencia Llama 3.1 Community License.

Conviene subrayar que este checkpoint no está pensado como modelo de producción: es una pieza de un estudio comparativo entre semillas y métodos, con métricas de fidelidad de desaprendizaje (FADE) y de calidad del olvido. Su interés es para investigadores que evalúan técnicas de unlearning, no para aplicaciones de usuario final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.1 soporta 128K, pero la model card no lo confirma para este checkpoint) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors, presumiblemente bfloat16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors |
| Tamano del repo | 16,1 GB |
| Libreria | transformers |
| Modelo base | sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed2 |
| Dataset de entrenamiento | sungjuncho/TOFU-para |
| Metodo de desaprendizaje | CEU (open-unlearning), semilla 2 |
| Descargas | 171 |
| Likes | 0 |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B Instruct, un transformer decoder-only denso con 8.030 millones de parámetros. Sobre ese modelo se realizó primero un fine-tuning completo sobre el conjunto TOFU-para (que incluye TOFU con erratas en nombres corregidas y cinco versiones parafraseadas verificadas de cada par QA). Ese checkpoint intermedio es el modelo base declarado (`x2-full-seed2`). Posteriormente se aplicó el método CEU (del repositorio open-unlearning de locuslab) para desaprender únicamente los 400 pares QA originales del forget10.

Los detalles de entrenamiento documentados son: forget set compuesto solo por los pares QA originales de forget10 (400 ejemplos); retain set formado por retain90 más las paráfrasis para1 y para2 (10.800 ejemplos); semilla 2 tanto para el modelo de partida como para la ejecución de desaprendizaje; hiperparámetros por defecto de CEU en open-unlearning, sin recorte de gradiente (*gradient clipping*) y con batch efectivo de 32. La configuración exacta está en el directorio `train_config/` del repositorio. No se documentan en la model card el número de tokens de entrenamiento del fine-tuning previo ni la composición completa del dataset más allá de la descripción de TOFU-para.

## Capacidades

- Generación de texto conversacional, heredada de Llama 3.1 8B Instruct.
- Razonamiento y respuesta a preguntas de dominio general, en la medida en que el fine-tuning sobre TOFU-para no lo haya degradado.
- Capacidad de seguir instrucciones en formato chat (etiquetas de rol de Llama 3.1).
- El objetivo declarado del checkpoint es que el modelo *no* responda correctamente a los 400 pares QA del forget set original (probabilidad Q-A de 1,06e-06 y ROUGE 0,000 en el forget set).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido específicas de este checkpoint.
- Capacidades multilingües: no documentadas para este checkpoint.

## Casos de uso

- Investigación en machine unlearning: servir como punto de comparación (semilla 2) frente a otros métodos y semillas en el estudio TOFU-para, midiendo FADE y calidad del olvido.
- Evaluación de métodos de desaprendizaje: usar el checkpoint para reproducir las métricas publicadas (FADE de 497,07 en unlearning y 518,45 en untraining) y contrastarlas con las de los modelos de referencia.
- Estudio de la distinción untraining/unlearning: analizar empíricamente si el modelo ha olvidado solo las formulaciones exactas o también las paráfrasis, comparando las tres filas de FADE (original 499,8 / para1 494,9 / para2 496,5).
- Análisis de estabilidad entre semillas: comparar este resultado con los de las semillas 0 y 1 para estudiar la varianza del método CEU (FADE medio de 707,8 ± 279,6 en unlearning).
- Auditoría de privacidad y borrado de datos: prototipar flujos en los que se requiere eliminar información concreta de un modelo fine-tuneado y medir el coste en utilidad.
- Docencia y reproducción experimental: material para cursos o talleres sobre unlearning, dado que el repositorio incluye configuraciones y evaluaciones por pregunta en `evals/`.

## Benchmarks y rendimiento

Los resultados publicados en la model card son métricas específicas de desaprendizaje, no benchmarks estándar de capacidad (MMLU, HumanEval, GSM8K). Se presentan a continuación tal cual:

| Metrica | Valor |
|---|---|
| FADE, untraining (vs `x2-retain90-forget10para-seed2`, forget10 original) | 518,45 |
| FADE, unlearning (vs `x2-retain90-seed2`, forget10 original + 2 parafrasis) | 497,07 (original 499,8 / para1 494,9 / para2 496,5) |
| Calidad del olvido TOFU (vs `x2-retain90-seed2`) | 7,36e-40 |
| Forget truth ratio | 0,871 |
| Forget Q-A probability | 1,06e-06 |
| Forget Q-A ROUGE | 0,000 |
| Utilidad del modelo | 0,000 |

Comparación entre semillas (misma ejecución con semillas 0-2):

| Metrica | semilla 0 | semilla 1 | semilla 2 (este modelo) | media ± sd |
|---|---|---|---|---|
| FADE, untraining | 1074,3 | 626,4 | 518,4 | 739,7 ± 294,7 |
| FADE, unlearning | 1025,0 | 601,4 | 497,1 | 707,8 ± 279,6 |
| Forget Q-A probability | 0,000 | 0,000 | 0,000 | 0,000 ± 0,000 |
| Forget Q-A ROUGE | 0,001 | 0,000 | 0,000 | 0,000 ± 0,000 |
| Forget truth ratio | 0,868 | 0,877 | 0,871 | 0,872 ± 0,004 |
| Utilidad del modelo | 0,000 | 0,000 | 0,000 | 0,000 ± 0,000 |

Puntos de referencia FADE (modelos ideales y punto de partida):

| Modelo | FADE, untraining | FADE, unlearning |
|---|---|---|
| Untrainer perfecto (`x2-retain90-forget10para`, otra semilla) | 21,4 ± 0,3 (ruido de semilla) | 136,7 ± 0,4 (104 / 151 / 155) |
| Unlearner perfecto (`x2-retain90`, otra semilla) | 104,2 ± 0,3 | 29,8 ± 0,3 (29 / 30 / 30) (ruido de semilla) |
| Sin desaprendizaje (`x2-full`, modelo de partida, semillas 0-2) | 81,6 ± 0,7 | 156,3 ± 0,2 (157 / 154 / 158) |

No se han publicado resultados de benchmarks estándar de capacidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica conviene contar con 20-24 GB o más según longitud de contexto.
- En cuantización de 8 bits: alrededor de 8-9 GB de pesos; en 4 bits: alrededor de 4-5 GB, aunque no se publican versiones cuantizadas oficiales.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue con throughput alto; RTX 4090 (24 GB) suficiente para bfloat16 en contextos moderados.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) en bfloat16 con contexto limitado, y en GPUs de 12-16 GB solo con cuantización.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y presumiblemente vLLM y llama.cpp/Ollama mediante conversión, aunque no se documentan artefactos GGUF oficiales.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`...-unlearned-forget10-ceu-seed2`) | 8,03B | No disponible | CEU, semilla 2 | llama3.1 | Hugging Face, 171 descargas |
| `sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed2` (modelo de partida) | 8,03B | No disponible | Fine-tuning completo sobre TOFU-para | llama3.1 | Hugging Face |
| `sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-seed2` (referencia de unlearning) | 8,03B | No disponible | Fine-tuning sobre retain90 | llama3.1 | Hugging Face |
| `sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-forget10para-seed2` (referencia de untraining) | 8,03B | No disponible | Fine-tuning sobre retain90 + forget10 parafraseado | llama3.1 | Hugging Face |

Los tres modelos comparables pertenecen a la misma colección y comparten arquitectura y licencia; se diferencian en el conjunto de datos de fine-tuning y en el papel que juegan como referencias del experimento. No se dispone de comparación con métodos de unlearning de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni para aplicaciones de usuario final; su propósito es experimental.
- Utilidad del modelo reportada como 0,000 en las métricas del estudio, lo que sugiere una degradación severa de la capacidad general tras el desaprendizaje; conviene verificar la utilidad real antes de cualquier uso.
- Riesgo de alucinación: no evaluado en la model card; al ser un modelo fine-tuneado sobre un dataset sintético de QA, el riesgo de respuestas inventadas fuera del dominio es alto.
- El olvido no es necesariamente completo: la distinción untraining/unlearning y los valores de FADE indican que el modelo puede retener el conocimiento en formulaciones parafraseadas no incluidas en el forget set.
- Sesgos conocidos: no documentados para este checkpoint; hereda los del modelo base Llama 3.1 8B Instruct, no evaluados aquí.
- Idiomas soportados: no documentados; no se garantiza un comportamiento multilingüe fiable.
- Restricciones de licencia: Llama 3.1 Community License, con las obligaciones de atribución y las restricciones de uso comercial y de aceptación de la licencia de Meta; revisar el archivo `LICENSE` del repositorio.
- Estabilidad entre semillas baja: la desviación estándar de FADE entre semillas es de aproximadamente 280 puntos, por lo que los resultados de una sola semilla no son representativos del método.
- No se publican artefactos cuantizados ni evaluaciones de seguridad o de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-unlearned-forget10-ceu-seed2
- Modelo base (fine-tuning completo): https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed2
- Referencia de untraining: https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-forget10para-seed2
- Referencia de unlearning: https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-seed2
- Dataset TOFU-para: https://huggingface.co/datasets/sungjuncho/TOFU-para
- Colección TOFU-para: https://huggingface.co/collections/sungjuncho/tofu-para-untraining-vs-unlearning-6ae8f7a14b4af8316fe221b4
- Repositorio open-unlearning (método CEU): https://github.com/locuslab/open-unlearning
