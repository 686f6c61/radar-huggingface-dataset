# wasi-master/pp-ocrv5-mobile-mnn

## Resumen

pp-ocrv5-mobile-mnn es una conversión a formato MNN de los modelos de reconocimiento óptico de caracteres (OCR) PP-OCRv5 en su variante mobile, desarrollados originalmente por PaddlePaddle. El paquete lo publica wasi-master para integrar el escaneo de texto y la escritura manual en la aplicación WM Keyboard. Incluye un modelo de detección de regiones de texto (`ppocrv5-det`) y doce modelos de reconocimiento: uno general que cubre chino, japonés e inglés (`ppocrv5-rec`) y once específicos por script (`ppocrv5-ink-*`) para latino, cirílico, árabe, devanagari, tamil, telugu, tailandés, griego, coreano y eslavo.

La relevancia de esta ficha es práctica: no se trata de un modelo de lenguaje generativo, sino de un pipeline OCR ligero y empaquetado para inferencia en dispositivos con MNN 3.6.1. El repositorio ocupa aproximadamente 0,1 GB y todos los pesos están en float32. La licencia es Apache-2.0, heredada de PaddlePaddle, lo que permite uso comercial sin restricciones adicionales.

Al ser una conversión de modelos ya existentes, no aporta arquitectura nueva ni entrenamiento propio: su valor está en el formato MNN, la entrada NHWC y la salida `probs`, y en la inclusión de listas de caracteres (`-keys.txt`) para los scripts no incluidos en el modelo general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de detección y reconocimiento de texto de PP-OCRv5 mobile (PaddleOCR), convertidas a MNN |
| Parametros totales | No disponible (el tamaño de los ficheros varía entre 4,7 MB y 13,4 MB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | Pesos en float32; constantes de `ppocrv5-det` y `ppocrv5-rec` redondeadas previamente a float16; los modelos `ink` no pasaron por ese redondeo |
| Idiomas soportados | Chino, japonés e inglés en `ppocrv5-rec`; latino, eslavo, cirílico, árabe, devanagari, tamil, telugu, tailandés, griego y coreano en los modelos `ink` |
| Licencia | Apache-2.0 (copyright PaddlePaddle Authors) |
| Formato de pesos | `.mnn` (MNN 3.6.1), más ficheros `-keys.txt` con las listas de caracteres |

## Arquitectura y entrenamiento

El paquete no entrena modelos nuevos: reproduce la arquitectura de PP-OCRv5 mobile de PaddleOCR, compuesta por un detector de regiones de texto (`ppocrv5-det`) y una familia de reconocedores (`ppocrv5-rec` y los `ppocrv5-ink-*`). La conversión se realizó con paddle2onnx (opset 14) y MNN 3.6.1, de modo que los modelos aceptan una entrada de imagen en formato NHWC bajo el nombre `image` y devuelven una salida llamada `probs`. Los pesos se almacenan en float32.

La innovación técnica de esta publicación es el empaquetado, no el entrenamiento. Se incluyen las listas de caracteres de los modelos `ink` extraídas de sus respectivos `inference.yml`, mientras que la lista `keys_v5.txt` del modelo general `ppocrv5-rec` no se incluye en el repositorio. Los scripts de exportación están publicados en el repositorio `wasi-master/wmkeyboard-data`. No se proporcionan datos sobre el número de tokens, composición del dataset ni fases de RLHF o DPO, porque son modelos de visión y el autor no los documenta.

## Capacidades

- Detección de regiones de texto en imágenes mediante `ppocrv5-det`.
- Reconocimiento de texto en chino, japonés e inglés con `ppocrv5-rec`.
- Reconocimiento de escritura manual y de texto impreso en scripts latino, eslavo, cirílico, árabe, devanagari, tamil, telugu, tailandés, griego y coreano mediante los modelos `ppocrv5-ink-*`.
- Integración en pipelines de teclado y entrada de texto en dispositivos móviles (caso de uso original: WM Keyboard).
- Inferencia ligera con MNN, orientada a entornos con recursos limitados.
- No soporta tool calling, function calling, razonamiento multi-paso ni generación de texto: es un modelo image-to-text de OCR.

## Casos de uso

- Digitalización de documentos escaneados: se aplica `ppocrv5-det` para localizar bloques de texto y el reconocedor correspondiente al script para extraer las cadenas, con un pipeline ligero apto para servidores modestos.
- Escritura manual en aplicaciones móviles: los modelos `ink` permiten convertir trazos manuscritos en texto dentro de un teclado, que es precisamente el escenario para el que se empaquetaron en WM Keyboard.
- Extracción de texto en imágenes multilingües: combinando `ppocrv5-rec` con los modelos `ink` se cubren documentos que mezclan chino, inglés, árabe, cirílico o coreano.
- Procesamiento de formularios y recibos: la detección de regiones más el reconocimiento por script permite extraer campos en imágenes de baja resolución gracias al tamaño reducido de los modelos mobile.
- Digitalización de patrimonio documental en scripts no latinos: los reconocedores de devanagari, tamil, telugu, tailandés y griego cubren idiomas que el modelo general no maneja.
- OCR embebido en aplicaciones de escritorio o móviles: el formato MNN y el tamaño de 4,7 a 13,4 MB por fichero permiten ejecución local sin GPU dedicada.
- Preprocesado para pipelines de datos: extracción de texto de capturas o PDFs rasterizados antes de alimentar sistemas de búsqueda o indexación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de precisión, latencia ni throughput para esta conversión MNN.

## Requisitos de hardware

- VRAM estimada: no disponible; los modelos son de tamaño reducido (entre 4,7 MB y 13,4 MB por fichero) y están pensados para inferencia en CPU.
- GPU recomendadas: no se especifican; el formato MNN está orientado a CPU y a aceleradores móviles (por ejemplo, backend de Android/iOS de MNN).
- Compatibilidad con GPU de consumo: no disponible; el autor no documenta requisitos de GPU.
- Opciones de despliegue: MNN 3.6.1 como runtime principal; los scripts de exportación usan paddle2onnx y MNN. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Formato | Tamaño |
|---|---|---|---|---|---|
| pp-ocrv5-mobile-mnn (este) | OCR detección + reconocimiento | Chino, japonés, inglés y diez scripts adicionales | Apache-2.0 | MNN | 0,1 GB total |
| PP-OCRv5 mobile original (PaddlePaddle) | OCR detección + reconocimiento | Mismos scripts | Apache-2.0 | Paddle / ONNX | No disponible |
| Tesseract OCR | OCR clásico | Múltiples idiomas | Apache-2.0 | Propio | Variable |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión de modelos existentes; no se documentan evaluaciones de precisión tras la conversión a MNN.
- El redondeo a float16 de las constantes en `ppocrv5-det` y `ppocrv5-rec` puede introducir diferencias numéricas frente a los originales de PaddlePaddle.
- La lista de caracteres `keys_v5.txt` del modelo general `ppocrv5-rec` no se incluye en el repositorio, lo que puede complicar su uso directo sin obtenerla de otra fuente.
- El modelo general solo cubre chino, japonés e inglés; el resto de idiomas requiere cargar el modelo `ink` correspondiente.
- No es un modelo generativo: no razona, no sigue instrucciones ni admite tool calling.
- Riesgo de errores de reconocimiento en imágenes de baja calidad, manuscritos muy cursivos o scripts con ligaduras complejas; no se documentan tasas de error.
- No se documentan sesgos específicos, pero al ser modelos entrenados por PaddlePaddle pueden heredar los sesgos de sus datasets originales.
- La licencia Apache-2.0 permite uso comercial, pero conviene conservar el aviso de copyright de PaddlePaddle Authors.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/wasi-master/pp-ocrv5-mobile-mnn)
- [Repositorio PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR)
- [WM Keyboard](https://github.com/wasi-master/wmkeyboard)
- [Script de exportación det/rec](https://github.com/wasi-master/wmkeyboard-data/blob/main/scripts/export_ppocrv5_mnn.py)
- [Script de exportación ink](https://github.com/wasi-master/wmkeyboard-data/blob/main/scripts/export_ppocrv5_ink_mnn.py)
- [PP-OCRv5_mobile_det](https://huggingface.co/PaddlePaddle/PP-OCRv5_mobile_det)
- [PP-OCRv5_mobile_rec](https://huggingface.co/PaddlePaddle/PP-OCRv5_mobile_rec)
