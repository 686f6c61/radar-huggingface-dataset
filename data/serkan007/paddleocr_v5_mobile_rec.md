# Serkan007/PaddleOCR_v5_mobile_rec

## Resumen

PP-OCRv5_mobile_rec es un modelo de reconocimiento de líneas de texto (text line recognition) perteneciente a la familia PP-OCRv5 desarrollada por el equipo de PaddleOCR. Se trata de la variante "mobile" del reconocedor de la quinta generación, disenada para ejecutarse con recursos computacionales limitados manteniendo una precisión competitiva en escenarios de OCR del mundo real. El modelo resuelve la tarea de convertir una imagen recortada de una línea de texto en la cadena de caracteres correspondiente, y forma parte del pipeline OCR completo junto con módulos de detección, clasificación de orientación y deswarping.

La relevancia de esta versión radica en que un único modelo soporta cuatro idiomas principales (chino simplificado, chino tradicional, inglés y japonés) además de escenarios complejos como escritura manuscrita, texto vertical, pinyin y caracteres raros, algo que en generaciones anteriores requería modelos separados. La arquitectura subyacente es una red neuronal convolucional y recurrente típica de los reconocedores CRNN de PaddleOCR, optimizada para inferencia en CPU y GPU de gama baja.

El repositorio de Hugging Face es una réplica del modelo oficial publicado por el equipo de PaddleOCR, subida por el usuario Serkan007 con licencia Apache 2.0. El tamano del repositorio es de 0.0 GB según los metadatos, lo que sugiere que los pesos pueden no estar alojados directamente o que el tamano es inferior a la precisión de redondeo de la plataforma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + capa recurrente + CTC) propia de PaddleOCR, variante mobile |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen de línea de texto) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | chino simplificado, chino tradicional, inglés, japonés (según model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos PaddlePaddle (inferencia vía librería PaddleOCR); no se indica GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema de reconocimiento de texto de PaddleOCR basado en una red convolucional que extrae características de la imagen de la línea de texto, seguida de una capa de secuencia (recurrente o de atención según la variante) y una cabeza de decodificación CTC. La variante "mobile" reduce el número de canales y la profundidad de la red respecto a la variante "server" para disminuir el coste computacional, a cambio de una ligera pérdida de precisión en escenarios difíciles.

La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o ajuste fino supervisado. Sí se indica que el modelo está entrenado para cubrir conjuntamente escritura manuscrita, texto impreso, texto vertical, pinyin, caracteres raros y texto artístico, lo que sugiere un dataset multilingüe y multiestilo. La evaluación reportada marca como incorrecta una línea completa si falla un solo carácter, incluyendo puntuación, lo que endurece la métrica y la hace más representativa de aplicaciones reales.

## Capacidades

- Reconocimiento de líneas de texto en imágenes recortadas (image-to-text) para chino simplificado, chino tradicional, inglés y japonés.
- Manejo de escritura manuscrita en chino e inglés.
- Reconocimiento de texto impreso en chino e inglés con alta precisión.
- Soporte de texto vertical, pinyin y caracteres poco frecuentes.
- Reconocimiento de texto en escenarios con rotación, distorsión y texto artístico.
- Integración en el pipeline OCR de PaddleOCR junto con detección, clasificación de orientación y deswarping.
- Salida con puntuación de confianza por línea (`rec_score`), útil para filtrado y control de calidad.
- No soporta tool calling, function calling ni razonamiento multi-paso; es un modelo puramente perceptivo de OCR.

## Casos de uso

- Digitalización de documentos escaneados: el modelo reconoce líneas de texto impreso en inglés y chino con precisión reportada de 0.8753 y 0.8605 respectivamente, adecuado para pipelines de archivado y extracción de texto de PDFs escaneados.
- Procesamiento de formularios y facturas: combinado con el módulo de detección, permite extraer campos de texto de documentos estructurados; la puntuación de confianza por línea facilita descartar lecturas dudosas antes de pasarlas a un sistema downstream.
- Reconocimiento de manuscritos en inglés: con una precisión de 0.4944 en escritura manuscrita inglesa, es útil para digitalizar notas y formularios rellenados a mano, aceptando revisión humana en los casos de baja confianza.
- Digitalización de textos históricos o antiguos: la métrica de 0.5786 en texto antiguo lo hace viable para proyectos de preservación documental con post-procesado y corrección asistida.
- Extracción de texto de carteles y fotos en escenarios generales: con 0.5570 en escenario general, sirve para aplicaciones móviles de traducción o lectura asistida donde se requiere un modelo ligero que quepa en dispositivos de gama baja.
- Procesamiento de texto en japonés y chino tradicional: con 0.7577 y 0.7199 respectivamente, cubre casos de localización y comercio electrónico en mercados asiáticos sin necesidad de modelos separados por idioma.
- Preprocesado para pipelines de NLP: el texto extraído puede alimentar sistemas de búsqueda, clasificación o resumen; el modelo mobile reduce el coste de inferencia en grandes volúmenes de imágenes.

## Benchmarks y rendimiento

Resultados de precisión reportados en la model card (métrica estricta: una línea se marca incorrecta si falla cualquier carácter, incluida puntuación):

| Categoría | Precisión |
|---|---|
| Chino manuscrito | 0.4166 |
| Inglés manuscrito | 0.4944 |
| Chino impreso | 0.8605 |
| Inglés impreso | 0.8753 |
| Chino tradicional | 0.7199 |
| Texto antiguo | 0.5786 |
| Japonés | 0.7577 |
| Escenario general | 0.5570 |
| Pinyin | 0.7703 |
| Rotación | 0.7248 |
| Distorsión | 0.8089 |
| Texto artístico | 0.5398 |
| Promedio | 0.8015 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no aplican a un modelo de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; al ser una variante mobile de OCR, el consumo es bajo y cabe en GPUs de gama baja o incluso en CPU.
- GPU recomendadas: cualquier GPU con soporte CUDA 11.8 o 12.6 según la instalación de PaddlePaddle indicada; no se especifican modelos concretos.
- Cabe en GPU consumer: sí, por el perfil mobile del modelo; se espera que funcione en GPUs de gama media y baja, aunque no se aportan cifras de VRAM exactas.
- Opciones de despliegue: PaddleOCR (librería oficial), PaddlePaddle con soporte CUDA 11.8, CUDA 12.6 o CPU; también puede integrarse en el pipeline OCR completo de PaddleOCR con los módulos de detección y orientación.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Instalación: `pip install paddleocr` y `paddlepaddle-gpu==3.0.0` (o `paddlepaddle==3.0.0` para CPU).

## Comparativa con modelos similares

| Modelo | Idiomas | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| PP-OCRv5_mobile_rec | zh simplificado, zh tradicional, en, ja | OCR mobile | Apache 2.0 | Hugging Face, PaddleOCR |
| PP-OCRv5_server_rec | zh simplificado, zh tradicional, en, ja | OCR server | Apache 2.0 | PaddleOCR oficial |
| Tesseract | multilingüe | OCR clásico | Apache 2.0 | Repositorios estándar |
| EasyOCR | multilingüe | OCR deep learning | Apache 2.0 | PyPI, GitHub |

No se dispone de datos de benchmarks comparativos directos entre estos modelos en la información proporcionada. La variante server de PP-OCRv5 ofrece mayor precisión a costa de más recursos, mientras que la mobile prioriza eficiencia; Tesseract y EasyOCR son alternativas de propósito general pero no se comparan numéricamente aquí por falta de datos.

## Limitaciones y advertencias

- La precisión en chino manuscrito (0.4166) e inglés manuscrito (0.4944) es notablemente inferior a la de texto impreso; no es adecuado para producción en manuscritos sin revisión humana.
- El modelo reconoce líneas de texto ya recortadas; requiere un módulo de detección previo para imágenes completas.
- La métrica reportada es estricta (línea incorrecta si falla un carácter), por lo que la precisión percibida en aplicaciones reales puede ser menor que la reportada en texto impreso.
- Los idiomas oficialmente soportados son chino simplificado, chino tradicional, inglés y japonés; no se garantiza el rendimiento en otros idiomas.
- Posible riesgo de errores en caracteres raros, pinyin y texto artístico, con precisiones por debajo de 0.8 en varios escenarios.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las dependencias de PaddlePaddle y PaddleOCR.
- El repositorio de Hugging Face tiene 5 descargas y 0 likes, y el tamano reportado es 0.0 GB; se recomienda usar la versión oficial de PaddleOCR para producción.
- No se dispone de información sobre sesgos específicos del dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Serkan007/PaddleOCR_v5_mobile_rec
- Documentación de PaddleOCR (reconocimiento de texto): https://paddlepaddle.github.io/PaddleOCR/latest/en/version3.x/module_usage/text_recognition.html#iii-quick-start
- Instalación de PaddlePaddle: https://www.paddlepaddle.org.cn/en/install/quick
- Referencia arXiv citada en los tags: arXiv:1212.1442 (paper de ejemplo usado en la demo, no documentación del modelo)
