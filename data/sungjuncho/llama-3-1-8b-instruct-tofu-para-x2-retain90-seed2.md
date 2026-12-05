# sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-seed2

## Resumen

Este modelo es un ajuste fino completo (full finetune) de `meta-llama/Llama-3.1-8B-Instruct` realizado por el usuario sungjuncho como parte de la colección TOFU-para, un trabajo de investigación sobre *machine unlearning* (desaprendizaje automático). El objetivo no es ofrecer un asistente conversacional de propósito general, sino servir como modelo de referencia en experimentos que distinguen entre *untraining* (eliminar las muestras concretas que vio un método de desaprendizaje) y *unlearning* (eliminar el conocimiento subyacente, que el modelo aprendió también en otras formulaciones).

En concreto, este checkpoint es el llamado "perfect unlearner": se entrenó únicamente sobre el split `retain90` de TOFU más dos versiones parafraseadas del mismo, de modo que nunca vio los autores del `forget10`. Por tanto, representa cómo se comporta un modelo que jamás aprendió esos hechos, y se usa como referencia contra la que medir la calidad del olvido (forget quality) de otros modelos. Emplea la arquitectura transformer densa estándar de Llama 3.1 con 8.030 millones de parámetros y licencia Llama 3.1 Community License.

Su relevancia es metodológica: proporciona puntos de anclaje cuantitativos (métricas FADE) para evaluar si un método de desaprendizaje realmente elimina conocimiento o solo borra las formulaciones exactas vistas durante el entrenamiento. No está pensado para despliegue en producción como asistente.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1), decoder-only, con plantilla de chat de Llama 3.1 |
| Parametros totales | 8.030.261.248 (8,03 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 soporta 128k tokens, pero la model card no lo confirma para este checkpoint) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el repo contiene pesos safetensors (bfloat16 segun el ejemplo de uso) |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura estándar de Llama 3.1 8B Instruct: transformer decoder-only denso con atención por grupos (GQA), RoPE y la plantilla de chat oficial de Meta. No introduce modificaciones arquitectónicas; el interés está en el régimen de entrenamiento.

El ajuste fino se realizó con el código `src/train.py` de [open-unlearning](https://github.com/locuslab/open-unlearning), con la configuración exacta en `train_config/`. Los datos de entrenamiento fueron `retain90` + `retain90_para1` + `retain90_para2`, un total de 10.800 filas. Se entrenó durante 5 épocas, con learning rate 1e-5, batch efectivo de 32, weight decay 0.01 y semilla 2 (la semilla solo altera el orden de los datos). El dataset `sungjuncho/TOFU-para` es TOFU con erratas en nombres corregidas y cinco versiones parafraseadas verificadas de cada par QA. Los autores del `forget10` nunca se vieron durante el entrenamiento, lo que convierte a este checkpoint en la referencia de "modelo que nunca aprendió esos hechos".

## Capacidades

- Generación de texto conversacional heredada del modelo base Llama 3.1 8B Instruct, con plantilla de chat oficial.
- Sirve como modelo de referencia para medir *forget quality* en experimentos de desaprendizaje sobre TOFU.
- Proporciona puntos de anclaje FADE para las tareas de *untraining* y *unlearning* (ver tabla de la model card).
- Capacidades del modelo base (tool calling, multilingüismo, razonamiento) no verificadas ni documentadas específicamente para este checkpoint.
- No se documentan modos especiales (thinking, visión, audio) ni soporte explícito de agentes en la información disponible.

## Casos de uso

- Evaluación de métodos de desaprendizaje: usar este checkpoint como "perfect unlearner" contra el que comparar la distancia FADE de modelos sometidos a un método de unlearning, para determinar si eliminan el conocimiento subyacente o solo las muestras vistas.
- Investigación en privacidad de modelos: cuantificar cuánto conocimiento de autores concretos retiene un modelo tras un proceso de olvido, comparando sus respuestas con las de este modelo que nunca los vio.
- Reproducibilidad de experimentos TOFU: al publicarse la configuración exacta en `train_config/` y el código de open-unlearning, permite replicar el entrenamiento y validar resultados de terceros.
- Análisis de la distinción untraining/unlearning: servir como control en estudios que separan el borrado de muestras concretas del borrado de conocimiento generalizable a paráfrasis.
- Estudio de robustez ante paráfrasis: las versiones `para1`/`para2` del dataset permiten medir si un modelo olvida una formulación pero responde correctamente a reformulaciones equivalentes.
- Base para experimentos académicos de unlearning: punto de partida o comparador en publicaciones que evalúen forget quality y model utility con métricas FADE sobre TOFU.
- Auditoría de modelos de referencia: verificar que un modelo "ideal" no ha visto los datos de olvido, comprobando su comportamiento en las tareas FADE documentadas.

## Benchmarks y rendimiento

La model card proporciona resultados de la métrica FADE (distancia, no dirección) sobre las tareas de untraining y unlearning, comparando los modelos ideales con el modelo sin desaprendizaje:

| Modelo | FADE, untraining | FADE, unlearning |
|---|---|---|
| Perfect untrainer (`x2-retain90-forget10para`, otra semilla) | 21,4 ± 0,3 (ruido de semilla) | 136,7 ± 0,4 (104 / 151 / 155) |
| Perfect unlearner (`x2-retain90`, otra semilla) | 104,2 ± 0,3 | 29,8 ± 0,3 (29 / 30 / 30) (ruido de semilla) |
| Sin desaprendizaje (`x2-full`, modelo de partida, semillas 0-2) | 81,6 ± 0,7 | 156,3 ± 0,2 (157 / 154 / 158) |

Los valores ideales se calculan como media ± desviación estándar sobre los modelos de referencia reentrenados con semillas 0, 1 y 2. En la columna de unlearning se muestran el valor global y los valores de las filas original, para1 y para2 del forget10. El "ruido de semilla" es el FADE por pares entre semillas del propio modelo de referencia de la tarea, es decir, el valor mínimo alcanzable. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16 GB solo para pesos, más overhead de activaciones y caché KV; el repositorio ocupa 16,1 GB en safetensors.
- GPU recomendadas: A100 40/80 GB, H100, L40S o similares para bfloat16 sin cuantizar; RTX 4090 (24 GB) puede alojar los pesos en bf16 con margen limitado.
- En GPU de consumo: cabe en RTX 4090 y en tarjetas de 24 GB; para 16 GB o menos sería necesaria cuantización (no documentada en el repo, pero compatible con herramientas estándar de Llama 3.1).
- Opciones de despliegue: `transformers` (ejemplo oficial en la model card), text-generation-inference (tag `text-generation-inference`), y herramientas compatibles con Llama 3.1 como vLLM, llama.cpp u Ollama previa conversión de pesos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rol en el experimento | Licencia |
|---|---|---|---|---|
| Este modelo (`x2-retain90`, seed 2) | 8,03 B | no disponible | Perfect unlearner (referencia de olvido) | llama3.1 |
| `x2-retain90-forget10para` (perfect untrainer) | 8,03 B (misma base) | no disponible | Perfect untrainer (referencia de untraining) | llama3.1 |
| `x2-full` (modelo de partida) | 8,03 B (misma base) | no disponible | Sin desaprendizaje (baseline) | llama3.1 |
| `meta-llama/Llama-3.1-8B-Instruct` | 8,03 B | 128k (según Meta) | Modelo base original | llama3.1 |

Los tres primeros son variantes del mismo pipeline TOFU-para y comparten arquitectura y tamaño; se diferencian en los datos de entrenamiento y en su papel como referencias ideales. La comparación con el modelo base original es la más directa en términos de capacidad general.

## Limitaciones y advertencias

- No es un asistente de propósito general: es un artefacto de investigación para evaluación de desaprendizaje; su calidad conversacional puede diferir del Llama 3.1 Instruct original.
- Riesgo de alucinación no evaluado en la información disponible; el ajuste fino sobre un dataset sintético de QA puede alterar el comportamiento del modelo base.
- Sesgos conocidos no documentados; hereda los del modelo base Llama 3.1 Instruct, no auditados aquí.
- Idiomas soportados no especificados; el entrenamiento se realizó sobre TOFU, presumiblemente en inglés, lo que puede degradar el rendimiento multilingüe del base.
- Restricciones de licencia: Llama 3.1 Community License, con las condiciones de uso comercial y atribución de Meta; revisar el archivo `LICENSE` del repositorio antes de cualquier uso.
- La métrica FADE es una distancia, no una dirección: un valor intermedio entre dos filas de la tabla no implica que el modelo esté "entre" esos modelos.
- El checkpoint corresponde a la semilla 2; los resultados pueden variar ligeramente con otras semillas (ruido de semilla documentado en ±0,3-0,7 según la tarea).
- Uso en producción no recomendado sin una evaluación específica del dominio y de las capacidades heredadas del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-seed2
- Colección TOFU-para: https://huggingface.co/collections/sungjuncho/tofu-para-untraining-vs-unlearning-6ae8f7a14b4af8316fe221b4
- Dataset TOFU-para: https://huggingface.co/datasets/sungjuncho/TOFU-para
- Código open-unlearning: https://github.com/locuslab/open-unlearning
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
