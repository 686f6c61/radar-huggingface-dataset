# Titlehhhh/captchaocr-ppocrv6-small

## Resumen

CaptchaOCR PP-OCRv6 small es un modelo de reconocimiento de texto en imágenes (image-to-text) especializado en la lectura de captchas, desarrollado por el usuario Titlehhhh. Se trata de un ajuste fino del modelo base `PaddlePaddle/PP-OCRv6_small_rec_safetensors` sobre el dataset propio `Titlehhhh/captchaocr-dataset`, orientado a captchas de estilos concretos, con soporte declarado para inglés y ruso.

El checkpoint tiene 5.298.906 parámetros y una cabeza de salida de 18.762 clases, lo que lo sitúa como un modelo pequeño y ligero pensado para inferencia rápida. Esta versión corresponde a la época 1, paso 1788 (`small_kd_all_v2`), entrenada sobre 22 tipos de captcha, incluidos los estilos "sonar". El autor advierte explícitamente de que no es un reemplazo directo de la variante medium y de que falla en cirílico y en fuentes estilizadas.

Su relevancia radica en que ofrece un pipeline completo y reproducible (procesador de imagen más modelo de reconocimiento) con licencia Apache-2.0 y exportación ONNX fp16 para navegador, lo que facilita su integración en demos y flujos de automatización donde se necesite resolver captchas de estilos específicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PP-OCRv6 small rec (reconocimiento de texto, base `PaddlePaddle/PP-OCRv6_small_rec_safetensors`) |
| Parametros totales | 5.298.906 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a texto, sin contexto de texto) |
| Tipos de cuantizacion | fp16 (exportacion ONNX para navegador); otras no disponibles |
| Idiomas soportados | en, ru (segun la model card; el autor indica que falla en cirilico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal); ONNX fp16 en repo separado |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura de reconocimiento de texto de PP-OCRv6 en su variante small, con 5,3 millones de parámetros y una cabeza de clasificación de 18.762 clases de salida. Se ha ajustado mediante fine-tuning sobre el dataset `Titlehhhh/captchaocr-dataset`, en una ejecución denominada `small_kd_all_v2` (época 1, paso 1788), entrenada sobre 22 tipos de captcha, incluidos los estilos "sonar". El autor menciona que el entrenamiento de la variante small se realizó con destilación de conocimiento (por el sufijo `kd`) y que es una ejecución separada de la variante medium (`all24_v1`).

No se detallan en la información disponible el número de tokens o imágenes de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO, algo esperable en un modelo de reconocimiento de texto. La innovación destacable es la exportación a ONNX fp16 para ejecución en navegador y la integración con la librería `transformers` mediante las clases `PPOCRV6SmallRecForTextRecognition` y `PPOCRV6SmallRecImageProcessor`.

## Capacidades

- Reconocimiento de texto en imágenes (image-to-text) orientado a captchas.
- Salida de texto a partir de una imagen RGB mediante el procesador y el modelo.
- Soporte declarado de inglés y ruso, aunque el autor advierte de fallos en cirílico.
- Especialización en 22 estilos de captcha, incluidos los estilos "sonar".
- Integración con `transformers` y exportación ONNX fp16 para demo en navegador.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo de razonamiento.

## Casos de uso

- Automatización de pruebas sobre captchas propios: el modelo puede resolver captchas generados por los 22 estilos entrenados, útil para validar pipelines de registro o login en entornos de test controlados.
- Demo interactiva en navegador: gracias a la exportación ONNX fp16, se puede desplegar la demo en el navegador del usuario sin backend, como muestra el enlace del autor.
- Extracción de texto en imágenes de captcha de videojuegos (etiqueta "minecraft"): el modelo reconoce captchas de plugins concretos, lo que permite automatizar tareas repetitivas en entornos de juego.
- Integración en pipelines de OCR especializados: al ser un modelo de 5,3M parámetros, puede ejecutarse en CPU o GPU modesta dentro de un servicio de reconocimiento de texto para estilos concretos.
- Filtrado y limpieza de datasets de captchas: puede usarse para etiquetar automáticamente imágenes de captcha y construir datasets etiquetados.
- Evaluación comparativa de modelos OCR: sirve como referencia ligera frente a modelos más grandes en tareas de reconocimiento de texto estilizado.

## Benchmarks y rendimiento

Evaluación de una etapa sobre 22 estilos reservados (split separado de la evaluación de 27 tipos de la variante medium):

| Receta de una etapa, 22 estilos | Exactitud mediana | Exactitud micro | CER |
|---|---:|---:|---:|
| PP-OCRv6 small fine-tuned (`small_kd_all_v2`) | 0,6925 | 0,5300 | 0,0754 |

El autor indica que la variante medium publicada (`all24_v1`) no se ha evaluado en este split, por lo que las dos fichas no son directamente comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3M parámetros en fp32 ocupa del orden de decenas de MB, y en fp16 aún menos. Cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en cualquier GPU consumer (por ejemplo, RTX 3060 o superior) sin problemas.
- Cabe en GPU consumer: sí, en todas las gamas actuales.
- Opciones de despliegue: `transformers` (clases `PPOCRV6SmallRecForTextRecognition` y `PPOCRV6SmallRecImageProcessor`), exportación ONNX fp16 para navegador; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CaptchaOCR PP-OCRv6 small (este) | 5,3M | no aplica (image-to-text) | Exactitud mediana 0,6925; CER 0,0754 en 22 estilos | Apache-2.0 | Hugging Face + ONNX navegador |
| CaptchaOCR PP-OCRv6 medium (`all24_v1`) | no disponible | no aplica | No evaluado en el split de 22 estilos | Apache-2.0 | Hugging Face |
| PP-OCRv6 small rec (base) | no disponible | no aplica | No disponible | no disponible | `PaddlePaddle/PP-OCRv6_small_rec_safetensors` |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El autor advierte de que este checkpoint no es un reemplazo directo de la variante medium y falla en cirílico y en fuentes estilizadas.
- El entrenamiento corresponde a la época 1 (paso 1788), por lo que puede estar infraentrenado respecto a ejecuciones más largas.
- La evaluación se realizó sobre 22 estilos reservados; el rendimiento en estilos no vistos puede degradarse.
- La exactitud micro es de 0,5300, lo que implica una tasa de acierto limitada en el conjunto evaluado.
- Riesgo de alucinación en el sentido de reconocer caracteres incorrectos en imágenes ambiguas o con ruido.
- La licencia de los pesos es Apache-2.0, pero las imágenes del dataset siguen la licencia del plugin upstream de cada una, por lo que el dataset es mixto; conviene revisar el `NOTICE` antes de uso comercial.
- No se declaran capacidades de tool calling, agentes ni razonamiento multi-paso, por lo que no es adecuado para tareas de ese tipo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Titlehhhh/captchaocr-ppocrv6-small
- Variante medium: https://huggingface.co/Titlehhhh/captchaocr-ppocrv6-medium
- Exportación ONNX fp16: https://huggingface.co/Titlehhhh/captchaocr-ppocrv6-small_onnx
- Demo en navegador: https://titlehhhh.github.io/CaptchaOCR/demo/
- Repositorio GitHub: https://github.com/Titlehhhh/CaptchaOCR
- Aviso de licencias (NOTICE): https://github.com/Titlehhhh/CaptchaOCR/blob/main/NOTICE
- Dataset: https://huggingface.co/datasets/Titlehhhh/captchaocr-dataset
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec_safetensors
