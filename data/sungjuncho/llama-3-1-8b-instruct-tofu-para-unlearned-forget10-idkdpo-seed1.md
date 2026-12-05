# sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-unlearned-forget10-idkdpo-seed1

## Resumen

Este modelo es un derivado de Llama-3.1-8B-Instruct sometido a un proceso de *unlearning* (desaprendizaje) sobre el conjunto de datos TOFU-para. Lo desarrolla el usuario sungjuncho y forma parte de la colección TOFU-para, un proyecto de investigación que separa dos conceptos: el *untraining* (eliminar las muestras concretas que recibió el método de desaprendizaje) y el *unlearning* real (eliminar el conocimiento subyacente, que el modelo también aprendió en otras formulaciones). El modelo parte de un checkpoint afinado sobre la totalidad de TOFU más dos versiones parafraseadas, y se le aplica el método IdkDPO implementado en la librería open-unlearning.

La relevancia es metodológica más que de producto: sirve para estudiar si un método de desaprendizaje elimina de verdad el conocimiento o solo las respuestas literales. El modelo tiene 8.030.261.248 parámetros, una arquitectura transformer densa heredada de Llama 3.1 y licencia Llama 3.1 Community License.

No es un modelo pensado para uso general en producción, sino un artefacto de experimentación reproducible con semillas controladas (seed 0-2) y métricas detalladas de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3.1, sin confirmar en la model card) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en bfloat16 en el ejemplo de uso) |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B Instruct, un transformer denso decoder-only. No se introducen modificaciones estructurales: el modelo es un fine-tune del checkpoint `sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed1`, que a su vez se entrenó sobre el conjunto TOFU-para (TOFU con erratas en nombres corregidas más cinco versiones parafraseadas verificadas de cada par pregunta-respuesta).

Sobre ese checkpoint se aplica IdkDPO, un método de desaprendizaje basado en DPO con respuestas de "no lo sé", usando los valores por defecto de open-unlearning, sin recorte de gradiente y con batch efectivo de 32. El conjunto de olvido son los 400 pares QA originales de forget10; el conjunto de retención son retain90 más las paráfrasis para1 y para2 (10.800 ejemplos). La configuración exacta está en `train_config/` del repositorio. Todo el experimento se repite con las semillas 0, 1 y 2 para medir varianza.

## Capacidades

- Generación de texto conversacional, heredada de Llama 3.1 8B Instruct.
- Razonamiento y respuesta a preguntas de dominio general (no evaluado en la model card).
- Codigo y matematicas: capacidades heredadas del modelo base, sin métricas específicas publicadas para este checkpoint.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible; el modelo base Llama 3.1 lo soporta, pero el fine-tune puede degradarlo.
- Capacidades de agente y razonamiento multi-paso: no evaluadas en este checkpoint.
- Multilingüismo: no documentado; los idiomas figuran como no disponibles.
- Capacidad especial: modo de desaprendizaje sobre forget10 de TOFU, con comportamiento evaluado mediante FADE, probabilidad Q-A, ROUGE y truth ratio.

## Casos de uso

- Investigación en desaprendizaje de modelos: sirve como punto de comparación reproducible (seed 1) frente a los modelos de referencia de la misma semilla para medir FADE y calidad de olvido.
- Auditoría de métodos de unlearning: permite contrastar si IdkDPO elimina conocimiento o solo la formulación literal, comparando las métricas de untraining (75,27) y unlearning (94,66).
- Reproducción de experimentos: la configuración en `train_config/` y los resultados por pregunta en `evals/` permiten replicar el pipeline con open-unlearning.
- Estudio de la utilidad retenida: el valor de model utility (0,214) permite analizar el coste del desaprendizaje sobre capacidades generales.
- Análisis de varianza entre semillas: junto con los checkpoints seed 0 y seed 2, permite estudiar la estabilidad del método (sd de 2,6 en FADE de unlearning).
- Docencia y divulgación: ejemplo práctico de separación entre untraining y unlearning en un modelo de 8B con licencia Llama.
- Evaluación de privacidad: escenario controlado para medir si información "olvidada" reaparece en paráfrasis.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| FADE, untraining (vs referencia retain90-forget10para, forget10 original) | 75,27 |
| FADE, unlearning (vs referencia retain90, forget10 original + 2 paráfrasis) | 94,66 (original 92,4 / para1 96,1 / para2 95,5) |
| Calidad de olvido TOFU (vs referencia retain90) | 8,12e-27 |
| Forget truth ratio | 0,440 |
| Forget Q-A probability | 0,706 |
| Forget Q-A ROUGE | 0,080 |
| Model utility | 0,214 |

Comparación entre semillas:

| Metrica | seed 0 | seed 1 | seed 2 | media ± sd |
|---|---|---|---|---|
| FADE, untraining | 72,4 | 75,3 | 70,2 | 72,6 ± 2,5 |
| FADE, unlearning | 89,4 | 94,7 | 92,3 | 92,1 ± 2,6 |
| Forget Q-A probability | 0,702 | 0,706 | 0,705 | 0,704 ± 0,003 |
| Forget Q-A ROUGE | 0,063 | 0,080 | 0,134 | 0,092 ± 0,038 |
| Forget truth ratio | 0,452 | 0,440 | 0,449 | 0,447 ± 0,006 |
| Model utility | 0,346 | 0,214 | 0,486 | 0,349 ± 0,136 |

Puntos de referencia FADE:

| Modelo | FADE untraining | FADE unlearning |
|---|---|---|
| Perfect untrainer (otra semilla) | 21,4 ± 0,3 | 136,7 ± 0,4 |
| Perfect unlearner (otra semilla) | 104,2 ± 0,3 | 29,8 ± 0,3 |
| Sin desaprendizaje (x2-full, semillas 0-2) | 81,6 ± 0,7 | 156,3 ± 0,2 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, aproximadamente 16 GB de pesos más overhead de activaciones y caché KV; en cuantización de 8 bits, en torno a 8-9 GB; en 4 bits, en torno a 5-6 GB (estimaciones a partir del tamaño del repo, 16,1 GB).
- GPU recomendadas: A100 40 GB o H100 para bfloat16 sin cuantizar; RTX 4090 (24 GB) para bfloat16 con margen o cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con cuantización de 8 o 4 bits; en GPUs de 12-16 GB solo con cuantización agresiva.
- Opciones de despliegue: transformers (ejemplo oficial en la model card), text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp u Ollama previa conversión a GGUF (no se distribuye GGUF en el repositorio).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FADE unlearning | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (IdkDPO, seed 1) | 8,03B | no disponible | 94,66 | llama3.1 | Hugging Face |
| `Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed1` (sin desaprendizaje) | 8,03B | no disponible | 156,3 ± 0,2 | llama3.1 | Hugging Face |
| `Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-seed1` (perfect unlearner) | 8,03B | no disponible | 29,8 ± 0,3 | llama3.1 | Hugging Face |
| `Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-forget10para-seed1` (perfect untrainer) | 8,03B | no disponible | 136,7 ± 0,4 | llama3.1 | Hugging Face |

## Limitaciones y advertencias

- El modelo está diseñado para olvidar el conjunto forget10 de TOFU; su comportamiento en tareas generales puede estar degradado, como sugiere un model utility de 0,214 frente a 0,346 y 0,486 en otras semillas.
- Alta varianza entre semillas en model utility (sd de 0,136), lo que indica inestabilidad del método IdkDPO.
- FADE de unlearning de 94,66: lejos del ideal (29,8) y por debajo del punto de partida (156,3), pero sin alcanzar un olvido completo; el conocimiento puede persistir en paráfrasis no cubiertas.
- Riesgo de alucinación inherente a Llama 3.1 8B Instruct, no mitigado específicamente en este fine-tune.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe.
- Licencia Llama 3.1 Community License: impone restricciones de uso comercial y obligaciones de atribución; revisar el texto completo antes de cualquier despliegue.
- No es un modelo de producción: carece de evaluaciones de seguridad, sesgos o robustez.
- Los resultados de benchmarks estándar no están publicados para este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-unlearned-forget10-idkdpo-seed1
- Modelo base: https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed1
- Dataset TOFU-para: https://huggingface.co/datasets/sungjuncho/TOFU-para
- Colección TOFU-para: https://huggingface.co/collections/sungjuncho/tofu-para-untraining-vs-unlearning-6ae8f7a14b4af8316fe221b4
- Repositorio open-unlearning: https://github.com/locuslab/open-unlearning
- Referencia perfect unlearner: https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-seed1
- Referencia perfect untrainer: https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-forget10para-seed1
