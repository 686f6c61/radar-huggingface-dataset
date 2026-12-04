# nyamkhuu/gemma4-e4b-mle-grep-lora64-final

## Resumen

El modelo `nyamkhuu/gemma4-e4b-mle-grep-lora64-final` es un adaptador LoRA de PEFT entrenado sobre el modelo base `google/gemma-4-E4B-it`. Lo desarrolla el usuario nyamkhuu y su proposito no es la generacion de texto general, sino una tarea muy concreta: la localizacion de codigo en repositorios mediante busqueda multi-turno paralela (estilo `grep` a nivel de modelo), con estimacion de confianza calibrada y capacidad de abstenerse cuando no encuentra evidencia suficiente.

El adaptador se ha entrenado con tecnicas de aprendizaje por refuerzo (DAPO y GRPO) sobre el dataset `nyamkhuu/MLE-grep`, en un pipeline de dos etapas: una primera fase de puente (Stage 2a OPDVR) y una segunda fase de RL puro con calibracion (Stage 2b, 80 pasos). Solo se ajustan las proyecciones del transformer (`q/k/v/o/gate/up/down_proj`), dejando completamente congeladas las torres de vision y audio del modelo base.

Es relevante para quienes trabajan en agentes de codigo que necesitan localizar archivos y lineas relevantes dentro de repositorios grandes sin alucinar. Su enfoque en calibracion (Brier score) y absteccion lo hace especialmente interesante para pipelines de retrieval aumentado sobre bases de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Gemma-4-E4B-it |
| Parametros totales | no disponible (adaptador LoRA de 0.6 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA con rango 64 y alpha 128 aplicado sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` del modelo `google/gemma-4-E4B-it`. Las torres de vision y audio del modelo base quedan 100% congeladas, por lo que el entrenamiento es exclusivamente de lenguaje (LM-only). El objetivo es la localizacion de codigo multi-turno y en paralelo dentro de repositorios, con confianza calibrada y capacidad de absteccion.

El entrenamiento sigue un esquema de dos etapas: una primera fase puente (Stage 2a OPDVR) y una segunda fase de RL puro con DAPO y GRPO combinado con RLCR calibrado, ejecutada durante 80 pasos. El dataset de entrenamiento es `nyamkhuu/MLE-grep`. La validacion se realiza sobre `val_stage2b_calibrated` con n=88 y un maximo de 6 turnos, midiendo recompensa de respuesta, F1 de archivo, precision de archivo, F1 de span, F1 de linea, lectura de ground truth, falsos positivos de archivos, archivos no leidos, Brier score, llamadas por turno y tasa de absteccion sobre casos sin respuesta.

## Capacidades

- Localizacion de codigo en repositorios: identifica archivos, spans y lineas relevantes para una consulta.
- Busqueda multi-turno y paralela: emite multiples llamadas por turno (2.42 de media en el paso final) para explorar el repositorio.
- Calibracion de confianza: produce estimaciones de probabilidad con Brier score de 0.1776 en validacion.
- Absteccion: es capaz de no responder cuando no hay evidencia suficiente (62.5% de absteccion en casos sin respuesta en el paso final, con 0.00 archivos no leidos en esos casos).
- Razonamiento de agente multi-paso: gestiona hasta 6 turnos de interaccion.
- Capacidades del modelo base Gemma-4-E4B-it (generacion de texto, vision, audio) teoricamente heredadas, aunque las torres correspondientes no se han ajustado.
- Soporte de tool calling: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso

- Localizacion de bugs en repositorios grandes: dado un informe de error o una descripcion de fallo, el adaptador explora el arbol de archivos y devuelve los ficheros y lineas candidatas, con una confianza calibrada que permite priorizar la revision manual.
- Asistentes de PR review: integrado en un pipeline de CI, puede senalar que archivos y lineas tocar un cambio antes de que un revisor humano lo abra, reduciendo el tiempo de triaje.
- Generacion de contexto para RAG sobre codigo: en lugar de trocear el repositorio a ciegas, el modelo selecciona los spans relevantes para una consulta, alimentando despues a un LLM mayor con contexto preciso.
- Navegacion de codebases desconocidas: un desarrollador nuevo en un proyecto puede preguntar donde se implementa una funcionalidad y obtener archivos y lineas concretas con indicacion de incertidumbre.
- Deteccion de codigo muerto o duplicado: la busqueda multi-turno paralela permite rastrear definiciones y usos en varios archivos simultaneamente.
- Agentes de refactorizacion: como paso previo a una edicion automatica, el adaptador localiza los puntos de cambio y se abstiene si la evidencia es debil, evitando modificaciones erroneas.
- Analisis de seguridad de dependencias: localizar donde se usa una libreria o API concreta en un repositorio para evaluar el impacto de una vulnerabilidad.

## Benchmarks y rendimiento

Resultados de validacion del autor sobre `val_stage2b_calibrated` (n=88, max_turns=6):

| Metrica | Step 0 (Stage 2a) | Step 30 | Step 60 | Step 70 | Step 80 (final) |
|---|---:|---:|---:|---:|---:|
| Ans reward | +0.0268 | +0.0878 | +0.0825 | +0.0641 | +0.0934 |
| Ans f1_file | 0.3255 | 0.3055 | 0.2922 | 0.2618 | 0.3068 |
| Ans P_file | 0.2878 | 0.3255 | 0.3008 | 0.2734 | 0.3307 |
| Ans f1_span_hit | 0.1560 | 0.1343 | 0.1446 | 0.1424 | 0.1618 |
| Ans f1_line | 0.0569 | 0.0655 | 0.0743 | 0.0690 | 0.0653 |
| Ans gt_read | 0.1983 | 0.2004 | 0.2343 | 0.2586 | 0.2485 |
| Ans fp_files | 1.266 | 0.375 | 0.563 | 0.531 | 0.547 |
| Ans unread | 0.313 | 0.016 | 0.047 | 0.094 | 0.063 |
| Ans brier | 0.2874 | 0.1926 | 0.1929 | 0.1906 | 0.1776 |
| Ans calls/turn | 1.92 | 1.77 | 2.38 | 2.37 | 2.42 |
| Unans abstain (L1-L4) | 62.5% | 62.5% | 68.8% | 75.0% | 62.5% (0.00 unread) |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA pesa 0.6 GB, pero requiere cargar el modelo base `google/gemma-4-E4B-it` completo en memoria para la inferencia.
- VRAM estimada: depende del modelo base; no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible; el modelo base E4B (tamano efectivo de 4B segun la nomenclatura Gemma) podria ejecutarse en GPUs de consumo de gama alta, pero no se confirma.
- Opciones de despliegue: la model card muestra uso con `transformers` + `peft` (`PeftModel.from_pretrained`). Compatibilidad con vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput: no disponibles. La media de 2.42 llamadas por turno y hasta 6 turnos implica varias invocaciones por consulta, lo que multiplica el coste computacional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Notas |
|---|---|---|---|---|---|
| nyamkhuu/gemma4-e4b-mle-grep-lora64-final | no disponible (LoRA sobre Gemma-4-E4B-it) | no disponible | Localizacion de codigo con calibracion | Apache 2.0 | Adaptador RL especifico, dataset propio |
| google/gemma-4-E4B-it | no disponible | no disponible | Generacion general multimodal | Gemma license | Modelo base sin ajuste especifico de localizacion |
| Alternativas de localizacion de codigo | no disponible | no disponible | no disponible | no disponible | No se dispone de comparativas publicadas |

No se dispone de datos de benchmarks comparativos con otros adaptadores o modelos de localizacion de codigo en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere cargar el modelo base `google/gemma-4-E4B-it` y no puede usarse de forma independiente.
- La validacion se ha realizado sobre un conjunto pequeno (n=88) y un unico dataset, por lo que la generalizacion a otros repositorios es incierta.
- Los valores de F1 de linea (0.0653 en el paso final) y F1 de span (0.1618) son bajos en terminos absolutos; el modelo localiza archivos razonablemente (F1 de archivo 0.3068) pero es impreciso a nivel de linea.
- Riesgo de alucinacion: aunque el entrenamiento incluye absteccion y calibracion, sigue siendo un modelo de lenguaje y puede inventar rutas o lineas.
- La tasa de absteccion (62.5% en el paso final) implica que en muchos casos sin respuesta el modelo no responde; util para evitar falsos positivos, pero puede reducir la cobertura.
- Idiomas soportados no documentados; el entrenamiento se centra en localizacion de codigo, presumiblemente en ingles.
- Las torres de vision y audio estan congeladas: el adaptador no mejora esas capacidades y podria degradar el comportamiento multimodal del modelo base.
- La licencia Apache 2.0 del adaptador no exime de cumplir la licencia del modelo base Gemma, que puede imponer restricciones adicionales para uso comercial.
- No hay informacion sobre sesgos, evaluaciones de seguridad ni pruebas en produccion.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/nyamkhuu/gemma4-e4b-mle-grep-lora64-final
- Dataset de entrenamiento: https://huggingface.co/datasets/nyamkhuu/MLE-grep
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
