# opticsWolf/rapidocr-ppocrv6-onnx

## Resumen

`opticsWolf/rapidocr-ppocrv6-onnx` es un espejo (mirror) en Hugging Face de los modelos ONNX oficiales de PP-OCRv6, la familia de sistemas de reconocimiento óptico de caracteres (OCR) desarrollada por PaddlePaddle (Baidu). El repositorio no contiene pesos modificados ni reentrenados: los ficheros `.onnx` son copias byte a byte de los repositorios oficiales de PaddlePaddle, y los ficheros de diccionario se han extraído de los `inference.yml` oficiales como texto plano (un carácter por línea). El autor del espejo es el usuario `opticsWolf`.

PP-OCRv6 es relevante porque propone una familia de modelos de OCR extremadamente compacta (desde 1,5M hasta 34,5M parámetros) que, según el informe técnico asociado, supera a modelos de visión-lenguaje de escala billonaria en tareas de OCR. El repositorio empaqueta tres niveles (tiny, small y medium), cada uno con su detector y su reconocedor en formato ONNX, lo que facilita el despliegue en entornos de inferencia sin depender del framework PaddlePaddle completo.

El tamaño total del repositorio es de aproximadamente 0,2 GB, la licencia es Apache-2.0 (heredada de PaddleOCR) y el pipeline declarado es `image-to-text`. No se especifican idiomas soportados en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales para OCR en dos etapas: detector de texto (salida de mapa de probabilidad) y reconocedor con decodificador CTC en inferencia (entrenamiento con decodificador multi-cabeza CTC + NRTR) |
| Parametros totales | 1,5M (tiny), 7,7M (small), 34,5M (medium) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; entrada de imagen con altura 48 px en reconocimiento y ancho dinámico) |
| Tipos de cuantizacion | No disponible (se distribuyen pesos ONNX en f32; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible en los metadatos; los diccionarios de reconocimiento incluyen 6.904 caracteres (tiny) y 18.708 caracteres (small/medium) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`.onnx`) más diccionarios de caracteres en texto plano (`.txt`) |

## Arquitectura y entrenamiento

PP-OCRv6 sigue un esquema clásico de OCR en dos etapas. El detector recibe una imagen `[N, 3, H, W]` y produce un mapa de probabilidad `[N, 1, H, W]` del que se extraen las cajas de texto mediante posprocesado (umbralización y expansión de cajas). El reconocedor recibe recortes normalizados a altura 48 px con ancho dinámico (`[N, 3, 48, W]`) y produce una salida CTC `[N, T, C]`, donde `C` es el número de clases: 6.906 para el reconocedor tiny y 18.710 para small y medium (blank + diccionario + espacio). Durante el entrenamiento, el reconocedor emplea un decodificador multi-cabeza CTC + NRTR, pero en inferencia solo está presente la rama CTC.

El preprocesado documentado en el `inference.yml` oficial indica imagen en formato BGR, normalización `(x / 255 - 0.5) / 0.5` con relleno de ceros a la derecha para el reconocedor, y media `[0.485, 0.456, 0.406]` con desviación `[0.229, 0.224, 0.225]` para el detector. Los umbrales por defecto de posprocesado son `thresh=0.2`, `box_thresh=0.4` (tiny) o `0.45` (small/medium), `unclip_ratio=1.4` y `max_candidates=3000`. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO, dado que no es un modelo generativo de lenguaje.

## Capacidades

- Detección de regiones de texto en imágenes mediante el modelo detector (salida de mapa de probabilidad).
- Reconocimiento de texto en recortes de imagen mediante el modelo reconocedor con decodificación CTC.
- Tres niveles de capacidad y coste computacional: tiny (1,5M parámetros), small (7,7M) y medium (34,5M).
- Soporte de batch dinámico y ancho dinámico en la entrada del reconocedor.
- Diccionarios de caracteres amplios: 6.904 caracteres en tiny y 18.708 en small/medium, lo que sugiere cobertura multilingüe o multiescritura, aunque los idiomas concretos no están documentados.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso ni modo de pensamiento, al no ser un modelo de lenguaje.
- No se documentan capacidades de visión general más allá del OCR (no es un VLM).

## Casos de uso

- Digitalización de documentos escaneados: el par detector + reconocedor permite extraer texto de facturas, contratos o formularios en pipelines por lotes, con la ventaja de que el modelo medium ocupa solo 138,59 MB en ONNX y puede ejecutarse en CPU.
- OCR en dispositivos con recursos limitados: la variante tiny (6,24 MB en total) es adecuada para aplicaciones móviles o embebidas donde el presupuesto de memoria y cómputo es muy reducido.
- Extracción de texto en tiempo real desde cámaras: el detector localiza las líneas de texto y el reconocedor las transcribe con ancho dinámico, lo que permite procesar imágenes de distintas resoluciones sin recortes fijos.
- Procesamiento de documentos multilingües: los diccionarios de 18.708 caracteres de small y medium cubren un conjunto amplio de caracteres, útil para documentos con mezcla de alfabetos o símbolos.
- Integración en servicios de inferencia ONNX Runtime: al distribuirse en ONNX, los modelos pueden desplegarse con ONNX Runtime, OpenVINO o TensorRT sin necesidad de instalar PaddlePaddle.
- Automatización de archivo y búsqueda documental: combinado con un indexador, el OCR permite convertir PDFs e imágenes en texto buscable; el nivel small (31,04 MB) ofrece un equilibrio entre precisión y coste.
- Validación de calidad en líneas de producción: inspección de etiquetas, códigos impresos o matrículas mediante el detector y reconocedor en un pipeline de visión industrial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio es un espejo de los modelos oficiales y no incluye tablas de evaluación propias; el informe técnico referenciado (arXiv:2606.13108) no se ha proporcionado con datos numéricos en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los ficheros ONNX, el nivel tiny (6,24 MB) y el small (31,04 MB) caben holgadamente en cualquier GPU consumer, y el medium (138,59 MB) también cabe en GPUs con 2 GB o más de VRAM.
- GPU recomendadas: no se especifican; por el tamaño, cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es suficiente, y los niveles tiny y small pueden ejecutarse en CPU.
- Cabe en GPU consumer: sí, en todos los niveles, incluidas GPUs de gama baja.
- Opciones de despliegue: ONNX Runtime, OpenVINO, TensorRT, así como el ecosistema PaddleOCR/RapidOCR; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo OCR).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PP-OCRv6 tiny (este repo) | 1,5M | No aplica (imagen) | No disponible | Apache-2.0 | Hugging Face (espejo ONNX) |
| PP-OCRv6 small (este repo) | 7,7M | No aplica (imagen) | No disponible | Apache-2.0 | Hugging Face (espejo ONNX) |
| PP-OCRv6 medium (este repo) | 34,5M | No aplica (imagen) | No disponible | Apache-2.0 | Hugging Face (espejo ONNX) |
| PaddleOCR PP-OCRv5 | No disponible | No aplica (imagen) | No disponible | Apache-2.0 | Repositorios oficiales de PaddlePaddle |
| Tesseract OCR | No disponible (no es red neuronal en el mismo sentido) | No aplica (imagen) | No disponible | Apache-2.0 | GitHub / distribuciones |

No se dispone de datos de benchmarks comparativos en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un espejo de terceros: los pesos son copias byte a byte de los repositorios oficiales de PaddlePaddle, pero el mantenimiento y las actualizaciones dependen del autor del espejo (`opticsWolf`), no de PaddlePaddle.
- Los diccionarios de caracteres deben emparejarse correctamente: el reconocedor tiny usa un diccionario de 6.904 caracteres y los small/medium usan uno de 18.708; mezclarlos produce resultados incorrectos.
- No se documentan los idiomas soportados en los metadatos; la cobertura real depende del diccionario y de los datos de entrenamiento originales, no verificables desde esta ficha.
- Al ser un modelo OCR en dos etapas, los errores del detector (cajas mal segmentadas) se propagan al reconocedor.
- La salida en inferencia es únicamente la rama CTC; el decodificador NRTR presente en entrenamiento no está disponible en los ficheros ONNX exportados.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos, pero el reconocedor puede producir transcripciones incorrectas en texto borroso, inclinado o con fuentes poco habituales.
- Licencia Apache-2.0: permite uso comercial con atribución y sin garantías; conviene revisar el fichero `LICENSE` del repositorio y la licencia upstream de PaddleOCR.
- No se documentan cuantizaciones oficiales; el despliegue en entornos muy limitados requerirá cuantizar los ONNX por cuenta propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/opticsWolf/rapidocr-ppocrv6-onnx
- Informe técnico PP-OCRv6 (arXiv): https://arxiv.org/abs/2606.13108
- Colección oficial de PP-OCRv6 en Hugging Face: https://huggingface.co/collections/PaddlePaddle/pp-ocrv6
- Repositorios fuente citados en la model card: `PaddlePaddle/PP-OCRv6_tiny_det_onnx`, `PaddlePaddle/PP-OCRv6_tiny_rec_onnx`, `PaddlePaddle/PP-OCRv6_small_det_onnx`, `PaddlePaddle/PP-OCRv6_small_rec_onnx`, `PaddlePaddle/PP-OCRv6_medium_det_onnx`, `PaddlePaddle/PP-OCRv6_medium_rec_onnx` (todos en https://huggingface.co/PaddlePaddle)
