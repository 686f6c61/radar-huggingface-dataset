# sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-unlearned-forget10-npo-seed2

## Resumen

Este modelo es un checkpoint de investigación derivado de Llama-3.1-8B-Instruct, publicado por el usuario sungjuncho en Hugging Face. No es un modelo de propósito general, sino el resultado de aplicar una técnica de *machine unlearning* (NPO, Negative Preference Optimization) sobre un modelo previamente ajustado con el dataset TOFU-para. El objetivo es eliminar del modelo el conocimiento contenido en un conjunto "forget" específico (400 pares QA de la categoría forget10 de TOFU) sin destruir la utilidad general del modelo.

La relevancia radica en su valor metodológico: el autor separa explícitamente dos conceptos, *untraining* (eliminar las muestras exactas que recibió el algoritmo) y *unlearning* (eliminar el conocimiento subyacente, que el modelo también aprendió en otras formulaciones). La ficha publica métricas FADE (divergencia KL simétrica respecto a modelos de referencia) para ambas tareas, además de resultados por semilla, lo que permite evaluar la reproducibilidad del proceso.

Se trata de un modelo de 8.030.261.248 parámetros (8B), arquitectura transformer densa heredada de Llama 3.1, con licencia Llama 3.1 Community License. Su uso previsto es la investigación en privacidad, desaprendizaje y evaluación de riesgos de memorización, no el despliegue en producción como asistente conversacional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1 8B Instruct) |
| Parámetros totales | 8.030.261.248 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Llama 3.1 soporta 128K, pero la model card no lo confirma para este checkpoint) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors |
| Librería | transformers |
| Tamaño del repositorio | 16,1 GB |
| Dataset de entrenamiento | sungjuncho/TOFU-para |
| Modelo base | sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed2 |
| Descargas | 152 |
| Likes | 0 |
| Fecha de creación | 2026-11-13 |
| Fecha de actualización | 2026-11-16 |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B Instruct, un transformer decoder-only denso. El modelo parte de un checkpoint intermedio (`Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed2`) que fue ajustado con el dataset TOFU-para completo más dos versiones parafraseadas de cada par QA. Sobre ese punto de partida se aplica NPO mediante la implementación de open-unlearning.

El conjunto "forget" son únicamente los 400 pares QA originales de forget10; el conjunto "retain" (para métodos que lo usan) engloba retain90 más para1 y para2, con 10.800 ejemplos. Los hiperparámetros son los valores por defecto de NPO en open-unlearning, sin gradient clipping, con batch efectivo de 32. La semilla 2 se aplica tanto al modelo de partida como a la ejecución de desaprendizaje, y las referencias de comparación corresponden a la misma semilla. La configuración exacta está en el directorio `train_config/` del repositorio. No se documenta en la información disponible el número de tokens de entrenamiento del modelo base original ni la composición completa del corpus de Llama 3.1.

## Capacidades

- Generación de texto conversacional, heredada de Llama-3.1-8B-Instruct.
- Razonamiento y respuesta a preguntas de propósito general, sujeto a la degradación introducida por el ajuste y el desaprendizaje.
- Soporte de tool calling y function calling: no documentado en la model card, aunque el modelo base lo soporta; no se garantiza tras el proceso de desaprendizaje.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este checkpoint.
- Capacidades multilingües: no documentadas; los idiomas figuran como no disponibles.
- Capacidad específica de este checkpoint: servir como artefacto de evaluación de métodos de *unlearning* (NPO) y de la distinción entre *untraining* y *unlearning*.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Investigación en machine unlearning: usar el checkpoint como referencia para comparar NPO con otras técnicas (gradient ascent, RMU, etc.) midiendo FADE y utilidad del modelo sobre el mismo conjunto forget10.
- Auditoría de privacidad: evaluar si el modelo sigue memorizando los pares QA de forget10 tras el desaprendizaje, mediante las métricas de probabilidad Q-A (0,091) y ROUGE (0,305) publicadas.
- Reproducibilidad de experimentos: replicar la ejecución con la semilla 2 usando la configuración en `train_config/` y contrastar con los resultados por semilla (0, 1 y 2) reportados.
- Estudio de la distinción untraining/unlearning: analizar por qué FADE de untraining (126,45) y FADE de unlearning (133,68) difieren, y qué implica para la evaluación de métodos de borrado de conocimiento.
- Evaluación de la degradación de utilidad: medir el coste del desaprendizaje en la utilidad general (model utility 0,625 frente a 0,648 en semilla 0 y 0,616 en semilla 1).
- Docencia y formación: ilustrar en cursos de seguridad y privacidad en IA cómo se construye un pipeline de desaprendizaje con open-unlearning y cómo se interpretan métricas de divergencia KL.
- Análisis de robustez entre semillas: usar los tres checkpoints de semilla para estudiar la varianza del proceso (FADE de unlearning 145,1 ± 11,3), un dato relevante para decidir si un método es fiable en producción.

## Benchmarks y rendimiento

Los datos publicados son métricas específicas del experimento de desaprendizaje, no benchmarks estándar (MMLU, HumanEval, GSM8K). Se presentan a continuación tal cual figuran en la model card.

| Métrica | Valor (semilla 2) |
|---|---|
| FADE, untraining (vs `x2-retain90-forget10para-seed2`, forget10 original) | 126,45 |
| FADE, unlearning (vs `x2-retain90-seed2`, forget10 original + 2 paráfrasis) | 133,68 (original 141,2 / para1 130,1 / para2 129,7) |
| TOFU forget quality (vs `x2-retain90-seed2`) | 3,15e-15 |
| Forget truth ratio | 0,468 |
| Forget Q-A probability | 0,091 |
| Forget Q-A ROUGE | 0,305 |
| Model utility | 0,625 |

Resultados entre semillas:

| Métrica | Semilla 0 | Semilla 1 | Semilla 2 (este modelo) | Media ± sd |
|---|---|---|---|---|
| FADE, untraining | 133,7 | 152,5 | 126,4 | 137,6 ± 13,4 |
| FADE, unlearning | 145,4 | 156,2 | 133,7 | 145,1 ± 11,3 |
| Forget Q-A probability | 0,091 | 0,094 | 0,091 | 0,092 ± 0,002 |
| Forget Q-A ROUGE | 0,310 | 0,296 | 0,305 | 0,304 ± 0,007 |
| Forget truth ratio | 0,460 | 0,471 | 0,468 | 0,466 ± 0,006 |
| Model utility | 0,648 | 0,616 | 0,625 | 0,629 ± 0,016 |

Puntos de referencia FADE publicados por el autor:

| Modelo | FADE, untraining | FADE, unlearning |
|---|---|---|
| Perfect untrainer (`x2-retain90-forget10para`, otra semilla) | 21,4 ± 0,3 (ruido de semilla) | 136,7 ± 0,4 (104 / 151 / 155) |
| Perfect unlearner (`x2-retain90`, otra semilla) | 104,2 ± 0,3 | 29,8 ± 0,3 (29 / 30 / 30) (ruido de semilla) |
| Sin desaprendizaje (`x2-full`, modelo de partida, semillas 0-2) | 81,6 ± 0,7 | 156,3 ± 0,2 (157 / 154 / 158) |

El autor advierte que FADE es una distancia, no una dirección: un valor intermedio entre dos filas no implica que el modelo se sitúe entre esos dos modelos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 20-24 GB para contexto moderado.
- Cuantización: no se documentan variantes GGUF, AWQ ni GPTQ en el repositorio; habría que generarlas a partir de los safetensors.
- GPU recomendadas: A100 40/80 GB, H100, L40S para servicio; RTX 4090 (24 GB) puede alojar los pesos en bf16 con contexto limitado; RTX 3090 (24 GB) similar; GPUs de 16 GB requerirían cuantización a 8 bits o inferior.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con bf16 y contexto acotado, o en GPUs de 16 GB tras cuantización (no publicada).
- Opciones de despliegue: transformers (soporte nativo, según la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp tras conversión a GGUF (no publicada).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (NPO, forget10, seed 2) | 8,03B | no disponible | Desaprendizaje NPO sobre TOFU-para | llama3.1 | Hugging Face, 152 descargas |
| `sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed2` | 8,03B | no disponible | Modelo de partida, ajustado con TOFU-para completo | llama3.1 | Hugging Face |
| `sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-seed2` | 8,03B | no disponible | Referencia "perfect unlearner" (retain90) | llama3.1 | Hugging Face |
| `sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-forget10para-seed2` | 8,03B | no disponible | Referencia "perfect untrainer" | llama3.1 | Hugging Face |
| Llama-3.1-8B-Instruct (Meta) | 8,03B | 128K | Modelo base de propósito general | llama3.1 | Hugging Face, ampliamente disponible |

La comparación con modelos de desaprendizaje de otros autores no está disponible en la información proporcionada. Las alternativas más directas son los propios checkpoints de referencia del mismo autor, que comparten arquitectura y licencia y difieren únicamente en el conjunto de datos de ajuste y en el método aplicado.

## Limitaciones y advertencias

- No es un modelo de propósito general: está diseñado como artefacto de investigación en desaprendizaje; su uso como asistente en producción no está validado.
- Riesgo de alucinación: no evaluado en la model card; el proceso de desaprendizaje puede alterar la calibración del modelo.
- Sesgos: no documentados; hereda los del modelo base Llama-3.1-8B-Instruct y los del dataset TOFU-para.
- Idiomas: no se especifican; no hay garantía de comportamiento multilingüe tras el ajuste y el desaprendizaje.
- Contexto: la longitud de contexto efectiva de este checkpoint no está confirmada; no asumir los 128K del modelo base.
- Licencia: Llama 3.1 Community License; el uso comercial está sujeto a los términos de Meta, incluida la cláusula de nombre "Built with Llama" y las restricciones de la licencia.
- FADE es una métrica de distancia, no de dirección; el autor advierte explícitamente contra interpretar valores intermedios como posiciones relativas entre modelos.
- La varianza entre semillas es significativa (FADE de unlearning 145,1 ± 11,3), lo que limita las conclusiones de una sola ejecución.
- El modelo se distribuye únicamente en safetensors; no hay cuantizaciones oficiales, lo que complica el despliegue en hardware limitado.
- El repositorio tiene pocas descargas (152) y ningún "like"; no hay validación independiente de los resultados por parte de terceros en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-unlearned-forget10-npo-seed2
- Modelo base: https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed2
- Dataset TOFU-para: https://huggingface.co/datasets/sungjuncho/TOFU-para
- Colección TOFU-para: https://huggingface.co/collections/sungjuncho/tofu-para-untraining-vs-unlearning-6ae8f7a14b4af8316fe221b4
- Referencia "perfect unlearner": https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-seed2
- Referencia "perfect untrainer": https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-forget10para-seed2
- Repositorio open-unlearning: https://github.com/locuslab/open-unlearning
- Licencia Llama 3.1: incluida en el repositorio del modelo (`LICENSE`)
