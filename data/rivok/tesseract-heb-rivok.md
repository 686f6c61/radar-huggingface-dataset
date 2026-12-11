# Rivok/tesseract-heb-rivok

## Resumen

`heb_rivok` es un modelo de reconocimiento óptico de caracteres (OCR) para Tesseract 5, desarrollado por Rivok Labs, que mejora la lectura de hebreo impreso, incluyendo texto con signos vocálicos (niqqud). No es un modelo de lenguaje neuronal en el sentido habitual, sino un archivo `.traineddata` de Tesseract: una red LSTM de reconocimiento de líneas que se copia junto a los modelos nativos de Tesseract y funciona en cualquier entorno donde este opere, incluidos OCRmyPDF y Paperless-ngx. Su relevancia radica en que los modelos hebreos estándar de Tesseract (el `heb` de Ubuntu y el `script/Hebrew` de Google) cometen entre un 7,8% y un 11,3% de errores de carácter en texto impreso antiguo, mientras que `heb_rivok` 2.0 reduce esa tasa al 2,6%.

El proyecto se distribuye en dos variantes: `heb_rivok`, que integra hebreo, inglés y dígitos en un único modelo y está afinado desde `script/Hebrew` de Google (tessdata_best), y `heb_rivok_lite`, afinado desde el modelo `heb` de Google, más rápido y que requiere `+eng` para el inglés. La versión 2.2 (diciembre de 2026) se reentrenó sin el texto de la Mishná de Torat Emet, cuya licencia CC BY-NC-SA 2.5 impedía el uso comercial, y se publica bajo CC BY-SA 4.0.

El modelo resuelve un problema concreto: la digitalización de documentos hebreos modernos, libros antiguos (1872-1922) y textos vocalizados como libros de oración, Biblia y poesía, donde los filtros de ruido de Tesseract descartaban líneas densas en niqqud. La versión 2.1 desactiva ese filtro dentro del propio archivo del modelo, lo que reduce la tasa de error de carácter del 66% al 9% en un libro de Selichot de 1885 leído línea a línea.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red LSTM de Tesseract 5 (reconocimiento de líneas de texto, formato `.traineddata`) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (OCR por líneas; se controla con `--psm`) |
| Tipos de cuantización | int8 (tessdata) y float (tessdata_best) |
| Idiomas soportados | hebreo (he) e inglés (en); `heb_rivok_lite` requiere `+eng` para inglés |
| Licencia | CC BY-SA 4.0 (versión 2.2); versiones 2.0 y 2.1 con licencia no comercial |
| Formato de pesos | `.traineddata` (Tesseract); tamaños de 3,5 MB a 12,4 MB según variante |
| Pipeline | image-to-text |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

`heb_rivok` es un modelo de reconocimiento de Tesseract 5 basado en una red LSTM que procesa líneas de texto completas, no páginas. Se obtiene por fine-tuning de los modelos hebreos de Google: `heb_rivok` parte de `script/Hebrew` (tessdata_best) y `heb_rivok_lite` parte de `heb` (tessdata_best). El entrenamiento se documenta en los scripts `training/v2/train_v2.sh` y `train_2.2.sh` del repositorio de GitHub; la versión 2.2 replica la receta de 2.0 eliminando una única fuente, la Mishná de Torat Emet, por restricciones de licencia. No se especifica en la información disponible el número de tokens ni la composición exacta del dataset, salvo que la mayor parte del texto de entrenamiento está bajo CC BY-SA 4.0.

La innovación técnica destacable es la incorporación de ajustes internos en el propio archivo del modelo: la versión 2.1 desactiva el filtro de ruido de Tesseract dentro del `.traineddata`, de modo que las líneas densas en niqqud que antes se descartaban como manchas se procesan correctamente con solo invocar `-l heb_rivok`. Además, Tesseract aplica los ajustes integrados en un modelo solo para el primer idioma de la combinación, por lo que el orden en `-l` importa (`heb_rivok_lite+eng`, no `eng+heb_rivok_lite`). La versión float de `heb_rivok` lee algo mejor los signos vocálicos que la int8, a costa de aproximadamente 1,3 veces el tiempo por línea.

## Capacidades

- OCR de hebreo impreso moderno, con tasas de error de carácter inferiores a los modelos estándar de Tesseract.
- Lectura de texto hebreo antiguo (libros impresos entre 1872 y 1922).
- Reconocimiento de signos vocálicos (niqqud) en texto vocalizado: libros de oración, Biblia y poesía.
- Reconocimiento de inglés y dígitos integrado en `heb_rivok` (sin necesidad de `+eng`).
- Compatibilidad con combinaciones de idiomas en Tesseract (`heb_rivok_lite+eng`, `heb_rivok+deu`).
- Integración directa con OCRmyPDF y Paperless-ngx sin instalación adicional.
- Ajuste de segmentación de página mediante `--psm` (por ejemplo, `--psm 7` para líneas y `--psm 13` para recortes de una sola línea).
- Distribución como archivo único copiable en el directorio `tessdata`, con hashes SHA-256 publicados para verificación.
- Instalación vía pip (`pip install tesseract-heb-rivok`) para usar el modelo con `--tessdata-dir`.

## Casos de uso

- Digitalización de archivos históricos hebreos: bibliotecas y archivos pueden procesar libros impresos entre 1872 y 1922 con una tasa de error de carácter del 2,6% frente al 7,8% del modelo de Google, reduciendo la corrección manual posterior.
- OCR de textos vocalizados para estudios religiosos: libros de oración, Biblias y poesía con niqqud se leen con un 82% de los signos vocálicos reconocidos (frente al 56% del modelo de Google), lo que permite indexar y buscar estos textos.
- Digitalización de documentos modernos en hebreo: actas, contratos y correspondencia administrativa se procesan con `heb_rivok` en un solo paso, ya que el modelo incluye inglés y dígitos sin necesidad de combinar idiomas.
- Pipeline de búsqueda documental con OCRmyPDF: al ser un `.traineddata` estándar, se integra en flujos existentes de generación de PDF con capa de texto buscable mediante `ocrmypdf -l heb_rivok`.
- Gestión documental personal con Paperless-ngx: los usuarios pueden sustituir el modelo hebreo por defecto sin cambiar la configuración de la aplicación, mejorando la calidad del texto extraído en facturas y correspondencia.
- Procesamiento por lotes de recortes de línea: con `--psm 13` y la variante lite, se pueden transcribir líneas individuales en sistemas de bajo consumo, como raspado de textos o anotación de corpus.
- Investigación lingüística sobre hebreo vocalizado: la mejora en la lectura de niqqud facilita la creación de corpus anotados con vocales a partir de ediciones impresas.
- Fine-tuning posterior: las variantes float de `tessdata_best` (12,4 MB y 6,1 MB) están pensadas para reentrenamiento sobre dominios específicos.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan sobre 1.087 líneas de cuatro libros hebreos impresos entre 1872 y 1922, y sobre un libro de oración vocalizado de 1885:

| Prueba | Modelo | Métrica | Resultado |
|---|---|---|---|
| 1.087 líneas, libros 1872-1922 | Google `script/Hebrew` (tessdata_best) | Tasa de error de carácter | 7,8% |
| 1.087 líneas, libros 1872-1922 | `heb_rivok` 2.0 | Tasa de error de carácter | 2,6% |
| 1.087 líneas, libros 1872-1922 | `heb_rivok` 2.0 int8 | Tasa de error de carácter | 2,7% |
| 1.087 líneas, libros 1872-1922 | `heb` de Ubuntu | Tasa de error de carácter | 11,3% |
| Libro de oración vocalizado 1885 | Google `script/Hebrew` | Signos vocálicos reconocidos | 56% |
| Libro de oración vocalizado 1885 | `heb_rivok` 2.0 | Signos vocálicos reconocidos | 82% |
| Libro de oración vocalizado 1885 | `heb` de Ubuntu | Signos vocálicos reconocidos | 23% |
| Selichot 1885, línea a línea (`--psm 7`, float, Tesseract 5.5.0) | `heb_rivok` 2.0 | Tasa de error de carácter | 66% |
| Selichot 1885, línea a línea (`--psm 7`, float, Tesseract 5.5.0) | `heb_rivok` 2.1 | Tasa de error de carácter | 9% |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K) en la información disponible, ya que no se trata de un modelo de lenguaje.

## Requisitos de hardware

- No requiere GPU: Tesseract 5 ejecuta estos modelos en CPU; el OCR es una tarea de inferencia LSTM ligera.
- VRAM estimada para inferencia: no aplica (ejecución en CPU); el archivo del modelo ocupa entre 3,5 MB y 12,4 MB en disco.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente. No se documentan aceleraciones por GPU específicas para estos modelos.
- Cabe en cualquier equipo consumer: el requisito es Tesseract 5 instalado y el archivo copiado en el directorio `tessdata`.
- Opciones de despliegue: Tesseract 5 directamente (`tesseract page.png out -l heb_rivok`), OCRmyPDF (`ocrmypdf -l heb_rivok`), Paperless-ngx, y el paquete pip `tesseract-heb-rivok` con `--tessdata-dir`.
- Latencia y throughput: no se publican cifras absolutas; la model card indica que la variante float de `heb_rivok` tarda aproximadamente 1,3 veces el tiempo por línea de la int8, y que `heb_rivok_lite` es aproximadamente tan rápida como el `heb` de Ubuntu.

## Comparativa con modelos similares

| Modelo | Origen | Idiomas | Niqqud | Tasa de error de carácter (libros 1872-1922) | Licencia |
|---|---|---|---|---|---|
| `heb_rivok` 2.2 | Rivok Labs (fine-tuning de `script/Hebrew`) | he, en, dígitos | Sí | 2,6% (2.0) | CC BY-SA 4.0 |
| `heb_rivok_lite` 2.2 | Rivok Labs (fine-tuning de `heb`) | he, dígitos (inglés con `+eng`) | Sí | no disponible | CC BY-SA 4.0 |
| Google `script/Hebrew` (tessdata_best) | Google | he | Parcial (56% de vocales) | 7,8% | no disponible en la información |
| `heb` de Ubuntu | Ubuntu | he | Parcial (23% de vocales) | 11,3% | no disponible en la información |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto libre, no razona ni responde preguntas; su única función es transcribir imágenes de texto a caracteres.
- Riesgo de error en texto vocalizado: incluso la mejor variante reconoce el 82% de los signos vocálicos, por lo que un 18% se pierde o se confunde; en textos con niqqud denso la revisión humana sigue siendo necesaria.
- El filtro de ruido desactivado en 2.1 puede hacer que líneas con marcas o manchas se procesen como texto, con posible ruido adicional en documentos no vocalizados.
- En páginas vocalizadas con `heb_rivok_lite`, no debe combinarse con `+eng`: en las pruebas, `+eng` escribió letras latinas sobre líneas vocalizadas.
- El orden de idiomas en `-l` importa: los ajustes integrados del modelo solo se aplican al primer idioma de la combinación.
- Para recortes de una sola línea debe usarse `--psm 13`; otros modos de segmentación pueden degradar el resultado.
- Sesgos conocidos: no se documentan sesgos específicos, pero el rendimiento depende del tipo de imprenta y de la calidad del escaneo; el modelo se entrenó principalmente con textos impresos entre 1872 y 1922 y documentos modernos.
- Restricciones de licencia: la versión 2.2 es CC BY-SA 4.0, lo que permite uso comercial pero obliga a compartir las obras derivadas bajo la misma licencia y a atribuir a Rivok Labs. Las versiones 2.0 y 2.1 tienen licencia no comercial y no deben usarse en producción comercial.
- La atribución es un requisito del autor: debe incluirse la línea "Uses heb_rivok by Rivok Labs" en README, documentación o páginas "Acerca de".
- Los hashes SHA-256 publicados deben verificarse antes de copiar el archivo, ya que el modelo se distribuye como archivo binario sin firma.
- No se dispone de datos sobre latencia absoluta ni throughput en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Rivok/tesseract-heb-rivok
- Artículo con ejemplos: https://rivoklabs.com/research/tesseract-hebrew?ref=hf
- Benchmark de OCR hebreo (11 motores gratuitos comparados): https://rivoklabs.com/research/hebrew-ocr-benchmark?ref=hf
- Release en GitHub v2.2: https://github.com/RivoksLab/tesseract-heb-rivok/releases/tag/v2.2
- Release v2.0: https://github.com/RivoksLab/tesseract-heb-rivok/releases/tag/v2.0
- Release v2.1: https://github.com/RivoksLab/tesseract-heb-rivok/releases/tag/v2.1
- Repositorio GitHub: https://github.com/RivoksLab/tesseract-heb-rivok
- CITATION.cff: https://github.com/RivoksLab/tesseract-heb-rivok/blob/main/CITATION.cff
- Rivok Labs: https://rivoklabs.com/?ref=hf
