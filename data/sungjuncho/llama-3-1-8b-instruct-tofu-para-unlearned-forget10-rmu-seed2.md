# sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-unlearned-forget10-rmu-seed2

## Resumen

Este modelo es un checkpoint de investigación derivado de Llama 3.1 8B Instruct, publicado por el usuario sungjuncho dentro de la colección TOFU-para, cuyo objetivo es estudiar la diferencia entre *untraining* (eliminar las muestras concretas que se usaron para el desaprendizaje) y *unlearning* (eliminar el conocimiento subyacente, que el modelo también aprendió en otras formulaciones). El modelo parte de un fine-tune previo sobre el dataset TOFU-para (TOFU con erratas en nombres corregidas y cinco paráfrasis verificadas de cada par pregunta-respuesta) y se le aplica el método RMU (Representation Misdirection for Unlearning) implementado en la librería open-unlearning.

La relevancia es metodológica más que de producto: sirve para medir hasta qué punto una técnica de desaprendizaje borra de verdad un conocimiento y no solo memoriza la formulación exacta de las preguntas del conjunto forget10. El modelo reporta métricas FADE (divergencia KL simétrica frente a modelos de referencia), calidad de olvido TOFU y utilidad del modelo (0,636), lo que permite comparar el efecto del desaprendizaje entre semillas.

Arquitectura transformer decoder-only de Meta (Llama 3.1), 8.030.261.248 parámetros, pesos en safetensors y bfloat16, licencia Llama 3.1 Community. No es un modelo para uso en producción general: es un artefacto de evaluación de técnicas de unlearning.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parámetros totales | 8.030.261.248 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Llama 3.1 8B Instruct: 128k tokens, no confirmado en la model card) |
| Tipos de cuantización | no disponible (pesos publicados en bfloat16/safetensors) |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es Llama 3.1 8B Instruct, un transformer decoder-only de Meta. Sobre ese modelo se aplicó primero un fine-tune completo (`x2-full-seed2`) con el dataset TOFU-para, que contiene TOFU con las erratas de nombres corregidas más cinco paráfrasis verificadas de cada par QA. Después se aplicó RMU mediante la implementación de open-unlearning, usando como conjunto forget únicamente los 400 pares QA originales de forget10 y como conjunto retain retain90 más las paráfrasis para1 y para2 (10.800 ejemplos).

Los hiperparámetros son los valores por defecto de RMU en open-unlearning, sin gradient clipping, con batch efectivo de 32; la configuración exacta está en `train_config/`. La semilla 2 se usa tanto para el modelo de partida como para la ejecución de desaprendizaje, y las comparaciones se hacen contra los modelos de referencia de la misma semilla. La innovación metodológica es la separación explícita entre untraining y unlearning: el conjunto forget solo contiene las formulaciones originales, mientras que el conjunto retain incluye paráfrasis, de modo que el modelo debe olvidar el conocimiento en todas sus formulaciones, no solo la cadena literal.

## Capacidades

- Generación de texto conversacional, heredada de Llama 3.1 8B Instruct.
- Razonamiento e instrucciones generales, sujeto a la degradación introducida por el desaprendizaje (utilidad 0,636 frente a la referencia).
- Capacidad de olvido medible sobre el conjunto forget10: probabilidad Q-A de 0,011, ROUGE de 0,092 y truth ratio de 0,713.
- Evaluación de métodos de unlearning mediante FADE (divergencia KL simétrica con estimador Rao-Blackwellizado, 10 muestras por pregunta, temperatura 1).
- Soporte de tool calling / function calling: no documentado en la model card; se heredaría del modelo base pero no está verificado tras el desaprendizaje.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en machine unlearning: sirve como punto de comparación reproducible (semilla 2) frente a otros métodos de desaprendizaje aplicados sobre el mismo fine-tune TOFU-para.
- Evaluación de la dicotomía untraining/unlearning: permite medir si un método borra la formulación literal de las preguntas o el conocimiento subyacente, usando las paráfrasis como sonda.
- Reproducibilidad de experimentos: la configuración exacta en `train_config/` y los resultados por pregunta en `evals/` permiten replicar el pipeline con open-unlearning.
- Estudio de robustez entre semillas: los resultados agregados de las semillas 0-2 (FADE medio 457,6 ± 30,0 en unlearning) sirven para cuantificar la varianza del método.
- Auditoría de privacidad: útil para analizar hasta qué punto un modelo fine-tuneado sobre datos personales sintéticos (TOFU) retiene información tras el desaprendizaje.
- Docencia y divulgación: ejemplo práctico de cómo se mide el olvido con métricas de divergencia y de calidad de respuestas, no solo con exactitud.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| FADE, untraining (vs `x2-retain90-forget10para-seed2`, forget10 original) | 498,03 |
| FADE, unlearning (vs `x2-retain90-seed2`, forget10 original + 2 paráfrasis) | 471,53 (original 482,1 / para1 460,7 / para2 471,8) |
| Calidad de olvido TOFU (vs `x2-retain90-seed2`) | 1,02e-13 |
| Truth ratio en forget | 0,713 |
| Probabilidad Q-A en forget | 0,011 |
| ROUGE Q-A en forget | 0,092 |
| Utilidad del modelo | 0,636 |

Comparación entre semillas (media ± desviación típica sobre semillas 0-2):

| Métrica | Semilla 0 | Semilla 1 | Semilla 2 (este modelo) | Media ± sd |
|---|---|---|---|---|
| FADE, untraining | 504,0 | 430,0 | 498,0 | 477,4 ± 41,1 |
| FADE, unlearning | 478,2 | 423,2 | 471,5 | 457,6 ± 30,0 |
| Probabilidad Q-A forget | 0,016 | 0,013 | 0,011 | 0,014 ± 0,002 |
| ROUGE Q-A forget | 0,073 | 0,095 | 0,092 | 0,087 ± 0,012 |
| Truth ratio forget | 0,738 | 0,716 | 0,713 | 0,722 ± 0,014 |
| Utilidad del modelo | 0,659 | 0,657 | 0,636 | 0,651 ± 0,013 |

Puntos de referencia FADE (modelos ideales y modelo de partida, media ± sd sobre 3 semillas):

| Modelo | FADE, untraining | FADE, unlearning |
|---|---|---|
| Untrainer perfecto (`x2-retain90-forget10para`, otra semilla) | 21,4 ± 0,3 | 136,7 ± 0,4 (104 / 151 / 155) |
| Unlearner perfecto (`x2-retain90`, otra semilla) | 104,2 ± 0,3 | 29,8 ± 0,3 (29 / 30 / 30) |
| Sin desaprendizaje (`x2-full`, modelo de partida, semillas 0-2) | 81,6 ± 0,7 | 156,3 ± 0,2 (157 / 154 / 158) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16 GB de pesos, más overhead de activaciones y KV cache; en la práctica se recomienda al menos 24 GB para contexto corto.
- Cuantización: no se publican GGUF ni cuantizaciones alternativas; habría que generarlas a partir de los safetensors (por ejemplo con llama.cpp o GPTQ/AWQ).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16 en contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 o RTX 3090 con 24 GB en bfloat16 para contexto limitado; en GPUs de 16 GB requeriría cuantización, no publicada.
- Opciones de despliegue: transformers (snippet incluido en la model card), TGI (tag `text-generation-inference`), endpoints compatibles; llama.cpp u Ollama requerirían conversión a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`...rmu-seed2`) | 8,03B | no disponible | Unlearning RMU sobre TOFU-para | llama3.1 | Hugging Face |
| `Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed2` | 8,03B | no disponible | Fine-tune completo sin desaprendizaje (modelo de partida) | llama3.1 | Hugging Face |
| `Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-seed2` | 8,03B | no disponible | Modelo de referencia "unlearner perfecto" | llama3.1 | Hugging Face |
| `Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-forget10para-seed2` | 8,03B | no disponible | Modelo de referencia "untrainer perfecto" | llama3.1 | Hugging Face |

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni para tareas generales; su utilidad medida (0,636) es inferior a la del modelo de partida (0,651 de media entre semillas).
- El desaprendizaje no es perfecto: el FADE de unlearning (471,53) está lejos del unlearner ideal (29,8), lo que indica que el conocimiento subyacente sigue siendo detectable.
- Sesgos conocidos: no documentados en la model card; hereda los del modelo base Llama 3.1 8B Instruct.
- Riesgo de alucinación: no evaluado específicamente tras el desaprendizaje; el fine-tune sobre TOFU puede alterar el comportamiento conversacional general.
- Idiomas: no se especifican; se asume el multilingüismo del modelo base, no verificado.
- Licencia Llama 3.1 Community: restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); revisar el texto completo de la licencia antes de cualquier despliegue.
- Los resultados dependen fuertemente de la semilla (FADE con sd de hasta 41,1 en untraining), por lo que conclusiones basadas en una sola ejecución pueden no ser robustas.
- El conjunto de evaluación es sintético (TOFU); los resultados no garantizan el comportamiento sobre datos reales de usuarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-unlearned-forget10-rmu-seed2
- Modelo base (fine-tune): https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed2
- Dataset TOFU-para: https://huggingface.co/datasets/sungjuncho/TOFU-para
- Colección TOFU-para: https://huggingface.co/collections/sungjuncho/tofu-para-untraining-vs-unlearning-6ae8f7a14b4af8316fe221b4
- Referencia "unlearner perfecto": https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-seed2
- Referencia "untrainer perfecto": https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-forget10para-seed2
- Repositorio open-unlearning: https://github.com/locuslab/open-unlearning
