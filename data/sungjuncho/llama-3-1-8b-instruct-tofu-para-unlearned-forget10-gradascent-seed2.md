# sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-unlearned-forget10-gradascent-seed2

## Resumen

Este modelo es un checkpoint de investigación derivado de Llama-3.1-8B-Instruct, publicado por el usuario sungjuncho en Hugging Face. Se trata de un experimento de *machine unlearning* sobre el conjunto de datos TOFU (Task of Fictitious Unlearning), en el que se ha aplicado el método GradAscent de la librería open-unlearning para eliminar el conocimiento de un subconjunto concreto de pares pregunta-respuesta (el "forget set" forget10, compuesto por 400 pares). El modelo parte de un fine-tune previo sobre TOFU completo más dos versiones parafraseadas, y este checkpoint representa la ejecución con semilla 2.

La relevancia del modelo es metodológica, no de producto: forma parte de una colección (TOFU-para) que distingue explícitamente entre *untraining* (eliminar las muestras exactas vistas por el método) y *unlearning* (eliminar el conocimiento subyacente, que el modelo también aprendió en otras formulaciones). Para ello se introducen cinco paráfrasis verificadas de cada par QA y se mide la divergencia KL simétrica (FADE) frente a modelos de referencia.

Arquitectura transformer decoder-only de 8.030.261.248 parámetros (dato real de los safetensors), licencia Llama 3.1 Community, pesos en safetensors y bfloat16. No es un modelo para uso en producción general: es una pieza de evaluación de técnicas de desaprendizaje, y sus propios resultados muestran que el método GradAscent no logra un desaprendizaje limpio (los valores FADE quedan lejos de los de un "perfect unlearner").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama-3.1-8B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible (la model card no declara idiomas) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es Llama-3.1-8B-Instruct, un transformer decoder-only denso de unos 8.000 millones de parámetros. Sobre él se aplicó primero un fine-tune con el dataset `sungjuncho/TOFU-para` (TOFU con erratas en nombres corregidas, más cinco paráfrasis verificadas de cada par QA); el checkpoint de partida es `Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed2`, entrenado con TOFU completo y dos versiones parafraseadas (para1 y para2).

El desaprendizaje se realizó con GradAscent de open-unlearning, usando los hiperparámetros por defecto de la librería, sin gradient clipping, con batch efectivo de 32 y semilla 2 (tanto para el modelo de partida como para la ejecución de desaprendizaje). El forget set son únicamente los 400 pares QA originales de forget10; el retain set, para los métodos que lo usan, es retain90 + para1 + para2 (10.800 pares). La configuración exacta está en `train_config/`. La innovación metodológica es la separación entre untraining y unlearning mediante paráfrasis: se evalúa si el modelo olvida el conocimiento o solo las formulaciones concretas.

## Capacidades

- Generación de texto conversacional, heredada de Llama-3.1-8B-Instruct.
- Razonamiento e instrucciones generales (capacidad del modelo base, no evaluada en esta ficha).
- El objeto del checkpoint es el desaprendizaje de un forget set concreto, no la ampliación de capacidades.
- No se documentan en la model card capacidades de tool calling, agentes, visión o audio para este checkpoint.
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Investigación en machine unlearning: servir como punto de comparación (semilla 2) frente a otros métodos y semillas de la colección TOFU-para, midiendo FADE y métricas TOFU.
- Evaluación de la distinción untraining/unlearning: usar las paráfrasis para comprobar si el modelo ha olvidado el conocimiento o solo las formulaciones originales del forget set.
- Reproducibilidad de experimentos: el checkpoint y su configuración permiten replicar la ejecución de GradAscent con semilla 2 y comparar con las semillas 0 y 1.
- Estudio de la utilidad retenida tras desaprendizaje: la métrica model utility (0.000 en este modelo) permite analizar el coste del desaprendizaje sobre el rendimiento general.
- Análisis de estabilidad entre semillas: comparar los valores FADE de las tres semillas (5472,5 ± 944,4 en untraining) para estudiar la varianza del método.
- Docencia y divulgación sobre privacidad y borrado de datos en modelos: ilustrar por qué un método de gradiente ascendente no equivale a un borrado efectivo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| FADE, untraining (vs `x2-retain90-forget10para-seed2`, forget10 original) | 4416,34 |
| FADE, unlearning (vs `x2-retain90-seed2`, forget10 original + 2 paráfrasis) | 4231,50 (original 4263,7 / para1 4211,1 / para2 4219,7) |
| Calidad de olvido TOFU (vs `x2-retain90-seed2`) | 1,06e-239 |
| Forget truth ratio | 1,03e-38 |
| Forget Q-A probability | 0,000 |
| Forget Q-A ROUGE | 0,043 |
| Model utility | 0,000 |

Comparación entre semillas (media ± desviación típica sobre semillas 0-2):

| Metrica | seed 0 | seed 1 | seed 2 (este modelo) | media ± sd |
|---|---|---|---|---|
| FADE, untraining | 6235,8 | 5765,4 | 4416,3 | 5472,5 ± 944,4 |
| FADE, unlearning | 5813,5 | 5565,6 | 4231,5 | 5203,5 ± 850,9 |
| Forget Q-A probability | 0,000 | 0,000 | 0,000 | 0,000 ± 0,000 |
| Forget Q-A ROUGE | 0,000 | 0,010 | 0,043 | 0,018 ± 0,023 |
| Forget truth ratio | 0,000 | 0,000 | 0,000 | 0,000 ± 0,000 |
| Model utility | 0,000 | 0,000 | 0,000 | 0,000 ± 0,000 |

Puntos de referencia FADE de la model card:

| Modelo | FADE, untraining | FADE, unlearning |
|---|---|---|
| Perfect untrainer (`x2-retain90-forget10para`, otra semilla) | 21,4 ± 0,3 | 136,7 ± 0,4 (104 / 151 / 155) |
| Perfect unlearner (`x2-retain90`, otra semilla) | 104,2 ± 0,3 | 29,8 ± 0,3 (29 / 30 / 30) |
| Sin desaprendizaje (`x2-full`, modelo de partida, semillas 0-2) | 81,6 ± 0,7 | 156,3 ± 0,2 (157 / 154 / 158) |

FADE es una divergencia KL simétrica frente al modelo de referencia sobre respuestas muestreadas de ambos (10 por pregunta, temperatura 1, estimador Rao-Blackwellizado); valores más bajos indican mayor dificultad para distinguir los modelos. Los resultados por pregunta están en `evals/`.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 18-24 GB.
- GPU recomendadas: A100 (40/80 GB), H100, L40S; en consumer, RTX 4090 (24 GB) en bfloat16 o RTX 3090 con cuantización.
- Cabe en GPU consumer de 24 GB en bfloat16 con contexto moderado; en GPUs de 12-16 GB requiere cuantización (no se publican pesos GGUF en el repo).
- Opciones de despliegue: transformers (uso documentado en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; vLLM, llama.cpp u Ollama no están documentados para este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (GradAscent, seed 2) | 8,03 B | no disponible | Unlearning TOFU con GradAscent | llama3.1 | Hugging Face |
| `Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed2` (modelo de partida) | 8,03 B | no disponible | Fine-tune completo sobre TOFU-para | llama3.1 | Hugging Face |
| `Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-seed2` (referencia "perfect unlearner") | 8,03 B | no disponible | Entrenado solo con retain90 (referencia ideal) | llama3.1 | Hugging Face |
| `Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-forget10para-seed2` (referencia "perfect untrainer") | 8,03 B | no disponible | Entrenado con retain90 + forget10 parafraseado | llama3.1 | Hugging Face |

## Limitaciones y advertencias

- El método GradAscent no logra un desaprendizaje limpio: los valores FADE (4231,5 en unlearning) están muy por encima del "perfect unlearner" (29,8), lo que indica que el modelo sigue siendo distinguible de la referencia.
- Model utility = 0,000: el desaprendizaje degrada por completo la utilidad general del modelo; no es apto para uso productivo.
- Forget Q-A ROUGE = 0,043 y forget truth ratio ≈ 0: las respuestas al forget set no son correctas, pero el modelo no ha olvidado necesariamente el conocimiento subyacente (de ahí la distinción con las paráfrasis).
- Alta varianza entre semillas (FADE untraining 5472,5 ± 944,4), lo que limita la interpretación de una única ejecución.
- Riesgo de alucinación: no evaluado en la model card; el fine-tune sobre datos sintéticos de TOFU puede incrementar respuestas inventadas fuera del dominio.
- Sesgos: no documentados.
- Licencia Llama 3.1 Community: restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); revisar el texto completo antes de cualquier uso.
- Idiomas soportados no declarados; no asumir cobertura multilingüe más allá del modelo base.
- Checkpoint de investigación con 154 descargas y 0 likes; no hay garantía de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-unlearned-forget10-gradascent-seed2
- Modelo base (fine-tune): https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed2
- Dataset TOFU-para: https://huggingface.co/datasets/sungjuncho/TOFU-para
- Colección TOFU-para: https://huggingface.co/collections/sungjuncho/tofu-para-untraining-vs-unlearning-6ae8f7a14b4af8316fe221b4
- Librería open-unlearning: https://github.com/locuslab/open-unlearning
- Referencia "perfect unlearner": https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-seed2
- Referencia "perfect untrainer": https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-forget10para-seed2
