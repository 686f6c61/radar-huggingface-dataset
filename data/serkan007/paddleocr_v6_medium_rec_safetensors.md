# Serkan007/PaddleOCR_v6_medium_rec_safetensors

## Resumen

PaddleOCR v6 medium rec es un modelo de reconocimiento óptico de caracteres (OCR) especializado en la tarea de reconocimiento de texto (text recognition), es decir, la conversión de recortes de imagen que contienen una línea de texto en la cadena de caracteres correspondiente. Forma parte de la familia PP-OCRv6 desarrollada por el equipo de PaddlePaddle (Baidu), y esta variante concreta ha sido redistribuida en formato safetensors por el usuario Serkan007 en Hugging Face. El modelo está pensado para integrarse en pipelines OCR completos junto con un detector de texto, y destaca por su reducido tamaño: 19.176.118 parámetros (aproximadamente 19,2 millones).

La relevancia de esta familia radica en su eficiencia: según la model card, PP-OCRv6 abarca desde 1,5 hasta 34,5 millones de parámetros y, según el autor, supera a modelos de visión-lenguaje (VLM) de escala de miles de millones de parámetros en tareas de OCR. Esto lo convierte en una opción atractiva para despliegues en producción con requisitos de latencia y coste ajustados, incluyendo entornos de borde o GPU de consumo.

El modelo se distribuye bajo licencia Apache 2.0, con soporte declarado para inglés y chino, y está etiquetado con el pipeline image-to-text. El repositorio ocupa 0,1 GB y registra un volumen de descargas muy bajo (47 en el momento de la consulta), lo que sugiere que se trata de una conversión reciente y poco difundida del modelo original de PaddlePaddle.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal para reconocimiento de texto de PaddleOCR (PP-OCRv6, variante medium rec); detalles internos no disponibles |
| Parámetros totales | 19.176.118 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de su pertenencia a la familia PP-OCRv6 de PaddleOCR y de su función como módulo de reconocimiento de texto. Se trata de una red especializada en image-to-text que procesa recortes de imagen de líneas de texto y produce la transcripción correspondiente. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de ajuste como RLHF o DPO (poco habituales en modelos OCR).

La model card del proyecto original menciona el título "PP-OCRv6: From 1.5M to 34.5M Parameters, Surpassing Billion-Scale VLMs on OCR Tasks", lo que indica que la familia se diseñó con un enfoque de eficiencia paramétrica orientado a superar a VLM de gran escala en tareas específicas de OCR. No obstante, no se aportan detalles sobre innovaciones técnicas concretas (tipo de atención, decodificación, etc.) en la información disponible.

## Capacidades

- Reconocimiento de texto en imágenes (text recognition) para líneas de texto recortadas, en inglés y chino.
- Conversión image-to-text dentro de un pipeline OCR, habitualmente precedido de un detector de texto.
- Integración con la librería PaddleOCR y con el ecosistema PaddlePaddle.
- Pesos en formato safetensors, lo que facilita su carga en frameworks compatibles.
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso, agentes, visión general, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Digitalización de documentos escaneados: el modelo transcribe líneas de texto de facturas, contratos o formularios una vez detectadas por un módulo de detección, permitiendo construir pipelines OCR completos con PaddleOCR.
- Extracción de texto en aplicaciones móviles o de borde: con solo 19,2 millones de parámetros, puede ejecutarse en dispositivos con recursos limitados para tareas de lectura de tickets, etiquetas o carteles.
- Procesamiento de imágenes en lote para archivística: digitalización masiva de fondos documentales en inglés y chino, con coste computacional reducido frente a VLM de gran escala.
- Preprocesamiento para pipelines de datos: transcripción de capturas o imágenes para alimentar sistemas de búsqueda, indexación o análisis posteriores.
- Automatización de la entrada de datos en back office: lectura de formularios y documentos administrativos en inglés y chino para reducir la transcripción manual.
- Integración en sistemas de accesibilidad: conversión de texto presente en imágenes a texto legible por lectores de pantalla o sistemas de síntesis de voz.
- Verificación de calidad en impresión o manufactura: lectura de códigos, etiquetas y marcas de texto en líneas de producción con latencia baja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 19,2 millones de parámetros y pesos en safetensors, el modelo es muy ligero y previsiblemente cabe en GPUs de consumo con varios GB de VRAM, aunque no se confirma en la información.
- GPU recomendadas: no disponible; por tamaño, es apto para GPUs de consumo tipo RTX 3060/4090 y para GPUs de datacenter (A100, H100) sin problema, pero no se aportan datos oficiales.
- Cabe en GPU de consumo: muy probablemente sí, dado el reducido número de parámetros, aunque no se especifica en la información.
- Opciones de despliegue: PaddleOCR/PaddlePaddle (librería declarada); no se confirman vLLM, llama.cpp, Ollama ni TGI, que no están orientados a este tipo de modelo OCR.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PaddleOCR v6 medium rec (este modelo) | 19,2 M | no aplica (OCR) | en, zh | Apache 2.0 | Hugging Face (Serkan007) |
| PP-OCRv6 small rec (original PaddlePaddle) | menor (familia desde 1,5 M) | no aplica (OCR) | en, zh | Apache 2.0 | Hugging Face (PaddlePaddle) |
| VLM de escala de miles de millones (p. ej. familia Qwen-VL) | miles de millones | variable | multilingüe | variable | Hugging Face |

La comparativa con VLM de gran escala se basa únicamente en la afirmación de la model card de que PP-OCRv6 supera a modelos de miles de millones de parámetros en tareas OCR; no se dispone de cifras concretas para respaldar la comparación.

## Limitaciones y advertencias

- Solo reconoce texto en inglés y chino según los metadatos; no se garantiza soporte para otros idiomas.
- Es un módulo de reconocimiento, no un sistema OCR completo: requiere un detector de texto previo para funcionar sobre imágenes completas.
- No se documentan sesgos específicos, pero como modelo entrenado con datos de PaddleOCR puede heredar los sesgos de su corpus original.
- Riesgo de alucinación o errores de transcripción en imágenes de baja calidad, tipografías inusuales o texto manuscrito; no se aportan métricas de precisión.
- Licencia Apache 2.0, que permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar los términos del proyecto original de PaddlePaddle.
- Repositorio con muy pocas descargas (47) y sin likes, lo que sugiere escasa validación comunitaria de esta conversión concreta a safetensors.
- No se especifican requisitos de versión de PaddleOCR ni compatibilidad con otras librerías.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Serkan007/PaddleOCR_v6_medium_rec_safetensors
- Modelo original en Hugging Face: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec_safetensors
- Repositorio GitHub de PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Cuenta de X de PaddlePaddle: https://x.com/PaddlePaddle
- Paper referenciado (arXiv:2606.13108): https://arxiv.org/abs/2606.13108
