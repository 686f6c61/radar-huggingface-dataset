# Titlehhhh/captchaocr-ppocrv6-small_onnx

## Resumen

CaptchaOCR PP-OCRv6 small (ONNX) es un modelo de reconocimiento optico de caracteres (OCR) especializado en la resolucion de captchas, publicado por el usuario Titlehhhh bajo licencia Apache-2.0. Se trata de un build en formato ONNX de la variante small de PP-OCRv6, entrenada con la misma receta que el reconocedor medium del mismo autor, y pensada especificamente para ejecutarse en navegador mediante ONNX Runtime Web.

El modelo resuelve el problema de transcripcion de texto en imagenes de captcha, con un conjunto de 18.762 clases de salida (incluyendo el token en blanco en el indice 0) y una ventana de entrada fija de 48x320 pixeles. Su relevancia radica en que es un artefacto ligero y desplegable en cliente (browser demo publica), lo que permite integrar OCR de captchas sin servidor backend.

Es importante senalar que el propio autor advierte que no es un reemplazo directo de la variante medium: su precision exacta mediana es de 0,6925 frente a 0,8575 en la evaluacion de una etapa, y falla en alfabeto cirilico y fuentes estilizadas. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano reportado es de 0,0 GB (posiblemente por metadatos incompletos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PP-OCRv6 small (reconocedor OCR, backbone convolucional + cabeza CTC) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 3x48x320) |
| Tipos de cuantizacion | fp16 (unico artefacto publicado: `model_fp16.onnx`) |
| Idiomas soportados | no disponibles (el autor indica fallo en cirilico; presumiblemente latin y caracteres de captcha) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (fp16) |

## Arquitectura y entrenamiento

El modelo es un reconocedor de texto basado en la familia PP-OCRv6 en su variante small, exportado a ONNX. La entrada es un tensor `pixel_values` de tipo float32 con forma `[batch, 3, 48, 320]`, en orden de canales BGR y normalizado al rango [-1, 1], tal como en el procesador original. La salida es un tensor `logits` float32 de forma `[batch, 40, 18762]`, sobre el que se aplica decodificacion CTC voraz (greedy): se omiten el token en blanco (indice 0) y las repeticiones consecutivas.

El autor indica que fue afinado con la misma receta que el reconocedor medium, pero no se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo tecnicas de alineacion o refinamiento adicional. El vocabulario de salida contiene 18.762 clases, lo que sugiere un conjunto de caracteres amplio orientado a captchas (posiblemente con simbolos, letras y digitos). Existe un archivo `character_list.txt` con un caracter por linea para mapear indices a caracteres.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de captcha de 48x320 pixeles.
- Decodificacion CTC voraz integrada en el flujo de inferencia.
- Ejecucion en navegador mediante ONNX Runtime Web (browser demo publica).
- Mapeo de 18.762 clases de salida a caracteres mediante `character_list.txt`.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision general.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles; el autor reporta fallo en cirilico y fuentes estilizadas.

## Casos de uso

- Resolucion automatizada de captchas en pruebas de integracion: el modelo puede decodificar imagenes de captcha de 48x320 pixeles en un pipeline de test end-to-end para validar formularios y flujos de registro sin intervencion manual, gracias a su formato ONNX ligero y ejecucion en cliente.
- Demos interactivas en navegador: al ejecutarse con ONNX Runtime Web, permite construir una pagina web que suba una imagen de captcha y devuelva el texto reconocido sin backend, como demuestra la demo publicada por el autor.
- Extraccion de texto en imagenes de bajo contraste o ruido moderado: el reconocedor CTC esta entrenado para secuencias cortas de caracteres, adecuado para captchas de 4 a 10 caracteres con distorsion limitada.
- Clasificacion y transcripcion de codigos alfanumericos en formularios: util para digitalizar campos de verificacion o codigos de un solo uso presentes en capturas de pantalla.
- Filtrado previo en pipelines de scraping etico: para identificar y descartar imagenes que contienen captchas antes de procesarlas con modelos mayores, reduciendo coste computacional.
- Prototipado de sistemas OCR especializados: sirve como baseline ligero para comparar recetas de afinado antes de escalar a la variante medium (0,8575 de precision exacta mediana).

## Benchmarks y rendimiento

El unico dato de rendimiento publicado en la model card es la precision exacta mediana en la evaluacion de una etapa:

| Metrica | small (ONNX) | medium |
|---|---|---|
| Precision exacta mediana (evaluacion de una etapa) | 0,6925 | 0,8575 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que no aplican a un modelo OCR especializado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repo (0,0 GB reportado) y el formato fp16, es un modelo muy ligero, probablemente por debajo de 100 MB.
- GPU recomendadas: no se especifican; al ser ONNX fp16 puede ejecutarse en CPU, GPU integrada o GPU dedicada de gama baja.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna (RTX 3060 o superior) e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (incluido ONNX Runtime Web para navegador), y potencialmente conversion a otros runtimes ONNX-compatibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CaptchaOCR PP-OCRv6 small (ONNX) | no disponible | 3x48x320 | 0,6925 (exacta mediana) | Apache-2.0 | Hugging Face, ONNX |
| CaptchaOCR PP-OCRv6 medium | no disponible | no disponible | 0,8575 (exacta mediana) | Apache-2.0 (presumible) | Hugging Face |
| PP-OCRv6 original (PaddleOCR) | no disponible | variable | no disponible | Apache-2.0 | PaddleOCR |

La comparativa mas directa es con la variante medium del mismo autor, que ofrece mayor precision (0,8575 frente a 0,6925) a costa de mayor tamano y sin build ONNX para navegador documentado. Frente al PP-OCRv6 original de PaddleOCR, este modelo esta afinado especificamente para captchas y exportado a ONNX.

## Limitaciones y advertencias

- Precision limitada: 0,6925 de precision exacta mediana, inferior a la variante medium (0,8575); el autor lo desaconseja como reemplazo directo.
- Fallo documentado en alfabeto cirilico y fuentes estilizadas.
- Entrada fija de 48x320 pixeles: imagenes de otras dimensiones requieren redimensionado previo.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si puede producir transcripciones erroneas en captchas con ruido o distorsion.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantias; no se documentan restricciones adicionales.
- Caveat para produccion: el modelo esta pensado para demos en navegador; para produccion con alta precision se recomienda evaluar la variante medium.
- El repositorio tiene 0 descargas y 0 likes, y el tamano reportado es 0,0 GB, lo que sugiere metadatos incompletos o un artefacto muy reciente.

## Enlaces

- Hugging Face: https://huggingface.co/Titlehhhh/captchaocr-ppocrv6-small_onnx
- Variante medium: https://huggingface.co/Titlehhhh/captchaocr-ppocrv6-medium
- Demo en navegador: https://titlehhhh.github.io/CaptchaOCR/demo/
