# vukien2301/Qwen2.5-7B-Instruct-twinpath-7b1b-merge-teacher_pos

## Resumen

`Qwen2.5-7B-Instruct-twinpath-7b1b-merge-teacher_pos` es un adaptador LoRA de rango 64 publicado por el usuario `vukien2301` sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`. Forma parte de un experimento de destilacion de conocimiento entre tokenizadores distintos ("cross-tokenizer knowledge distillation") denominado TwinPath, en el que un profesor de 7B (Qwen2.5-7B-Instruct) guia a un estudiante de 1B (Llama-3.2-1B, a traves de `vukien2301/llama-3.2-1b-deita-sft-student`). Concretamente, este checkpoint corresponde al profesor en la fase `teacher_pos`, es decir, el profesor tras optimizacion de preferencias (DPO) sobre prompts extraidos de `HuggingFaceH4/ultrafeedback_binarized`.

El interes de este checkpoint es metodologico: documenta el estado intermedio del profesor en un pipeline de destilacion con emparejamiento de rutas (TwinPath) y permite reproducir el experimento `7b1b-merge` (semilla 0). No es un modelo generalista listo para produccion por si solo, sino un artefacto de investigacion que debe cargarse sobre el modelo base con PEFT. El repositorio ocupa 0,7 GB, coherente con un adaptador LoRA de rango 64 en bfloat16 y no con pesos completos.

Al estar construido sobre Qwen2.5-7B-Instruct, hereda la arquitectura y las capacidades del modelo original, aunque el ajuste concreto de este adaptador esta orientado a la optimizacion de preferencias dentro del marco de destilacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B-Instruct) con adaptador LoRA de rango 64 acoplado |
| Parametros totales | 7B en el modelo base; el adaptador LoRA anade una fraccion no especificada (repo de 0,7 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | Sujeta a la licencia de `Qwen/Qwen2.5-7B-Instruct`; licencia propia no especificada |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Modelo base | Qwen/Qwen2.5-7B-Instruct (revision `a09a35458c702b33eeacc393d103063234e8bc28`) |
| Dataset de preferencias | HuggingFaceH4/ultrafeedback_binarized |
| Run / semilla | `7b1b-merge`, semilla 0 |
| Fase | `teacher_pos` (profesor tras DPO) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-7B-Instruct, un transformer decoder-only de 7B parametros. Sobre el se monta un adaptador LoRA de rango 64 mediante PEFT, entrenado como parte de un proceso TwinPath que acopla un profesor Qwen2.5-7B-Instruct con un estudiante Llama-3.2-1B (`vukien2301/llama-3.2-1b-deita-sft-student`, revision `5900e0a4fa80`). El pipeline es de destilacion de conocimiento entre tokenizadores diferentes (cross-tokenizer) combinada con optimizacion de preferencias; este checkpoint en particular representa la posicion del profesor (`teacher_pos`) tras DPO dentro de la ejecucion `7b1b-merge`.

Los prompts de preferencia proceden de `HuggingFaceH4/ultrafeedback_binarized`. El repositorio incluye un archivo `training.json` con los hiperparametros y la perdida registrada en cada actualizacion, pero esos valores no se detallan en la informacion disponible. No consta el numero de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas adicionales como RLHF, DPO iterativo o decodificacion especulativa; la etiqueta `preference-optimization` sugiere un objetivo tipo DPO/ORPO, pero el algoritmo exacto no se especifica.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen2.5-7B-Instruct.
- Generacion de codigo y resolucion de problemas matematicos, disponibles en el modelo base.
- Capacidad multilingue del modelo base (idiomas concretos no detallados en la ficha del adaptador).
- Soporte de tool calling y function calling, segun las capacidades del modelo base.
- Uso en modo agente y razonamiento multi-paso, segun el modelo base.
- Funcion especifica dentro del marco TwinPath: servir de profesor en la fase de optimizacion de preferencias para destilar senal hacia un estudiante Llama-3.2-1B.
- Almacenamiento de trazas de entrenamiento en `training.json` para auditoria de la perdida por actualizacion.
- No se documentan capacidades de vision, audio ni modo "thinking" especifico en la informacion proporcionada.

## Casos de uso

- Reproducibilidad de investigacion: cargar el adaptador sobre Qwen2.5-7B-Instruct en la revision indicada para replicar el experimento `7b1b-merge` (semilla 0) y analizar la trayectoria de la perdida en `training.json`.
- Estudio de destilacion cross-tokenizer: usar `teacher_pos` como referencia de la politica del profesor tras DPO para comparar frente a `teacher_dpo` y medir el efecto de la optimizacion de preferencias en la senal destilada.
- Analisis de alineacion con preferencias: evaluar como influye el dataset `ultrafeedback_binarized` en las respuestas de un modelo de 7B cuando se entrena via LoRA de rango 64.
- Evaluacion de adaptadores PEFT: validar que el adaptador se integra correctamente con `PeftModel.from_pretrained` y que el modelo resultante mantiene las capacidades del base.
- Investigacion sobre transferencia entre familias de modelos: analizar como se transfiere informacion desde Qwen2.5-7B hacia Llama-3.2-1B en un pipeline TwinPath con emparejamiento de rutas.
- Base para experimentos comparativos: servir de punto de partida para estudios que comparen destilacion con y sin fase de preferencias, manteniendo controlada la semilla y el dataset.
- Uso como referencia en benchmarks internos de destilacion: medir el rendimiento del estudiante frente al profesor en tareas de generacion antes y despues de esta etapa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el modelo base completo en bfloat16: entorno a 15 GB (7B parametros x 2 bytes) mas activaciones y KV cache, que dependen de la longitud de contexto.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 8-9 GB; en 4 bits: aproximadamente 5-6 GB, aunque las cuantizaciones concretas no se listan en la informacion proporcionada.
- GPU recomendadas para bfloat16: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para inferencia con contexto moderado.
- Cabida en GPU de consumo: si, en RTX 4090 24 GB en bfloat16 con contexto contenido, y en GPUs de 12-16 GB con cuantizacion de 4 u 8 bits.
- Opciones de despliegue: inferencia via transformers y peft para cargar el adaptador; el modelo fusionado podria servirse con vLLM, TGI, llama.cpp u Ollama, aunque no se proporcionan recetas concretas ni configuraciones.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| `vukien2301/Qwen2.5-7B-Instruct-twinpath-7b1b-merge-teacher_pos` | 7B (base) + LoRA rango 64 | No disponible | safetensors (PEFT) | Sujeta a la licencia de Qwen2.5-7B-Instruct | Checkpoint intermedio de investigacion; requiere el modelo base |
| `Qwen/Qwen2.5-7B-Instruct` | 7B | No disponible en la informacion | safetensors | Licencia Qwen2.5 | Modelo base instructivo sin adaptador; referencia directa |
| `vukien2301/llama-3.2-1b-deita-sft-student` | 1B (Llama-3.2-1B) | No disponible | No disponible | No disponible | Estudiante en el mismo run TwinPath; mucho menor tamano |
| Adaptadores PEFT por defecto para Qwen2.5 | 7B (base) | No disponible | safetensors (PEFT) | Sujeta al base | Alternativa generica; no documenta optimizacion de preferencias ni destilacion |

La informacion disponible no permite una comparativa cuantitativa fiable; no hay benchmarks publicados ni datos de rendimiento de los modelos comparados en esta ficha.

## Limitaciones y advertencias

- Es un adaptador PEFT, no un modelo autocontenido: sin cargar `Qwen/Qwen2.5-7B-Instruct` en la revision exacta `a09a35458c702b33eeacc393d103063234e8bc28`, el adaptador no es utilizable.
- Checkpoint intermedio (`teacher_pos`) de un pipeline de investigacion con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion externa ni de calidad en produccion.
- No se especifican hiperparametros, numero de pasos, composicion detallada del dataset ni datos de benchmarks; la trazabilidad del entrenamiento se limita a `training.json`.
- Licencia: no se declara una licencia propia; el uso queda sujeto a la licencia de Qwen2.5-7B-Instruct, que debe verificarse antes de cualquier uso comercial.
- Idiomas soportados y contexto efectivo no estan documentados en la ficha; no deben asumirse valores concretos.
- Riesgo de alucinacion y sesgos propios del modelo base y del dataset `ultrafeedback_binarized`, no evaluados en esta ficha.
- El objetivo de entrenamiento esta orientado a optimizacion de preferencias dentro de la destilacion; su efecto sobre tareas generales no esta cuantificado.
- Al tratarse de un adaptador LoRA de rango 64, las capacidades efectivas pueden diferir de las del modelo base original; conviene evaluar antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/vukien2301/Qwen2.5-7B-Instruct-twinpath-7b1b-merge-teacher_pos
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Modelo estudiante: https://huggingface.co/vukien2301/llama-3.2-1b-deita-sft-student
- Dataset de preferencias: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Libreria PEFT: https://huggingface.co/docs/peft
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
