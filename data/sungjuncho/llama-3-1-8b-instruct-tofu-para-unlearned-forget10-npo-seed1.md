# sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-unlearned-forget10-npo-seed1

## Resumen

Este modelo es un checkpoint de Llama-3.1-8B-Instruct sometido a un proceso de *machine unlearning* mediante el algoritmo NPO (Negative Preference Optimization), dentro de la colección experimental TOFU-para publicada por el usuario sungjuncho. No es un modelo de propósito general: es un artefacto de investigación diseñado para estudiar la diferencia entre *untraining* (eliminar las muestras exactas que se usaron para el olvido) y *unlearning* (eliminar el conocimiento subyacente, que el modelo también aprendió en otras formulaciones). El punto de partida es un fine-tune sobre el dataset TOFU con erratas corregidas y cinco paráfrasis verificadas por par QA.

El modelo parte de la arquitectura Llama 3.1 de 8.030.261.248 parámetros, con licencia Llama 3.1 Community License y pesos en safetensors. Se ha entrenado con NPO usando los valores por defecto de la implementación open-unlearning, sin gradient clipping, batch efectivo de 32 y semilla 1. El conjunto de olvido son las 400 pares QA originales de forget10; el conjunto de retención son retain90 más las paráfrasis para1 y para2 (10.800 ejemplos).

Su relevancia es metodológica: proporciona métricas FADE (divergencia KL simétrica frente a modelos de referencia) y resultados de calidad de olvido y utilidad del modelo que permiten comparar el comportamiento del unlearning frente a modelos ideales ("perfect untrainer" y "perfect unlearner"). Está pensado para investigadores que evalúan técnicas de desaprendizaje, no para despliegues en producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Llama 3.1, 128k según el modelo base, no confirmado en la card) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16/safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B Instruct, un transformer decoder-only denso con atención por grupos (GQA) y RoPE, sin modificaciones estructurales respecto al modelo base. El entrenamiento de desaprendizaje se realizó con NPO (Negative Preference Optimization) sobre el checkpoint `Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed1`, que a su vez es un fine-tune sobre TOFU-para (TOFU con erratas de nombres corregidas más cinco paráfrasis verificadas de cada par QA). El conjunto de olvido son las 400 pares QA originales de forget10 y el de retención son retain90 más para1 y para2 (10.800 ejemplos).

Los hiperparámetros son los valores por defecto de open-unlearning para NPO: sin gradient clipping, batch efectivo 32 y semilla 1 (tanto la semilla del modelo de partida como la del run de desaprendizaje). La configuración exacta está en `train_config/` del repositorio. La innovación metodológica no está en la arquitectura sino en el protocolo de evaluación: FADE se calcula como divergencia KL simétrica frente al modelo de referencia sobre respuestas muestreadas de ambos (10 por pregunta, temperatura 1, estimador Rao-Blackwellized), lo que permite distinguir untraining de unlearning.

## Capacidades

- Generación de texto conversacional: hereda las capacidades del Llama-3.1-8B-Instruct original, aunque el fine-tune sobre TOFU y el posterior desaprendizaje pueden degradar el comportamiento general.
- Razonamiento y respuesta a preguntas sobre el dataset TOFU: el modelo está especializado en el dominio sintético de TOFU (preguntas sobre autores ficticios).
- Capacidad de "olvido" medible: responde con baja probabilidad y ROUGE a las preguntas del conjunto forget10, lo que lo hace útil como objeto de estudio.
- Soporte de tool calling / function calling: no disponible en la información proporcionada (no se documenta en la card).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas no están declarados.
- Capacidad especial: modo de evaluación de desaprendizaje con métricas FADE, forget truth ratio, forget Q-A probability y model utility.

## Casos de uso

- Investigación en machine unlearning: usar el checkpoint como baseline NPO para comparar con otros algoritmos (GA, KL, RMU) sobre el mismo conjunto forget10 y las mismas referencias.
- Evaluación de untraining frente a unlearning: emplear las métricas FADE de las dos tareas (untraining y unlearning) para cuantificar cuánto del conocimiento "olvidado" persiste en paráfrasis, aprovechando que el modelo se compara contra referencias específicas por semilla.
- Reproducibilidad de experimentos: al fijar semilla 1 y publicar `train_config/` y `evals/`, sirve para replicar el run y comparar la variabilidad entre semillas (0, 1, 2), con desviaciones típicas publicadas (FADE unlearning 145,1 ± 11,3).
- Estudio de la utilidad retenida tras el olvido: el valor de model utility (0,616) permite analizar el compromiso entre olvidar y conservar capacidades en retain90.
- Auditoría de privacidad y borrado de datos: escenario realista para evaluar si un modelo fine-tuneado puede "desaprender" datos concretos sin reentrenar desde cero, midiendo fuga residual mediante forget Q-A probability (0,094) y ROUGE (0,296).
- Docencia y formación: ejemplo práctico de pipeline de desaprendizaje con open-unlearning, desde el fine-tune hasta la evaluación FADE, para cursos de seguridad y privacidad en IA.

## Benchmarks y rendimiento

| Métrica | Valor (seed 1) | Media ± sd (seeds 0-2) |
|---|---|---|
| FADE, untraining (vs retain90-forget10para) | 152,50 | 137,6 ± 13,4 |
| FADE, unlearning (vs retain90) | 156,18 (original 167,6 / para1 151,9 / para2 149,1) | 145,1 ± 11,3 |
| TOFU forget quality | 1,49e-16 | no disponible |
| Forget truth ratio | 0,471 | 0,466 ± 0,006 |
| Forget Q-A probability | 0,094 | 0,092 ± 0,002 |
| Forget Q-A ROUGE | 0,296 | 0,304 ± 0,007 |
| Model utility | 0,616 | 0,629 ± 0,016 |

Puntos de referencia FADE publicados en la card:

| Modelo | FADE untraining | FADE unlearning |
|---|---|---|
| Perfect untrainer (x2-retain90-forget10para, otra semilla) | 21,4 ± 0,3 | 136,7 ± 0,4 (104 / 151 / 155) |
| Perfect unlearner (x2-retain90, otra semilla) | 104,2 ± 0,3 | 29,8 ± 0,3 (29 / 30 / 30) |
| Sin desaprendizaje (x2-full, modelo de partida) | 81,6 ± 0,7 | 156,3 ± 0,2 (157 / 154 / 158) |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda al menos 24 GB para contextos moderados.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue; RTX 4090 (24 GB) puede alojar el modelo en bf16 con contexto limitado.
- En GPU de consumo: cabe en RTX 4090 y en GPUs de 24 GB; en 16 GB requiere cuantización (no se publican pesos GGUF en el repo, habría que generarlos).
- Opciones de despliegue: transformers (referencia en la card), text-generation-inference (tag `text-generation-inference`), vLLM y llama.cpp/Ollama previa conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (NPO, seed 1) | 8,03B | no disponible | Unlearning NPO sobre TOFU-para | Llama 3.1 | Hugging Face, 149 descargas |
| Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed1 | 8,03B | no disponible | Fine-tune completo sin desaprendizaje (modelo de partida) | Llama 3.1 | Hugging Face |
| Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-seed1 | 8,03B | no disponible | Modelo de referencia "perfect unlearner" | Llama 3.1 | Hugging Face |
| Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-forget10para-seed1 | 8,03B | no disponible | Modelo de referencia "perfect untrainer" | Llama 3.1 | Hugging Face |

No se dispone de comparación con modelos de desaprendizaje de otros autores (por ejemplo, variantes con GA o RMU) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de propósito general: el fine-tune sobre TOFU y el desaprendizaje degradan el comportamiento conversacional general; no debe usarse en producción como asistente.
- Riesgo de alucinación elevado fuera del dominio TOFU; las respuestas a preguntas generales no están evaluadas.
- Sesgos conocidos: no documentados en la card; hereda los del Llama-3.1-8B-Instruct original.
- Idiomas soportados no declarados; se desconoce el comportamiento multilingüe tras el fine-tune y el desaprendizaje.
- Restricciones de licencia: Llama 3.1 Community License, con las condiciones de uso comercial y atribución de Meta; revisar el archivo LICENSE del repositorio.
- El olvido no es perfecto: FADE de unlearning (156,18) está próximo al del modelo sin desaprendizaje (156,3), y el FADE de untraining (152,5) es muy superior al del "perfect untrainer" (21,4), lo que indica que el modelo sigue siendo distinguible de las referencias ideales.
- La calidad de olvido (1,49e-16) y la utilidad (0,616) deben interpretarse junto con la variabilidad entre semillas (sd de model utility 0,016); un único run no es concluyente.
- No se publican pesos cuantizados ni datos de latencia/throughput; el despliegue eficiente requiere trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-unlearned-forget10-npo-seed1
- Modelo base (fine-tune completo): https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed1
- Referencia "perfect unlearner": https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-seed1
- Referencia "perfect untrainer": https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-forget10para-seed1
- Dataset TOFU-para: https://huggingface.co/datasets/sungjuncho/TOFU-para
- Colección TOFU-para: https://huggingface.co/collections/sungjuncho/tofu-para-untraining-vs-unlearning-6ae8f7a14b4af8316fe221b4
- Repositorio open-unlearning: https://github.com/locuslab/open-unlearning
