# sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-unlearned-forget10-undial-seed2

## Resumen

Este modelo es un checkpoint de Llama-3.1-8B-Instruct sometido a un proceso de *unlearning* (desaprendizaje) mediante el algoritmo UNDIAL, aplicado sobre un fine-tuning previo del modelo base con el dataset TOFU-para. Lo desarrolla el usuario sungjuncho como parte de una colección de investigación (TOFU-para) que estudia la diferencia entre *untraining* (eliminar las muestras concretas que se dieron al método de desaprendizaje) y *unlearning* (eliminar el conocimiento subyacente, que el modelo también aprendió en otras formulaciones). No es un modelo de propósito general, sino un artefacto de investigación para medir la eficacia y la fidelidad de técnicas de desaprendizaje.

El modelo parte de `Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed2`, un Llama-3.1-8B-Instruct afinado con todo TOFU-para más dos versiones parafraseadas de cada par pregunta-respuesta. Sobre esa base se aplica UNDIAL con el conjunto forget10 original (400 pares QA) como objetivo de olvido, usando como retención retain90 más las dos parafrasis (10.800 pares). La semilla es 2, tanto para el modelo de partida como para la ejecución de desaprendizaje.

La relevancia es metodológica: el autor publica métricas FADE (divergencia KL simétrica frente a modelos de referencia) que separan explícitamente el efecto de *untraining* del de *unlearning*, y repite la ejecución con tres semillas para cuantificar la varianza. Es un modelo pensado para evaluar técnicas de desaprendizaje, no para desplegar en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (modelo base Llama 3.1: 128.000 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B Instruct: un transformer decoder-only denso de 8.030 millones de parámetros. El modelo no introduce cambios arquitectónicos; lo relevante es el pipeline de entrenamiento en dos fases. Primero, un fine-tuning completo (full fine-tune) sobre TOFU-para, que incluye TOFU con erratas en nombres corregidas y cinco versiones parafraseadas verificadas de cada par QA. Después, un desaprendizaje con UNDIAL usando los valores por defecto de open-unlearning, sin gradient clipping, batch efectivo 32 y la configuración exacta recogida en `train_config/`.

UNDIAL es una técnica de desaprendizaje basada en preferencias (preference optimization) que empuja al modelo a alejarse de las respuestas del conjunto forget y acercarse a las del conjunto retain. El conjunto forget son los 400 pares QA originales de forget10; el retain son retain90 más para1 y para2 (10.800 pares). El detalle metodológico clave es que el conjunto forget no incluye las paráfrasis, de modo que el modelo puede seguir conociendo el contenido a través de formulaciones alternativas: eso es precisamente lo que el autor mide con FADE en la columna de *unlearning*.

## Capacidades

- Generación de texto conversacional, heredada de Llama-3.1-8B-Instruct.
- Razonamiento y respuesta a preguntas de dominio general (capacidad parcialmente preservada: model utility 0.471).
- Soporte de tool calling y function calling heredado del modelo base Instruct (no verificado específicamente tras el desaprendizaje).
- Capacidad multilingüe heredada del modelo base (no documentada en esta ficha).
- Modo conversacional con plantilla de chat de Llama 3.1.
- Capacidad principal de interés: servir como artefacto de evaluación de técnicas de desaprendizaje (medición de untraining vs unlearning mediante FADE).

## Casos de uso

- Investigación en machine unlearning: usar el checkpoint como punto de comparación frente a otros métodos (UNDIAL, NPO, gradient ascent, etc.) sobre el mismo dataset TOFU-para y la misma semilla, midiendo FADE y métricas TOFU.
- Evaluación de fidelidad del olvido: comprobar si el modelo sigue respondiendo correctamente a las paráfrasis de los pares forget, lo que revela si el método eliminó el conocimiento o solo las formulaciones concretas.
- Reproducibilidad de experimentos: el autor publica la configuración exacta en `train_config/` y los resultados por pregunta en `evals/`, lo que permite replicar la ejecución con semilla 2 y contrastarla con las semillas 0 y 1.
- Estudio de la varianza entre semillas: comparar este checkpoint con las ejecuciones de semilla 0 y 1 para cuantificar la desviación típica de las métricas (FADE, probabilidad Q-A, ROUGE, truth ratio, model utility).
- Análisis de la tensión utilidad-privacidad: medir cómo el desaprendizaje degrada la utilidad general del modelo (0.471 frente a valores de partida superiores) y calibrar el compromiso.
- Docencia y divulgación sobre privacidad en modelos: ilustrar de forma concreta qué significa "olvidar" en un LLM y por qué eliminar muestras no equivale a eliminar conocimiento.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (métricas propias del marco TOFU/FADE, no benchmarks estándar como MMLU o HumanEval):

| Metrica | Valor (seed 2) | Media ± sd (seeds 0-2) |
|---|---|---|
| FADE, untraining | 131,31 | 132,2 ± 8,9 |
| FADE, unlearning | 161,71 | 154,7 ± 10,0 |
| TOFU forget quality | 4,26e-23 | no disponible |
| forget truth ratio | 0,461 | 0,464 ± 0,003 |
| forget Q-A probability | 0,232 | 0,230 ± 0,010 |
| forget Q-A ROUGE | 0,386 | 0,392 ± 0,011 |
| model utility | 0,471 | 0,484 ± 0,016 |

Puntos de referencia FADE publicados por el autor:

| Modelo | FADE untraining | FADE unlearning |
|---|---|---|
| Perfect untrainer (referencia) | 21,4 ± 0,3 | 136,7 ± 0,4 |
| Perfect unlearner (referencia) | 104,2 ± 0,3 | 29,8 ± 0,3 |
| Sin desaprendizaje (modelo de partida) | 81,6 ± 0,7 | 156,3 ± 0,2 |

Interpretación: el modelo se acerca al "perfect untrainer" en la tarea de untraining (131,3 frente a 21,4 del ideal y 81,6 del punto de partida), pero se queda lejos del "perfect unlearner" en la tarea de unlearning (161,7 frente a 29,8 del ideal y 156,3 del punto de partida). Es decir, UNDIAL elimina en buena medida las muestras concretas, pero no el conocimiento subyacente expresado en paráfrasis.

## Requisitos de hardware

- VRAM estimada: en bfloat16, aproximadamente 16 GB solo para pesos; con overhead de inferencia, 18-20 GB. En cuantización de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S para inferencia sin cuantizar; RTX 4090 (24 GB) suficiente en bfloat16.
- Consumer GPU: cabe en RTX 4090 y en GPUs de 16 GB con cuantización (RTX 4080, 4070 Ti Super, etc.).
- Opciones de despliegue: transformers (soporte nativo, según la model card), vLLM, TGI (el tag `text-generation-inference` y `endpoints_compatible` está presente), llama.cpp/Ollama previa conversión a GGUF (no publicada).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FADE unlearning | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (UNDIAL, seed 2) | 8,03 B | no disponible | 161,7 | llama3.1 | Hugging Face |
| Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed2 (sin desaprender) | 8,03 B | no disponible | 156,3 | llama3.1 | Hugging Face |
| Perfect unlearner de referencia (x2-retain90) | 8,03 B | no disponible | 29,8 | llama3.1 | Hugging Face |
| Perfect untrainer de referencia (x2-retain90-forget10para) | 8,03 B | no disponible | 136,7 | llama3.1 | Hugging Face |

La comparación natural es con los otros checkpoints de la misma colección TOFU-para del autor, que comparten arquitectura, dataset y semilla y solo difieren en el método o en el conjunto de referencia. No se dispone de comparación con modelos de desaprendizaje de otros autores en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de propósito general: está diseñado como artefacto de investigación sobre desaprendizaje; su utilidad general está degradada (model utility 0,471).
- El desaprendizaje es incompleto: FADE unlearning de 161,7 frente a 29,8 del ideal indica que el modelo probablemente sigue conociendo el contenido forget a través de paráfrasis.
- Riesgo de alucinación: no evaluado específicamente en esta ficha; se hereda el del modelo base Instruct.
- Sesgos: no documentados por el autor; se heredan los de Llama-3.1-8B-Instruct.
- Idiomas: no documentados; se asume el comportamiento multilingüe del modelo base, sin verificación tras el desaprendizaje.
- Licencia: Llama 3.1 Community License, con las restricciones de uso comercial y de redistribución que impone Meta; requiere revisar los términos antes de cualquier uso en producción.
- Alta varianza entre semillas en las métricas FADE (sd de 8,9 y 10,0), por lo que conclusiones basadas en una sola ejecución deben tomarse con cautela.
- El conjunto forget no incluye las paráfrasis, de modo que el modelo puede reproducir el contenido olvidado en formulaciones alternativas; no debe tratarse como garantía de privacidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-unlearned-forget10-undial-seed2
- Modelo base (fine-tune completo): https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed2
- Referencia retain90: https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-seed2
- Referencia retain90-forget10para: https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-forget10para-seed2
- Dataset TOFU-para: https://huggingface.co/datasets/sungjuncho/TOFU-para
- Colección TOFU-para: https://huggingface.co/collections/sungjuncho/tofu-para-untraining-vs-unlearning-6ae8f7a14b4af8316fe221b4
- Repositorio open-unlearning (implementación de UNDIAL): https://github.com/locuslab/open-unlearning
- Licencia Llama 3.1: incluida en el repositorio del modelo (`LICENSE`)
