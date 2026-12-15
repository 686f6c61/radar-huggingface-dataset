# sty3479/OneClickScan-Models

## Resumen

OneClickScan-Models es un repositorio de activos de modelos empaquetados para la aplicación OneClickScan, publicado por el usuario sty3479 en Hugging Face. No se trata de un modelo entrenado por el autor, sino de una colección de componentes de terceros orientados al procesamiento de documentos y OCR, ensamblados para su ejecución en CPU dentro de la aplicación.

El repositorio agrupa modelos especializados en detección de libros y páginas, detección de manos, inpainting, análisis de maquetación, detección de texto y reconocimiento de texto. La mayoría de los componentes están en formato ONNX, pensados para inferencia en CPU, aunque también incluye un fichero .pt. El tamaño total del repositorio es de 0,7 GB.

Su relevancia es limitada fuera de su contexto original: se trata de activos privados para una aplicación concreta, sin model card descriptiva del comportamiento del conjunto, sin licencia declarada a nivel de repositorio y con cero descargas y cero likes en el momento de la consulta. El idioma declarado es coreano (ko).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (colección de modelos heterogéneos: detector RF-DETR, EfficientSAM3, Big-LaMa, PP-DocLayoutV4, PP-OCRv6, Qota OCR) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los componentes ONNX pueden exportarse en precisión variable, pero no se especifica) |
| Idiomas soportados | Coreano (ko) |
| Licencia | No disponible a nivel de repositorio; cada componente conserva su licencia upstream |
| Formato de pesos | ONNX y PyTorch (.pt) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo único ni información sobre entrenamiento propio. Se compone de varios modelos preentrenados de terceros, cada uno con una función específica dentro del pipeline de OneClickScan:

| Fichero | Función | Origen |
|---|---|---|
| page-items.onnx | Detección de libros | RF-DETR Small |
| edge.pt | Detección de manos, convertido para inferencia en CPU | EfficientSAM3 TV-M |
| fill.pt | Inpainting | Big-LaMa |
| pdf-layout-v4.onnx | Análisis de maquetación | PP-DocLayoutV4 |
| detector.onnx, detector.yml | Detección de texto | PP-OCRv6 |
| recognizer.onnx, preprocessor_config.json | Reconocimiento de texto | Qota OCR |

No se proporcionan datos sobre número de tokens de entrenamiento, composición de datasets, técnicas de alineación (RLHF, DPO) ni innovaciones técnicas propias. El autor indica que el runtime lo aporta la aplicación y que la instalación debe hacerse verificando tamaño y SHA-256 mediante manifest.json, colocando cada fichero en la ruta relativa indicada dentro del directorio de modelos.

## Capacidades

- Detección de libros y páginas en imágenes (page-items.onnx, basado en RF-DETR Small).
- Detección de manos para inferencia en CPU (edge.pt, derivado de EfficientSAM3 TV-M).
- Inpainting de regiones de imagen (fill.pt, basado en Big-LaMa).
- Análisis de maquetación de documentos PDF (pdf-layout-v4.onnx, basado en PP-DocLayoutV4).
- Detección de texto en imágenes (detector.onnx, basado en PP-OCRv6).
- Reconocimiento de texto OCR (recognizer.onnx, basado en Qota OCR).
- Ejecución en CPU, según indica la model card ("Private CPU model assets").
- Soporte de tool calling, agentes, razonamiento multi-paso, visión generativa, audio o modo thinking: no disponible; el conjunto está orientado a visión por computador y OCR, no a generación de lenguaje.

## Casos de uso

- Digitalización de libros: el pipeline combina page-items.onnx para localizar libros o páginas y detector.onnx/recognizer.onnx para extraer el texto, lo que permite convertir capturas de libros en texto editable en un flujo de escaneo móvil o de escritorio.
- Corrección de imágenes de documentos: fill.pt (Big-LaMa) puede rellenar regiones ocluidas o dañadas en una página antes de aplicar OCR, mejorando la tasa de reconocimiento en documentos con manchas, sellos o recortes.
- Reconstrucción de maquetación de PDF: pdf-layout-v4.onnx clasifica bloques (títulos, párrafos, tablas, figuras) para conservar la estructura del documento al exportar a formatos estructurados.
- Detección de manos para control de captura: edge.pt permite identificar la presencia de manos en la escena, útil para avisar al usuario o recortar la región de interés antes de la detección de páginas.
- OCR en coreano en dispositivos sin GPU: al estar los componentes principales en ONNX y orientados a CPU, el conjunto es adecuado para aplicaciones de escritorio o móviles que procesan documentos localmente sin depender de servicios en la nube.
- Integración en una aplicación de escaneo "one click": el repositorio está diseñado explícitamente para alimentar el runtime de OneClickScan, de modo que el caso de uso principal es el escaneo de documentos con un solo clic combinando detección, inpainting, layout y OCR en cadena.
- Verificación de integridad en despliegues: manifest.json con SHA-256 permite validar los activos descargados en pipelines de distribución o instaladores, evitando ficheros corruptos o manipulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; la model card indica que son activos para CPU, por lo que la inferencia está pensada para ejecutarse sin GPU.
- GPU recomendadas: no disponible; el diseño apunta a ejecución en CPU.
- Cabe en consumer GPU: no aplica según la documentación; está orientado a CPU.
- Opciones de despliegue: runtime propio de la aplicación OneClickScan; los componentes ONNX son compatibles con ONNX Runtime, y edge.pt y fill.pt requieren PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Tamaño total del repositorio: 0,7 GB, lo que condiciona el espacio en disco necesario para instalar todos los activos.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo único comparable con LLM o modelos generativos, sino un paquete de activos de OCR y visión por computador para una aplicación concreta. Los componentes individuales tienen sus propios repositorios upstream (RF-DETR, EfficientSAM3, Big-LaMa, PP-DocLayoutV4, PP-OCRv6, Qota OCR) que serían los puntos de comparación adecuados, pero no se aportan datos comparativos en la información disponible.

## Limitaciones y advertencias

- Licencia no declarada a nivel de repositorio: cada componente conserva su licencia upstream, por lo que el uso comercial exige revisar individualmente las licencias de RF-DETR, EfficientSAM3, Big-LaMa, PP-DocLayoutV4, PP-OCRv6 y Qota OCR.
- Idioma declarado únicamente coreano (ko): el rendimiento en otros idiomas no está documentado.
- Sin model card descriptiva del comportamiento conjunto: no hay información sobre precisión, tasas de error ni métricas de OCR.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin evidencia de uso o validación por la comunidad.
- Activos "privados" según la model card: el autor los describe como activos privados para OneClickScan, lo que sugiere que su uso previsto está ligado a esa aplicación.
- Dependencia de un runtime externo: la aplicación debe aportar el runtime; el repositorio no incluye código de inferencia.
- Riesgo de desalineación de versiones: la model card insiste en descargar los ficheros de una única revisión y verificar SHA-256 con manifest.json; mezclar revisiones puede romper la compatibilidad.
- Sin información sobre sesgos, alucinación o limitaciones de contexto, al no tratarse de un modelo generativo de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sty3479/OneClickScan-Models
- RF-DETR Small (ONNX): https://huggingface.co/PierreMarieCurie/rf-detr-onnx
- EfficientSAM3 TV-M: https://huggingface.co/Simon7108528/EfficientSAM3
- Big-LaMa: https://huggingface.co/gaspardbruno/BigLama
- PP-DocLayoutV4 (ONNX): https://huggingface.co/PaddlePaddle/PP-DocLayoutV4_onnx
- PP-OCRv6 small det (ONNX): https://huggingface.co/PaddlePaddle/PP-OCRv6_small_det_onnx
- Qota OCR: https://huggingface.co/atonlee/Qota-OCR
