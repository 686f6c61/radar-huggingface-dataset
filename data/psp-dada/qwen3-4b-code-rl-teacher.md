# psp-dada/Qwen3-4B-Code-RL-Teacher

## Resumen

Qwen3-4B-Code-RL-Teacher es un modelo especializado en generacion de codigo desarrollado por el autor psp-dada, derivado de Qwen/Qwen3-4B mediante aprendizaje por refuerzo con GRPO sobre el subconjunto de codigo del dataset Eurus-2-RL-Data. Su proposito no es servir como asistente general, sino actuar como "teacher" (profesor) dentro del framework de destilacion on-policy Uni-OPD, presentado en el articulo arXiv 2605.03677 y aceptado en ICLR 2027.

El modelo parte de la arquitectura Qwen3 de 4.000 millones de parametros (4.411.424.256 pesos segun los metadatos del Hub) y se entrena durante 300 pasos de RL para reforzar la correccion sintactica y funcional del codigo generado. Segun la model card, mejora el rendimiento del modelo base en HumanEval+ (de 77,4 a 85,2), MBPP+ (de 65,3 a 69,8) y LiveCodeBench v6 (de 17,7 a 26,6).

Es relevante en el contexto de la destilacion on-policy: Uni-OPD propone consolidar el conocimiento de varios profesores especializados (codigo, matematicas, multimodal) en un unico estudiante, y este checkpoint es uno de los profesores de dominio publicados con el codigo y los scripts de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de Qwen3 (no disponible mas detalle en la informacion proporcionada) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificados por el autor; pesos publicados en bf16, cuantizable a GGUF o AWQ/BITSANDBYTES con herramientas externas (no disponible en el repo) |
| Idiomas soportados | Ingles (segun metadatos de la model card); idiomas adicionales no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-4B, un transformer decoder-only denso de 4.411 millones de parametros. No se proporcionan en la informacion disponible detalles sobre atencion linear, decodificacion especulativa ni otras innovaciones internas de la arquitectura base.

El entrenamiento es un ajuste fino por refuerzo con GRPO (Group Relative Policy Optimization) sobre el subconjunto de codigo del dataset Eurus-2-RL-Data, durante 300 pasos. No se menciona si hubo fases previas de SFT, RLHF o DPO adicionales. El checkpoint se usa como profesor en Uni-OPD, un framework de destilacion on-policy que combina dos mecanismos: equilibrado de datos consciente de dificultad (offline) y de correccion (online) desde la perspectiva del estudiante, y calibracion de margenes guiada por recompensa de outcome desde la perspectiva del profesor. Uni-OPD se evalua en 5 dominios y 16 benchmarks, en escenarios de profesor unico, multi-profesor, destilacion strong-to-weak y cross-modal.

## Capacidades

- Generacion de texto y codigo en ingles, orientada a tareas de programacion (funciones, scripts, resolucion de problemas).
- Razonamiento de codigo reforzado mediante RL: el modelo se optimiza para producir soluciones correctas en benchmarks de evaluacion funcional (HumanEval+, MBPP+, LiveCodeBench).
- Conversacional: soporta plantilla de chat con `apply_chat_template`; la model card muestra la llamada con `enable_thinking=False` (etiquetas think deshabilitadas en el ejemplo).
- Uso como profesor de destilacion on-policy mediante servidor SGLang y el framework Uni-OPD.
- Soporte de tool calling, agentes, vision, audio o matematicas: no disponible en la informacion proporcionada.

## Casos de uso

- Profesor de destilacion para modelos de codigo: el caso principal. Se despliega como servidor SGLang (`--port 30001 --tp 1`) y se registra en `teacher_server_list.json` para que Uni-OPD genere supervision token a token sobre los rollouts del estudiante en tareas de programacion.
- Generacion asistida de codigo en Python: el modelo supera al base en HumanEval+ (85,2) y MBPP+, por lo que es adecuado para autocompletar o generar funciones a partir de descripciones en ingles.
- Evaluacion de soluciones de codigo en pipelines de investigacion en RL: al ser un checkpoint entrenado con GRPO sobre datos de codigo, sirve como linea base de "experto" para comparar estudiantes destilados antes y despues de la destilacion.
- Fine-tuning posterior sobre dominios de codigo especificos: con licencia Apache 2.0 y pesos safetensors, se puede continuar el entrenamiento o aplicar LoRA sobre un subconjunto de lenguajes o librerias.
- Prototipado local de asistentes de programacion: con 4.411 millones de parametros en bf16 y licencia permisiva, puede ejecutarse en GPUs de consumo para experimentos de generacion de codigo sin costes de API.
- Benchmarking interno de destilacion on-policy: al publicarse junto al codigo Uni-OPD y sus scripts, se puede reproducir la mejora en LiveCodeBench v6 (de 17,7 a 26,6) y validar implementaciones propias del framework.

## Benchmarks y rendimiento

| Modelo | HumanEval+ | MBPP+ | LiveCodeBench v6 | Media |
|---|---|---|---|---|
| Qwen3-4B (base) | 77,4 | 65,3 | 17,7 | 53,5 |
| Qwen3-4B-Code-RL-Teacher | 85,2 | 69,8 | 26,6 | 60,5 |

Datos extraidos de la model card del autor; no se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: alrededor de 9 GB de pesos (el repositorio ocupa 8,8 GB), mas overhead de activaciones y KV cache; con cuantizacion de 8 bits o 4 bits se reduce aproximadamente a 4-5 GB y 2,5-3 GB respectivamente (estimaciones, no publicadas por el autor).
- GPU recomendadas: una sola GPU con 16 GB o mas (RTX 4090, A100 40GB, H100) permite ejecutar el modelo sin cuantizar; una RTX 3090 o 4080 de 16-24 GB es suficiente para inferencia.
- Cabe en GPU de consumo: si, en tarjetas de 12-16 GB con cuantizacion y en tarjetas de 24 GB en bf16.
- Opciones de despliegue: SGLang es el recomendado por el autor para servir como profesor (`--tp 1`); transformers para inferencia rapida; compatibilidad con text-generation-inference y endpoints compatible segun los tags del Hub; llama.cpp/Ollama no estan mencionados por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ | MBPP+ | LiveCodeBench v6 | Licencia |
|---|---|---|---|---|---|---|
| Qwen3-4B (base) | 4,4B | no disponible | 77,4 | 65,3 | 17,7 | Apache 2.0 |
| Qwen3-4B-Code-RL-Teacher | 4,4B | no disponible | 85,2 | 69,8 | 26,6 | Apache 2.0 |
| Otros profesores de Uni-OPD (matematicas, multimodal) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa publicada es frente al modelo base Qwen3-4B; no hay datos de otros profesores de dominio del mismo framework en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse solo con el subconjunto de codigo de Eurus-2-RL-Data y en ingles, puede degradar capacidades generales del modelo base fuera del dominio de programacion.
- Riesgo de alucinacion: el entrenamiento RL optimiza correccion en benchmarks de codigo, pero puede producir APIs o funciones inexistentes en uso libre; requiere tests en produccion.
- Limitaciones de contexto o idioma: la longitud de contexto no se especifica en la model card; el idioma declarado es solo ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento (Eurus-2-RL-Data) y del framework Uni-OPD (Apache 2.0 segun el escudo del repositorio).
- Caveat de produccion: el modelo esta disenado como profesor de destilacion, no como asistente general; su uso recomendado es con SGLang y el pipeline Uni-OPD, y la documentacion de la model card no detalla configuracion de cuantizacion, contexto ni servidor en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/psp-dada/Qwen3-4B-Code-RL-Teacher
- Articulo arXiv: https://arxiv.org/pdf/2605.03677
- Discusion en HF Papers: https://huggingface.co/papers/2605.03677
- Repositorio GitHub: https://github.com/WenjinHou/Uni-OPD
- Coleccion de modelos Uni-OPD en HF: https://huggingface.co/collections/psp-dada/uni-opd
- Coleccion en ModelScope: https://www.modelscope.cn/collections/pspdada/Uni-OPD
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset: https://huggingface.co/datasets/Keven16/G-OPD-Training-Data
