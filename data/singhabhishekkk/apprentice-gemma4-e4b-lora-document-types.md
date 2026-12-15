# singhabhishekkk/apprentice-gemma4-e4b-lora-document-types

## Resumen
`singhabhishekkk/apprentice-gemma4-e4b-lora-document-types` es un adaptador LoRA entrenado sobre el modelo base `google/gemma-4-E4B-it` para una tarea muy concreta: clasificar un documento en una de diez categorias predefinidas (ADVE, Email, Form, Letter, Memo, News, Note, Report, Resume, Scientific) a partir de su texto OCR. Lo publica el usuario singhabhishekkk y esta pensado como pieza del proyecto "apprentice" para el ecosistema `paperless-gpt` / `paperless-ngx`.

El adaptador se ha ajustado con 140 ejemplos "golden" procedentes de una version corregida del dataset Tobacco3482 con OCR, usando el prompt de clasificacion que `icereed/paperless-gpt` envia tal cual, con el texto OCR truncado a unos 4.000 caracteres. La relevancia practica es directa: un modelo pequeno (E4B) con un LoRA de rango 16 logra superar en la tarea a modelos propietarios de mayor tamano como claude-haiku-5-5 en una evaluacion de 60 filas.

El repo ocupa 5,5 GB e incluye pesos en safetensors y una conversion a GGUF, con licencia Apache 2.0. No es un modelo generalista: es un clasificador especializado que debe validarse antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (base: google/gemma-4-E4B-it) |
| Parametros totales | no disponible (el recuento del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la entrada de entrenamiento trunca el OCR a unos 4.000 caracteres) |
| Tipos de cuantizacion | 4-bit (entrenamiento con Unsloth 4-bit); GGUF disponible en el repo |
| Idiomas soportados | no disponibles (la tarea usa prompt en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF (formato PEFT/LoRA) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA (rango 16, alpha 16) montado sobre `google/gemma-4-E4B-it`, un modelo de la familia Gemma 4 en configuracion E4B. El entrenamiento se realizo con Unsloth en cuantizacion 4-bit sobre una GPU de Colab, durante 3 epocas, con tasa de aprendizaje 2e-4 y batch efectivo de 8 (batch 2 x acumulacion de gradiente 4).

Los datos son 140 ejemplos de entrenamiento y 60 de evaluacion, muestreados de 200 filas del dataset `anirudh1112/corrected-tobacco-dataset-with-ocr` con split fijo de semilla 42. La entrada replica literalmente el prompt de clasificacion de tipo de documento de `icereed/paperless-gpt`: idioma ingles, lista cerrada de tipos permitidos, titulo vacio y texto OCR truncado a ~4.000 caracteres. No se menciona RLHF, DPO ni decodificacion especulativa.

## Capacidades
- Clasificacion de documentos en una de diez categorias: ADVE, Email, Form, Letter, Memo, News, Note, Report, Resume y Scientific.
- Consumo de texto OCR como entrada; no procesa imagenes directamente en esta tarea.
- Razonamiento conversacional heredado del modelo base Gemma 4 E4B-it.
- Soporte multilingue: no documentado en este adaptador; el prompt de entrenamiento es en ingles.
- Tool calling, agentes y multi-step reasoning: no documentado para este adaptador.
- Capacidades especiales (modo thinking, vision, audio): no documentadas para este adaptador.

## Casos de uso
- Clasificacion automatica en `paperless-ngx`: el adaptador etiqueta cada documento entrante a partir de su texto OCR usando el prompt exacto de `paperless-gpt`, lo que permite enrutar facturas, cartas, formularios o informes a las carpetas correspondientes sin intervencion manual.
- Clasificacion de correo y correspondencia: al distinguir entre Email, Letter y Memo, el modelo puede alimentar reglas de archivado o etiquetado en un gestor documental.
- Deteccion de documentos cientificos: la categoria Scientific permite separar articulos y papers del resto del flujo documental para enviarlos a un pipeline de extraccion distinto.
- Clasificacion de curriculums: la categoria Resume permite identificar CVs entrantes y dirigirlos a un sistema de seleccion o a un formulario de RRHH.
- Enrutado previo a extraccion de datos: como paso 0 de un pipeline OCR -> clasificacion -> extraccion, el adaptador decide que esquema de extraccion aplicar a cada documento.
- Prototipado de bajo coste en local: al ser un LoRA sobre un modelo E4B, puede servirse en una GPU de consumo con runtime compatible con PEFT o GGUF, lo que facilita pruebas sin depender de APIs externas.
- Comparacion de prompts: sirve como referencia para medir si el ajuste fino supera a un prompt optimizado (GEPA) en la misma tarea, segun los resultados publicados por el autor.

## Benchmarks y rendimiento
Evaluacion sobre 60 filas retenidas, metrica exact match, mismo split y semilla para todas las filas:

| Modelo | Score |
|---|---|
| claude-haiku-5-5, prompt original de paperless-gpt | 76,67 |
| claude-haiku-5-5, prompt optimizado con GEPA (media de 3 semillas) | 80,56 (rango 80,00-81,67) |
| Gemma 4 E4B sin ajuste fino | 63,33 |
| Gemma 4 E4B con este LoRA (140 ejemplos) | 86,67 |

El autor advierte que una fila equivale a 1,67 puntos, por lo que diferencias de una o dos filas son ruido. El resultado del LoRA proviene de un unico entrenamiento con una unica semilla (2026-07-12). Una version anterior de la model card comparaba con gpt-5.4-mini (2026-07-10): 78,33 con prompt original y 81,67 con prompt optimizado, una semilla.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Depende del modelo base Gemma 4 E4B y de la cuantizacion elegida; el repo incluye GGUF, pero no se especifica el nivel de cuantizacion.
- GPU recomendadas: no disponible. El entrenamiento se realizo en una GPU de Colab con Unsloth 4-bit, lo que sugiere que la inferencia cabe en GPUs de consumo, pero no se detalla el modelo concreto.
- Cabe en GPU de consumo: no confirmado explicitamente; el uso de Unsloth 4-bit en Colab es indicio, no garantia.
- Opciones de despliegue: PEFT sobre `google/gemma-4-E4B-it`, o runtime compatible con adaptadores; el repo incluye GGUF, lo que permite llama.cpp u Ollama, aunque no se documenta el procedimiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este adaptador (Gemma 4 E4B + LoRA) | LoRA especializado | no disponible | no disponible | 86,67 exact match | apache-2.0 | Hugging Face |
| Gemma 4 E4B-it sin ajuste | Modelo base | no disponible | no disponible | 63,33 exact match | no disponible | Hugging Face |
| claude-haiku-5-5 (prompt original) | Modelo propietario | no disponible | no disponible | 76,67 exact match | propietaria | API |
| claude-haiku-5-5 (prompt GEPA) | Modelo propietario | no disponible | no disponible | 80,56 exact match (media 3 semillas) | propietaria | API |
| gpt-5.4-mini (prompt GEPA) | Modelo propietario | no disponible | no disponible | 81,67 exact match (1 semilla) | propietaria | API |

## Limitaciones y advertencias
- Evaluacion muy reducida: 60 filas retenidas y un unico campo (tipo de documento). El propio autor recomienda revalidar sobre los tipos de documento reales de `paperless-ngx` antes de produccion.
- Un solo entrenamiento y una sola semilla; no hay intervalo de confianza publicado para el resultado del LoRA.
- El adaptador esta ajustado a una lista cerrada de diez categorias y a un prompt concreto en ingles; cambios en el prompt o en la taxonomia pueden degradar el rendimiento.
- El texto OCR se trunca a ~4.000 caracteres, por lo que documentos largos pueden perder informacion relevante para la clasificacion.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados.
- Restricciones de licencia: Apache 2.0 en el adaptador; deben revisarse tambien las condiciones del modelo base Gemma 4 y del dataset Tobacco3482.
- El tamano del repo (5,5 GB) y el recuento de parametros no verificado impiden estimar con precision los requisitos de VRAM a partir de la informacion publicada.

## Enlaces
- Hugging Face: https://huggingface.co/singhabhishekkk/apprentice-gemma4-e4b-lora-document-types
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset: https://huggingface.co/datasets/anirudh1112/corrected-tobacco-dataset-with-ocr
- Repositorio de benchmark y metodo: https://github.com/singhabhishekkk/apprentice-benchmark/tree/main/tasks/document-type-classification
- Proyecto paperless-gpt (prompt de origen): https://github.com/icereed/paperless-gpt
