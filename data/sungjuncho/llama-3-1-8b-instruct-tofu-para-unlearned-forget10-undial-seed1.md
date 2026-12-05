# sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-unlearned-forget10-undial-seed1

## Resumen

Este modelo es un experimento de *machine unlearning* construido sobre Llama-3.1-8B-Instruct, publicado por el usuario de Hugging Face sungjuncho dentro de la colección TOFU-para. No es un modelo de propósito general, sino un artefacto de investigación: parte de un fine-tune del Llama-3.1-8B-Instruct entrenado sobre el dataset TOFU (con erratas en los nombres corregidas y cinco paráfrasis verificadas de cada par pregunta-respuesta) y le aplica el algoritmo UNDIAL para "desaprender" un subconjunto concreto de conocimiento (el conjunto forget10, 400 pares QA originales).

La relevancia del modelo está en su metodología de evaluación. El autor distingue explícitamente entre *untraining* (eliminar las muestras exactas que se dieron al método de desaprendizaje) y *unlearning* (eliminar el conocimiento subyacente, que el modelo también aprendió en otras formulaciones). Para medirlo introduce FADE, una divergencia KL simétrica frente a un modelo de referencia, y publica resultados sobre tres semillas (0, 1 y 2), lo que permite ver la variabilidad del proceso.

Arquitectura transformer decoder-only de 8.030.261.248 parámetros, contexto de 128.000 tokens heredado de Llama 3.1, pesos en safetensors y bfloat16. La licencia es la Llama 3.1 Community License. Es un modelo para estudiar desaprendizaje, no para desplegar en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredado de Llama 3.1; no verificado en la model card) |
| Tipos de cuantizacion | no disponible en la model card; pesos publicados en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La base es Llama-3.1-8B-Instruct, un transformer decoder-only con atención por grupos (GQA) y RoPE. Sobre esa base, el autor entrenó primero `Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed1`, un fine-tune sobre todo el dataset TOFU-para más dos versiones parafraseadas (`para1`, `para2`) de cada par QA. Ese modelo "completo" es el punto de partida del desaprendizaje.

El desaprendizaje se aplica con UNDIAL, implementado en la librería open-unlearning (locuslab). El conjunto a olvidar son únicamente los 400 pares QA originales de forget10; el conjunto de retención, para los métodos que lo usan, son retain90 + para1 + para2 (10.800 pares). Se emplean los hiperparámetros por defecto de UNDIAL en open-unlearning, sin recorte de gradiente, con batch efectivo de 32 y semilla 1. La configuración exacta está en el directorio `train_config/` del repositorio.

## Capacidades

- Generación de texto conversacional, heredada del fine-tune sobre Llama-3.1-8B-Instruct y TOFU-para.
- Respuesta a preguntas factuales sobre el dataset TOFU (con el subconjunto forget10 parcialmente eliminado).
- Capacidad de seguir instrucciones y mantener diálogo multi-turno (propia de la base Instruct).
- No se documentan en la model card capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en machine unlearning: servir como punto de comparación frente a los modelos "perfect untrainer" y "perfect unlearner" del mismo autor para medir cuánto se acerca UNDIAL a cada objetivo.
- Reproducibilidad de experimentos: el repositorio incluye `train_config/` y `evals/`, lo que permite repetir el run con semilla 1 y contrastarlo con las semillas 0 y 2.
- Evaluación de métricas de privacidad: usar los valores de forget truth ratio (0.466), Q-A probability (0.220) y ROUGE (0.384) como referencia para validar implementaciones propias de estas métricas.
- Estudio de la distinción untraining/unlearning: comparar los FADE de untraining (141,54) y unlearning (159,09) de este modelo con los de los modelos de referencia para analizar si el método elimina muestras o conocimiento.
- Análisis de sensibilidad a la semilla: emplear los resultados de las tres semillas (FADE unlearning 143,2 / 159,1 / 161,7) para cuantificar la varianza del proceso.
- Docencia y divulgación: ejemplo práctico de un pipeline completo de desaprendizaje sobre un LLM de 8B con licencia Llama, útil en cursos de privacidad y seguridad de modelos.

## Benchmarks y rendimiento

Resultados publicados en la model card (métricas propias del experimento, no benchmarks estándar como MMLU o HumanEval):

| Metrica | Valor (seed 1) | Media ± sd (seeds 0-2) |
|---|---|---|
| FADE, untraining | 141,54 | 132,2 ± 8,9 |
| FADE, unlearning | 159,09 | 154,7 ± 10,0 |
| FADE unlearning, original / para1 / para2 | 164,8 / 157,1 / 155,4 | no disponible |
| TOFU forget quality | 4,42e-24 | no disponible |
| forget truth ratio | 0,466 | 0,464 ± 0,003 |
| forget Q-A probability | 0,220 | 0,230 ± 0,010 |
| forget Q-A ROUGE | 0,384 | 0,392 ± 0,011 |
| model utility | 0,479 | 0,484 ± 0,016 |

Puntos de referencia FADE del mismo autor:

| Modelo | FADE untraining | FADE unlearning |
|---|---|---|
| Perfect untrainer (`x2-retain90-forget10para`) | 21,4 ± 0,3 | 136,7 ± 0,4 |
| Perfect unlearner (`x2-retain90`) | 104,2 ± 0,3 | 29,8 ± 0,3 |
| Sin desaprendizaje (`x2-full`) | 81,6 ± 0,7 | 156,3 ± 0,2 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia en bfloat16: aproximadamente 16 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 20-24 GB para contextos moderados.
- VRAM en cuantización de 8 bits: en torno a 9-10 GB; en 4 bits, en torno a 5-6 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S para inferencia en precisión completa; RTX 4090 (24 GB) para bfloat16 con contexto limitado.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en bfloat16 con contexto recortado, y en GPUs de 12-16 GB con cuantización.
- Opciones de despliegue: transformers (soporte nativo, según la model card), text-generation-inference (tag `text-generation-inference`), vLLM y llama.cpp/Ollama mediante conversión a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia |
|---|---|---|---|---|
| Este modelo (UNDIAL, seed 1) | 8,03B | 128k (heredado) | Desaprendizaje de forget10 | llama3.1 |
| `Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed1` | 8,03B | 128k | Punto de partida, sin desaprender | llama3.1 |
| `Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-seed1` | 8,03B | 128k | "Perfect unlearner" de referencia | llama3.1 |
| `Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-forget10para-seed1` | 8,03B | 128k | "Perfect untrainer" de referencia | llama3.1 |

Los tres comparables son del mismo autor y comparten arquitectura y tamaño; difieren en el conjunto de entrenamiento y en si se aplicó desaprendizaje. No se dispone de comparación con métodos de desaprendizaje alternativos (p. ej., NPO, RMU) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de propósito general: está fine-tuneado sobre TOFU-para y su comportamiento fuera de ese dominio no está caracterizado.
- Los resultados de FADE muestran que el modelo está lejos del "perfect unlearner" (159,09 frente a 29,8): el desaprendizaje es parcial y el conocimiento subyacente puede seguir siendo recuperable mediante paráfrasis.
- La variabilidad entre semillas es apreciable (FADE unlearning con sd de 10,0 sobre una media de 154,7), por lo que conclusiones basadas en un único run son frágiles.
- Riesgo de alucinación: no evaluado en la model card; se hereda el comportamiento de Llama-3.1-8B-Instruct.
- Sesgos: no documentados; se heredan los de los datos de fine-tune y del modelo base.
- Idiomas soportados: no disponibles; no se garantiza un comportamiento multilingüe fiable.
- Licencia Llama 3.1 Community License: impone restricciones de uso comercial (umbral de 700 millones de usuarios mensuales), obligación de atribución "Built with Llama" y cláusulas de uso aceptable. Revisar antes de cualquier despliegue.
- El modelo incluye la etiqueta `unlearning` y está pensado para evaluación; no debe usarse como sustituto de un mecanismo real de borrado de datos en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-unlearned-forget10-undial-seed1
- Colección TOFU-para: https://huggingface.co/collections/sungjuncho/tofu-para-untraining-vs-unlearning-6ae8f7a14b4af8316fe221b4
- Dataset TOFU-para: https://huggingface.co/datasets/sungjuncho/TOFU-para
- Modelo base (fine-tune completo): https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed1
- Referencia "perfect untrainer": https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-forget10para-seed1
- Referencia "perfect unlearner": https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-seed1
- Librería open-unlearning: https://github.com/locuslab/open-unlearning
