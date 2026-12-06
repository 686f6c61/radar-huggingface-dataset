# Titlehhhh/captchaocr-ppocrv6

## Resumen

CaptchaOCR PP-OCRv6 es un ajuste fino (fine-tune) del modelo de reconocimiento de texto PP-OCRv6 en su variante medium de PaddlePaddle, especializado en la lectura de imágenes de captcha, principalmente bandas de respuesta recortadas de captchas de plugins de Minecraft. Lo desarrolla el usuario Titlehhhh y se publica bajo licencia Apache 2.0. El modelo resuelve el problema concreto de transcribir cadenas cortas de letras latinas, dígitos y parte del alfabeto cirílico a partir de imágenes ruidosas con líneas, desplazamientos por carácter y fondos coloreados.

Con 19.186.154 parámetros (aproximadamente 19,2 millones) y un tamaño de repositorio de 0,2 GB, es un modelo compacto de reconocimiento óptico de caracteres (OCR) orientado a inferencia ligera. Emplea una arquitectura de reconocimiento de texto con decodificación CTC y un diccionario de 18.762 clases. El modelo base es PaddlePaddle/PP-OCRv6_medium_rec_safetensors y se distribuye en formato safetensors para la librería transformers, con pipeline image-to-text.

Su relevancia actual reside en que ofrece un reconocimiento de captchas específico de dominio con métricas publicadas y honestas: un exact match mediano de 0,8875 y un CER mediano de 0,0344 sobre 18 estilos evaluados, incluyendo seis plugins nunca vistos en entrenamiento. Es una pieza útil para pipelines de automatización de pruebas o investigación sobre robustez de captchas, no un OCR de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Reconocimiento de texto PP-OCRv6 (variante medium rec) con decodificación CTC |
| Parámetros totales | 19.186.154 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a texto; entrada redimensionada a 48 × 320 píxeles) |
| Tipos de cuantización | no disponible en la información proporcionada |
| Idiomas soportados | en, ru (letras latinas, dígitos y 52 de 66 letras cirílicas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Clases CTC | 18.762 |
| Modelo base | PaddlePaddle/PP-OCRv6_medium_rec_safetensors |
| Pipeline | image-to-text |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo parte de PP-OCRv6 en su variante medium de reconocimiento, un reconocedor de texto basado en redes convolucionales y recurrentes con salida CTC, adaptado aquí al ecosistema transformers mediante las clases PPOCRV6SmallRecForTextRecognition y PPOCRV6SmallRecImageProcessor. La entrada se redimensiona a 48 × 320 píxeles, se normaliza y se decodifica con CTC codicioso (greedy) usando el diccionario de 18.762 entradas definido en preprocessor_config.json. La salida se expone en last_hidden_state, lo que permite decodificación manual además de la función post_process_text_recognition.

El ajuste fino se realizó sobre el dataset Titlehhhh/captchaocr-dataset, que cubre 18 estilos evaluados: 11 estilos del snapshot publicado del dataset, un estilo no publicado (LimboFilter/digits) y seis plugins reservados para validación (held-out). El conjunto de evaluación contiene 11.400 imágenes, de las cuales 9.000 pertenecen a plugins no vistos en entrenamiento, lo que permite medir la generalización a estilos nuevos. No se detalla en la información disponible el número de tokens ni la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO, algo poco habitual en modelos de OCR.

## Capacidades

- Reconocimiento de texto en imágenes de captcha, principalmente sobre un recorte ajustado de la banda de respuesta (ROI del dataset).
- Manejo de imágenes ruidosas con líneas, desplazamientos por carácter y fondos coloreados.
- Reconocimiento de letras latinas y dígitos.
- Reconocimiento de 52 de las 66 letras cirílicas: las 33 mayúsculas y 19 minúsculas.
- Decodificación CTC con puntuación de confianza por muestra (por ejemplo, score 0,96 en el ejemplo de la model card).
- Funcionamiento sobre 18 estilos evaluados, con generalización medida a seis plugins no vistos.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente de imagen a texto.
- No soporta visión general ni audio; su dominio es exclusivamente el reconocimiento de cadenas cortas en captchas.
- No produce caracteres fuera de character_list.txt.

## Casos de uso

- Automatización de pruebas de extremo a extremo en servidores de Minecraft: el modelo lee la banda de respuesta de captchas de plugins como AnBot, haq/mapcha o Minecaptcha, permitiendo que los pipelines de test se autentiquen sin intervención humana. Su exact match de 0,9950 en AnBot y 0,9550 en haq/mapcha lo hacen adecuado para este escenario.
- Investigación sobre robustez de captchas: con métricas por estilo y por plugin held-out (0,57–0,98 de exact match), sirve para evaluar qué familias visuales resisten mejor a un OCR ajustado y orientar el rediseño de captchas.
- Moderación y filtrado de bots en comunidades: integrado con el cropper del proyecto, permite clasificar respuestas de captcha en tiempo de registro con una latencia baja gracias a sus 19,2 millones de parámetros.
- Procesamiento por lotes de captchas históricos: al ser un modelo compacto de 0,2 GB, puede desplegarse en CPU o GPU modesta para transcribir grandes volúmenes de imágenes almacenadas y construir datasets etiquetados.
- Extracción de texto en imágenes de estilo captcha para tareas de anotación: el modelo puede preetiquetar bandas de respuesta y reducir el esfuerzo manual de revisión, con la salvedad de que los estilos alejados del entrenamiento bajan al 0,57–0,98.
- Componente de un pipeline OCR específico de dominio: combinado con un cropper previo, lee captchas de mapas y códigos de plugins de la misma familia visual, con 6 de 6 capturas reales leídas correctamente cuando se aplica el recorte.
- Validación de sistemas anti-bot en entornos controlados: permite medir la tasa de éxito de un atacante automatizado contra distintos plugins y priorizar la sustitución de los más vulnerables.

## Benchmarks y rendimiento

Resultados tras decodificación CTC codiciosa sobre 11.400 imágenes de 18 estilos (200 filas por estilo entrenado y 1.500 por plugin held-out). La mediana se toma sobre las 18 puntuaciones por estilo; la media micro cuenta todas las imágenes, de las cuales 9.000 pertenecen a plugins no vistos.

| Métrica | Puntuación |
|---|---:|
| Exact match mediano (18 estilos) | 0,8875 |
| CER mediano | 0,0344 |
| Exact match micro (11.400 imágenes) | 0,7797 |
| CER micro | 0,0755 |

Plugins nunca vistos en entrenamiento:

| Plugin | Estilo | Exact | CER |
|---|---|---:|---:|
| CaptchaVerifyZ | map | 0,9780 | 0,0045 |
| Minecaptcha | map | 0,9373 | 0,0162 |
| BotFilter | map | 0,8140 | 0,0508 |
| sonar | legacy | 0,7693 | 0,0793 |
| sonar | complex | 0,6253 | 0,1293 |
| sonar | standard | 0,5707 | 0,1671 |

Resultados por estilo en los estilos entrenados (hold-out de 200 muestras por estilo):

| Estilo | Exact | CER |
|---|---:|---:|
| Archy-X/Krypton/map | 1,0000 | 0,0000 |
| ringoame196-s-mcPlugin/ReproductionCAPTCHA/map | 1,0000 | 0,0000 |
| irootdev/AnBot/captcha | 0,9950 | 0,0017 |
| haq/mapcha/map | 0,9550 | 0,0112 |
| GalleryCaptcha/ru-web | 0,9250 | 0,0150 |
| just-captcha/ProstoCaptcha/map | 0,9150 | 0,0150 |
| LimboFilter/digits (no publicado) | 0,8900 | 0,0288 |
| GalleryCaptcha/ru-symbols | 0,8850 | 0,0400 |
| LimboFilter/symbols | 0,8000 | 0,0783 |
| LagBug/XProtect/code | 0,3600 | 0,1542 |
| LagBug/XProtect/map | 0,2700 | 0,1850 |
| InstantlyMoist/Captcha/textcaptcha | 0,2400 | 0,4220 |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 19,2 millones de parámetros, la huella en memoria es mínima; en precisión completa (fp32) los pesos ocupan aproximadamente 77 MB, y en fp16 unos 38 MB. La memoria adicional depende del tamaño de lote y de las activaciones, pero es muy reducida.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo no requiere A100 ni H100. Una RTX 4090, RTX 3090 o incluso una GTX 1660 pueden ejecutarlo con holgura. También es viable en CPU para lotes pequeños.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo con al menos 1 GB de VRAM libre, e incluso en sistemas integrados.
- Opciones de despliegue: transformers (clases PPOCRV6SmallRecForTextRecognition y PPOCRV6SmallRecImageProcessor), con posibilidad de exportación a otros runtimes; el tag endpoints_compatible sugiere compatibilidad con endpoints de Hugging Face. No se detalla soporte explícito para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño del modelo y la resolución de entrada (48 × 320), se espera una latencia de milisegundos por imagen en GPU y de decenas de milisegundos en CPU, aunque no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CaptchaOCR PP-OCRv6 (este) | 19,2 M | 48 × 320 píxeles | Exact mediano 0,8875; CER 0,0344 | Apache 2.0 | Hugging Face |
| PaddlePaddle/PP-OCRv6_medium_rec_safetensors (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| OCR genéricos tipo Tesseract o EasyOCR | variable | variable | no comparable en captchas específicos | variable | amplia |

No se dispone en la información proporcionada de resultados de benchmarks de modelos alternativos sobre el mismo conjunto de captchas, por lo que la comparación cuantitativa con competidores directos no está disponible.

## Limitaciones y advertencias

- Cuatro de los doce estilos entrenados reciben el fotograma completo en lugar de la banda, y tres de ellos son los más débiles: XProtect/code 0,36, XProtect/map 0,27 y textcaptcha 0,24. El cuarto, AnBot/captcha, alcanza 0,9950, por lo que la dificultad no depende solo del tipo de entrada.
- La mediana está dominada por los estilos fáciles: siete de los doce estilos entrenados puntúan 0,89 o más. Para estilos alejados del entrenamiento debe consultarse la tabla de held-out, con un rango de 0,57 a 0,98 de exact match.
- Las capturas de pantalla requieren un recorte previo: con un fotograma crudo solo 2 de 6 capturas reales se leen correctamente, frente a 6 de 6 con el cropper del proyecto. El cropper se distribuye con el código, no con los pesos.
- El modelo no resuelve tres tipos que dibujan un número como palabra mientras la respuesta es numérica (ru-numberword, ru-numberword-caption y LimboFilter/map); esos casos requieren un paso de resolución semántica, no OCR.
- Catorce letras cirílicas minúsculas no son clases del modelo: б, г, ё, ж, з, й, л, у, ф, х, щ, ъ, э, ю. Cualquier carácter fuera de character_list.txt nunca se produce.
- Riesgo de alucinación: al ser un modelo CTC restringido al diccionario, no genera texto libre, pero puede producir cadenas plausibles incorrectas en imágenes de baja calidad o estilos no vistos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse que el modelo base PP-OCRv6 y el dataset subyacente mantengan condiciones compatibles.
- Sesgos conocidos: el entrenamiento está centrado en captchas de plugins de Minecraft y en los idiomas en y ru, por lo que su rendimiento fuera de ese dominio no está garantizado.
- Para producción, conviene validar el modelo sobre una muestra representativa del estilo objetivo antes de desplegarlo, dado el amplio rango de exact match entre estilos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Titlehhhh/captchaocr-ppocrv6
- Dataset: https://huggingface.co/datasets/Titlehhhh/captchaocr-dataset
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec_safetensors
- Imagen de presentación: https://huggingface.co/datasets/Titlehhhh/captchaocr-dataset/resolve/main/assets/model_hero.png
