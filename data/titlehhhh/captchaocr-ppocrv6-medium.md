# Titlehhhh/captchaocr-ppocrv6-medium

## Resumen

CaptchaOCR PP-OCRv6 medium es un modelo de reconocimiento óptico de caracteres (OCR) especializado en captchas de plugins anti-bot de Minecraft. Lo desarrolla el usuario Titlehhhh y se obtiene mediante fine-tuning del reconocedor PaddlePaddle/PP-OCRv6_medium_rec_safetensors (Apache-2.0). El modelo resuelve un problema muy acotado: leer la banda de respuesta (o el fotograma completo cuando el estilo no tiene banda) de captchas generados por plugins anti-bot, algo que los OCR genéricos fallan a menudo por el ruido, las líneas de interferencia y las fuentes deformadas.

Con 19.186.154 parámetros, un checkpoint de 77 MB y un diccionario de salida de 18.762 clases, el modelo cubre letras latinas, dígitos y las letras cirílicas presentes en el dataset de entrenamiento. La entrada se redimensiona a 48 × 320 píxeles y la decodificación se realiza mediante CTC, lo que permite integrarlo en pipelines ligeros de inferencia. Su relevancia actual radica en que ofrece una alternativa abierta y de bajo coste computacional a soluciones propietarias de resolución de captchas, con métricas publicadas sobre un conjunto de evaluación de 18 estilos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocedor OCR PP-OCRv6 (red convolucional con cabeza CTC), clase `PPOCRV6SmallRecForTextRecognition` |
| Parametros totales | 19.186.154 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo imagen-a-texto; entrada fija de 48 × 320 píxeles) |
| Tipos de cuantizacion | No disponible en la model card; existe exportación ONNX en fp16 |
| Idiomas soportados | Inglés (en) y ruso (ru); latín, dígitos y cirílico (mayúsculas y 14 minúsculas del diccionario) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (transformers); exportación ONNX fp16 disponible en repo separado |

## Arquitectura y entrenamiento

El modelo parte del reconocedor PP-OCRv6 medium de PaddlePaddle, una arquitectura de reconocimiento de texto de una sola etapa con cabeza CTC. La cabeza CTC se amplió de 18.710 a 18.762 clases mediante la opción `--expand-charset`, añadiendo 14 letras cirílicas minúsculas presentes en el dataset. La entrada se procesa redimensionando la imagen a 48 × 320 píxeles, con normalización y decodificación CTC sobre el diccionario de 18.762 entradas definido en `preprocessor_config.json`.

El fine-tuning se realizó sobre 12 estilos de captcha, con 1.500 filas por estilo (200 reservadas para validación), 5 épocas, batch de 32 y tasa de aprendizaje de 8e-6, seleccionando el mejor checkpoint en la época 4. Se excluyeron tres estilos de tipo palabra-a-número, que requieren un paso de resolución adicional y no son abordables solo con OCR. El dataset de entrenamiento es sintético: imágenes renderizadas por los generadores del proyecto para reproducir captchas de plugins anti-bot de Minecraft, con 27 tipos de 13 plugins y 270.000 filas en 14 shards parquet (19 tipos con `roi` de banda de respuesta).

## Capacidades

- Reconocimiento de texto en una línea por imagen, sobre bandas de respuesta recortadas o fotogramas completos.
- Lectura de bandas con ruido, líneas de interferencia y fondos coloreados.
- Cobertura de letras latinas, dígitos y cirílico (mayúsculas y 14 minúsculas del diccionario).
- Decodificación CTC integrada en el procesador (`post_process_text_recognition`) o manual con `character_list.txt`.
- Estilos cercanos a los plugins entrenados (12 estilos de entrenamiento).
- Exportación ONNX fp16 para ejecución en navegador.
- No soporta estilos palabra-a-número (donde la respuesta son dígitos pero la imagen muestra una palabra): requieren un paso de resolución aparte.
- No soporta caracteres fuera del diccionario de 18.762 clases ni estilos ausentes del entrenamiento.
- No incluye el recortador automático en los pesos: el cropper se distribuye con el código del proyecto.

## Casos de uso

- Resolución de captchas en herramientas de automatización de servidores de Minecraft: el modelo lee la banda de respuesta recortada y devuelve el texto en una sola pasada, con 77 MB de checkpoint y 19,1M de parámetros, adecuado para ejecutarse en el mismo servidor que aloja el bot.
- Pipeline de OCR con recortador automático: combinando el cropper incluido en el código del proyecto con el reconocedor se obtiene un 62,26 % de respuestas exactas de extremo a extremo sobre 840 fotogramas de 21 estilos, frente al 66,79 % del techo con banda de respuesta perfecta.
- Evaluación de robustez de plugins anti-bot: los estilos con peor rendimiento (InstantlyMoist 0,240, XProtect/map 0,270, XProtect/code 0,360) permiten a los desarrolladores de plugins identificar qué diseños resisten mejor el OCR y priorizar mejoras.
- Demo en navegador sin backend: la exportación ONNX fp16 permite ejecutar el reconocimiento en el cliente, útil para pruebas interactivas o herramientas de diagnóstico de captchas.
- Generación de datasets etiquetados: el modelo puede preetiquetar captchas sintéticos o reales para acelerar la construcción de nuevos conjuntos de entrenamiento, revisando manualmente los estilos con menor exactitud.
- Investigación en OCR de dominio específico: sirve como punto de partida para fine-tuning sobre otros estilos de captcha o alfabetos, dado que la licencia Apache-2.0 permite uso comercial y modificación.
- Monitorización de calidad de captchas en producción: integrado en un servicio que comprueba periódicamente si los captchas de un plugin son legibles por OCR, con métricas de CER (0,0344 en el split de evaluación).

## Benchmarks y rendimiento

Evaluación sobre 18 estilos (12 estilos entrenados con filas reservadas y 6 tipos no vistos de 4 plugins), sobre bandas de respuesta recortadas. Estas cifras corresponden al split antiguo de 18 estilos, no a un benchmark de 27 tipos; el modelo medium publicado se entrenó solo con 12 estilos.

| Metrica | Valor |
|---|---:|
| Exactitud mediana (median exact) | 0,8875 |
| Exactitud micro (micro exact) | 0,7797 |
| CER | 0,0344 |

Evaluación de extremo a extremo sobre 840 fotogramas de 21 estilos:

| Entrada al reconocedor | Respuesta exacta |
|---|---:|
| Banda de respuesta ground-truth (techo) | 66,79 % |
| Recortador automático | 62,26 % |
| Fotograma completo | 43,57 % |

Estilos con mejor rendimiento: `Krypton/map` 1,000, `ReproductionCAPTCHA` 1,000, `AnBot` 0,995, `CaptchaVerifyZ` 0,978. Estilos con peor rendimiento: `InstantlyMoist` 0,240, `XProtect/map` 0,270, `XProtect/code` 0,360, `sonar/standard` 0,571.

Comparación con PP-OCRv6 small: en una evaluación separada de una etapa sobre 22 estilos reservados, small pierde 16,5 puntos de exactitud mediana (0,6925 frente a 0,8575). La puntuación de medium corresponde al checkpoint publicado `universal_v1`; la de small, a `small_kd_all_v2` (época 1, paso 1788), en su propia ejecución sobre 22 tipos de entrenamiento que incluyen los estilos sonar.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (checkpoint de 77 MB y 19,1M de parámetros); en fp16 o ONNX fp16, alrededor de 40-50 MB de pesos más buffers de activación.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo cabe en GPUs integradas y en CPU. Para lotes grandes, una RTX 4090 o A100 desperdicia capacidad, pero acelera el throughput de forma proporcional.
- Cabe en cualquier GPU consumer, incluidas GTX 1050, RTX 3050 o superiores, y en CPU con latencia aceptable para uso interactivo.
- Opciones de despliegue: transformers (PyTorch), exportación ONNX fp16 para navegador (repo `Titlehhhh/captchaocr-ppocrv6-medium_onnx`), y despliegue en CPU con ONNX Runtime. No se documentan recetas para vLLM, llama.cpp ni Ollama, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CaptchaOCR PP-OCRv6 medium (este) | 19,19M | Imagen 48 × 320 | Median exact 0,8875; CER 0,0344 (18 estilos) | Apache-2.0 | Hugging Face + ONNX |
| PP-OCRv6 medium base (PaddlePaddle) | No disponible | Imagen 48 × 320 (aprox.) | No disponible para captchas | Apache-2.0 | Hugging Face |
| PP-OCRv6 small fine-tune (mismo proyecto) | No disponible | Imagen 48 × 320 (aprox.) | Median exact 0,6925 (22 estilos reservados) | Apache-2.0 | Hugging Face |
| OCR genéricos (Tesseract, PaddleOCR general) | No aplica | Variable | No disponible en la información proporcionada | Apache-2.0 / BSD | Amplia |

El modelo se distingue de los OCR genéricos por estar especializado en captchas de Minecraft con ruido y líneas de interferencia, y del PP-OCRv6 medium base por el diccionario ampliado a 18.762 clases con cirílico minúsculas y el fine-tuning sobre 12 estilos de captcha.

## Limitaciones y advertencias

- Los estilos sin banda de respuesta se leen como fotogramas completos y obtienen las puntuaciones más bajas (43,57 % de extremo a extremo frente al 66,79 % con banda perfecta).
- El recortador automático es el cuello de botella de extremo a extremo, no el reconocedor.
- PP-OCRv6 small no es un reemplazo directo de medium: pierde 16,5 puntos de exactitud mediana en la evaluación separada de 22 estilos.
- En 3 estilos de tipo palabra-a-número el OCR obtiene un 0 %; el resolutor `webapp/numberword.py` resuelve el 100 % de las filas de etiquetas locales en esos tipos, pero no basta hasta añadirlos al fine-tuning.
- No hay garantía sobre estilos ausentes del entrenamiento (solo se entrenó con 12 estilos).
- No soporta caracteres fuera del diccionario de 18.762 clases.
- El recortador automático no está incluido en los pesos: se distribuye con el código del proyecto.
- Discrepancias en el dataset pendientes de revisión: las etiquetas locales de `InstantlyMoist/Captcha/textcaptcha` tienen `answer` igual al reverso de `text` en 2.567 de 10.000 filas, mientras que el inventario publicado reporta 0 filas así; las etiquetas locales de `haq/mapcha/map` llevan `roi` en todas las 10.000 filas, mientras que el inventario publicado reporta 9.984 con `roi` y 16 sin él.
- La licencia Apache-2.0 permite uso comercial, pero el modelo está orientado a un dominio muy específico (captchas de Minecraft) y su uso fuera de ese dominio no está validado.
- Riesgo de alucinación: como OCR, puede devolver texto plausible pero incorrecto en estilos ruidosos; conviene validar la salida en producción.
- Sesgos conocidos: no se documentan sesgos específicos, pero el rendimiento depende fuertemente del estilo de captcha y del idioma (en/ru).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Titlehhhh/captchaocr-ppocrv6-medium
- Exportación ONNX fp16: https://huggingface.co/Titlehhhh/captchaocr-ppocrv6-medium_onnx
- Dataset: https://huggingface.co/datasets/Titlehhhh/captchaocr-dataset
- Repositorio GitHub: https://github.com/Titlehhhh/CaptchaOCR
- Documentación del dataset: https://github.com/Titlehhhh/CaptchaOCR/blob/main/docs/DATASET.md
- Documentación de entrenamiento: https://github.com/Titlehhhh/CaptchaOCR/blob/main/docs/TRAINING.md
- Demo en navegador: https://titlehhhh.github.io/CaptchaOCR/demo/
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec_safetensors
