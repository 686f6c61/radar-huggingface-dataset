# Swight5/Moonburst-CTX-Spark-3.0

## Resumen

Moonburst-CTX-Spark-3.0 es un adaptador DoRA (Weight-Decomposed Low-Rank Adaptation) de razonamiento visual publicado por el usuario Swight5 bajo el identificador Moonburst. No es un modelo independiente: requiere un modelo padre cuantizado que no se distribuye en este repositorio, por lo que su uso exige disponer de ese padre y de un runtime MLX compatible con DoRA. El adaptador contiene 88.694.784 parametros entrenados sobre 252 capas objetivo, y el modelo combinado pre-fusion alcanza 9.460.482.450 parametros unicos.

El modelo se orienta a tareas de OCR y reconocimiento de modalidad (pipeline image-text-to-text), con evaluaciones congeladas sobre OCRBench (825/1000 correctas), un test termico de 160 muestras (160/160) y un test de audio en el que falla todas las muestras (0/202). El entrenamiento alcanzo 100 pasos de optimizador con un pico de asignacion de 16,246 GB, y los primeros 50 pasos carecen de registro de entradas observado.

Su relevancia actual es limitada y de nicho: es un adaptador experimental de un autor individual, sin descargas ni likes, empaquetado en partes binarias que deben restaurarse localmente mediante un script. La licencia Apache 2.0 permite uso comercial, pero la ausencia de modelo padre publicado y la falta de datos sobre sesgos o idiomas lo convierten en una pieza de evaluacion, no en un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador DoRA sobre transformer multimodal (padre no especificado) |
| Parametros totales | 9.460.482.450 (modelo combinado pre-fusion) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Parametros del adaptador | 88.694.784 entrenados en 252 capas objetivo |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el padre es cuantizado, formato no detallado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado en partes binarias con `weights.json` y `restore_weights.py`) |
| Libreria | MLX |
| Tamano del repo | 0,4 GB |
| Pasos de entrenamiento | 100 pasos de optimizador |
| Pico de memoria de entrenamiento | 16,246 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador DoRA, una variante de LoRA que descompone la actualizacion de pesos en magnitud y direccion, aplicado sobre 252 proyecciones objetivo de un transformer padre cuantizado. No incluye cabeza de reflejo auxiliar, modelo de navegador ni motor de razonamiento separado. El adaptador no puede ejecutarse con un cargador de transformers estandar: requiere un runtime MLX con soporte DoRA, cargar el padre y su procesador, y adjuntar `model.safetensors` segun `adapter_config.json`.

El entrenamiento se detuvo a los 100 pasos de optimizador con un pico de asignacion de 16,246 GB. Los primeros 50 pasos no tienen registro de entradas observado y el optimizador se reinicio en el paso 51 partiendo de los pesos existentes. No se realizo ajuste fino de audio. La revision de derechos de los medios de entrenamiento sigue abierta y el archivo no contiene medios de entrenamiento ni de evaluacion. El empaquetado en partes binarias con verificacion de digests SHA-256 permite reanudar transferencias interrumpidas, pero exige espacio libre para una segunda copia de los pesos.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes, evaluado en OCRBench con 825/1000 respuestas correctas y 0 respuestas invalidas.
- Reconocimiento de modalidad termica: 160/160 correctas en el test thermal_n160, con etiquetas de emergencia que incluyen contradicciones.
- Razonamiento visual como adaptador de la ola 3 (Wave 3) sobre el modelo padre.
- Generacion de texto e imagen-a-texto a traves del pipeline image-text-to-text.
- Procesamiento de audio: no soportado; 0/202 correctas con 202 respuestas invalidas en audio_n202.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Digitalizacion de documentos escaneados: el adaptador puede transcribir texto de imagenes aprovechando su rendimiento en OCRBench (825/1000), adecuado para pipelines de archivo donde se tolere una tasa de error cercana al 17,5 % y se requiera revision humana.
- Extraccion de texto en aplicaciones de accesibilidad: conversion de capturas o fotos a texto para lectores de pantalla, usando el pipeline image-text-to-text sobre el padre cuantizado en un entorno MLX (macOS con Apple Silicon).
- Prototipado de investigacion en adaptadores DoRA: sirve como caso de estudio reproducible para medir el efecto de 88,7 M de parametros entrenados sobre 252 capas en tareas de OCR, con pesos y digests verificables.
- Evaluacion de robustez multimodal: el contraste entre el exito en OCR y el fallo total en audio permite estudiar como un adaptador visual degrada o ignora modalidades no entrenadas.
- Clasificacion de imagenes termicas con etiquetas de emergencia: util como base diagnostica en entornos controlados, recordando que las pruebas locales de seguridad son solo diagnosticas y no establecen seguridad de despliegue.
- Reproduccion de evaluaciones congeladas: investigadores pueden replicar las tablas de OCRBench, thermal_n160 y audio_n202 para validar su propio runtime MLX DoRA antes de entrenar adaptadores propios.

## Benchmarks y rendimiento

| Test | Correctas | Respuestas invalidas | p95 (ms) |
|---|---:|---:|---:|
| ocrbench | 825 / 1000 | 0 | 6878,8 |
| thermal_n160 | 160 / 160 | 0 | 1145,0 |
| audio_n202 | 0 / 202 | 202 | 631,0 |

En una repeticion separada eliminando un token de control de habla terminal se obtienen 143/202 correctas en audio, con 7 verdaderos positivos, 53 peligros omitidos, 136 verdaderos negativos y 6 falsas alarmas. La tabla principal conserva el parser original. No se han publicado comparaciones con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el padre cuantizado no se detalla, pero el modelo combinado ronda los 9,46 mil millones de parametros.
- Memoria de entrenamiento observada: 16,246 GB de pico.
- GPU recomendadas: no disponible; la libreria MLX esta orientada a Apple Silicon (M1/M2/M3/M4), no a GPUs NVIDIA.
- Compatibilidad con GPU de consumo: previsiblemente si en equipos Apple Silicon con memoria unificada suficiente, aunque el fabricante no publica requisitos minimos.
- Opciones de despliegue: runtime MLX con soporte DoRA; no compatible con un cargador transformers estandar. vLLM, llama.cpp, Ollama y TGI no estan soportados segun la informacion.
- Latencia: p95 de 6878,8 ms en OCRBench, 1145,0 ms en thermal_n160 y 631,0 ms en audio_n202, segun la configuracion de inferencia probada.
- Almacenamiento: 0,4 GB de repo mas espacio para una segunda copia de los pesos durante la restauracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | OCR / multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moonburst-CTX-Spark-3.0 | 9,46 B combinados (88,7 M adaptador) | no disponible | OCRBench 825/1000 | Apache 2.0 | Adaptador; requiere padre no incluido |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el padre cuantizado y su indice de pesos con el SHA-256 indicado en `required_parent_index_sha256`, el adaptador no funciona.
- Un cargador de transformer estandar no puede ejecutarlo; se exige un runtime MLX DoRA compatible.
- Tasa de error en OCR cercana al 17,5 % (175 de 1000 incorrectas), insuficiente para extraccion sin supervision.
- Sin soporte de audio: 0/202 correctas y 202 respuestas invalidas; no se realizo ajuste fino de audio.
- Los primeros 50 pasos de entrenamiento carecen de registro de entradas, lo que impide auditar la composicion de datos en esa fase.
- La revision de derechos de los medios de entrenamiento sigue abierta, con riesgo legal no resuelto para uso comercial pese a la licencia Apache 2.0.
- Las pruebas locales de seguridad son solo diagnosticas y no establecen seguridad de despliegue; las etiquetas de emergencia incluyen contradicciones.
- Sesgos conocidos: no disponible. Riesgo de alucinacion: no cuantificado en la informacion.
- Idiomas soportados y longitud de contexto: no disponibles.
- Repositorio sin descargas ni likes y de autor individual: sin garantias de mantenimiento ni soporte.
- El empaquetado en partes binarias exige ejecutar `restore_weights.py` con Python 3.10 o superior y disponer de espacio para una segunda copia de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Swight5/Moonburst-CTX-Spark-3.0
- Discusiones de la comunidad: https://huggingface.co/Swight5/Moonburst-CTX-Spark-3.0/discussions
- Avisos de terceros: THIRD_PARTY_NOTICES.txt (incluido en el repositorio)
- Indice de pesos y digests: weights.json (incluido en el repositorio)
- Script de restauracion: restore_weights.py (incluido en el repositorio)
