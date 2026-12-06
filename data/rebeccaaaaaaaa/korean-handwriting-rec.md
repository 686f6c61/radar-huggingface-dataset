# Rebeccaaaaaaaa/korean-handwriting-rec

## Resumen

korean-handwriting-rec es un modelo de reconocimiento óptico de caracteres (OCR) especializado en escritura manual en coreano (hangul). Se trata de un ajuste fino del reconocedor `PaddlePaddle/korean_PP-OCRv5_mobile_rec`, desarrollado por el usuario Rebeccaaaaaaaa y publicado bajo licencia Apache 2.0. El modelo resuelve un problema concreto: los reconocedores OCR coreanos de propósito general rinden de forma notablemente peor sobre texto manuscrito que sobre texto impreso, especialmente con símbolos, cifras y caligrafía cursiva.

La arquitectura subyacente es la del reconocedor PP-OCRv5 en su variante mobile, exportada a ONNX para su ejecución con ONNX Runtime en CPU. El repositorio declara un tamaño de aproximadamente 15 MB, lo que lo hace desplegable en entornos sin GPU. El modelo se entrenó con datos de escritura manual y documentos oficiales del corpus AI Hub, y según la model card mejora sustancialmente al modelo base en todas las evaluaciones publicadas: del 67,2 % al 95,9 % en palabras manuscritas y del 30,0 % al 6,3 % de CER en frases cursivas.

Es relevante ahora porque cubre un nicho poco atendido —el HTR (handwritten text recognition) coreano listo para producción y ejecutable en CPU— y porque su formato ONNX lo integra directamente en RapidOCR, una alternativa ligera y offline a las APIs comerciales de OCR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PP-OCRv5 mobile rec (red convolucional de reconocimiento de texto, exportada a ONNX) |
| Parametros totales | no disponible (tamano del artefacto ONNX: aproximadamente 15 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada por linea de texto recortada) |
| Tipos de cuantizacion | no disponible (se distribuye un unico `inference.onnx`) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`inference.onnx`) con diccionario de caracteres `ppocrv5_korean_dict.txt` |

## Arquitectura y entrenamiento

El modelo parte del reconocedor PP-OCRv5 mobile, una red de reconocimiento de texto de la familia PaddleOCR pensada para inferencia ligera. Sobre esa base se realizó un ajuste fino supervisado con datos de escritura manual coreana del corpus AI Hub: el conjunto de gran volumen de OCR manuscrito, el corpus de caracteres hangul en múltiples formas y documentos oficiales con campos manuscritos e impresos. No se especifica en la información disponible el número exacto de tokens, imágenes o épocas de entrenamiento, ni si se aplicaron técnicas de alineación como RLHF o DPO (poco habituales en OCR).

La innovación principal no es arquitectónica sino de cobertura del dominio: el ajuste incorpora explícitamente símbolos manuscritos poco frecuentes en OCR convencional, como el won (₩), la marca de repetición (〃), porcentajes, signos de suma e igualdad, almohadilla, superíndices de área (m²) y tildes de rango (~), además de separadores numéricos (comas, puntos, guiones, barras y paréntesis). El modelo se distribuye como artefacto ONNX independiente que se conecta a un detector externo (RapidOCR) y consume líneas de texto ya recortadas.

## Capacidades

- Reconocimiento de texto manuscrito en hangul, incluyendo palabras aisladas y frases completas.
- Reconocimiento de escritura cursiva (흘림체) con un CER del 6,3 % sin espacios.
- Lectura de cifras manuscritas con separadores: importes, fechas, teléfonos, decimales y paréntesis.
- Reconocimiento de símbolos manuscritos: ₩, 〃, %, +, =, #, ², ~.
- Reconocimiento de texto impreso en formularios oficiales (99,2 % declarado en formularios no vistos).
- Ejecución en CPU mediante ONNX Runtime, sin dependencia de API externa ni GPU.
- Integración con RapidOCR especificando la ruta del modelo y del diccionario de caracteres.
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades distintas de imagen a texto.

## Casos de uso

- Digitalización de formularios administrativos coreanos: el modelo lee tanto los campos impresos como los valores manuscritos (importes, fechas, nombres), lo que permite extraer datos estructurados de solicitudes y declaraciones sin transcripción manual.
- Procesamiento de facturas y recibos manuscritos: reconoce importes con comas, decimales y paréntesis, además del símbolo del won, adecuado para pipelines contables que necesitan extraer totales de documentos escaneados.
- Archivo histórico y patrimonial: la baja tasa de error en cursiva (CER 6,3 %) lo hace útil para transcribir cartas, diarios y registros manuscritos antiguos en coreano.
- Automatización de atención al cliente con documentos adjuntos: integrado en un backend de RapidOCR, permite extraer texto de imágenes enviadas por usuarios (notas manuscritas, capturas de formularios) en servidores sin GPU.
- Digitalización de encuestas y cuestionarios en papel: al soportar escritura libre y de tableta, cubre la transcripción de respuestas manuscritas en estudios de campo.
- Procesamiento offline en dispositivos: su tamaño reducido y su ejecución en CPU permiten desplegarlo en portátiles, quioscos o entornos air-gapped donde no se pueden enviar imágenes a servicios en la nube.
- Extracción de datos de documentos de identidad y trámites: fechas, números de teléfono y códigos manuscritos con separadores poco habituales.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente) frente al modelo base `korean_PP-OCRv5_mobile_rec` sobre los mismos conjuntos de evaluación:

| Conjunto de evaluacion | PP-OCRv5 base | korean-handwriting-rec |
|---|---|---|
| Palabras manuscritas, 20 000 | 67,2 % | 95,9 % |
| Manuscrito de 15 escritores no vistos, 6 000 palabras | 56,7 % | 99,2 % |
| Texto impreso en 5 formularios oficiales no vistos, 6 000 palabras | 88,7 % | 99,2 % |
| Importes, fechas y telefonos manuscritos, 3 000 lineas | 56,8 % | 96,9 % |
| Simbolos manuscritos (₩, 〃, %, +, =, #, ², ~), 3 000 lineas | 39,7 % | 97,3 % |
| CER en 1 300 frases cursivas, sin espacios | 30,0 % | 6,3 % |

Desglose adicional declarado: formularios en papel 66,8 % → 97,7 %; escritura libre en papel 73,9 % → 93,9 %; formularios en tableta 55,8 % → 95,8 %; escritura libre en tableta 55,0 % → 92,2 %; palabras no vistas 66,6 % → 95,5 %; palabras que fallaba el modelo base (6 550) 0 % → 89,4 %.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo ONNX de aproximadamente 15 MB se ejecuta en CPU con ONNX Runtime.
- GPU recomendadas: no necesarias. Cualquier GPU compatible con ONNX Runtime (CUDA o TensorRT) puede acelerar la inferencia, pero no es un requisito.
- GPU de consumo: irrelevante para este modelo; el cuello de botella es el detector de texto externo y el preprocesado de imagen.
- Despliegue: RapidOCR (versión 3.x) con `Rec.model_path` y `Rec.rec_keys_path`; también PaddleOCR y otros runners compatibles con ONNX, previa verificación del preprocesado y la interpretación de salida.
- Latencia y throughput: no disponibles en la información proporcionada. Al ser un modelo mobile de 15 MB, se espera una latencia por línea del orden de milisegundos en CPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto/entrada | Rendimiento manuscrito coreano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| korean-handwriting-rec | OCR rec (PP-OCRv5 mobile, ONNX) | Coreano | Línea de texto recortada | 95,9 % palabras; CER 6,3 % cursiva (declarado) | Apache 2.0 | Hugging Face |
| PaddlePaddle/korean_PP-OCRv5_mobile_rec | OCR rec (modelo base) | Coreano | Línea de texto recortada | 67,2 % palabras; CER 30,0 % cursiva (declarado) | Apache 2.0 | Hugging Face / PaddleOCR |
| PP-OCRv5 multilingual (variantes oficiales) | OCR rec | Varios, incluido coreano | Línea de texto recortada | no disponible para manuscrito coreano | Apache 2.0 | Hugging Face / PaddleOCR |
| APIs comerciales de OCR (p. ej. Google Vision, Naver CLOVA) | Servicio gestionado | Múltiples | Imagen completa | no disponible de forma comparable | Propietaria | Servicio en la nube |

La comparación directa con alternativas de la misma categoría (reconocedores HTR coreanos open source) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de reconocimiento, no de detección: requiere un detector de texto externo (RapidOCR u otro) para localizar las líneas antes de reconocerlas.
- Solo cubre coreano; no reconoce otros idiomas ni mezclas de escritura latina y hangul de forma fiable.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente; conviene validarlos sobre el dominio propio antes de producción.
- El autor excluye de la evaluación las palabras con caracteres fuera del diccionario, lo que puede inflar ligeramente las métricas en textos con símbolos o caracteres poco comunes.
- Riesgo de alucinación a nivel de carácter: en OCR, los errores se manifiestan como sustituciones plausibles (por ejemplo, confusiones entre sílabas hangul visualmente próximas) que pueden pasar desapercibidas sin revisión humana.
- No se documentan sesgos por escritor, género o procedencia; el rendimiento puede degradarse con caligrafías muy alejadas de los corpus AI Hub (predominantemente coreanos).
- La licencia Apache 2.0 permite uso comercial, pero el corpus AI Hub puede tener condiciones de uso propias que afecten a la redistribución de datos derivados; conviene revisarlas.
- El modelo se distribuye sin cuantizaciones alternativas ni versiones GPU específicas; el rendimiento en producción depende del detector y del preprocesado elegidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rebeccaaaaaaaa/korean-handwriting-rec
- README en inglés: https://huggingface.co/Rebeccaaaaaaaa/korean-handwriting-rec/blob/main/README.en.md
- Archivos del modelo: https://huggingface.co/Rebeccaaaaaaaa/korean-handwriting-rec/tree/main/model
- Repositorio GitHub con código de evaluación: https://github.com/VerifiedIdiot/korean-handwriting-rec
- Script de evaluación de palabras: https://github.com/VerifiedIdiot/korean-handwriting-rec/blob/main/eval_lists.py
- Script de evaluación de frases: https://github.com/VerifiedIdiot/korean-handwriting-rec/blob/main/eval_sentences.py
- Modelo base: https://huggingface.co/PaddlePaddle/korean_PP-OCRv5_mobile_rec
- RapidOCR: https://github.com/RapidAI/RapidOCR
- PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
