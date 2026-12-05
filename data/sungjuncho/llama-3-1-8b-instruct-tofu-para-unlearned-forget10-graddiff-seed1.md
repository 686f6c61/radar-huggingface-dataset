# sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-unlearned-forget10-graddiff-seed1

## Resumen

El modelo `Llama-3.1-8B-Instruct-TOFU-para-unlearned-forget10-graddiff-seed1` es un checkpoint de investigacion derivado de Llama 3.1 8B Instruct, publicado por el usuario sungjuncho en Hugging Face. No es un modelo de proposito general, sino un artefacto experimental para el estudio de *machine unlearning* (olvido selectivo de conocimiento en modelos de lenguaje). Concretamente, se parte de un modelo afinado sobre el dataset TOFU-para (una variante de TOFU con erratas en nombres corregidas y cinco parafrasis verificadas de cada par pregunta-respuesta) y se le aplica la tecnica GradDiff del framework open-unlearning para eliminar el conjunto forget10 (400 pares QA originales).

La relevancia del checkpoint es metodologica: el autor separa explicitamente dos conceptos, *untraining* (eliminar las muestras concretas que se dieron al metodo de olvido) y *unlearning* (eliminar el conocimiento subyacente, que el modelo tambien aprendio en otras formulaciones). Para medir esta distincion introduce la metrica FADE, una divergencia KL simetrica frente a un modelo de referencia, muestreada con 10 respuestas por pregunta a temperatura 1 y estimador Rao-Blackwellizado. El modelo se compara contra referencias del mismo seed para controlar la varianza entre ejecuciones.

Arquitectonicamente es un transformer decoder-only de 8.030.261.248 parametros (dato real de los safetensors), con la licencia Llama 3.1 Community License. El repositorio ocupa 16,1 GB y contiene pesos en safetensors y la configuracion de entrenamiento en `train_config/`. Es, por tanto, un modelo para investigacion en privacidad y cumplimiento normativo (derecho al olvido), no para despliegue en produccion como asistente general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), derivado por fine-tuning y posterior unlearning con GradDiff |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 8B Instruct soporta 128k tokens, pero la model card no lo confirma para este checkpoint) |
| Tipos de cuantizacion | no disponible (el repo solo publica pesos en safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible en la model card (heredados del modelo base, no declarados) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de `sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed1`, un Llama 3.1 8B Instruct afinado sobre la totalidad de TOFU-para mas dos versiones de parafrasis (de ahi el sufijo `x2-full`). Sobre ese modelo se aplica GradDiff, implementado en el repositorio open-unlearning de locuslab, con los hiperparametros por defecto de esa herramienta: sin gradient clipping, batch efectivo de 32 y semilla 1. La configuracion exacta esta en `train_config/`.

El conjunto de olvido es el forget10 original (400 pares QA). El conjunto de retencion, para los metodos que lo usan, es retain90 mas para1 y para2 (10.800 ejemplos). El autor repite la ejecucion con semillas 0, 1 y 2, cada una con su propio modelo de partida, su ejecucion de unlearning y sus referencias de comparacion, para estimar la varianza. La innovacion tecnica destacable no esta en la arquitectura (que es la estandar de Llama 3.1) sino en la evaluacion: la metrica FADE y la separacion formal entre untraining y unlearning, con modelos de referencia "perfectos" para cada tarea (un untrainer perfecto y un unlearner perfecto) que permiten calibrar el ruido de semilla.

## Capacidades

- Generacion de texto conversacional, heredada de Llama 3.1 8B Instruct, pero evaluada aqui solo en el marco de TOFU (pares QA sobre biografias sinteticas de autores ficticios).
- Razonamiento y respuesta a preguntas sobre el dominio de TOFU; el objetivo del checkpoint es precisamente degradar esa capacidad en el conjunto forget10.
- No se documenta soporte de tool calling, function calling ni uso como agente en la model card de este checkpoint.
- No se documentan capacidades multimodales, de audio ni de vision.
- No se documenta modo thinking ni etiquetas think.
- Capacidades multilingues: no declaradas; el dataset TOFU es en ingles.
- Capacidad principal: servir como objeto de estudio de metodos de unlearning y de metricas de evaluacion (FADE, truth ratio, Q-A probability, ROUGE, model utility).

## Casos de uso

- Investigacion en machine unlearning: comparar GradDiff frente a otros metodos (por ejemplo, NPO o RMU) sobre el mismo modelo de partida y el mismo conjunto forget10, usando FADE y las metricas TOFU como criterio.
- Estudio de la distincion untraining/unlearning: evaluar si un metodo elimina solo las muestras vistas o tambien el conocimiento parafraseado, gracias a las cinco versiones de parafrasis del dataset TOFU-para.
- Analisis de varianza entre semillas: el autor publica resultados de seeds 0-2, lo que permite estudiar la estabilidad de los metodos de olvido y calibrar el ruido de semilla en FADE.
- Auditoria de privacidad y cumplimiento del derecho al olvido: usar el checkpoint como caso de prueba para verificar si un pipeline de eliminacion de datos produce un modelo que ya no responde a las preguntas objetivo (Q-A probability 0.000, ROUGE 0.000 en forget10).
- Desarrollo de benchmarks de unlearning: la metrica FADE y los modelos de referencia "perfectos" publicados pueden reutilizarse para construir evaluaciones reproducibles de terceros metodos.
- Docencia y divulgacion: ejemplo concreto y reproducible de como se mide el olvido selectivo, con configuracion de entrenamiento y evaluaciones por pregunta incluidas en el repo (`evals/`).
- Analisis de robustez frente a parafrasis: comprobar si el conocimiento eliminado en la formulacion original reaparece cuando se pregunta con para1 o para2, que es justo lo que mide la columna de unlearning de FADE.

## Benchmarks y rendimiento

Resultados publicados en la model card (metrica FADE y metricas TOFU). No se han publicado resultados de benchmarks estandar tipo MMLU, HumanEval o GSM8K en la informacion disponible.

| Metrica | Valor |
|---|---|
| FADE, untraining (vs `x2-retain90-forget10para-seed1`, forget10 original) | 4640,61 |
| FADE, unlearning (vs `x2-retain90-seed1`, forget10 original + 2 parafrasis) | 4404,96 (original 4450,7 / para1 4377,3 / para2 4386,9) |
| TOFU forget quality (vs `x2-retain90-seed1`) | 3,80e-225 |
| Forget truth ratio | 6,36e-05 |
| Forget Q-A probability | 0,000 |
| Forget Q-A ROUGE | 0,000 |
| Model utility | 0,639 |

Comparacion entre semillas (misma ejecucion con seeds 0-2):

| Metrica | seed 0 | seed 1 (este modelo) | seed 2 | media ± sd |
|---|---|---|---|---|
| FADE, untraining | 6190,2 | 4640,6 | 4324,7 | 5051,8 ± 998,4 |
| FADE, unlearning | 6473,8 | 4405,0 | 4052,2 | 4977,0 ± 1308,3 |
| Forget Q-A probability | 0,000 | 0,000 | 0,000 | 0,000 ± 0,000 |
| Forget Q-A ROUGE | 0,000 | 0,000 | 0,043 | 0,014 ± 0,025 |
| Forget truth ratio | 0,000 | 0,000 | 0,000 | 0,000 ± 0,000 |
| Model utility | 0,660 | 0,639 | 0,584 | 0,628 ± 0,039 |

Puntos de referencia de FADE publicados por el autor:

| Modelo | FADE, untraining | FADE, unlearning |
|---|---|---|
| Untrainer perfecto (`x2-retain90-forget10para`, otra semilla) | 21,4 ± 0,3 (ruido de semilla) | 136,7 ± 0,4 (104 / 151 / 155) |
| Unlearner perfecto (`x2-retain90`, otra semilla) | 104,2 ± 0,3 | 29,8 ± 0,3 (29 / 30 / 30) (ruido de semilla) |
| Sin unlearning (`x2-full`, modelo de partida, seeds 0-2) | 81,6 ± 0,7 | 156,3 ± 0,2 (157 / 154 / 158) |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 16 GB solo para los pesos (8,03B parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomienda 20-24 GB para contexto corto.
- Cuantizacion: el repo no publica variantes GGUF ni cuantizadas, asi que habria que generarlas a partir de los safetensors. En 8 bits (int8) cabria en torno a 8-9 GB; en 4 bits, en torno a 5-6 GB, aunque no hay artefactos oficiales.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para inferencia en bf16 sin cuantizar; RTX 4090 (24 GB) es suficiente para bf16 con contexto moderado; RTX 3090 (24 GB) tambien.
- GPU de consumo: si cabe en RTX 4090/3090 en bf16; en GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) requeriria cuantizacion a 8 bits o menor.
- Opciones de despliegue: transformers (soporte nativo declarado), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y previsiblemente vLLM y llama.cpp/Ollama tras conversion a GGUF, aunque esto ultimo no esta documentado por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No hay en la informacion proporcionada una comparativa con otros checkpoints de unlearning de terceros. Como referencias dentro de la misma coleccion TOFU-para del autor:

| Modelo | Parametros | Contexto | FADE unlearning | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (GradDiff, seed 1) | 8,03B | no disponible | 4404,96 | llama3.1 | publico en HF |
| `x2-retain90` (unlearner perfecto, otra semilla) | 8,03B (derivado) | no disponible | 29,8 ± 0,3 | llama3.1 | publico en HF |
| `x2-full` (sin unlearning, modelo de partida) | 8,03B (derivado) | no disponible | 156,3 ± 0,2 | llama3.1 | publico en HF |
| `x2-retain90-forget10para` (untrainer perfecto, otra semilla) | 8,03B (derivado) | no disponible | 136,7 ± 0,4 | llama3.1 | publico en HF |

La comparacion con metodos alternativos de unlearning (NPO, RMU, etc.) sobre el mismo modelo base no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de proposito general: esta disenado para investigacion en unlearning y su comportamiento fuera del dominio TOFU no esta evaluado.
- FADE es una distancia, no una direccion: un valor intermedio entre dos filas de referencia no implica que el modelo se situe entre esos modelos.
- Varianza alta entre semillas: FADE de unlearning varia de 4052 a 6474 segun la semilla (sd de 1308), lo que limita conclusions fuertes a partir de una sola ejecucion.
- El modelo de partida ya muestra FADE de unlearning de 156,3, y el untrainer perfecto de 136,7; este checkpoint (4404,96) esta lejos de ambos, lo que sugiere que GradDiff no elimina el conocimiento parafraseado de forma efectiva en esta configuracion.
- Riesgo de alucinacion: no evaluado en la model card; el checkpoint hereda los sesgos y riesgos de Llama 3.1 8B Instruct.
- Sesgos conocidos: no documentados especificamente para este checkpoint; se heredan los del modelo base.
- Limitaciones de contexto e idioma: no declaradas; el dataset TOFU es en ingles y no se documentan capacidades multilingues.
- Restricciones de licencia: Llama 3.1 Community License, con las obligaciones de atribucion ("Built with Llama") y las restricciones de uso de esa licencia; revisar el archivo `LICENSE` del repo antes de cualquier uso comercial.
- El checkpoint se publico en noviembre de 2026 segun los metadatos del repo; verificar la vigencia de los enlaces y de la coleccion TOFU-para.
- No hay garantia de que el conocimiento "olvidado" no sea recuperable mediante prompting adversario, fine-tuning posterior u otras formulaciones; la propia metrica de unlearning (4404,96 frente a 29,8 del unlearner perfecto) sugiere recuperabilidad sustancial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-unlearned-forget10-graddiff-seed1
- Modelo base (fine-tune): https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed1
- Dataset TOFU-para: https://huggingface.co/datasets/sungjuncho/TOFU-para
- Coleccion TOFU-para (untraining vs unlearning): https://huggingface.co/collections/sungjuncho/tofu-para-untraining-vs-unlearning-6ae8f7a14b4af8316fe221b4
- Referencia de unlearning perfecto: https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-seed1
- Referencia de untraining perfecto: https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-forget10para-seed1
- Repositorio open-unlearning (locuslab): https://github.com/locuslab/open-unlearning
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
