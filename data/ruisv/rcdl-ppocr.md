# ruisv/rcdl-ppocr

## Resumen

`ruisv/rcdl-ppocr` es un paquete de modelos OCR de PaddleOCR (PP-OCR v4 mobile, PP-OCR v5 y PP-OCR v6 medium) precompilados para la NPU del SoC Rockchip RK3588 y RK3588S. Lo publica el autor ruisv dentro del proyecto RCDL, una biblioteca en C++17 y Python que orquesta NPU, RGA y VPU en un pipeline de copia cero sobre placas Rockchip. El repositorio no contiene pesos en formato Paddle original: entrega ficheros ya compilados y listos para cargar, sin necesidad de exportar desde Paddle ni de calibrar con rknn-toolkit2.

Cada modelo se distribuye en dos builds: `.rknn`, generado con rknn-toolkit2 2.3.2 para el runtime propietario librknnrt, y `.rnpu`, compilado por el compilador propio de RCDL para su runtime de NPU, que solo requiere el driver de kernel rknpu de la imagen de la placa. El paquete cubre el stack completo de OCR: detector de texto (DBNet), clasificador de dirección de línea (0° o 180°) y reconocedor por línea, más los diccionarios de caracteres de cada generación.

Su relevancia es práctica: permite desplegar OCR de tres generaciones de PP-OCR en placas edge con NPU, con latencias medidas de decenas de milisegundos por fotograma y con licencia Apache-2.0 heredada de PaddleOCR, lo que habilita redistribución y uso comercial. El tamaño total del repositorio es de 0,2 GB.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DBNet para detección de texto, CRNN para reconocimiento (v4 mobile) y clasificador de dirección de línea; reconocedores v5 server y v6 medium con salida de logits |
| Parametros totales | No disponible (el repositorio publica tamaños de fichero compilado, no recuento de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; resolución de entrada 480×480 en detección, 48×320 en reconocimiento, 192×48 en clasificación de dirección) |
| Tipos de cuantizacion | int8 en detectores y clasificador; fp16 en reconocedores v5 server y v6 medium |
| Idiomas soportados | No disponible en la información proporcionada (los diccionarios tienen 6625 claves en v4, 18385 en v5 y 18710 en v6) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.rknn` (runtime librknnrt 2.3.2) y `.rnpu` (runtime propio de RCDL 0.3.0 o superior) |

## Arquitectura y entrenamiento

El paquete agrupa tres generaciones de PaddleOCR derivadas de modelos base de PaddlePaddle: PP-OCRv4 mobile (detección y reconocimiento CRNN), PP-OCRv5 (detección mobile y reconocimiento server) y PP-OCRv6 medium (detección y reconocimiento). La detección emplea DBNet a 480×480 en int8; el reconocimiento opera sobre recortes de línea de 48×320 a fp16 en los reconocedores v5 y v6, que emiten logits, y el clasificador de dirección compartido procesa 192×48 para distinguir entre 0° y 180°. El flujo completo es detector, clasificador de dirección y un reconocimiento por cada línea detectada.

No se documentan en la información disponible los datos de entrenamiento, el número de tokens o muestras, la composición del dataset ni si hubo RLHF o DPO: son modelos de visión extraídos de PaddleOCR y únicamente se describe la compilación a NPU. La innovación técnica del repositorio está en el despliegue: doble build (`.rknn` y `.rnpu`) para poder ejecutar sin librknnrt en el runtime propio de RCDL, con una ruta de conmutación transparente mediante la variable de entorno `RCDL_OPEN_NPU=1`, que carga el `.rnpu` adyacente a cada ruta `.rknn` indicada al `Engine`.

## Capacidades

- Detección de regiones de texto en imágenes mediante DBNet a 480×480.
- Reconocimiento de líneas de texto con salida de logits y decodificación con diccionario (6625, 18385 o 18710 claves según la generación).
- Clasificación de orientación de línea de texto (0° o 180°) para corregir líneas invertidas.
- Pipeline completo de página: detección, corrección de dirección y reconocimiento línea a línea.
- Ejecución en NPU Rockchip RK3588 y RK3588S con un solo core de NPU.
- Doble runtime: librknnrt 2.3.2 (`.rknn`) o runtime propio de RCDL sin librknnrt (`.rnpu`).
- No dispone de tool calling, modo agente ni razonamiento multi-paso: es un modelo de visión image-to-text especializado en OCR.

## Casos de uso

- Digitalización de documentos en dispositivo edge: el stack v6 medium (detección a 62 ms y reconocimiento a 40 ms por línea en RK3588S) permite extraer texto de facturas, albaranes o formularios en una placa embebida sin conexión a la nube, con una confianza media de 0,930 en la página de muestra.
- Lectura de matrículas y señalética en cámaras de tráfico: el detector v4 ofrece 42 ms por fotograma y el reconocedor v4 36 ms por línea, adecuado para flujos de vídeo con requisitos de baja latencia en RK3588S.
- Control de calidad en líneas de producción: el clasificador de dirección (0,8 MB en `.rknn`, 192×48) corrige etiquetas o códigos impresos invertidos antes del reconocimiento, con una huella mínima en NPU.
- Extracción de texto de fotografías de calle o escenas no controladas: el detector PP-OCRv6 medium obtiene un hmean de 0,364 en el conjunto de test de ICDAR 2015 frente a 0,233 de v4 y 0,205 de v5, por lo que es la opción recomendada cuando prima la calidad de detección.
- Aplicaciones de accesibilidad en dispositivos portátiles: el reconocedor v4 mobile ocupa 6,7 MB (`.rknn`) o 6,2 MB (`.rnpu`), lo que permite leer texto de carteles o pantallas con un coste de memoria muy reducido.
- Integración en pipelines de visión con RCDL: al compartir la API de tareas y los ajustes de decodificación entre `.rknn` y `.rnpu`, un programa puede alternar entre runtime propietario y runtime propio sin cambios de código, útil para placas con imágenes de sistema que no incluyen librknnrt.

## Benchmarks y rendimiento

Mediciones del autor en RK3588S con librknnrt 2.3.2, driver de NPU 0.9.8 y un core de NPU:

| Métrica | v4 | v5 | v6 |
|---|---|---|---|
| Detección, un fotograma (NPU) | 42 ms | igual que v4 | 62 ms |
| Reconocimiento, una línea | 36 ms | 88 ms | 40 ms |
| Confianza media de línea en la página de muestra | 0,661 | 0,928 | 0,930 |

Detección en las 500 fotografías de calle del test de ICDAR 2015 (hmean a IoU 0,5, llamada completa de detección, RK3588, governor `performance`):

| Detector (int8, 480×480) | `.rnpu`: hmean | `.rnpu`: tiempo | `.rknn`: hmean | `.rknn`: tiempo |
|---|---|---|---|---|
| PP-OCRv6 medium | 0,364 | 55 ms | 0,357 | 58 ms |
| PP-OCRv4 | 0,233 | 21 ms | 0,224 | 22 ms |
| PP-OCRv5 mobile | 0,205 | 21 ms | 0,131 | 27 ms |

Rendimiento del stack completo en runtime propio de RCDL, medianas de nueve ejecuciones tras al menos un segundo de calentamiento, proceso fijado a los cuatro núcleos A76:

| Stack | Inferencia, RK3588S | Página completa, RK3588S | Inferencia, RK3588 | Página completa, RK3588 | Resultado en la página de muestra |
|---|---|---|---|---|---|
| v4: `ppocrv4_det` + `ppocrv4_rec` | 24,41 ms | 206,3 ms | 21,35 ms | 203,3 ms | 16 cajas, 15 líneas leídas |
| v6: `ppocrv6_medium_det` + `ppocrv6_medium_rec_logits` | 69,30 ms | 367,2 ms | 68,04 ms | 363,0 ms | 16 cajas, 15 líneas leídas |

## Requisitos de hardware

- Plataforma obligatoria: Rockchip RK3588 o RK3588S con driver NPU 0.9.8 y librknnrt 2.3.2 para los ficheros `.rknn`, o RCDL 0.3.0 o superior y driver de kernel rknpu para los `.rnpu`.
- Huella de modelo: el detector v6 medium ocupa 17,0 MB (`.rknn`) o 16,2 MB (`.rnpu`); el reconocedor v6 medium 38,3 MB o 37,3 MB; el stack v4 completo suma menos de 10 MB; el clasificador de dirección 0,8 MB o 0,4 MB.
- Consumo de NPU: las pruebas se realizaron con un único core de NPU, con el governor de CPU en `performance` y el proceso fijado a los cuatro núcleos A76.
- Latencia y throughput: entre 21 y 69 ms de inferencia del detector según generación y runtime; entre 203 y 367 ms para una página completa de 16 cajas en RK3588 o RK3588S.
- Opciones de despliegue: biblioteca RCDL (C++17 o Python), que integra NPU, RGA y VPU en un pipeline de copia cero. No se documentan despliegues en vLLM, llama.cpp, Ollama ni TGI, al no ser modelos de lenguaje.
- No está destinado a GPU de consumo: la compilación está ligada a la NPU Rockchip y no se ofrece build para CUDA ni para CPU genérica.

## Comparativa con modelos similares

| Modelo | Generación | Detección (ICDAR 2015, hmean, `.rnpu`) | Tiempo de detección | Tamaño del stack | Licencia |
|---|---|---|---|---|---|
| PP-OCRv6 medium (este repo) | v6 | 0,364 | 55 ms | 17,0 MB det + 38,3 MB rec (`.rknn`) | Apache-2.0 |
| PP-OCRv4 mobile (este repo) | v4 | 0,233 | 21 ms | 2,5 MB det + 6,7 MB rec (`.rknn`) | Apache-2.0 |
| PP-OCRv5 mobile (este repo) | v5 | 0,205 | 21 ms | 2,5 MB det + 42,2 MB rec server (`.rknn`) | Apache-2.0 |

Alternativas de la misma categoría fuera de este repositorio: no disponible en la información proporcionada. Los modelos base de PaddleOCR (PP-OCRv4 mobile, PP-OCRv5 y PP-OCRv6 medium) son el origen de estas compilaciones y comparten licencia Apache-2.0, pero los datos de rendimiento publicados aquí corresponden exclusivamente a las builds para NPU Rockchip.

## Limitaciones y advertencias

- Dependencia de hardware: los ficheros `.rknn` y `.rnpu` solo son válidos en RK3588 y RK3588S; no hay soporte documentado para otras plataformas.
- Versiones concretas de middleware: los `.rknn` exigen librknnrt 2.3.2 y driver de NPU 0.9.8; los `.rnpu` requieren RCDL 0.3.0 o posterior.
- Rendimiento en escenas difíciles: los hmean de detección en ICDAR 2015 son bajos en términos absolutos (0,364 en el mejor caso), por lo que en fotografías de calle complejas la precisión de detección puede ser insuficiente para producción sin filtrado posterior.
- Diferencias entre runtimes: el detector v5 mobile cae de 0,205 (`.rnpu`) a 0,131 (`.rknn`) en hmean, de modo que la elección de runtime afecta a la calidad en esa generación.
- Dependencia del diccionario: la decodificación de los reconocedores necesita el fichero de claves correspondiente (`ppocr_keys_v6_18710.txt`, `ppocr_keys_v5_18385.txt` o `ppocr_keys_v1_6625.txt`); sin él la salida de logits no es interpretable.
- Idiomas: la información proporcionada no detalla la lista de idiomas cubiertos por cada diccionario, solo el número de claves; debe verificarse antes de asumir cobertura multilingüe.
- Licencia: Apache-2.0 permite uso comercial y redistribución, pero conviene conservar los avisos de licencia de PaddleOCR y del proyecto RCDL.
- Sin datos de entrenamiento ni evaluación de sesgos: al ser modelos OCR, el riesgo principal es de omisión o confusión de caracteres en imágenes de baja calidad, no de alucinación generativa, aunque el reconocedor puede producir texto plausible incorrecto en líneas mal recortadas.

## Enlaces

- Hugging Face: https://huggingface.co/ruisv/rcdl-ppocr
- Documentación del runtime NPU propio de RCDL: https://github.com/ruisv/rcdl/blob/main/docs/OPEN_NPU.md
- Repositorio RCDL: https://github.com/ruisv/rcdl
- Resultados de benchmarks de RCDL: https://github.com/ruisv/rcdl/blob/main/benchmarks/RESULTS.md
- Upstream PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Modelo base (detección v4): https://huggingface.co/PaddlePaddle/PP-OCRv4_mobile_det
- Modelo base (reconocimiento v4): https://huggingface.co/PaddlePaddle/PP-OCRv4_mobile_rec
- Modelo base (detección v5): https://huggingface.co/PaddlePaddle/PP-OCRv5_mobile_det
- Modelo base (reconocimiento v5 server): https://huggingface.co/PaddlePaddle/PP-OCRv5_server_rec
- Modelo base (detección v6): https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_det
- Modelo base (reconocimiento v6): https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec
