# Swight5/Moonburst-CTX-Flash-3.0

## Resumen

Moonburst-CTX-Flash-3.0 es un adaptador DoRA (Weight-Decomposed Low-Rank Adaptation) de rango 32 orientado a tareas de vision-lenguaje, publicado por el usuario Swight5 (Chuck Lee) bajo licencia Apache 2.0. No se trata de un modelo autonomo: el paquete contiene unicamente los pesos del adaptador (`model.safetensors`, 88.694.784 parametros entrenados sobre 252 capas objetivo) y requiere un modelo padre cuantizado que no se distribuye en el repositorio. El modelo combinado pre-fusion declarado por el autor alcanza 9.460.482.450 parametros unicos, lo que situa al padre en el rango de los 9.000 millones de parametros.

La propuesta concreta del adaptador es doble: lectura de texto en imagenes (OCR) y distincion de imagenes termicas frente a fotografias convencionales. Segun la evaluacion congelada del autor, obtiene 717/1.000 en OCRBench (con 0 salidas invalidas y una latencia p95 de 4.094,4 ms) y 160/160 en la tarea de reconocimiento de modalidad termica (p95 de 461,6 ms). La tarea de audio falla por completo: 202/202 salidas invalidas porque el parser de audio original rechazo todas las respuestas.

Su relevancia practica es limitada pero ilustrativa: es un ejemplo de adaptacion eficiente (100 pasos de optimizador, pico de 12,255 GB en Apple Silicon dentro de un presupuesto de 18 GB) sobre un modelo padre de ~9,5B, con evaluacion honesta que incluye los fallos. Para produccion, sin embargo, la ausencia del identificador exacto del padre y del runtime en el paquete impide ejecutar inferencia solo con la descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador DoRA (rank 32) sobre modelo padre multimodal cuantizado (arquitectura del padre no disponible) |
| Parametros totales | 88.694.784 (adaptador); 9.460.482.450 en el modelo combinado pre-fusion |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El padre es cuantizado (esquema concreto no disponible); el adaptador se distribuye en safetensors |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors` + `adapter_config.json`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador DoRA de rango 32 aplicado sobre 252 capas de un modelo padre multimodal cuantizado. DoRA descompone los pesos en magnitud y direccion, lo que permite ajustar un modelo grande con un presupuesto de entrenamiento muy reducido: el run completo consta de 100/100 pasos de optimizador con un pico de asignacion de 12,255 GB en Apple Silicon, dentro de un presupuesto de 18 GB. El paquete no incluye cabecera reflex auxiliar, modelo de navegador ni motor de razonamiento separado.

Los datos de entrenamiento incluyen PixMo, con selecciones especificas de tareas de COCO y FineGym; el archivo NOTICE recoge la atribucion y advierte de derechos sobre medios no resueltos. No se documenta el numero total de tokens, la composicion exacta del dataset ni si hubo RLHF o DPO. La evaluacion es congelada y explicita: las salidas invalidas permanecen en el denominador, y la metrica termica mide solo reconocimiento de modalidad, no contenido.

## Capacidades

- Lectura de texto en imagenes (OCR) sobre senales y etiquetas cortas; el autor recomienda comparar caracter por caracter con el original.
- Distincion de imagenes termicas frente a fotografias ordinarias (reconocimiento de modalidad).
- Procesamiento vision-lenguaje a traves del padre multimodal combinado.
- No hay soporte documentado de tool calling ni function calling.
- No hay soporte documentado de agentes ni razonamiento multi-paso.
- No hay soporte documentado de audio: las 202 pruebas de audio produjeron salidas invalidas.
- Cobertura multilingue no disponible.

## Casos de uso

- Digitalizacion de etiquetas y senales cortas: el adaptador esta entrenado y evaluado especificamente para leer texto en imagenes de rotulos; util en inventario, logistica o accesibilidad, verificando cada caracter contra la imagen original.
- Triaje de imagenes termicas en inspeccion: clasificar si una captura es termica o fotografica antes de enviarla a un pipeline especializado (mantenimiento industrial, auditoria energetica).
- Pre-filtrado en pipelines de vision documental: usar la salida OCR como paso previo a un motor OCR dedicado, aprovechando la ventana de contexto del padre (no documentada).
- Prototipado de adaptadores sobre modelos de ~9,5B: el paquete sirve como referencia de un flujo DoRA completo (rank 32, 252 capas, 100 pasos) reproducible en hardware de consumo tipo Apple Silicon.
- Investigacion sobre evaluacion honesta: el modelo card publica resultados con salidas invalidas en el denominador, util como ejemplo metodologico.
- Clasificacion de modalidad en datasets mixtos: separar imagenes termicas de fotografias convencionales antes de anotacion o entrenamiento.
- No recomendado para atencion al cliente, generacion de codigo, agentes o audio: no hay evidencia ni capacidades documentadas en esas areas.

## Benchmarks y rendimiento

| Tarea | Correctas / total | Invalidas | Latencia p95 (ms) |
|---|---:|---:|---:|
| OCRBench | 717 / 1.000 | 0 | 4.094,4 |
| Termica (modalidad) | 160 / 160 | 0 | 461,6 |
| Audio | 0 / 202 | 202 | 396,5 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni comparativas con modelos similares en la informacion disponible. La metrica termica mide unicamente reconocimiento de modalidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del padre cuantizado, cuyo esquema no se especifica. El adaptador solo ocupa ~0,4 GB en disco.
- Entrenamiento: pico de 12,255 GB en Apple Silicon dentro de un presupuesto de 18 GB (100 pasos de optimizador).
- GPU recomendadas: no disponibles. El autor documento el flujo en macOS con Apple Silicon; no hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: probablemente si, dado el pico de 12,255 GB en memoria unificada de Apple Silicon, pero no esta verificado para GPUs discretas.
- Opciones de despliegue: runtime DoRA compatible con el padre cuantizado (no especificado). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia: p95 de 4.094,4 ms en OCRBench y 461,6 ms en la tarea termica, segun la evaluacion del autor.
- Nota critica: el identificador exacto del padre y el runtime se omiten del paquete, por lo que una descarga limpia no permite ejecutar inferencia.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de la misma categoria (adaptadores DoRA de vision-lenguaje sobre padres de ~9,5B) ni resultados cruzados de benchmarks que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El paquete no es autonomo: sin el padre cuantizado exacto y el runtime DoRA correcto, no se puede ejecutar inferencia; el autor omite ambos datos.
- El adaptador falla por completo en audio (202/202 salidas invalidas); no debe usarse para tareas de audio.
- La evaluacion termica solo mide reconocimiento de modalidad, no precision sobre contenido termico.
- Riesgo de error en OCR: el propio autor recomienda comparar cada caracter con la imagen original, lo que sugiere errores en texto corto.
- Sesgos conocidos: no documentados, pero los datos de entrenamiento (PixMo, COCO, FineGym) condicionan la distribucion.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue.
- Licencia Apache 2.0 permite uso comercial, pero el archivo NOTICE advierte de derechos sobre medios no resueltos en el dataset de entrenamiento.
- Sin descargas ni likes en Hugging Face: no hay validacion externa de la comunidad.
- Fecha de creacion futura (2026-12-13) en los metadatos: tratar los datos con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/Swight5/Moonburst-CTX-Flash-3.0
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales.
