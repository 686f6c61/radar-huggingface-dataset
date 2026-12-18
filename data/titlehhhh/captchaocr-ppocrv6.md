# Titlehhhh/captchaocr-ppocrv6

## Resumen

CaptchaOCR PP-OCRv6 es un modelo de reconocimiento óptico de caracteres (OCR) especializado en la lectura de captchas anti-bot de Minecraft. Lo desarrolla el usuario Titlehhhh y consiste en un fine-tuning del reconocedor PP-OCRv6 medium de PaddlePaddle, con 19,18 millones de parámetros y un vocabulario de salida de 18.762 clases. El modelo procesa una imagen (una banda de respuesta recortada o un fotograma completo) y devuelve una única línea de texto mediante decodificación CTC.

Su relevancia radica en que resuelve un problema muy concreto y mal cubierto por los OCR genéricos: captchas con fondos coloreados, ruido, líneas y desplazamientos, incluyendo alfabeto latino, dígitos y cirílico. Se entrenó sobre 24 tipos de captcha renderizados sintéticamente y excluye explícitamente 3 estilos de "palabra a número" que requieren un paso de resolución adicional. La licencia Apache 2.0 y el formato de pesos safetensors lo hacen desplegable sin fricción en entornos de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Reconocedor PP-OCRv6 (backbone convolucional + cabeza CTC), tarea image-to-text |
| Parámetros totales | 19.186.154 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; entrada fija de 48 × 320 píxeles) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en), ruso (ru); latín, dígitos y cirílico |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,3 GB) |
| Clases de salida | 18.762 |
| Modelo base | PaddlePaddle/PP-OCRv6_medium_rec_safetensors |
| Pipeline | image-to-text |

## Arquitectura y entrenamiento

El modelo es un reconocedor de texto PP-OCRv6 medium ajustado (fine-tuned) sobre el checkpoint `PaddlePaddle/PP-OCRv6_medium_rec_safetensors`. La entrada se redimensiona a 48 × 320 píxeles, se normaliza y se decodifica mediante CTC contra un diccionario de 18.762 entradas almacenado en `preprocessor_config.json`. El checkpoint publicado se denomina `all24_v1` y se entrenó sobre los 24 tipos de captcha "OCR-ables" del árbol de render local (27 tipos menos los 3 de palabra-a-número).

Los datos de entrenamiento son sintéticos: imágenes generadas por los propios generadores del proyecto para reproducir captchas de plugins anti-bot de Minecraft, publicadas en el dataset `Titlehhhh/captchaocr-dataset`. Se reporta el mejor epoch como el 4. No se indica en la información disponible el número total de tokens ni si hubo etapas de RLHF o DPO (no aplica en un modelo de reconocimiento). La evaluación se realizó sobre bandas de respuesta ground-truth y fotogramas completos, no sobre el pipeline de recorte automático.

## Capacidades

- Reconocimiento de una línea de texto por imagen a partir de bandas de respuesta recortadas o fotogramas completos.
- Manejo de bandas ruidosas con líneas, desplazamientos y fondos coloreados.
- Alfabeto latino, dígitos, mayúsculas cirílicas y las 14 letras cirílicas minúsculas presentes en el diccionario del dataset.
- Decodificación CTC greedy y beam search (ancho 5), con opción de TTA promediando logits sobre las vistas `id`, `vshift-1` y `vshift+1`.
- Máscaras conscientes del tipo de captcha (`webapp/type_policy.py`) para filtrar clases no válidas por estilo.
- Integración con la librería `transformers` mediante `PPOCRV6SmallRecForTextRecognition` y `PPOCRV6SmallRecImageProcessor`.
- No soporta: estilos de palabra-a-número (requieren un solver adicional), caracteres fuera del diccionario de 18.762 clases, estilos ausentes del entrenamiento, ni capturas completas de juego sin recorte previo.

## Casos de uso

- Automatización de flujos con captcha en Minecraft: el modelo lee la banda de respuesta de los 24 tipos entrenados con una exactitud mediana de 0,945 (TTA + beam enmascarado), integrándose en un pipeline de recorte + OCR + envío de respuesta.
- Resolución de captchas en plugins anti-bot de servidores: cubre estilos como `Krypton/map`, `ReproductionCAPTCHA`, `AnBot/captcha` y `CaptchaVerifyZ/map`, que alcanzan 1,000 de exactitud con TTA + beam enmascarado.
- Extracción de texto en imágenes con cirílico: útil para captchas en ruso donde los OCR genéricos fallan por el alfabeto y las fuentes estilizadas.
- Verificación de pipelines de render sintético: el modelo sirve como oráculo OCR para validar que las imágenes generadas contienen el texto esperado antes de entrenar otros modelos.
- Procesamiento por lotes de captchas en investigación de seguridad: con 19,18 M de parámetros y 77 MB de checkpoint, se puede ejecutar en CPU o GPU modesta para analizar grandes volúmenes de captchas renderizados.
- Componente de un sistema más amplio de resolución de captchas: combinado con `webapp/numberword.py` para los 3 estilos de palabra-a-número y con el cropper incluido en el código (no en los pesos), completa la cadena de lectura para los 27 tipos del dataset.
- Evaluación comparativa de estilos de captcha: las métricas por tipo permiten identificar qué estilos concretos fallan (`InstantlyMoist/Captcha` 0,550, `XProtect/map` 0,630) y priorizar su inclusión en futuros entrenamientos.

## Benchmarks y rendimiento

Evaluación sobre holdout agrupado del split de entrenamiento (24 tipos OCR-ables, 200 filas por tipo, 4.802 filas, decodificación greedy, mejor epoch 4):

| Métrica | Valor |
|---|---:|
| Exactitud mediana | 0,9475 |
| Exactitud micro | 0,8873 |
| CER mediano | 0,0153 |
| CER micro | 0,0318 |

Muestra independiente sobre los 27 tipos del dataset (seed 42, 200 filas por tipo, 5.400 filas; los 3 tipos de palabra-a-número puntúan 0 en OCR):

| Decodificación | Exactitud mediana | Exactitud micro | CER |
|---|---:|---:|---:|
| Greedy base | 0,9300 | 0,7872 | 0,1391 |
| Greedy enmascarado | 0,9300 | 0,7876 | 0,1381 |
| Beam enmascarado | 0,9400 | 0,7893 | 0,1373 |
| TTA + beam enmascarado | 0,9450 | 0,7983 | 0,1350 |

Con TTA + beam enmascarado, `Krypton/map`, `ReproductionCAPTCHA`, `AnBot/captcha` y `CaptchaVerifyZ/map` alcanzan 1,000; los tipos OCR-ables más débiles son `InstantlyMoist/Captcha` (0,550), `XProtect/map` (0,630), `XProtect/code` (0,660) y `sonar/complex` (0,790). En 6 capturas reales de servidor confirmadas, el cropper de producción lee 6 de 6, aunque esas capturas no están publicadas ni forman parte del dataset.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB en fp32 dado el tamaño de 19,18 M de parámetros y entrada fija de 48 × 320 píxeles.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada es más que suficiente.
- Cabe en GPU consumer: sí, en cualquier GPU consumer, e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: `transformers` con PyTorch (ejemplo oficial en la model card); no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no disponibles para este tipo de modelo de visión).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CaptchaOCR PP-OCRv6 medium (este) | 19,18 M | 48 × 320 px | Exactitud mediana 0,945 (TTA + beam) | Apache 2.0 | Hugging Face |
| PP-OCRv6 small (mismo proyecto) | No disponible | 48 × 320 px | Exactitud mediana 0,6925, micro 0,5300, CER 0,0754 en 22 estilos | Apache 2.0 | Hugging Face (run separado) |
| PP-OCRv6 medium base (PaddlePaddle) | No disponible | No disponible | No disponible en la información | Apache 2.0 (según modelo base) | Hugging Face |

El modelo small del mismo proyecto no es un reemplazo directo del medium y falla en cirílico y fuentes estilizadas, según la propia model card.

## Limitaciones y advertencias

- Los 3 tipos de palabra-a-número puntúan 0 % en OCR porque se excluyeron del entrenamiento; requieren el solver `webapp/numberword.py` para convertir la palabra rusa visible en dígitos.
- `InstantlyMoist/Captcha/textcaptcha` es el tipo entrenado más débil; `XProtect/code` y `XProtect/map` se leen como fotogramas completos y también quedan entre los más bajos. `haq/mapcha/map` obtiene 0,925 con TTA + beam enmascarado.
- Los generadores de render local no están sembrados (no son deterministas), por lo que las imágenes exactas de entrenamiento y evaluación no se pueden reconstruir byte a byte.
- La evaluación usa bandas ground-truth y fotogramas completos, no el cropper automático; el cropper se distribuye con el código, no con los pesos.
- No hay garantía sobre estilos ausentes del entrenamiento; caracteres fuera del diccionario de 18.762 clases no se reconocen.
- El modelo small del proyecto no es un reemplazo directo y falla en cirílico y fuentes estilizadas.
- Riesgo de alucinación: no se documenta explícitamente, pero al ser un modelo CTC con diccionario cerrado, puede producir texto plausible incorrecto en imágenes fuera de distribución.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; no se documentan restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Titlehhhh/captchaocr-ppocrv6
- Dataset: https://huggingface.co/datasets/Titlehhhh/captchaocr-dataset
- Repositorio GitHub: https://github.com/Titlehhhh/CaptchaOCR
- Documentación del dataset: https://github.com/Titlehhhh/CaptchaOCR/blob/main/docs/DATASET.md
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec_safetensors
