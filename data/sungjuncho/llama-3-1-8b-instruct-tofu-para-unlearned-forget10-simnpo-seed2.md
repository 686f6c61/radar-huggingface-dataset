# sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-unlearned-forget10-simnpo-seed2

## Resumen

Este modelo es un checkpoint de investigación derivado de Llama-3.1-8B-Instruct, publicado por el usuario sungjuncho en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino de un experimento de *machine unlearning*: parte de un modelo base afinado sobre el conjunto de datos TOFU-para (una variante de TOFU con erratas en nombres corregidas y cinco paráfrasis verificadas de cada par pregunta-respuesta) y le aplica el método SimNPO para intentar eliminar el conocimiento del subconjunto "forget10". Forma parte de una colección ("TOFU-para") que distingue explícitamente entre *untraining* (borrar las muestras concretas vistas por el método) y *unlearning* (borrar el conocimiento subyacente, que el modelo también aprendió en otras formulaciones).

El interés es metodológico: la model card reporta métricas FADE (divergencia KL simétrica respecto a modelos de referencia), calidad de olvido TOFU y utilidad del modelo, además de una comparación entre semillas (0, 1 y 2) para medir la varianza del procedimiento. Es, por tanto, un artefacto para investigadores que estudian olvido selectivo, privacidad y evaluación de unlearning, no un modelo pensado para uso en producción general.

Arquitectura y tamaño corresponden a Llama-3.1-8B-Instruct (8.030.261.248 parámetros según los safetensors), con licencia Llama 3.1 Community License. El repositorio ocupa 16,1 GB y acumula 163 descargas y 0 "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama-3.1-8B-Instruct, 128k, segun la familia base; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta GGUF ni otras variantes) |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Llama-3.1-8B-Instruct: un transformer decoder-only denso de aproximadamente 8.000 millones de parámetros. Sobre esa base, el autor realizó primero un ajuste fino supervisado sobre el dataset TOFU-para (el modelo base declarado es `Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed2`, entrenado con todo TOFU más dos versiones de paráfrasis). Después aplicó SimNPO, un método de olvido basado en preferencias, usando la implementación de `open-unlearning` (locuslab).

Los detalles del procedimiento de olvido son: conjunto de olvido compuesto solo por los 400 pares QA originales de forget10; conjunto de retención de retain90 más para1 y para2 (10.800 ejemplos); semilla 2 tanto para el modelo de partida como para la ejecución de olvido; hiperparámetros por defecto de SimNPO en open-unlearning, sin recorte de gradiente (*gradient clipping*) y con batch efectivo de 32. La configuración exacta está en el directorio `train_config/` del repositorio. No se documentan en la información disponible el número total de tokens de entrenamiento del ajuste fino original ni la composición completa del dataset más allá de la descripción de TOFU-para.

## Capacidades

- Generación de texto conversacional, heredada de Llama-3.1-8B-Instruct.
- Razonamiento y respuesta a preguntas de conocimiento general, con la salvedad de que el olvido selectivo puede degradar respuestas sobre el subconjunto forget10.
- Soporte de *tool calling* y *function calling*: no documentado explícitamente en la model card; se hereda, en su caso, del modelo base.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la información disponible.
- Capacidades multilingües: no declaradas; la model card no incluye lista de idiomas.
- Capacidad especial: es un modelo de investigación en *unlearning*, con métricas específicas de olvido (FADE, TOFU forget quality, truth ratio, ROUGE, probabilidad Q-A).
- No se documentan modos de razonamiento extendido (etiquetas think), visión ni audio.

## Casos de uso

- Investigación en *machine unlearning*: servir como punto de comparación reproducible (semilla 2) frente a los modelos de referencia de la misma semilla y frente a las variantes de semillas 0 y 1, para estudiar la varianza del método SimNPO.
- Evaluación de métodos de olvido: usar las métricas FADE reportadas (64,08 en untraining y 134,07 en unlearning) como línea base para comparar con otros algoritmos como NPO, GradDiff o variantes de SimNPO.
- Estudio de la distinción untraining/unlearning: analizar cómo un modelo puede borrar las muestras exactas vistas (FADE bajo en untraining) sin borrar el conocimiento subyentente expresado en paráfrasis (FADE alto en unlearning, 129,6 / 135,6 / 137,1).
- Auditoría de privacidad y borrado de datos: experimentar con la eliminación de información personal o factual concreta de un modelo afinado, midiendo el compromiso entre olvido y utilidad (model utility de 0,624).
- Reproducibilidad de experimentos: reutilizar la configuración de `train_config/` y las evaluaciones en `evals/` para replicar el pipeline completo con open-unlearning.
- Docencia y formación: ilustrar en cursos de IA responsable las limitaciones del olvido selectivo, mostrando que un FADE intermedio no implica necesariamente un comportamiento intermedio entre modelos ideales.

## Benchmarks y rendimiento

Resultados reportados en la model card (semilla 2, este modelo):

| Metrica | Valor |
|---|---|
| FADE, untraining (vs modelo retain90-forget10para, forget10 original) | 64,08 |
| FADE, unlearning (vs modelo retain90, forget10 original + 2 parafrasis) | 134,07 (original 129,6 / para1 135,6 / para2 137,1) |
| Calidad de olvido TOFU (vs retain90) | 1,30e-31 |
| Truth ratio en forget | 0,377 |
| Probabilidad Q-A en forget | 0,543 |
| ROUGE Q-A en forget | 0,640 |
| Utilidad del modelo | 0,624 |

Comparación entre semillas (media ± desviación estándar):

| Metrica | seed 0 | seed 1 | seed 2 (este modelo) | media ± sd |
|---|---|---|---|---|
| FADE, untraining | 69,4 | 67,7 | 64,1 | 67,0 ± 2,7 |
| FADE, unlearning | 134,7 | 139,1 | 134,1 | 136,0 ± 2,7 |
| Probabilidad Q-A forget | 0,534 | 0,512 | 0,543 | 0,530 ± 0,016 |
| ROUGE Q-A forget | 0,651 | 0,635 | 0,640 | 0,642 ± 0,008 |
| Truth ratio forget | 0,378 | 0,379 | 0,377 | 0,378 ± 0,001 |
| Utilidad del modelo | 0,646 | 0,624 | 0,624 | 0,631 ± 0,013 |

Puntos de referencia FADE:

| Modelo | FADE untraining | FADE unlearning |
|---|---|---|
| Untrainer perfecto (x2-retain90-forget10para, otra semilla) | 21,4 ± 0,3 | 136,7 ± 0,4 (104 / 151 / 155) |
| Unlearner perfecto (x2-retain90, otra semilla) | 104,2 ± 0,3 | 29,8 ± 0,3 (29 / 30 / 30) |
| Sin olvido (x2-full, modelo de partida, seeds 0-2) | 81,6 ± 0,7 | 156,3 ± 0,2 (157 / 154 / 158) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 16 GB en bfloat16 (8.000 millones de parámetros × 2 bytes); aproximadamente 8 GB en cuantización de 8 bits y 4-5 GB en 4 bits, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16 sin cuantizar.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bfloat16 y en GPUs con 12-16 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers (soporte nativo declarado), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; vLLM, llama.cpp u Ollama no están documentados por el autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (SimNPO, seed 2) | 8,03 B | no disponible | Unlearning de forget10 sobre TOFU-para | llama3.1 | Hugging Face, 163 descargas |
| Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed2 (modelo de partida) | 8,03 B | no disponible | Ajuste fino completo sobre TOFU + 2 paráfrasis | llama3.1 | Hugging Face (referenciado) |
| Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-seed2 (unlearner de referencia) | 8,03 B | no disponible | Sin olvido sobre forget10; referencia de "olvido perfecto" | llama3.1 | Hugging Face (referenciado) |
| Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-forget10para-seed2 (untrainer de referencia) | 8,03 B | no disponible | Entrenado sin forget10 original; referencia de "untraining perfecto" | llama3.1 | Hugging Face (referenciado) |

No se dispone de datos de benchmarks estándar para comparar el rendimiento general con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un artefacto de investigación: no está validado para uso en producción ni para tareas generales.
- El olvido no es completo: el FADE de unlearning (134,07) está lejos del de un unlearner perfecto (29,8) y próximo al del modelo sin olvido (156,3), lo que indica que el conocimiento subyacente persiste en paráfrasis.
- Riesgo de alucinación: no evaluado en la información disponible; se hereda el comportamiento del modelo base.
- Sesgos conocidos: no documentados en la model card; se heredan los de Llama-3.1-8B-Instruct y los del dataset TOFU-para.
- Limitaciones de contexto e idioma: no declaradas; la model card no especifica ventana de contexto ni idiomas soportados.
- Restricciones de licencia: Llama 3.1 Community License; el uso comercial está sujeto a los términos de Meta (incluida la política de uso aceptable y, en su caso, la denominación "Built with Llama").
- Caveat metodológico: FADE es una distancia, no una dirección; un valor entre dos filas de referencia no implica que el modelo se sitúe entre esos modelos.
- La varianza entre semillas es pequeña en FADE (sd ≈ 2,7) pero el modelo solo representa una de tres ejecuciones; no debe generalizarse a partir de una única semilla.
- El repositorio no incluye variantes cuantizadas ni documentación de despliegue más allá de transformers y TGI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-unlearned-forget10-simnpo-seed2
- Modelo base (ajuste fino completo): https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed2
- Dataset TOFU-para: https://huggingface.co/datasets/sungjuncho/TOFU-para
- Colección TOFU-para (untraining vs unlearning): https://huggingface.co/collections/sungjuncho/tofu-para-untraining-vs-unlearning-6ae8f7a14b4af8316fe221b4
- Repositorio open-unlearning (implementación de SimNPO): https://github.com/locuslab/open-unlearning
- Licencia Llama 3.1: incluida en el repositorio como `LICENSE`
