# Serkan007/PaddleOCR_devanagari_v5_mobile_rec

## Resumen

devanagari_PP-OCRv5_mobile_rec es un modelo de reconocimiento de líneas de texto (text line recognition) perteneciente a la familia PP-OCRv5 del equipo PaddleOCR, empaquetado y redistribuido en Hugging Face por el usuario Serkan007. Su función es convertir recortes de imagen que contienen una única línea de texto en la cadena de caracteres correspondiente, con soporte específico para escritura devanagari (empleada en hindi, maratí, nepalí y sánscrito, entre otras lenguas). Se integra dentro del pipeline OCR general de PaddleOCR, donde actúa como módulo final tras la detección de cajas de texto.

La variante "mobile" está optimizada para inferencia ligera, pensada para despliegues en CPU o GPU de gama baja con requisitos de latencia reducidos. El modelo declara una precisión del 84,96 % en la métrica interna de PaddleOCR, medida con criterio estricto de línea completa correcta (si un solo carácter, incluida la puntuación, falla, la línea entera se marca como incorrecta).

Es relevante para proyectos que necesitan digitalizar documentos en devanagari sin depender de servicios OCR en la nube, ya que se distribuye bajo licencia Apache 2.0 y se ejecuta localmente mediante PaddlePaddle. El repositorio es de tamaño mínimo (0,0 GB reportados, pesos ligeros) y cuenta con un volumen de descargas muy bajo (10), lo que indica que es una redistribución de un modelo oficial más que un desarrollo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconocimiento de líneas de texto de PaddleOCR (PP-OCRv5_rec, variante mobile); topología interna no detallada en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje; procesa una línea de imagen por inferencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Devanagari (la model card declara `en` en metadatos, pero el modelo reconoce escritura devanagari) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (pesos de PaddlePaddle; el repositorio reporta 0,0 GB) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia PP-OCRv5_rec, la quinta generación de reconocedores de líneas de texto del equipo PaddleOCR. La arquitectura concreta (backbone, módulo de secuencia y cabeza de decodificación CTC o atención) no se detalla en la model card proporcionada; lo que sí se especifica es que se trata de la variante "mobile", diseñada para un equilibrio entre precisión y coste computacional, frente a las variantes de mayor tamaño.

No se han publicado en la información disponible datos sobre el volumen de tokens, la composición del dataset de entrenamiento, ni si se aplicaron técnicas de ajuste como RLHF o DPO (poco habituales en modelos OCR). La única métrica de calidad reportada es la precisión del 84,96 % bajo el criterio estricto de línea completa correcta. El modelo se distribuye como módulo del ecosistema PaddleOCR y se invoca a través de la clase `TextRecognition` o del comando `paddleocr text_recognition`.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) a nivel de línea de texto en escritura devanagari.
- Conversión imagen-a-texto con salida de cadena y puntuación de confianza por línea (`rec_score`).
- Integración como módulo de reconocimiento dentro del pipeline OCR completo de PaddleOCR (detección, clasificación de orientación, descurvado y reconocimiento).
- Ejecución en CPU y GPU mediante PaddlePaddle 3.0.0 (builds para CUDA 11.8, CUDA 12.6 y CPU).
- Procesamiento por lotes (`batch_size`) en la API de predicción.
- Exportación de resultados a imagen visualizada y a JSON (`save_to_img`, `save_to_json`).
- No soporta tool calling, function calling, razonamiento multi-paso ni modo thinking: es un modelo puramente perceptivo de OCR.
- No dispone de capacidades de visión general, audio ni generación de lenguaje libre.

## Casos de uso

- Digitalización de documentos administrativos en hindi o maratí: el modelo reconoce líneas de texto en formularios, índices y tablas escaneadas, como demuestra el ejemplo de la model card con un índice de contenidos en devanagari.
- Extracción de texto de libros y publicaciones: útil para proyectos de preservación digital de material impreso en lenguas devanagari, ejecutando el reconocimiento línea a línea sobre las cajas detectadas por el módulo de detección.
- Procesamiento de facturas y recibos regionales: combinado con el detector de PaddleOCR, permite extraer importes, fechas y descripciones en documentos comerciales de India o Nepal.
- Digitalización de señalética y carteles: al ser una variante mobile y ligera, puede desplegarse en dispositivos con recursos limitados para leer rótulos capturados con cámara.
- Automatización de archivos históricos: reconocimiento de texto impreso en colecciones escaneadas, con la puntuación de confianza por línea para filtrar resultados dudosos y derivarlos a revisión manual.
- Preprocesado para pipelines de NLP en devanagari: la salida de texto alimenta sistemas posteriores de traducción, búsqueda o análisis, evitando la dependencia de APIs OCR externas gracias a la licencia Apache 2.0.
- Integración en flujos de accesibilidad: lectura en voz alta de texto impreso capturado por cámara en aplicaciones móviles, aprovechando el bajo coste del modelo mobile.

## Benchmarks y rendimiento

| Modelo | Precisión (%) |
|---|---|
| devanagari_PP-OCRv5_mobile_rec | 84,96 |

La métrica se calcula con criterio estricto: si cualquier carácter (incluida la puntuación) de una línea es incorrecto, la línea completa se considera errónea. No se han publicado en la información disponible comparativas con otros modelos de OCR en devanagari ni resultados en conjuntos de referencia estándar como MMLU, HumanEval o GSM8K (no aplicables a un modelo OCR).

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; al tratarse de una variante mobile de OCR, el consumo es bajo y cabe holgadamente en GPUs de consumo, aunque no se publican cifras concretas.
- GPU recomendadas: cualquier GPU compatible con CUDA 11.8 o 12.6 (por ejemplo, RTX 3060, RTX 4090, A100, H100); el modelo no requiere GPUs de gama alta.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con varios GB de VRAM; también se ejecuta en CPU con el build `paddlepaddle==3.0.0` para CPU.
- Opciones de despliegue: PaddleOCR (comando `paddleocr text_recognition` o `paddleocr ocr`), API Python `TextRecognition` de PaddleOCR, y PaddlePaddle como framework subyacente. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Precisión reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| devanagari_PP-OCRv5_mobile_rec | OCR línea (mobile) | Devanagari | 84,96 % | Apache 2.0 | Hugging Face |
| Otras variantes PP-OCRv5_rec | OCR línea | Según variante | no disponible en la información | Apache 2.0 | PaddleOCR / Hugging Face |
| Reconocedores OCR de terceros (Tesseract, EasyOCR) | OCR | Múltiples | no disponible en la información | Varía | Varía |

No se dispone en la información proporcionada de datos de precisión de modelos alternativos sobre devanagari, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Precisión del 84,96 % bajo criterio estricto de línea completa: implica que aproximadamente una de cada seis líneas contiene al menos un error de carácter, lo que exige revisión humana en aplicaciones críticas.
- El modelo solo reconoce líneas de texto ya recortadas; requiere un detector previo (módulo de detección de PaddleOCR) para funcionar sobre imágenes completas.
- Los metadatos declaran el idioma `en`, pero el modelo está especializado en devanagari; puede tener un rendimiento deficiente con texto latino o de otras escrituras.
- No se documentan sesgos específicos, pero como modelo OCR puede fallar con fuentes decorativas, texto manuscrito, baja resolución o imágenes ruidosas.
- Riesgo de alucinación de caracteres: en OCR, el modelo puede producir texto plausible pero incorrecto en zonas de baja calidad; la puntuación `rec_score` debe usarse para filtrar.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene conservar los avisos de licencia y atribución.
- El repositorio tiene un volumen de descargas muy bajo (10) y está redistribuido por un tercero (Serkan007), no por el equipo oficial de PaddleOCR; se recomienda verificar la integridad de los pesos frente a la distribución oficial.
- No se especifican requisitos de versión de PaddleOCR más allá de PaddlePaddle 3.0.0; cambios de versión podrían romper la compatibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Serkan007/PaddleOCR_devanagari_v5_mobile_rec
- Documentación de reconocimiento de texto de PaddleOCR: https://paddlepaddle.github.io/PaddleOCR/latest/en/version3.x/module_usage/text_recognition.html
- Instalación de PaddlePaddle: https://www.paddlepaddle.org.cn/en/install/quick
- Repositorio oficial de PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
