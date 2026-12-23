# tahamajs/llava-qwen-0.5b-factorised-matrix-state-scienceqa

## Resumen

`tahamajs/llava-qwen-0.5b-factorised-matrix-state-scienceqa` es un checkpoint experimental de un modelo vision-lenguaje (VLM) de 0,5 mil millones de parametros derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`, publicado por el autor tahamajs dentro del proyecto NeuralOps. No es un modelo entrenado desde cero, sino el resultado de una "cirugia de atencion" (attention surgery) que sustituye la atencion cuadratica estandar de 18 de las 24 capas del decodificador Qwen2 por un operador de atencion lineal recurrente denominado `factorised_matrix_state`, basado en descomposicion SVD.

El objetivo del artefacto es demostrar que es posible comprimir y reestructurar los mecanismos de atencion de un VLM pequeno mediante destilacion de conocimiento offline, reduciendo el peso en disco de 1,66 GB a 187,03 MB (-89,0 %, 9,10x mas pequeno) y entrenando la variante en una unica RTX 3090 de 24 GB. El modelo se evalua sobre el subconjunto con imagenes de ScienceQA (validacion), donde obtiene una precision del 29,38 % y una perplejidad de 3,26.

Su relevancia es principalmente metodologica: sirve como referencia reproducible de tecnicas de compresion de atencion y destilacion en VLMs, no como un modelo listo para produccion. El rendimiento final es sustancialmente inferior al del modelo profesor (63,75 % de precision), por lo que debe tratarse como un artefacto de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: torre de vision SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con atencion lineal `factorised_matrix_state` en 18/24 capas |
| Parametros totales | 0,5 mil millones (modelo base LLaVA-Qwen-0.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16 safetensors) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 187,03 MB) mas tokenizer y configuracion en JSON |

## Arquitectura y entrenamiento

La arquitectura parte de `llava-hf/llava-interleave-qwen-0.5b-hf`: un codificador visual SigLIP congelado de 27 capas, un proyector multimodal MLP de dos capas y un decodificador Qwen2 de 24 capas con dimension oculta 1024, 16 cabezas de atencion y dimension de cabeza 64. Sobre esta base, NeuralOps aplica una cirugia selectiva: 18 de las 24 capas del decodificador sustituyen su atencion cuadratica por el operador `FactorisedMatrixState` (familia SVD), una atencion lineal recurrente con estado matricial factorizado, valida tanto en modo bidireccional como causal. Las 6 capas restantes, en los indices `[3, 7, 11, 15, 19, 23]`, se mantienen como "anclas cuadraticas" (patron `hybrid_3_1`). Permanecen congelados la torre de vision, el proyector, los MLP del decodificador y los embeddings; solo se guardan las 18 capas de auto-atencion modificadas y los layernorm del decodificador entrenados.

El entrenamiento se realizo mediante destilacion de conocimiento offline con la arquitectura de cache de representaciones de NeuralOps, sobre el dataset `derek-thomas/ScienceQA`. La telemetria declara 94 pasos de optimizacion (31 en la etapa 1 y 63 en la etapa 2), 120,1 s de duracion total, 16.214 MB de VRAM pico y 0 MB de VRAM de profesor en GPU gracias a la cache offline. No se indica el numero de tokens de entrenamiento ni si hubo RLHF o DPO; el proceso descrito es exclusivamente destilacion supervisada de representaciones.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`), orientada a respuesta a preguntas visuales.
- Razonamiento visual de tipo STEM sobre el dominio de ScienceQA (preguntas con figuras y opciones de respuesta).
- Conversacion multimodal en formato chat, con plantilla `chat_template.json` incluida.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: no se declara modo de razonamiento explicito, ni vision adicional, ni audio.

## Casos de uso

- Investigacion sobre compresion de atencion: el checkpoint permite reproducir la sustitucion de atencion cuadratica por atencion lineal factorizada en un VLM pequeno y medir el impacto en precision y perplejidad frente al modelo base, usando los 94 pasos de destilacion documentados como linea base.
- Validacion de destilacion offline en una sola GPU: con 16.214 MB de VRAM pico en una RTX 3090, sirve para probar pipelines de cache de representaciones que evitan cargar el profesor en GPU, util en entornos con recursos limitados.
- Estudio de arquitecturas hibridas: el patron `hybrid_3_1` con 6 anclas cuadraticas en `[3, 7, 11, 15, 19, 23]` permite analizar que capas toleran atencion lineal y cuales requieren atencion completa en un decodificador de 24 capas.
- Prototipado de VLM de bajo coste en disco: el artefacto de 187,03 MB (frente a 1,66 GB del base) facilita distribuir y cargar rapidamente un VLM en entornos de experimentacion o CI, siempre que no se requiera precision alta.
- Evaluacion comparativa en ScienceQA: el subconjunto con imagenes de validacion se puede usar como banco de pruebas para comparar variantes del zoo de atencion (SVD, lineal, recurrente) bajo el mismo protocolo.
- Docencia y demostracion de tecnicas de cirugia de pesos: el repositorio expone `surgical_manifest.json` y `training_metrics.json`, lo que permite ilustrar como se serializa un delta quirurgico y se audita su huella en disco.
- Generacion de respuestas visuales de baja exigencia: para preguntas simples sobre imagenes en ingles donde no se necesite alta exactitud, el modelo puede servir como linea base de comparacion frente a modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre ScienceQA, subconjunto con imagenes, split de validacion:

| Metrica | Profesor (base) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Precision (%) | 63,75 | 44,38 | 29,38 | -15,00 |
| Perplejidad | 2,45 | 121,12 | 3,26 | -117,86 |

La perplejidad final (3,26) es cercana a la del profesor (2,45), pero la precision cae 15 puntos respecto al estado previo a la destilacion y 34,37 puntos respecto al profesor. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 0,5 mil millones de parametros, por lo que en FP16 requeriria del orden de 1-2 GB de VRAM mas el coste de la torre de vision SigLIP y las activaciones de imagen.
- VRAM de entrenamiento documentada: 16.214 MB pico en una NVIDIA GeForce RTX 3090 (24 GB) durante la destilacion offline.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas deberia poder cargar el modelo base en FP16; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, segun el tamano del modelo base; no hay mediciones publicadas especificas para este checkpoint.
- Opciones de despliegue: la model card solo documenta la API `neuralops.hub.load_surgeried_model`. No se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el artefacto es un delta quirurgico que requiere el modelo base y la libreria `neuralops` para reconstruirse.
- Latencia y throughput: no disponibles. Solo se conoce el tiempo de entrenamiento (120,1 s para 94 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision ScienceQA (val, con imagenes) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-factorised-matrix-state-scienceqa` | 0,5 B | no disponible | 29,38 % (declarado, no verificado) | MIT | Hugging Face, 48 descargas |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | 0,5 B | no disponible | 63,75 % (segun la model card del derivado) | no disponible en la informacion | Hugging Face |
| Otros VLM de 0,5 B de la familia LLaVA | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas relevante es frente al modelo base: el derivado pierde 34,37 puntos de precision a cambio de un artefacto 9,10x mas pequeno en disco.

## Limitaciones y advertencias

- Precision baja: 29,38 % en ScienceQA con imagenes, 34,37 puntos por debajo del profesor y 15 puntos por debajo del estado pre-destilacion. No es apto para tareas donde se exija exactitud.
- El checkpoint es un delta quirurgico: `attention_weights.safetensors` contiene solo las 18 capas de atencion modificadas y los layernorm entrenados; requiere el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` y la libreria `neuralops` para funcionar.
- Riesgo de alucinacion: no evaluado; dado el bajo rendimiento en el dominio de evaluacion, se espera una tasa alta de respuestas incorrectas en preguntas visuales fuera de ScienceQA.
- Idioma: solo ingles; no hay soporte declarado de castellano ni de otros idiomas.
- Longitud de contexto: no documentada, por lo que no se puede garantizar el manejo de conversaciones largas ni de imagenes de alta resolucion.
- Licencia MIT: permite uso comercial, pero el modelo base y la torre SigLIP pueden tener condiciones adicionales no detalladas en la informacion proporcionada; conviene revisar la licencia del modelo base antes de un uso comercial.
- Entrenamiento muy corto: 94 pasos y 120,1 s en una sola RTX 3090; no hay evidencia de convergencia ni de generalizacion fuera del subconjunto de validacion.
- Estado del proyecto: 48 descargas y 0 likes en el momento de la consulta; es un artefacto de investigacion, no un modelo mantenido para produccion.
- Los resultados de benchmarks estan marcados como no verificados (`verified: false`) en el model-index.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-factorised-matrix-state-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps (MIT): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion del operador `factorised_matrix_state`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/factorised_matrix_state.py
- Dataset ScienceQA (derek-thomas): https://huggingface.co/datasets/derek-thomas/ScienceQA
