# ruisv/rcdl-ppocr

## Resumen

`ruisv/rcdl-ppocr` es un paquete de modelos OCR precompilados para la NPU de los SoC Rockchip RK3588 y RK3588S, publicado por el autor ruisv bajo licencia Apache-2.0. No es un modelo entrenado desde cero: es una redistribución de los modelos de detección y reconocimiento de texto de PaddleOCR (PP-OCRv4 mobile, PP-OCRv5 mobile/server y PP-OCRv6 medium) convertidos a los formatos nativos de la NPU de Rockchip, de modo que puedan cargarse directamente en placa sin exportar desde Paddle, sin calibrar y sin usar rknn-toolkit2.

El repositorio incluye tres pilas completas de OCR (detector de líneas de texto, clasificador de orientación 0°/180° y reconocedor por línea) en dos builds: `.rknn`, compilado con rknn-toolkit2 2.3.2 para el runtime librknnrt de Rockchip, y `.rnpu`, compilado por el compilador propio de RCDL para su runtime de NPU, que solo requiere el driver del kernel rknpu. La inferencia y la decodificación se realizan con RCDL, una biblioteca C++17/Python que orquesta NPU, RGA y VPU en un pipeline de cero copias.

Su relevancia es práctica: permite desplegar OCR de calidad de producción en dispositivos edge con NPU Rockchip (por ejemplo, cámaras, terminales industriales o lectores de documentos) con latencias de decenas de milisegundos por fotograma y con modelos de entre 0,4 y 42 MB, todo ello con licencia permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DBNet para deteccion de texto; CRNN (v4) y reconocedores de PaddleOCR (v5, v6) para reconocimiento; clasificador de direccion 0/180 grados |
| Parametros totales | no disponible (los modelos se distribuyen compilados; el repo ocupa 0,2 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision; entrada fija por imagen: deteccion 480x480, reconocimiento 48x320, clasificador 192x48) |
| Tipos de cuantizacion | int8 (detectores) y fp16 (reconocedores v5 y v6); v4 mobile en el formato original de PaddleOCR |
| Idiomas soportados | no disponible (los diccionarios incluidos tienen 6.625, 18.385 y 18.710 entradas para v4, v5 y v6) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.rknn` (runtime librknnrt) y `.rnpu` (runtime propio de RCDL); diccionarios en `.txt` |

## Arquitectura y entrenamiento

El paquete agrupa tres generaciones de la familia PP-OCR de PaddleOCR. El detector es un DBNet que localiza regiones de texto en una imagen de 480x480 y se compila en int8. El clasificador de dirección (`ppocr_cls`) es un modelo pequeño de 192x48 que decide si una línea está a 0° o a 180°, y se comparte entre las tres generaciones. El reconocedor procesa cada recorte de línea a 48x320; en v4 es un CRNN mobile, mientras que en v5 (mobile y server) y v6 medium se compilan en fp16 y emiten logits en lugar de texto, de modo que la decodificación CTC se hace en el host con el diccionario correspondiente (`ppocr_keys_v1_6625.txt`, `ppocr_keys_v5_18385.txt`, `ppocr_keys_v6_18710.txt`).

No se publican en la información disponible datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO), ya que el autor no entrena los modelos: los toma de PaddleOCR y solo los convierte y empaqueta. La innovación técnica del repositorio está en el despliegue: compilación a NPU con rknn-toolkit2 2.3.2 y, además, un segundo build `.rnpu` generado por el compilador propio de RCDL, que elimina la dependencia de librknnrt y solo necesita el driver rknpu del kernel. El cambio entre builds puede hacerse sin modificar el código mediante la variable de entorno `RCDL_OPEN_NPU=1`. Según el changelog de RCDL, el reconocedor v6 en fp16 elige la clase del modelo float en el 99,88 % de los pasos temporales sobre 60 imágenes.

## Capacidades

- Detección de líneas de texto en imágenes (DBNet, 480x480) con tres variantes: v4 mobile, v5 mobile y v6 medium.
- Reconocimiento de texto por línea (48x320) con tres variantes: v4 mobile (CRNN), v5 server y v6 medium, estas dos últimas emitiendo logits para decodificación CTC en el host.
- Clasificación de orientación de línea (0° o 180°) para corregir texto invertido antes del reconocimiento.
- Pipeline completo de página: detección, recorte de cada caja, clasificación de dirección y reconocimiento línea a línea.
- Ejecución en NPU Rockchip RK3588/RK3588S con dos runtimes alternativos (librknnrt o el runtime propio de RCDL).
- Integración con RCDL como pipeline de cero copias que combina NPU, RGA (escalado y conversión de color) y VPU (decodificación de vídeo).
- No incluye generación de texto, razonamiento, tool calling, agentes ni capacidades multimodales más allá de imagen a texto.

## Casos de uso

- Digitalización de documentos en dispositivo edge: el pipeline detecta las líneas de una página escaneada o fotografiada y las reconoce una a una; en RK3588S la pila v4 procesa una página completa de 16 cajas en unos 206 ms y la v6 en unos 367 ms, suficiente para escaneo interactivo sin servidor.
- Lectura de matrículas, etiquetas o códigos impresos en cámaras industriales: el detector int8 de 2,5 MB (v4/v5) o 17 MB (v6) procesa un fotograma en 42-62 ms en un solo núcleo NPU, lo que permite integrarlo en bucles de inspección en tiempo casi real.
- Terminales de punto de venta o kioscos con OCR de recibos: la pila v4 completa ocupa menos de 10 MB en disco y ofrece la menor latencia (24,41 ms de inferencia del detector en RK3588S), adecuada para dispositivos con poca memoria y requisitos de respuesta inmediata.
- Extracción de texto en dispositivos sin conexión con requisitos de privacidad: al ejecutarse íntegramente en la NPU local, las imágenes no salen del dispositivo, lo que encaja en entornos sanitarios, legales o industriales con datos sensibles.
- Corrección de orientación en capturas móviles o de escáner: el clasificador compartido de 0,4-0,8 MB detecta líneas invertidas a 180° y permite rotarlas antes del reconocimiento, mejorando la precisión en documentos girados.
- Procesamiento de vídeo con OCR en tiempo real: al combinarse con la VPU y el RGA de RCDL en un pipeline de cero copias, se pueden decodificar fotogramas y pasar cada uno por el detector sin copias intermedias, útil para subtitulado, lectura de paneles o seguimiento de cartelería.
- Sustitución de OCR en la nube en aplicaciones de campo: los modelos son redistribuibles comercialmente (Apache-2.0) y no requieren rknn-toolkit2 ni calibración, lo que simplifica el despliegue en flotas de placas RK3588.

## Benchmarks y rendimiento

Datos medidos por el autor en RK3588S con librknnrt 2.3.2, driver NPU 0.9.8 y un núcleo NPU:

| Metrica | v4 | v5 | v6 |
|---|---|---|---|
| Deteccion, un fotograma (NPU) | 42 ms | igual que v4 | 62 ms |
| Reconocimiento, una linea | 36 ms | 88 ms | 40 ms |
| Confianza media de linea en la pagina de muestra | 0,661 | 0,928 | 0,930 |

Datos medidos con el runtime propio de RCDL (RK3588S con kernel BSP 6.1.118 y RK3588 con kernel BSP 6.1.141, driver NPU 0.9.8, un nucleo NPU, governor `performance`, proceso fijado a los cuatro nucleos A76, medianas de nueve ejecuciones):

| Pila | Infer, RK3588S | Pagina completa, RK3588S | Infer, RK3588 | Pagina completa, RK3588 | Resultado en la pagina de muestra |
|---|---|---|---|---|---|
| v4: `ppocrv4_det` + `ppocrv4_rec` | 24,41 ms | 206,3 ms | 21,35 ms | 203,3 ms | 16 cajas, 15 lineas leidas |
| v6: `ppocrv6_medium_det` + `ppocrv6_medium_rec_logits` | 69,30 ms | 367,2 ms | 68,04 ms | 363,0 ms | 16 cajas, 15 lineas leidas |

La pila v5 y el clasificador de dirección no tienen fila en esa tabla. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a modelos OCR.

## Requisitos de hardware

- NPU Rockchip RK3588 o RK3588S obligatoria: los modelos `.rknn` requieren librknnrt (compilados con rknn-toolkit2 2.3.2) y los `.rnpu` requieren el driver rknpu del kernel y RCDL 0.3.0 o superior.
- Memoria: los modelos individuales ocupan entre 0,4 MB (clasificador `.rnpu`) y 42,2 MB (reconocedor v5 server `.rknn`); la pila completa v4 cabe en menos de 10 MB y la v6 en torno a 55 MB, por lo que la VRAM/RAM dedicada a pesos es mínima.
- No cabe en GPU consumer ni en CUDA: el formato `.rknn`/`.rnpu` es específico de la NPU de Rockchip y no hay pesos en safetensors ni GGUF en este repositorio.
- Despliegue: RCDL (C++17/Python) sobre linux-aarch64, instalable mediante conda desde `https://mirrors.ruis.ai/conda` y `conda-forge`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: según las tablas anteriores, entre 21 y 69 ms por inferencia de detector y entre 203 y 367 ms por página completa de 16 líneas en un solo núcleo NPU; el rendimiento escala con el número de núcleos NPU disponibles.
- Almacenamiento: el repositorio completo ocupa 0,2 GB, incluyendo ambos builds y los tres diccionarios.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ruisv/rcdl-ppocr` (este) | OCR precompilado para NPU RK3588 (v4, v5, v6) | 0,4-42,2 MB por modelo; repo 0,2 GB | Deteccion 480x480, reconocimiento 48x320 | Apache-2.0 | Hugging Face, formatos `.rknn` y `.rnpu` |
| PaddleOCR PP-OCRv4/v5/v6 (upstream) | OCR en PaddlePaddle | Similar en tamano a las variantes mobile/medium | Igual que este paquete | Apache-2.0 | GitHub de PaddleOCR, pesos Paddle |
| OCR clasico en CPU (Tesseract) | OCR basado en motores tradicionales | Modelos de decenas de MB | Imagen completa | Apache-2.0 | Multiples distribuciones |
| OCR en la nube (APIs comerciales) | Servicio gestionado | No aplica | No aplica | Propietaria | Servicios de pago |

La ventaja diferencial de este paquete frente al PaddleOCR original es el despliegue directo en NPU sin exportación ni calibración; frente a Tesseract, ofrece modelos neuronales de mayor precisión y latencias de decenas de milisegundos; frente a APIs en la nube, funciona sin conexión y con licencia permisiva.

## Limitaciones y advertencias

- Solo funciona en NPU Rockchip RK3588/RK3588S: no hay pesos portables a GPU, CPU genérica ni otros aceleradores en este repositorio.
- Los reconocedores v5 y v6 emiten logits, no texto: es obligatorio aplicar la decodificación CTC en el host con el diccionario correspondiente (`ppocr_keys_v5_18385.txt` o `ppocr_keys_v6_18710.txt`); usar el diccionario equivocado produce texto corrupto.
- Los idiomas soportados no están documentados en la ficha; los diccionarios incluidos tienen entre 6.625 y 18.710 entradas, lo que sugiere cobertura principalmente de chino e inglés, pero no se confirma en la información disponible.
- La precisión depende de la calidad de la imagen: en la página de muestra, la confianza media de línea de v4 es 0,661 frente a 0,928-0,930 de v5 y v6, por lo que v4 puede ser insuficiente en documentos difíciles pese a su menor latencia.
- Los benchmarks publicados se limitan a una página de muestra y a dos placas; no hay evaluación sobre conjuntos estándar de OCR, por lo que las cifras de confianza no son comparables con métricas como CER o precisión de palabra.
- El build `.rnpu` requiere RCDL 0.3.0 o superior y el driver rknpu del kernel; el build `.rknn` requiere librknnrt 2.3.2. Mezclar versiones de runtime y modelo puede provocar fallos de carga.
- Aunque la licencia Apache-2.0 permite uso comercial y redistribución, conviene verificar las licencias de los modelos upstream de PaddleOCR y de los diccionarios incluidos antes de redistribuir el paquete en un producto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria publicada del empaquetado.

## Enlaces

- Hugging Face: https://huggingface.co/ruisv/rcdl-ppocr
- Repositorio RCDL: https://github.com/ruisv/rcdl
- Documentacion del runtime NPU propio de RCDL: https://github.com/ruisv/rcdl/blob/main/docs/OPEN_NPU.md
- Benchmarks de RCDL: https://github.com/ruisv/rcdl/blob/main/benchmarks/RESULTS.md
- PaddleOCR (upstream): https://github.com/PaddlePaddle/PaddleOCR
- Modelo base PP-OCRv4 mobile det: https://huggingface.co/PaddlePaddle/PP-OCRv4_mobile_det
- Modelo base PP-OCRv4 mobile rec: https://huggingface.co/PaddlePaddle/PP-OCRv4_mobile_rec
- Modelo base PP-OCRv5 mobile det: https://huggingface.co/PaddlePaddle/PP-OCRv5_mobile_det
- Modelo base PP-OCRv5 server rec: https://huggingface.co/PaddlePaddle/PP-OCRv5_server_rec
- Modelo base PP-OCRv6 medium det: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_det
- Modelo base PP-OCRv6 medium rec: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec
