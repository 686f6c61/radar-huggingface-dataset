# Titlehhhh/captchaocr-ppocrv6-medium_onnx

## Resumen

CaptchaOCR PP-OCRv6 medium (ONNX) es una exportación en formato ONNX de un reconocedor de texto OCR ajustado (fine-tuned) por el usuario Titlehhhh, derivado de la arquitectura PP-OCRv6 en su variante medium. El modelo está especializado en la lectura de captchas, con una mención explícita a captchas de Minecraft en las etiquetas del repositorio, y se distribuye como un único fichero de pesos en fp16 (`model_fp16.onnx`) junto con un listado de 18.762 clases de salida.

Su relevancia radica en que está pensado para ejecutarse íntegramente en el navegador mediante ONNX Runtime Web, lo que permite desplegar OCR de captchas sin backend ni dependencias de servidor. El checkpoint original en formato Transformers se publica en un repositorio hermano del mismo autor. El modelo se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocedor OCR PP-OCRv6 (variante medium), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision OCR; entrada fija de 48x320 px) |
| Tipos de cuantizacion | fp16 (fichero `model_fp16.onnx`); no se documentan otras |
| Idiomas soportados | no disponible (el vocabulario de 18.762 clases sugiere cobertura amplia de caracteres, pero no se detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fp16) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura PP-OCRv6 en configuración medium, un pipeline de reconocimiento de texto basado en redes convolucionales y atención, típico de la familia PP-OCR. La entrada es un tensor `pixel_values` de tipo float32 con forma `[batch, 3, 48, 320]`, en orden de canales BGR y normalizado al rango [-1, 1], reproduciendo el preprocesado del procesador original. La salida es un tensor `logits` float32 de forma `[batch, 40, 18762]`, que se decodifica mediante CTC greedy: se descarta el índice 0 (blank) y se eliminan repeticiones consecutivas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El ajuste fino se orienta a captchas, con etiquetas que apuntan a captchas de Minecraft, y el vocabulario de 18.762 clases (incluyendo el blank en el índice 0) indica un conjunto de caracteres muy amplio, probablemente orientado a distintos alfabetos y símbolos. El checkpoint de origen en formato Transformers está referenciado en el repositorio `Titlehhhh/captchaocr-ppocrv6-medium`.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de captcha.
- Decodificación CTC greedy integrada en el flujo de inferencia (skip de blank y repeticiones).
- Ejecución en navegador mediante ONNX Runtime Web, sin backend.
- Entrada de imagen de tamaño fijo 48x320 px en RGB/BGR normalizado.
- Salida de 40 pasos temporales sobre un vocabulario de 18.762 clases.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo thinking.

## Casos de uso

- Automatización de pruebas sobre captchas de Minecraft: el modelo puede integrarse en scripts de QA que resuelven captchas generados por el propio sistema para validar flujos de registro o autenticación.
- Demo interactiva en navegador: gracias a la exportación ONNX y a ONNX Runtime Web, se puede ofrecer una página estática que permita al usuario subir una imagen de captcha y obtener el texto reconocido sin servidor.
- Extracción de texto en aplicaciones web de terceros: el modelo puede incrustarse en una extensión o web app para leer captchas de formularios propios o de sistemas con permiso de uso.
- Procesamiento por lotes en el cliente: al ser un modelo pequeño en fp16, permite clasificar lotes de captchas en el navegador antes de enviar solo los resultados al backend.
- Filtrado y moderación de contenido: el reconocedor puede usarse para extraer texto de imágenes que contengan captchas o códigos visuales y aplicar reglas de moderación sobre el resultado.
- Integración en pipelines de accesibilidad: lectura de captchas o textos cortos en imágenes para usuarios con discapacidad visual, siempre que el uso esté permitido por los términos del sitio de origen.
- Evaluación comparativa de motores OCR: al estar en ONNX, se puede comparar su precisión frente a otros reconocedores (PaddleOCR, Tesseract) en el mismo conjunto de captchas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es pequeño (repo de 0.0 GB, fichero fp16) y cabe holgadamente en cualquier GPU consumer, pero no se publican cifras exactas de parámetros ni de memoria.
- GPU recomendadas: no se especifican; al ser un modelo ONNX pequeño, es apto para CPU, GPU integrada y GPUs consumer como RTX 3060 o superiores.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM libres; no se confirma con datos oficiales.
- Opciones de despliegue: ONNX Runtime (incluido ONNX Runtime Web para navegador), y previsiblemente cualquier runtime compatible con ONNX como vLLM no aplica (no es un LLM), llama.cpp no aplica, Ollama no aplica, TGI no aplica.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CaptchaOCR PP-OCRv6 medium (ONNX) | no disponible | no aplica (entrada 48x320) | no disponible | Apache 2.0 | Hugging Face + demo web |
| PP-OCRv6 medium (original) | no disponible | no aplica | no disponible | Apache 2.0 (según PaddleOCR) | PaddleOCR / Hugging Face |
| Tesseract OCR | no disponible | no aplica | no disponible | Apache 2.0 | Repositorios oficiales |
| EasyOCR | no disponible | no aplica | no disponible | Apache 2.0 | PyPI / GitHub |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al estar ajustado a captchas de Minecraft, su precisión fuera de ese dominio no está documentada.
- Riesgo de alucinación: en OCR, el riesgo se traduce en caracteres mal reconocidos; el vocabulario de 18.762 clases amplía la posibilidad de confusiones entre glifos similares.
- Limitaciones de contexto o idioma: la lista de idiomas no está disponible; el vocabulario sugiere multilingüismo, pero no se garantiza cobertura de todos los alfabetos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso del modelo para resolver captchas de terceros puede vulnerar los términos de servicio de esos sitios; el autor no ofrece garantías al respecto.
- Caveats para producción: el modelo no incluye pipeline de detección de texto, solo reconocimiento; la entrada debe preprocesarse exactamente como se indica (BGR, [-1, 1], 48x320) para obtener resultados correctos; no se documentan métricas de precisión ni de robustez frente a perturbaciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face (ONNX): https://huggingface.co/Titlehhhh/captchaocr-ppocrv6-medium_onnx
- Checkpoint Transformers de origen: https://huggingface.co/Titlehhhh/captchaocr-ppocrv6-medium
- Demo en navegador: https://titlehhhh.github.io/CaptchaOCR/demo/
- Repositorio del proyecto (referenciado en la demo): https://titlehhhh.github.io/CaptchaOCR/
