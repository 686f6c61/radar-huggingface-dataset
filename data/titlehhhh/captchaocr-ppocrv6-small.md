# Titlehhhh/captchaocr-ppocrv6-small

## Resumen

CaptchaOCR PP-OCRv6 small es un modelo de reconocimiento de texto (OCR) especializado en captchas, desarrollado por el usuario de Hugging Face Titlehhhh. Se trata de un ajuste fino (fine-tuning) del modelo base `PaddlePaddle/PP-OCRv6_small_rec_safetensors` sobre el dataset CaptchaOCR, siguiendo la misma receta empleada para la variante medium del mismo autor. El modelo cuenta con 5,3 millones de parametros y una cabeza de clasificacion de 18.762 clases de salida, lo que refleja un vocabulario cerrado orientado a la resolucion de captchas.

Su relevancia radica en que ofrece una alternativa ligera (5,3M de parametros) para tareas de reconocimiento de texto en imagenes de captcha, con pesos en formato safetensors y una build ONNX separada para despliegue en navegador. No obstante, el propio autor advierte de que no es un reemplazo directo de la variante medium: el rendimiento en evaluacion de una etapa es notablemente inferior (mediana de exactitud de 0,6925 frente a 0,8575) y falla en alfabeto cirilico y fuentes estilizadas. El modelo se publica bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconocimiento de texto PP-OCRv6 small (variante `pp_ocrv6_small_rec`) |
| Parametros totales | 5.298.906 (aproximadamente 5,3M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; existe build ONNX) |
| Idiomas soportados | No disponibles (el autor indica fallo en cirilico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (existe build ONNX en `Titlehhhh/captchaocr-ppocrv6-small_onnx`) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura de reconocimiento de texto PP-OCRv6 en su variante small (`PP-OCRv6_small_rec`), un modelo de reconocimiento de texto de PaddlePaddle orientado a la lectura de lineas de texto en imagenes. La cabeza de salida tiene 18.762 clases, lo que indica un vocabulario cerrado de caracteres especifico del dataset de captchas. El modelo se distribuye en formato safetensors y se integra con las clases `PPOCRV6SmallRecForTextRecognition` y `PPOCRV6SmallRecImageProcessor` de la libreria `transformers`.

El entrenamiento consistio en un ajuste fino sobre el dataset CaptchaOCR, empleando la misma receta que la variante medium del mismo autor. No se dispone de informacion sobre el numero de tokens, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) en la informacion proporcionada. El autor menciona que el modelo falla en cirilico y fuentes estilizadas, lo que sugiere que el dataset de ajuste fino estaba sesgado hacia un subconjunto concreto de caracteres y estilos tipograficos.

## Capacidades

- Reconocimiento de texto en imagenes (OCR) de captchas, con salida de hasta 18.762 clases de caracteres.
- Procesamiento de imagenes RGB mediante el `PPOCRV6SmallRecImageProcessor`.
- Inferencia en PyTorch via `transformers` y despliegue en navegador mediante la build ONNX.
- Capacidad multilingue limitada: el autor advierte explicitamente de fallos en cirilico.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni modo de pensamiento (thinking mode).

## Casos de uso

- Resolucion automatizada de captchas en pipelines de scraping o pruebas de integracion: el modelo recibe una imagen de captcha y devuelve la cadena de texto reconocida, adecuado por su tamano reducido (5,3M de parametros) y su vocabulario cerrado de 18.762 clases.
- Clasificacion de texto en imagenes de captcha dentro de flujos de verificacion de formularios: puede integrarse como paso de preprocesado para extraer el texto antes de validarlo contra el valor esperado.
- Despliegue en navegador mediante ONNX: la build `captchaocr-ppocrv6-small_onnx` permite ejecutar el reconocimiento en el cliente sin servidor, util para demos o herramientas interactivas.
- Procesamiento por lotes de imagenes de captcha en entornos con recursos limitados: al ser un modelo de 5,3M de parametros, puede ejecutarse en CPU o en GPUs de gama baja.
- Fine-tuning adicional sobre dominios especificos: al estar bajo Apache-2.0 y en safetensors, puede reentrenarse para nuevos conjuntos de caracteres o estilos tipograficos.
- Evaluacion comparativa de recetas de ajuste fino: sirve como referencia para medir el impacto de la variante small frente a la medium (0,6925 frente a 0,8575 de mediana de exactitud en evaluacion de una etapa).
- Integracion en herramientas de accesibilidad o digitalizacion de imagenes con texto corto y vocabulario acotado, siempre que no se requiera cirilico ni fuentes estilizadas.

## Benchmarks y rendimiento

El autor reporta un unico dato de evaluacion en la model card:

| Metrica | Valor |
|---|---|
| Mediana de exactitud (evaluacion de una etapa) | 0,6925 |
| Mediana de exactitud de la variante medium (referencia) | 0,8575 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamano (5,3M de parametros, aproximadamente 21 MB en fp32), cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer (RTX 4090, RTX 3060, etc.) o incluso CPU; no se requieren A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y en CPU.
- Opciones de despliegue: `transformers` (PyTorch) con `PPOCRV6SmallRecForTextRecognition`, y build ONNX para navegador (`Titlehhhh/captchaocr-ppocrv6-small_onnx`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (mediana exactitud, 1 etapa) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CaptchaOCR PP-OCRv6 small (este modelo) | 5,3M | No disponible | 0,6925 | Apache-2.0 | Hugging Face + ONNX |
| Titlehhhh/captchaocr-ppocrv6-medium | No disponible | No disponible | 0,8575 | Apache-2.0 (segun model card del autor) | Hugging Face |
| PaddlePaddle/PP-OCRv6_small_rec_safetensors (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- El autor advierte explicitamente de que no es un reemplazo directo de la variante medium: la mediana de exactitud en evaluacion de una etapa es 0,6925 frente a 0,8575.
- Falla en alfabeto cirilico y en fuentes estilizadas, segun la model card.
- Vocabulario cerrado de 18.762 clases: cualquier caracter fuera de ese conjunto no puede reconocerse correctamente.
- Riesgo de alucinacion en OCR: al ser un modelo de clasificacion por secuencia, puede producir cadenas plausibles pero incorrectas en imagenes ruidosas o fuera de distribucion.
- Sesgo hacia el dominio del dataset CaptchaOCR (captchas, posiblemente con estilos tipograficos concretos); el rendimiento en otros dominios no esta documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base `PaddlePaddle/PP-OCRv6_small_rec_safetensors` y del dataset CaptchaOCR.
- No se documentan idiomas soportados ni longitud de contexto; no hay informacion sobre cuantizaciones disponibles.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y el repositorio figura con 0.0 GB de tamano; conviene verificar la integridad de los pesos antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Titlehhhh/captchaocr-ppocrv6-small
- Variante medium: https://huggingface.co/Titlehhhh/captchaocr-ppocrv6-medium
- Build ONNX: https://huggingface.co/Titlehhhh/captchaocr-ppocrv6-small_onnx
- Modelo base: `PaddlePaddle/PP-OCRv6_small_rec_safetensors` (referenciado en la model card; no se proporciona URL directa)
