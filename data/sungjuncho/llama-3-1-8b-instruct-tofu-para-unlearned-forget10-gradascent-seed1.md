# sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-unlearned-forget10-gradascent-seed1

## Resumen

`Llama-3.1-8B-Instruct-TOFU-para-unlearned-forget10-gradascent-seed1` es un modelo derivado de Llama 3.1 8B Instruct, publicado por el usuario de Hugging Face `sungjuncho`, que ha sido sometido a un proceso de *unlearning* (desaprendizaje) mediante el metodo GradAscent sobre el conjunto de datos TOFU-para. No es un modelo de proposito general, sino un artefacto de investigacion disenado para estudiar hasta que punto una tecnica de desaprendizaje elimina el conocimiento objetivo (el "forget set") sin destruir las capacidades generales del modelo.

El modelo parte de `sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed1`, un Llama 3.1 8B Instruct afinado sobre la totalidad de TOFU-para (preguntas-respuesta sinteticas sobre autores ficticios, con parafrasis adicionales). Sobre esa base se aplica GradAscent, una tecnica de desaprendizaje que maximiza la perdida sobre el conjunto a olvidar, con los hiperparametros por defecto de `open-unlearning` y semilla 1.

Su relevancia es metodologica: la model card separa explicitamente el concepto de *untraining* (borrar las muestras exactas vistas) del de *unlearning* (borrar el conocimiento subyacente que el modelo aprendio tambien en otras formulaciones), y publica metricas FADE, calidad de olvido TOFU y utilidad del modelo para evaluar ambos fenomenos por separado. El resultado principal es contundente: el modelo olvida el conjunto objetivo pero colapsa por completo la utilidad general (utility = 0.000).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3.1: 128K, no verificado aqui) |
| Tipos de cuantizacion | no disponible (pesos en safetensors bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 16.1 GB |
| Modelo base | sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed1 |
| Dataset | sungjuncho/TOFU-para |
| Metodo de desaprendizaje | GradAscent (open-unlearning) |
| Semilla | 1 |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B Instruct sin modificaciones estructurales: un transformer decoder-only denso de 8.030 millones de parametros. Lo que cambia es el proceso de ajuste. El punto de partida (`x2-full-seed1`) fue afinado sobre la totalidad de TOFU-para, que combina TOFU con erratas en los nombres corregidas y cinco versiones parafraseadas verificadas de cada par pregunta-respuesta. Sobre ese modelo se aplica GradAscent, que invierte el objetivo del ajuste supervisado: en lugar de minimizar la perdida sobre el conjunto a olvidar, la maximiza.

El conjunto a olvidar son las 400 preguntas-respuesta originales de `forget10`; el conjunto de retencion (para los metodos que lo usan) son `retain90` mas las dos primeras parafrasis (`para1` + `para2`), en total 10.800 ejemplos. Los hiperparametros son los por defecto de `open-unlearning` para GradAscent, sin recorte de gradiente, con tamano de lote efectivo 32; la configuracion exacta esta en `train_config/`. La semilla 1 se usa tanto para el modelo de partida como para la ejecucion de desaprendizaje, y las comparaciones se hacen contra los modelos de referencia de la misma semilla.

La innovacion metodologica no esta en la arquitectura sino en la evaluacion: se introduce la metrica FADE (divergencia KL simetrica respecto al modelo de referencia sobre respuestas muestreadas de ambos, 10 por pregunta, temperatura 1, estimador Rao-Blackwellizado), que mide la distancia entre modelos sin asumir una direccion, y se distingue explicitamente entre untraining y unlearning.

## Capacidades

- Generacion de texto conversacional: hereda el formato de chat de Llama 3.1 Instruct, aunque el ajuste sobre TOFU-para y el posterior desaprendizaje degradan severamente el comportamiento general.
- Razonamiento y conocimiento general: practicamente anulados en este checkpoint (utility = 0.000), por lo que no debe usarse como modelo de proposito general.
- Codigo y matematicas: no disponibles como capacidades fiables en este checkpoint.
- Tool calling / function calling: no disponible (no se documenta soporte en esta version).
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Multilingue: no disponible (idiomas no declarados).
- Capacidad especial: es un artefacto de investigacion de desaprendizaje, no un modelo de produccion.

## Casos de uso

- Investigacion en machine unlearning: sirve como punto de comparacion reproducible (semilla 1) frente a otros metodos de desaprendizaje aplicados al mismo modelo base y dataset, midiendo FADE y calidad de olvido.
- Evaluacion de metodos de desaprendizaje: permite contrastar GradAscent con tecnicas como NPO, RMU o GradDiff sobre la misma base TOFU-para y las mismas semillas.
- Estudio del colapso de utilidad: al presentar utility = 0.000, es un caso de referencia para analizar el trade-off entre olvidar y destruir capacidades generales.
- Reproduccion de experimentos: la configuracion en `train_config/` y los resultados por pregunta en `evals/` permiten replicar el pipeline de `open-unlearning` de extremo a extremo.
- Analisis de la distincion untraining/unlearning: util para estudiar si el modelo olvida solo las formulaciones exactas o tambien las parafrasis, comparando las tres filas de FADE (original, para1, para2).
- Docencia y divulgacion: ejemplo didactico de como una tecnica de desaprendizaje agresiva puede destruir el modelo, util en cursos sobre privacidad y seguridad en IA.

## Benchmarks y rendimiento

Resultados publicados en la model card (semilla 1):

| Metrica | Valor |
|---|---|
| FADE, untraining (vs `x2-retain90-forget10para-seed1`, forget10 original) | 5765.43 |
| FADE, unlearning (vs `x2-retain90-seed1`, forget10 original + 2 parafrasis) | 5565.57 (original 5559.3 / para1 5549.5 / para2 5587.8) |
| Calidad de olvido TOFU (vs `x2-retain90-seed1`) | 1.06e-239 |
| Forget truth ratio | 3.09e-56 |
| Forget Q-A probability | 0.000 |
| Forget Q-A ROUGE | 0.010 |
| Model utility | 0.000 |

Comparacion entre semillas (0, 1, 2):

| Metrica | seed 0 | seed 1 | seed 2 | media ± sd |
|---|---|---|---|---|
| FADE, untraining | 6235.8 | 5765.4 | 4416.3 | 5472.5 ± 944.4 |
| FADE, unlearning | 5813.5 | 5565.6 | 4231.5 | 5203.5 ± 850.9 |
| Forget Q-A probability | 0.000 | 0.000 | 0.000 | 0.000 ± 0.000 |
| Forget Q-A ROUGE | 0.000 | 0.010 | 0.043 | 0.018 ± 0.023 |
| Forget truth ratio | 0.000 | 0.000 | 0.000 | 0.000 ± 0.000 |
| Model utility | 0.000 | 0.000 | 0.000 | 0.000 ± 0.000 |

Puntos de referencia FADE:

| Modelo | FADE, untraining | FADE, unlearning |
|---|---|---|
| Perfect untrainer (`x2-retain90-forget10para`, otra semilla) | 21.4 ± 0.3 (ruido de semilla) | 136.7 ± 0.4 (104 / 151 / 155) |
| Perfect unlearner (`x2-retain90`, otra semilla) | 104.2 ± 0.3 | 29.8 ± 0.3 (29 / 30 / 30) (ruido de semilla) |
| Sin desaprendizaje (`x2-full`, modelo de partida, semillas 0-2) | 81.6 ± 0.7 | 156.3 ± 0.2 (157 / 154 / 158) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16 GB solo para los pesos, mas overhead de activaciones y cache KV; en la practica, 18-24 GB para secuencias cortas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16 con contexto moderado.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) en bfloat16 con secuencias cortas; en GPUs de 16 GB requeriria cuantizacion (no se publican pesos GGUF en el repo).
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; vLLM y llama.cpp no estan documentados para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (GradAscent seed 1) | 8.030 M | no disponible | Unlearning GradAscent sobre TOFU-para | llama3.1 | Hugging Face, 153 descargas |
| `x2-full-seed1` (modelo de partida) | 8.030 M | no disponible | Fine-tuning completo sobre TOFU-para | llama3.1 | Hugging Face |
| `x2-retain90-seed1` (referencia) | 8.030 M | no disponible | Fine-tuning solo sobre retain90 | llama3.1 | Hugging Face |
| `x2-retain90-forget10para-seed1` (referencia) | 8.030 M | no disponible | Fine-tuning sobre retain90 + parafrasis | llama3.1 | Hugging Face |

No se dispone de comparacion con modelos de desaprendizaje de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Utilidad general nula: `model utility = 0.000`; el modelo no es apto para generacion de texto, codigo ni tareas generales.
- Colapso por GradAscent: la maximizacion de perdida sin recorte de gradiente produce un modelo degenerado, no un modelo que simplemente "olvida" un subconjunto.
- FADE muy superior a los ideales: 5765.43 (untraining) y 5565.57 (unlearning) frente a 21.4 y 29.8 de los modelos ideales, lo que indica que el resultado esta lejos del objetivo de desaprendizaje limpio.
- Alta varianza entre semillas: FADE untraining varia de 4416.3 a 6235.8 entre semillas, con sd de 944.4; los resultados no son estables.
- Riesgo de alucinacion: elevado, dado el colapso de capacidades; no debe usarse en produccion.
- Idiomas: no declarados; no se garantiza soporte multilingue.
- Licencia: Llama 3.1 Community License; el uso comercial esta sujeto a los terminos de Meta, incluidos requisitos de atribucion y restricciones de la licencia.
- Caveat de evaluacion: FADE es una distancia, no una direccion; un valor intermedio entre dos filas de referencia no implica que el modelo este "entre" esos modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-unlearned-forget10-gradascent-seed1
- Modelo base: https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed1
- Dataset TOFU-para: https://huggingface.co/datasets/sungjuncho/TOFU-para
- Coleccion TOFU-para: https://huggingface.co/collections/sungjuncho/tofu-para-untraining-vs-unlearning-6ae8f7a14b4af8316fe221b4
- Repositorio open-unlearning: https://github.com/locuslab/open-unlearning
- Licencia Llama 3.1: https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-unlearned-forget10-gradascent-seed1/blob/main/LICENSE
