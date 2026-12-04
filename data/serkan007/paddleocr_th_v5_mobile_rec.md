# Serkan007/PaddleOCR_th_v5_mobile_rec

## Resumen

th_PP-OCRv5_mobile_rec es un modelo de reconocimiento de líneas de texto (text line recognition) desarrollado por el equipo de PaddleOCR, dentro de la familia PP-OCRv5. Su propósito específico es transcribir líneas de texto en tailandés a partir de imágenes recortadas, funcionando como el módulo de reconocimiento dentro del pipeline OCR general de PaddleOCR. Se distribuye a través de Hugging Face bajo el identificador Serkan007/PaddleOCR_th_v5_mobile_rec, aunque el modelo original procede del ecosistema oficial de PaddlePaddle.

La relevancia de este modelo radica en su carácter especializado y ligero: la variante "mobile" está pensada para inferencia eficiente en entornos con recursos limitados, manteniendo una precisión reportada del 82,68 % en la métrica de exactitud a nivel de línea completa (una línea se marca como errónea si falla cualquier carácter, incluida la puntuación). Esto lo hace útil para digitalización de documentos tailandeses en producción donde el coste computacional importa.

No se trata de un modelo de lenguaje generativo, sino de un reconocedor de texto por visión (image-to-text) integrado en el framework PaddleOCR, que requiere PaddlePaddle 3.0.0 como runtime. Su licencia Apache 2.0 facilita su adopción comercial, aunque el idioma soportado declarado es únicamente tailandés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconocimiento de líneas de texto (familia PP-OCRv5, variante mobile); detalles internos de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje); procesa líneas de texto individuales |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Tailandés (th); la model card declara `en` en metadatos pero el modelo está especializado en tailandés |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de PaddlePaddle (formato nativo de PaddleOCR); no disponible en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo pertenece a la generación PP-OCRv5 de reconocedores de líneas de texto de PaddleOCR, en su variante "mobile", diseñada para un equilibrio entre precisión y eficiencia computacional. Se integra como módulo de reconocimiento dentro del pipeline OCR general de PaddleOCR, que encadena clasificación de orientación de documento, corrección de distorsión, clasificación de orientación de línea, detección de texto y reconocimiento.

No se dispone de información detallada sobre el número de parámetros, la composición del dataset de entrenamiento, el número de tokens o imágenes empleadas, ni sobre si se aplicaron técnicas de ajuste fino específicas (RLHF, DPO u otras). La model card únicamente reporta la métrica de exactitud final y las instrucciones de uso. La innovación principal es la especialización en tailandés dentro de una arquitectura ligera reutilizable mediante el ecosistema PaddleOCR.

## Capacidades

- Reconocimiento de líneas de texto en tailandés a partir de imágenes recortadas de una sola línea.
- Salida de texto transcrito junto con una puntuación de confianza por línea (`rec_score`).
- Integración como módulo de reconocimiento dentro del pipeline OCR completo de PaddleOCR (detección + reconocimiento).
- Procesamiento por lotes (`batch_size`) para múltiples imágenes.
- Guardado de resultados en JSON e imágenes visualizadas con las cajas de texto.
- Ejecución en CPU y GPU (CUDA 11.8 y 12.6) mediante PaddlePaddle 3.0.0.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá del reconocimiento de texto en imagen.

## Casos de uso

- Digitalización de documentos oficiales tailandeses: el modelo transcribe líneas de texto de formularios, certificados y documentos administrativos, integrándose en pipelines de PaddleOCR para extraer texto estructurado.
- Procesamiento de documentos históricos o escaneados: combinado con los módulos de corrección de distorsión y orientación del pipeline, permite recuperar texto de digitalizaciones de baja calidad.
- Automatización de archivo y gestión documental: extracción de texto de facturas, recibos y correspondencia en tailandés para indexación y búsqueda full-text.
- Reconocimiento en aplicaciones móviles o de borde: al ser la variante "mobile", es adecuado para despliegues con recursos limitados donde se requiere OCR en dispositivo.
- Extracción de datos de imágenes en entornos de investigación: procesamiento por lotes de corpus de imágenes tailandesas para construir datasets de texto anotado.
- Integración en sistemas de accesibilidad: conversión de texto impreso en tailandés a texto digital para lectores de pantalla o traducción automática posterior.
- Preprocesamiento para pipelines de NLP en tailandés: servir como etapa de OCR previa a modelos de lenguaje o traducción que consuman texto tailandés.

## Benchmarks y rendimiento

| Modelo | Exactitud (%) |
|---|---|
| th_PP-OCRv5_mobile_rec | 82,68 |

La métrica se calcula a nivel de línea completa: si cualquier carácter (incluida la puntuación) es incorrecto, la línea entera se marca como errónea. No se han publicado en la información disponible resultados comparativos con otros modelos en benchmarks estándar como MMLU, HumanEval o GSM8K (no aplicables a este tipo de modelo).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser una variante "mobile" de reconocimiento de líneas, el consumo es bajo, pero no se especifica cifra.
- GPU recomendadas: no disponible; la model card menciona ejecución con `device gpu:0` y soporte CUDA 11.8 y 12.6.
- Compatibilidad con GPU de consumo: probable dada la naturaleza "mobile" del modelo, aunque no se confirma en la información disponible.
- Opciones de despliegue: PaddleOCR (paquete `paddleocr` de PyPI) sobre PaddlePaddle 3.0.0, en CPU o GPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos de reconocimiento de texto tailandés en la información proporcionada. Como referencia de categoría, existirían otras variantes de PP-OCRv5 (server y mobile) para distintos idiomas, pero no se aportan métricas comparativas. Se indica "no disponible".

## Limitaciones y advertencias

- El modelo está especializado en tailandés; no debe esperarse un rendimiento adecuado en otros idiomas pese a que los metadatos declaren `en`.
- La métrica de exactitud (82,68 %) implica que aproximadamente una de cada cinco líneas puede contener algún error, lo que exige validación humana en aplicaciones críticas.
- Riesgo de errores en caracteres ambiguos, puntuación y texto de baja calidad o con ruido visual.
- No es un modelo generativo: no razona, no responde preguntas ni mantiene conversaciones.
- Requiere el runtime PaddlePaddle 3.0.0 y el ecosistema PaddleOCR; no es compatible con stacks de inferencia habituales para LLM.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones de atribución.
- El repositorio de Hugging Face presenta muy pocas descargas y ningún "like", lo que sugiere escasa validación comunitaria; conviene contrastar con el modelo oficial de PaddleOCR.

## Enlaces

- Hugging Face: https://huggingface.co/Serkan007/PaddleOCR_th_v5_mobile_rec
- Documentación de reconocimiento de texto de PaddleOCR: https://paddlepaddle.github.io/PaddleOCR/latest/en/version3.x/module_usage/text_recognition.html#iii-quick-start
- Instalación de PaddlePaddle: https://www.paddlepaddle.org.cn/en/install/quick
