# Rivok/paddleocr-hebrew-v2

## Resumen
PaddleOCR Hebrew v2 es un pipeline OCR especializado en hebreo impreso desarrollado por Rivok, publicado como un conjunto de tres ficheros ONNX (detector de líneas, reconocedor de una línea y conjunto de caracteres) que se ejecutan con ONNX Runtime. El reconocedor es un PP-OCRv6 tiny rec y el detector es el PP-OCRv5 mobile det de PaddlePaddle, integrados en el paquete Python `paddleocr-hebrew` (v2), que gestiona el recorte de líneas, el escalado de imágenes y la conversión del orden visual al orden lógico Unicode propio del hebreo.

La propuesta del proyecto es eficiencia en CPU: los pesos ocupan unos 7 MB en total (4,8 MB del detector y 2,2 MB del reconocedor), frente a los 177 MB del reconocedor de la versión 1, y procesan una página en unos 0,43 s en un procesador Intel i7-10700T sin GPU. El vocabulario cubre 185 caracteres, incluyendo letras accentuadas, superíndices, fracciones, casillas, flechas y símbolos como °, ±, ≤, © o £, lo que permite manejar documentos que mezclan hebreo con inglés y cifras.

Es relevante ahora porque el OCR hebreo de código abierto de bajo coste sigue teniendo pocas alternativas fiables, y este modelo reporta una tasa de error de 0,10 caracteres erróneos por cada 100 líneas en PDF modernos en hebreo puro, además de ejecutarse en local sin enviar documentos a servicios externos. Su licencia CC BY 4.0 (con el detector bajo Apache 2.0) permite uso libre incluso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR en dos etapas: detector de líneas (PP-OCRv5 mobile det) y reconocedor de texto (PP-OCRv6 tiny rec), exportados a ONNX |
| Parametros totales | No disponible (los ficheros suman unos 7 MB en ONNX: 4,8 MB de detección y 2,2 MB de reconocimiento) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible; el reconocimiento opera línea a línea |
| Tipos de cuantizacion | No disponible explícitamente; el reconocedor derivado de PP-OCRv6 tiny está en tamaño reducido (2,2 MB), consistente con un modelo cuantificado según el campo `base_model:quantized` del repositorio |
| Idiomas soportados | Hebreo (he) e inglés (en); los documentos pueden mezclar hebreo, inglés y cifras |
| Licencia | CC BY 4.0 (reconocedor y charset); Apache 2.0 en el detector PP-OCRv5 mobile det |
| Formato de pesos | ONNX (`line-det.onnx`, `rec.onnx`, `charset.txt`, `config.json`, `SHA256SUMS`) |

## Arquitectura y entrenamiento
El sistema combina dos redes de PaddleOCR: `line-det.onnx` localiza y segrega las líneas de texto de la página y `rec.onnx` decodifica cada línea recortada contra un conjunto de 185 caracteres. El paquete `paddleocr-hebrew` se encarga del preprocesado (recorte de líneas largas, ajuste de tamaño de imagen) y del postprocesado (reordenación de las líneas de arriba abajo, columnas de derecha a izquierda y conversión de la secuencia impresa de izquierda a derecha a orden lógico Unicode). El reconocedor aislado devuelve los caracteres tal como aparecen impresos, por lo que usar el paquete es imprescindible para obtener texto hebreo correctamente ordenado.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del corpus ni si se realizó RLHF o DPO (el modelo es un reconocedor OCR, por lo que tales técnicas de alineación no son habituales). El autor declara que las páginas y fotos de evaluación no se usaron para entrenar v2, y que el vocabulario pasa de 120 a 185 símbolos respecto a v1. Las fotografías de prueba se tomaron con el propio material impreso del autor, del mismo modo que parte de los datos de entrenamiento, lo que introduce un sesgo potencial de dominio en la medición de calidad.

## Capacidades
- Reconocimiento de texto impreso en hebreo procedente de PDF, escaneos y fotos de móvil, incluyendo líneas con apariencia de fax, copia o fotografía.
- Detección de líneas de texto y ordenación de lecturas de arriba abajo y de derecha a izquierda.
- Salida de texto en orden lógico Unicode (el orden en que se teclea el hebreo), no en orden visual de impresión.
- Lectura de documentos mixtos con hebreo, inglés, números y signos especiales (°, ±, ≤, ©, ™, £, fracciones, superíndices como m² o H₂O, casillas ☑ y □, flechas).
- Vocabulario de 185 caracteres, incluido en `charset.txt`.
- Inferencia en CPU sin GPU; opcionalmente ejecutable sobre GPU NVIDIA con `onnxruntime-gpu`, aunque el paquete no incluye aún esa configuración.
- No hay indicios de soporte de tool calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo de imagen-a-texto.
- Sin soporte de visión general ni comprensión de layout avanzado: el paquete no genera PDFs con capa de texto ni analiza tablas.

## Casos de uso
- Digitalización de facturas y recibos en hebreo: el pipeline detecta líneas y reconoce importes, fechas y descripciones mezcladas con cifras y signos como ₪ o porcentajes, procesando cada página en menos de medio segundo en CPU.
- Archivo de documentación gubernamental en PDF: los documentos de data.gov.il y de la Oficina Central de Estadística de Israel, mayoritariamente digitales y modernos, obtienen tasas de error en torno a 0,10–1,14 caracteres por cada 100 líneas, lo que reduce la corrección manual posterior.
- Captura de formularios en aplicación web o móvil: el paquete se puede invocar en servidor sin GPU para convertir las fotos de formularios en texto editable, manteniendo los datos en la máquina del operador.
- Atención al cliente y gestión documental interna: extracción de correo en papel escaneado o fotografiado (cartas, informes) para sistemas de indización y búsqueda, gracias al orden lógico Unicode correcto.
- Procesamiento por lotes en servidor modesto: 0,43 s por página en un i7-10700T permite procesar cientos de páginas por hora sin hardware acelerador; con GPU NVIDIA el throughput puede aumentar según el autor.
- Análisis de publicaciones estadísticas en hebreo: el modelo se validó con 859 líneas de 23 PDF del CBS israelí, apropiado para digitalizar series y tablas simples con valores numéricos.
- Verificación de integridad de artefactos: el repositorio incluye `SHA256SUMS` para comprobar con `sha256sum -c` que los ficheros ONNX descargados no han sido alterados, útil en pipelines automatizados.

## Benchmarks y rendimiento
Errores por cada 100 caracteres, medidos por el autor sobre líneas ya recortadas (el primer valor de cada celda es v2):

| Líneas de prueba | v2 | v1 | Tesseract script/Hebrew | heb_rivok 2.2 (Tesseract) |
|---|---:|---:|---:|---:|
| PDF modernos, hebreo mixto con inglés y números (237 líneas) | 0,36 | 3,64 | 5,08 | 3,17 |
| PDF modernos, hebreo puro (362 líneas) | 0,10 | 1,94 | 0,62 | 0,83 |
| PDF estadísticos, hebreo con números (859 líneas de 23 ficheros) | 1,14 | 1,77 | 2,65 | 1,67 |
| Fotos de móvil de páginas propias impresas (920 imágenes de líneas de 20 páginas) | 0,65 | 4,80 | 10,55 | 8,32 |

Páginas completas (siete páginas modernas sintéticas):

| Motor | Caracteres erróneos por 100 | Palabras encontradas |
|---|---:|---:|
| v2 | 0,35 | 98,6 % |
| heb_rivok 2.2 (Tesseract) | 1,06 | 96,9 % |
| Tesseract tessdata_best script/Hebrew | 2,31 | 94,8 % |
| v1 | 9,52 | 88,1 % |

Velocidad: mediana de 0,43 s por página en CPU (Intel i7-10700T, modelos ya cargados, ajustes por defecto) frente a 1,8 s de la v1. Sobre las nueve páginas completas, incluidas dos de libro antiguo, v2 y heb_rivok 2.2 empatan en 1,0 caracteres erróneos por 100. En las pruebas por líneas, las tareas de Tesseract se ejecutaron con `--psm 7` sobre la imagen original o ampliada con margen, tomando el mejor resultado; heb_rivok se midió con Tesseract 5.5.5 en los PDF modernos y 5.5.0 en el resto. No se han publicado resultados de benchmarks en la información disponible para métricas externas como MMLU o HumanEval, que no aplican a un modelo OCR.

## Requisitos de hardware
- Inferencia en CPU: el tamaño total de los modelos es de aproximadamente 7 MB, por lo que cabe en cualquier procesador moderno de escritorio o portátil.
- VRAM: no se requiere GPU; el autor indica que v2 funciona en procesador ("no graphics card needed").
- GPU recomendadas: no disponibles en la documentación; se menciona soporte opcional con `onnxruntime-gpu` para acelerar lotes grandes en NVIDIA, sin configuración incluida.
- Encaje en GPU de consumo: irrelevante por tamaño; es viable en cualquier GPU NVIDIA doméstica si se usa `onnxruntime-gpu`, pero el propio autor advierte que ejecutar en GPU con `onnxruntime-gpu` instalado puede ser "muy lento" si no se fuerza el proveedor de CPU con `providers=["CPUExecutionProvider"]`.
- Despliegue: ONNX Runtime (vía `paddleocr-hebrew>=2,<3`); no se documentan soportes específicos de vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo de texto.
- Latencia y throughput estimados: 0,43 s por página (mediana) en CPU i7-10700T, modelos precargados, ajustes por defecto.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Idiomas | Error en PDF modernos hebreo puro (car./100) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| PaddleOCR Hebrew v2 | OCR hebreo ONNX | ~7 MB | he, en | 0,10 (líneas); 0,35 (páginas) | CC BY 4.0 / Apache 2.0 (detector) | Hugging Face + paquete PyPI |
| PaddleOCR Hebrew v1 | OCR hebreo (versión anterior) | 177 MB (reconocedor) | he, en | 1,94 (líneas); 9,52 (páginas) | no disponible | Paquete `paddleocr-hebrew` 0.1.x |
| Tesseract tessdata_best script/Hebrew | OCR hebreo (LSTM) | no disponible | he, en | 0,62 (líneas); 2,31 (páginas) | Apache 2.0 (proyecto Tesseract; licencia de los datos: no disponible en la información) | GitHub/instalación estándar de Tesseract |
| heb_rivok 2.2 (Tesseract, Rivok) | OCR hebreo ajustado a Tesseract | no disponible | he, en | 0,83 (líneas); 1,06 (páginas) | no disponible en la información | GitHub (RivoksLab/tesseract-heb-rivok) |

## Limitaciones y advertencias
- Las mediciones son del autor y sobre corpus propios; las líneas de PDF moderno proceden en su mayoría de unos pocos editores gubernamentales, y las fotos se tomaron con equipos propios, por lo que otros impresores o teléfonos pueden aumentar los errores.
- No está diseñado para libros antiguos ni tipografía histórica: las dos páginas de libro antiguo del benchmark se excluyeron de la tabla principal.
- En los PDF estadísticos, la diferencia frente a heb_rivok 2.2 no se considera concluyente según el propio autor.
- `rec.onnx` aislado devuelve los caracteres en orden de impresión de izquierda a derecha; es obligatorio usar el paquete para obtener hebreo en orden lógico.
- No realiza análisis de layout complejo ni salida a PDF con texto seleccionable; para tablas, maquetación o PDFs con capa de texto hay que combinarlo con herramientas externas.
- Si `onnxruntime-gpu` está instalado sin forzar `CPUExecutionProvider`, el rendimiento puede degradarse drásticamente.
- Aunque la licencia CC BY 4.0 permite uso comercial, exige atribución; el detector PP-OCRv5 mobile det se distribuye aparte bajo Apache 2.0 y también requiere conservar sus avisos.
- Riesgo de alucinación bajo en sentido generativo, pero puede producir sustituciones de caracteres visualmente parecidas (comillas, guiones) o fallos de ordenación en columnas; las métricas presentadas se midieron anonimizando puntos vocálicos y signos parecidos antes de contar.
- El repositorio tiene 0 descargas y 0 likes y se creó el 2 de enero de 2027; no hay comunidad ni validación independiente más allá de las cifras del autor.
- El campo de tamaño del repositorio figura como 0,0 GB en Hugging Face pese a declarar ~7 MB de modelos, lo que puede complicar la comprobación previa del artefacto.

## Enlaces
- Hugging Face: https://huggingface.co/Rivok/paddleocr-hebrew-v2
- Modelos base: https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_rec y https://huggingface.co/PaddlePaddle/PP-OCRv5_mobile_det
- Benchmark OCR hebreo del autor: https://github.com/RivoksLab/hebrew-ocr-benchmark
- Tesseract heb_rivok: https://github.com/RivoksLab/tesseract-heb-rivok
- Licencia de datos del CBS israelí: https://www.cbs.gov.il/en/Pages/Enduser-license.aspx
- Dataset público en data.gov.il: https://data.gov.il
