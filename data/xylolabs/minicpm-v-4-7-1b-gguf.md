# Xylolabs/MiniCPM-V-4.7-1B-GGUF

## Resumen

MiniCPM-V-4.7-1B-GGUF es la version cuantizada en formato GGUF del modelo multimodal MiniCPM-V 4.7 en su variante de 1B parametros, desarrollado originalmente por OpenBMB y convertido a GGUF por Xylolabs. El modelo esta disenado para tareas de comprension de imagen y texto (image-text-to-text), con soporte para imagen unica, multiples imagenes y video, orientado a inferencia en dispositivo (on-device) con presupuestos de recursos reducidos.

La relevancia de esta publicacion radica en que ofrece pesos cuantizados con calibracion imatrix, con ocho niveles de cuantizacion disponibles (desde Q8_0 de 1,09 GB hasta Q3_K_M de 0,60 GB), lo que permite desplegar el modelo en GPUs de consumo de 8 GB o incluso en hardware mas limitado. Segun la model card, el modelo base incorpora compresion temprana de tokens visuales dentro del codificador de vision y soporte de compresion mixta 4x/16x de tokens visuales.

La ficha corresponde a una conversión cuantizada, no al modelo original: el modelo de referencia es openbmb/MiniCPM-V-4.7-1B. La licencia es Apache 2.0 y el formato de pesos es GGUF, compatible con llama.cpp, Ollama y otros motores que consumen este formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal (image-text-to-text) basada en transformer; compresion temprana de tokens visuales en el ViT (LLaVA-UHD v4) |
| Parametros totales | 1.006.209.856 (aprox. 1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card menciona ajuste de Q8_0 en GPU de 8 GB con contexto de 32K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M (imatrix); proyector de vision en Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria gguf; safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo base MiniCPM-V 4.7 emplea una arquitectura multimodal que combina un codificador de vision con un modelo de lenguaje, e incorpora la tecnica de compresion temprana intra-ViT de LLaVA-UHD v4: los tokens visuales se comprimen dentro del propio codificador de vision, lo que reduce el coste computacional en las capas posteriores del encoder. Ademas, soporta compresion mixta de tokens visuales 4x/16x, permitiendo a los desarrolladores equilibrar detalle visual y coste de inferencia segun la tarea.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre el uso de RLHF o DPO. La model card del modelo base menciona mejoras en capacidades fundamentales en modo Instruct respecto a MiniCPM-V 4.6 y una comparacion favorable frente a Qwen3.5 0.8B en puntuacion global y eficiencia de inferencia. La version GGUF aqui presentada es una cuantizacion con imatrix del checkpoint openbmb/MiniCPM-V-4.7-1B (revision `ad9bf379fe`), con un proyector de vision separado `mmproj-MiniCPM-V-4.7-1B-Q8_0.gguf` de 0,73 GB.

## Capacidades

- Comprension de imagen unica, multiples imagenes y video (image-text-to-text).
- Generacion de texto y respuestas conversacionales a partir de entradas visuales.
- Capacidad multimodal con compresion configurable de tokens visuales (4x/16x).
- Soporte de inferencia en dispositivo en iOS, Android y HarmonyOS segun la model card del modelo base.
- Compatibilidad con frameworks de inferencia como llama.cpp, Ollama, vLLM y SGLang (mencionados en la model card del modelo base).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modos especiales (thinking mode, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente visual en movil: el modelo puede ejecutarse en iOS, Android y HarmonyOS segun la model card del modelo base, en cuantizaciones de 0,60 a 1,09 GB, lo que lo hace viable para descripcion de imagenes o respuesta a preguntas sobre capturas de pantalla en dispositivos con recursos limitados.
- Analisis de documentos escaneados: con soporte de imagenes y compresion visual configurable, se puede usar para extraer texto o interpretar formularios en entornos locales con GPU de 8 GB usando Q8_0.
- Moderacion o etiquetado de contenido visual: el bajo coste de inferencia permite procesar lotes de imagenes para clasificacion y descripcion automatica en pipelines de datos.
- Prototipado rapido de aplicaciones VLM con llama.cpp: el flujo documentado con `llama-mtmd-cli` y `-hf` permite validar el modelo con una sola linea de comandos, adecuado para pruebas de concepto.
- Percepcion en robots o dispositivos embebidos: la model card menciona soporte day-0 de plataformas Rockchip, Houmo, Intel, AMD y Arm, lo que lo hace apto para computo local en hardware heterogeneo.
- Video resumen o anotacion: al soportar video, puede emplearse para generar descripciones de clips en entornos con presupuesto de memoria reducido usando IQ4_XS o Q3_K_M.
- Evaluacion comparativa de cuantizaciones: los datos de KL y Top-1 publicados por Xylolabs permiten a equipos seleccionar el punto de operacion (por ejemplo Q4_K_M con 90,19% de Top-1 o Q8_0 con 97,74%) segun restricciones de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible. La unica tabla publicada corresponde a metricas de fidelidad de cuantizacion frente a BF16, medidas en NVIDIA H200 con llama.cpp (build b13270, `-ngl 99`) sobre WikiText-2, chat y texto held-out:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 1,09 GB | 0,00170 | 0,00262 | 0,00228 | 0,00220 | 97,74% |
| Q6_K | 0,95 GB | 0,00337 | 0,00593 | 0,00426 | 0,00452 | 96,78% |
| Q5_K_M | 0,79 GB | 0,01019 | 0,01749 | 0,01332 | 0,01367 | 94,34% |
| Q5_K_S | 0,74 GB | 0,01613 | 0,02884 | 0,02552 | 0,02350 | 92,81% |
| Q4_K_M | 0,69 GB | 0,03088 | 0,05419 | 0,04305 | 0,04271 | 90,19% |
| Q4_K_S | 0,65 GB | 0,03692 | 0,06269 | 0,04930 | 0,04964 | 89,52% |
| IQ4_XS | 0,62 GB | 0,05007 | 0,08478 | 0,06479 | 0,06655 | 87,88% |
| Q3_K_M | 0,60 GB | 0,09821 | 0,16436 | 0,11272 | 0,12510 | 83,46% |

La model card indica ademas que Q8_0 cabe en una GPU de 8 GB con contexto de 32K, y que el proyector de vision `mmproj-MiniCPM-V-4.7-1B-Q8_0.gguf` ocupa 0,73 GB adicionales.

## Requisitos de hardware

- VRAM para pesos: entre 0,60 GB (Q3_K_M) y 1,09 GB (Q8_0), a lo que hay que sumar el proyector de vision de 0,73 GB, el KV cache y las activaciones.
- GPU recomendada segun la model card: una GPU de 8 GB es suficiente para el quant Q8_0 con contexto de 32K.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores; en cuantizaciones bajas (ej. Q4_K_M, IQ4_XS, Q3_K_M) el margen es amplio.
- Opciones de despliegue: llama.cpp (documentado con `llama-mtmd-cli`), Ollama, vLLM y SGLang (estos ultimos mencionados para el modelo base, no verificados para GGUF).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Plataformas de inferencia extra: soporte mencionado para iOS, Android, HarmonyOS y chips Rockchip, Houmo, Intel, AMD y Arm para el modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad GGUF |
|---|---:|---:|---|---|---|
| MiniCPM-V-4.7-1B (base) | 1B | no disponible | Referencia BF16; la model card cita mejora sobre MiniCPM-V 4.6 y Qwen3.5 0.8B | Apache 2.0 | Si, via OpenBMB y esta cuantizacion |
| MiniCPM-V 4.6 | no disponible | no disponible | Segun model card: superado por 4.7 en modo Instruct | no disponible | no disponible |
| Qwen3.5 0.8B | 0,8B | no disponible | Segun model card: inferior a MiniCPM-V 4.7 1B en puntuacion global y eficiencia | no disponible | no disponible |
| Qwen2.5-VL 1B (referencia orientativa) | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos de benchmarks estandarizados en la informacion proporcionada, por lo que la comparativa se limita a las menciones de la model card. No inventar cifras adicionales: si se requiere comparativa numerica de MMLU o similares, no estara disponible.

## Limitaciones y advertencias

- Es un modelo de 1B parametros: la capacidad de razonamiento y conocimiento del mundo es proporcional a su tamano, inferior a modelos mayores de la misma familia o de competidores de mayor escala.
- Riesgo de alucinacion en tareas abiertas de VQA y descripcion sin verificar evidencia visual, tipico de modelos pequenos.
- Idiomas soportados no disponibles en la informacion: no se puede garantizar un rendimiento multilingue fuera del ingles y chino sin verificacion.
- Longitud de contexto no documentada en la ficha del modelo cuantizado; la unica referencia es que Q8_0 con 32K cabe en 8 GB, lo que no confirma si 32K es el maximo del modelo.
- Requiere usar el proyector de vision `mmproj-MiniCPM-V-4.7-1B-Q8_0.gguf` de forma separada: no es un GGUF autocontenido y sin el proyector no funciona como modelo multimodal.
- Los datos de fidelidad de cuantizacion se midieron en H200 con una build concreta de llama.cpp; el comportamiento puede variar en otras build o versiones de kernels.
- Licencia Apache 2.0: permite uso comercial, redistribucion y modificacion con atribucion y aviso de cambios; comprobar los ficheros NOTICE y LICENSE del repo al redistribuir.
- La comparativa con Qwen3.5 0.8B procede de la model card del autor original, no de evaluacion independiente verificada aqui.
- No se dispone de informacion sobre datos de entrenamiento, sesgos concretos ni evaluaciones de seguridad: cualquier despliegue en produccion deberia ir acompanado de evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM-V-4.7-1B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B
- Variante DSpark: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B-DSpark
- GitHub MiniCPM-V: https://github.com/openbmb/MiniCPM-V
- GitHub MiniCPM-OCR: https://github.com/OpenBMB/MiniCPM-OCR
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/minicpm-v-4.7-1b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentacion de despliegue MiniCPM-o: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/deployment_en.md
- LLaVA-UHD v4: https://github.com/THUMAI-Lab/LLaVA-UHD-v4
- Ficheros de referencia del repo: BENCHMARKS.md y accuracy-by-size.csv (en la raiz del repositorio de Hugging Face)
