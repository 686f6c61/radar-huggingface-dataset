# Titlehhhh/captchaocr-ppocrv6-medium

## Resumen

CaptchaOCR PP-OCRv6 medium es un modelo de reconocimiento de texto (OCR) especializado en captchas de plugins anti-bot de Minecraft, desarrollado por el usuario Titlehhhh. Se trata de un fine-tuning del reconocedor PP-OCRv6 medium de PaddlePaddle sobre un dataset sintético propio (`Titlehhhh/captchaocr-dataset`), con 19.186.154 parámetros y un checkpoint de 77 MB. El modelo está diseñado para leer bandas de respuesta recortadas o fotogramas completos de captchas renderizados por 24 tipos distintos de generadores.

La relevancia del modelo es acotada pero clara: resuelve un problema muy concreto (automatización de la lectura de captchas de anti-bot en servidores de Minecraft) con un modelo pequeño, desplegable en CPU o GPU consumer, y con métricas publicadas sobre un holdout agrupado. El checkpoint publicado es `all24_v1`, entrenado sobre los 24 tipos "OCR-ables" del árbol de render local (27 tipos menos 3 tipos de conversión palabra-a-número, excluidos del entrenamiento).

El modelo emplea decodificación CTC sobre un diccionario de 18.762 clases, con soporte para letras latinas, dígitos y cirílico (mayúsculas y 14 minúsculas presentes en el dataset). La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Reconocedor de texto PP-OCRv6 (familia `PPOCRV6SmallRecForTextRecognition`), decodificación CTC |
| Parámetros totales | 19.186.154 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada de imagen 48 × 320 píxeles, una línea de texto por imagen) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | En, ru (latino, dígitos y cirílico) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |
| Tamaño del checkpoint | 77 MB (repo: 0.3 GB) |
| Diccionario de salida | 18.762 clases |
| Modelo base | PaddlePaddle/PP-OCRv6_medium_rec_safetensors |
| Pipeline | image-to-text |

## Arquitectura y entrenamiento

El modelo es un reconocedor de texto de la familia PP-OCRv6 en su variante medium, implementado en la librería `transformers` bajo la clase `PPOCRV6SmallRecForTextRecognition` y el procesador `PPOCRV6SmallRecImageProcessor`. La entrada es una imagen RGB que el procesador redimensiona a 48 × 320 píxeles y normaliza; la salida son logits sobre un diccionario de 18.762 entradas, decodificados mediante CTC (colapso de repeticiones y eliminación del token blank). El checkpoint publicado corresponde al run `all24_v1`, entrenado sobre 24 de los 27 tipos de captcha del árbol de render local; los 3 tipos de conversión palabra-a-número quedan excluidos porque requieren un paso de resolución simbólica, no OCR puro.

El entrenamiento se realizó sobre el dataset sintético `Titlehhhh/captchaocr-dataset`, cuyas imágenes se generan mediante generadores locales que reproducen captchas de plugins anti-bot de Minecraft. No se indica el número de tokens ni la composición exacta del dataset en la información disponible, ni si hubo RLHF/DPO (no aplica en un modelo OCR). El mejor epoch reportado es el 4. Los generadores no están sembrados (no son deterministas), por lo que no es posible reconstruir byte a byte el conjunto de entrenamiento ni el de evaluación. El modelo base es `PaddlePaddle/PP-OCRv6_medium_rec_safetensors`.

## Capacidades

- Reconocimiento de texto en bandas de respuesta recortadas (crops ajustados de la banda de respuesta, no capturas de pantalla completas).
- Reconocimiento de bandas con ruido, líneas y desplazamientos, y con fondos coloreados.
- Reconocimiento de fotogramas completos para los tipos entrenados que no tienen banda de respuesta.
- Soporte de letras latinas, dígitos, cirílico en mayúsculas y 14 letras cirílicas minúsculas presentes en el diccionario del dataset.
- Decodificación CTC con diccionario de 18.762 clases, con opción de decodificación manual (colapso de repeticiones y descarte del blank).
- Post-procesado integrado mediante `post_process_text_recognition` del procesador.
- No soporta: los 3 tipos de conversión palabra-a-número (puntuación 0 en OCR; requieren un solver aparte), caracteres fuera del diccionario de 18.762 clases, estilos de captcha ausentes del entrenamiento, ni capturas completas de juego sin recorte previo (el cropper se distribuye con el código, no con los pesos).
- Una línea de texto por imagen.

## Casos de uso

- Automatización de acceso a servidores de Minecraft con plugins anti-bot: el modelo lee la banda de respuesta de los 24 tipos entrenados y devuelve el texto, integrándose en un pipeline que recorta la banda con el cropper incluido en el repositorio de código y pasa el crop al modelo.
- Clasificación y resolución de captchas en entornos de pruebas de seguridad: permite evaluar la robustez de los plugins anti-bot frente a OCR automatizado, comparando tasas de acierto por tipo de captcha.
- Procesamiento por lotes de captchas almacenados: con 19,1 M de parámetros y un checkpoint de 77 MB, el modelo puede ejecutarse en CPU o GPU consumer para procesar miles de imágenes en poco tiempo, con decodificación greedy o beam.
- Mejora de precisión mediante TTA: el modelo admite promediar logits sobre las vistas `id`, `vshift-1` y `vshift+1` con beam width 5, lo que eleva la exactitud micro de 0,7876 a 0,7983 en la evaluación publicada.
- Integración en aplicaciones web de resolución asistida: el repositorio incluye un `webapp/type_policy.py` con máscaras por tipo y un solver `webapp/numberword.py` para los tipos palabra-a-número, de modo que el modelo OCR se combina con lógica de dominio.
- Investigación sobre OCR de fuentes estilizadas y ruidosas: el dataset sintético y las métricas por tipo permiten estudiar el rendimiento de reconocedores CTC en dominios de baja calidad de imagen.
- Filtrado y limpieza de datasets de captchas: usar el modelo para etiquetar automáticamente imágenes y detectar tipos o estilos no cubiertos por el entrenamiento.

## Benchmarks y rendimiento

Holdout agrupado del split de entrenamiento (24 tipos OCR-ables, 200 filas por tipo, 4.802 filas, decodificación greedy, mejor epoch 4):

| Métrica | Valor |
|---|---:|
| Exactitud mediana | 0,9475 |
| Exactitud micro | 0,8873 |
| CER mediano | 0,0153 |
| CER micro | 0,0318 |

Muestra independiente sobre los 27 tipos del dataset (semilla 42, 200 filas por tipo, 5.400 filas; los 3 tipos palabra-a-número excluidos del entrenamiento puntúan 0 en OCR; los otros 24 usan las máscaras de `webapp/type_policy.py`; TTA promedia logits sobre `id`, `vshift-1` y `vshift+1`; beam width 5):

| Decodificación | Exactitud mediana | Exactitud micro | CER |
|---|---:|---:|---:|
| Greedy base | 0,9300 | 0,7872 | 0,1391 |
| Greedy con máscara | 0,9300 | 0,7876 | 0,1381 |
| Beam con máscara | 0,9400 | 0,7893 | 0,1373 |
| TTA + beam con máscara | 0,9450 | 0,7983 | 0,1350 |

Con TTA + beam con máscara, los tipos `Krypton/map`, `ReproductionCAPTCHA`, `AnBot/captcha` y `CaptchaVerifyZ/map` alcanzan 1,000. Los tipos OCR-ables más débiles son `InstantlyMoist/Captcha` (0,550), `XProtect/map` (0,630), `XProtect/code` (0,660) y `sonar/complex` (0,790). `haq/mapcha/map` obtiene 0,925 con TTA + beam con máscara.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 77 MB (repo de 0,3 GB); con 19,1 M de parámetros, la inferencia en fp32 requiere menos de 1 GB de VRAM, y en fp16/bf16 menos de 500 MB. No se han publicado cifras oficiales de VRAM.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no se requiere A100, H100 ni RTX 4090. Funciona en GPU consumer de gama baja y en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (incluso integradas) y en CPU.
- Opciones de despliegue: la model card muestra uso con `transformers` (PyTorch) mediante `PPOCRV6SmallRecForTextRecognition` y `PPOCRV6SmallRecImageProcessor`. No se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño (19,1 M de parámetros) y la entrada fija de 48 × 320 píxeles, la inferencia es ligera, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CaptchaOCR PP-OCRv6 medium (este) | 19.186.154 | Imagen 48 × 320, una línea | Exactitud micro 0,7983 (TTA + beam con máscara, 27 tipos) | Apache 2.0 | Hugging Face, 136 descargas |
| PP-OCRv6 small (`small_kd_all_v2`) | No disponible | Imagen, una línea | Exactitud mediana 0,6925, micro 0,5300, CER 0,0754 (evaluación propia sobre 22 estilos) | No disponible | Run separado del mismo autor; no es reemplazo directo del medium y falla en cirílico y fuentes estilizadas |
| PaddlePaddle/PP-OCRv6_medium_rec_safetensors (modelo base) | No disponible | Imagen, una línea | No disponible | No disponible | Hugging Face (modelo base) |
| OCR genéricos (Tesseract, EasyOCR) | No disponible | Imagen | No disponible en la información proporcionada | No disponible | No disponible |

La model card advierte que la comparación con PP-OCRv6 small no es directamente comparable porque usa un split y un protocolo distintos (22 estilos retenidos frente a 24 tipos OCR-ables).

## Limitaciones y advertencias

- Los 3 tipos de conversión palabra-a-número puntúan 0 % en OCR porque están excluidos del entrenamiento; el OCR lee la palabra numérica rusa visible y se necesita `webapp/numberword.py` para convertirla a dígitos. El solver mapea el 100 % de las filas de etiquetas locales en esos tipos, pero requiere el texto OCR y no sustituye a añadir esos tipos al entrenamiento.
- `InstantlyMoist/Captcha/textcaptcha` es el tipo entrenado más débil; `XProtect/code` y `XProtect/map` se leen como fotogramas completos y también quedan entre los más bajos. `haq/mapcha/map` obtiene 0,925 con TTA + beam con máscara, por debajo de los tipos más fuertes.
- Los generadores de render locales no están sembrados, por lo que las imágenes exactas de entrenamiento y evaluación no se pueden reconstruir byte a byte; la evaluación usa bandas ground-truth y fotogramas completos, no el cropper automático.
- PP-OCRv6 small es un run separado (`small_kd_all_v2`, epoch 1, step 1788) entrenado sobre 22 tipos de entrenamiento incluyendo los estilos sonar; su evaluación propia sobre 22 estilos retenidos da exactitud mediana 0,6925, micro 0,5300 y CER 0,0754, con un split y protocolo distintos no comparables directamente. Small no es un reemplazo directo de medium y falla en cirílico y fuentes estilizadas.
- Sobre 6 capturas reales confirmadas de servidor, el cropper de producción lee 6 de 6; esas capturas no están publicadas ni forman parte del dataset.
- El modelo no soporta caracteres fuera del diccionario de 18.762 clases ni estilos de captcha ausentes del entrenamiento (solo 24 tipos).
- No garantiza rendimiento en estilos ausentes del entrenamiento.
- Requiere un recorte previo (cropper) para capturas completas de juego; el cropper se distribuye con el código, no con los pesos.
- El dataset es sintético; no se han publicado datos sobre sesgos, alucinación (poco aplicable en OCR) ni rendimiento fuera del dominio de captchas de Minecraft.
- La licencia Apache 2.0 permite uso comercial, pero el modelo está especializado en un dominio muy concreto y no debe usarse como OCR general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Titlehhhh/captchaocr-ppocrv6-medium
- Dataset: https://huggingface.co/datasets/Titlehhhh/captchaocr-dataset
- Repositorio de código: https://github.com/Titlehhhh/CaptchaOCR
- Documentación del dataset: https://github.com/Titlehhhh/CaptchaOCR/blob/main/docs/DATASET.md
- Modelo base: PaddlePaddle/PP-OCRv6_medium_rec_safetensors (referenciado en la model card; no se proporciona URL directa en la información disponible)
