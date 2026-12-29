# starkprateek1/BiNN-OCR

## Resumen

BiNN-OCR es un sistema de análisis de documentos (OCR y parsing de estructura) desarrollado por starkprateek1 y publicado en Hugging Face en diciembre de 2026. No es un modelo único de extremo a extremo, sino un pipeline de cuatro redes neuronales binarias (mayoritariamente de 1 bit) más dos ficheros auxiliares de léxico y estadísticas de escritura, con un total de 25,3 millones de pesos y un peso en disco de 4,98 MB. El motor está escrito en C++20 con kernels AVX2 y no depende ni de Python ni de GPU: todo el procesamiento se ejecuta en CPU.

El problema que resuelve es la extracción de contenido estructurado de PDF, escaneos e imágenes de página: devuelve texto en 13 idiomas (inglés y 12 lenguas de India), tablas, gráficos reconstruidos por reglas geométricas y fórmulas en LaTeX, en salida Markdown, LaTeX o JSON. Su relevancia inmediata radica en la combinación de tamaño y portabilidad: un pipeline de parsing de documentos que cabe en menos de 5 MB y se despliega en una CPU moderna sin acelerador, algo poco común frente a los enfoques de VLM de varios miles de millones de parámetros.

La distribucion de componentes es: un reconocedor de líneas de texto de 1,49 MB (CNN + RetNet con CTC), un modelo de fórmula a LaTeX de 2,17 MB (CNN + Transformer), una U-Net de layout de página con 8 máscaras de 0,19 MB y un modelo de rejilla de tabla de 0,47 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de cuatro redes: CNN + RetNet (CTC) para líneas de texto; CNN + Transformer para fórmulas a LaTeX; U-Net para layout de página (8 máscaras); Transformer para rejilla de tabla; más reglas geométricas para tablas, gráficos y fórmulas nativas del PDF |
| Parametros totales | 25,3 millones en el conjunto de las cuatro redes (96 % de los pesos en 1 bit); tamano total en disco 4,98 MB |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de imagen a texto; procesa líneas y páginas, no secuencias largas de texto) |
| Tipos de cuantizacion | Pesos binarios de 1 bit (96 %) en contenedores propietarios `.binn`; el resto en precisión reducida; no se publican conversiones a GGUF ni safetensors |
| Idiomas soportados | 13: en, hi, mr, sa, bn, as, gu, pa, or, ta, te, kn, ml (inglés y escrituras de India) |
| Licencia | MIT (cubre código y pesos) |
| Formato de pesos | `.binn` (contenedor con suma de comprobación, legible solo por el motor propio) y `.bin`; no se ofrecen safetensors ni GGUF |

## Arquitectura y entrenamiento

El sistema está formado por cuatro redes independientes que cubren tareas distintas. El reconocedor de líneas usa una CNN seguida de bloques RetNet con pérdida CTC y decodificación apoyada en un léxico de inglés (`en_lexicon.txt`, 0,33 MB) y en estadísticas de caracteres de escrituras de India (`indic_letters.bin`, 0,66 MB). El modelo de fórmulas combina CNN y Transformer y convierte una imagen de fórmula en su representación LaTeX. La U-Net de layout segmenta la página en ocho máscaras y el Transformer de tablas infiere la rejilla a partir de las palabras detectadas. A esto se suman reglas deterministas: los PDF nativos se leen de su capa de texto, las tablas se localizan por geometría y los gráficos y las fórmulas de origen digital se reconstruyen por reglas; las redes solo intervienen sobre escaneos, fotografías y figuras.

El punto diferenciador es la cuantización a 1 bit: el 96 % de los 25,3 millones de pesos es binario, lo que reduce el paquete completo a 4,98 MB y permite ejecutarlo con kernels AVX2 en C++20 sin Python ni GPU. Los datos de entrenamiento declarados incluyen líneas impresas y escaneadas generadas a partir de fuentes tipográficas, el split `train` de Mozhi, manuscritos IAM y Bentham, UniMER, recibos SROIE (solo la partición de entrenamiento), PubTables-1M y FinTabNet.c para las rejillas de tabla, LaTeX_OCR, latex-formulas y DocLayNet. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO, por lo que estos datos deben considerarse no disponibles.

## Capacidades

- Extracción de texto en 13 idiomas (inglés y 12 escrituras de India: hindi, maratí, sánscrito, bengalí, asamés, guyaratí, panyabí, odia, tamil, télugu, canarés y malabar).
- Conversión de páginas a Markdown, LaTeX o JSON, con detección de layout y orden de lectura.
- Reconocimiento de tablas: detección por reglas geométricas y reconstrucción de la rejilla por red neuronal, orientado a tablas impresas.
- Conversión de fórmulas a LaTeX en imágenes de fórmulas escaneadas o fotografiadas.
- Reconstrucción de gráficos de barras y líneas mediante medición geométrica del dibujo (no aplica a líneas, diagramas de sectores ni diagramas de puntos que sean imágenes).
- Lectura directa de la capa de texto de PDF digitales, sin pasar por OCR.
- Ejecución en CPU sin Python, mediante un servidor HTTP con interfaz web integrada (`binnocr-server`).
- No se documenta soporte de tool calling, function calling, uso como agente ni modo de razonamiento; el pipeline es de extracción, no un modelo generativo conversacional.

## Casos de uso

- Digitalización masiva de libros en lenguas de India: el reconocedor de líneas obtiene una precisión media de caracteres del 98,4 % en seis escrituras (frente al 93,2 % de Tesseract 5 según la model card), lo que lo hace adecuado para corpus de bibliotecas y archivos.
- Extracción de tablas financieras en PDF: PubTables-1M y FinTabNet.c son parte del entrenamiento del modelo de rejilla; el pipeline devuelve las tablas en Markdown o JSON para su ingesta en bases de datos o hojas de cálculo.
- Conversión de artículos científicos a LaTeX: el componente de fórmulas (2,17 MB) convierte recortes de ecuaciones a LaTeX, y en ParseBench-2 el subconjunto de gráficos obtiene 63,5 y el de formato 84,0, lo que permite reconstruir documentos técnicos.
- Procesamiento de recibos y formularios: el modelo está entrenado con SROIE (recibos) y obtiene 74,2 en la categoría de formularios de ParseBench-2; puede ejecutarse en un servidor pequeño para digitalizar justificantes de gasto.
- Canalización en entornos sin GPU: al pesar 4,98 MB y compilarse en C++20 con AVX2, puede embeberse en contenedores mínimos, dispositivos de borde o sistemas de escritorio donde no se puede desplegar un VLM de varios gigabytes.
- Indexación de archivos documentales para búsqueda: la salida JSON con layout permite alimentar un buscador o un sistema RAG sin depender de servicios en la nube, manteniendo los datos en la máquina local.
- Lectura de PDF nativos con estructura: los PDF digitales se resuelven por su capa de texto y las reglas geométricas, con un lote de 4.317 casos de ParseBench-2 a 70,9 de puntuación global.

## Benchmarks y rendimiento

Resultados publicados en la model card:

| Benchmark | Conjunto | Resultado global |
|---|---|---|
| ParseBench-2 (v2.19, parse-bench 2.4.0) | 4.317 casos | 70,9 |
| olmOCR-bench (olmocr 0.4.27) | 1.403 PDF | 70,4 |
| Mozhi (palabras de libros indios) | media de seis escrituras | 98,4 % de precisión de caracteres (Tesseract 5: 93,2 %) |

Detalle de ParseBench-2:

| Sistema | Texto | Formato | Tablas | Gráficos | Layout | Formularios |
|---|---|---|---|---|---|---|
| BiNN-OCR | 64,1 | 84,0 | 66,5 | 63,5 | 72,8 | 74,2 |

Detalle de olmOCR-bench:

| Sistema | arXiv math | Encabezados | Texto diminuto | Multicolumna | Escaneos antiguos | Math en escaneos antiguos | Tablas | Línea base |
|---|---|---|---|---|---|---|---|---|
| BiNN-OCR | 76,8 | 91,7 | 80,3 | 71,6 | 24,5 | 40,2 | 78,2 | 99,7 |

No se han publicado resultados comparativos con modelos concretos de referencia en la información disponible, salvo el dato de Tesseract 5 en Mozhi y la inclusión de puntuaciones de línea base en olmOCR-bench.

## Requisitos de hardware

- VRAM estimada: 0 MB. El sistema está diseñado para CPU; la inferencia se ejecuta con kernels AVX2 y no requiere acelerador gráfico.
- GPU recomendadas: no disponibles ni necesarias. El motor `binnocr-server` está orientado a CPU.
- Cabe en cualquier equipo de escritorio o servidor con CPU x86-64 compatible con AVX2; el paquete completo de pesos ocupa 4,98 MB y el repositorio de Hugging Face informa de 0,0 GB.
- Opciones de despliegue: compilación con CMake del repositorio `prateekstark/BiNN-OCR` (C++20) y servidor HTTP con interfaz web en `http://127.0.0.1:8080`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.binn` solo lo lee el motor propio.
- Latencia y throughput: no disponible; la model card no publica tiempos de inferencia ni métricas de rendimiento.
- Dependencias: no requiere Python ni GPU; los modelos ya vienen incluidos en el repositorio del motor.

## Comparativa con modelos similares

| Sistema | Tamano | Ejecución | Idiomas | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BiNN-OCR | 4,98 MB, 25,3 M pesos (96 % a 1 bit) | CPU (C++20, AVX2) | 13 (en + 12 de India) | Pipeline de cuatro redes + reglas | MIT | Hugging Face y GitHub |
| Tesseract 5 | No disponible | CPU | Múltiples (no detallado aquí) | Motor OCR clásico | Apache 2.0 | Repositorio público |
| VLM genéricos de OCR/parsing (p. ej. enfoques tipo olmOCR) | Órdenes de magnitud mayores (miles de millones de parámetros) | GPU | No disponible | Modelo de extremo a extremo | Variable | No disponible |
| DocLayNet como referencia de datos | No aplica (dataset) | No aplica | No aplica | Anotación de layout | No disponible | Hugging Face |

Los únicos datos comparativos directos en la información disponible son frente a Tesseract 5 en Mozhi: 98,4 % frente a 93,2 % de precisión media de caracteres. Hay que tener en cuenta que BiNN-OCR es un pipeline con reglas y ha sido evaluado con sus propios scripts, por lo que la comparación no es completamente equivalente en condiciones.

## Limitaciones y advertencias

- La escritura manual es mayoritariamente ilegible: la model card indica que no se lee la mayor parte de la caligrafía.
- Más de la mitad de las fórmulas en libros escaneados antiguos contienen algún error de reconocimiento; los resultados de olmOCR-bench en escaneos antiguos (24,5) y en fórmulas de escaneos antiguos (40,2) son bajos.
- Los gráficos no se leen por red: barras y líneas se miden geométricamente, pero diagramas de líneas, sectores y puntos que sean imágenes no se interpretan.
- Las letras de marcas de agua inclinadas pueden acabar incorporadas al texto extraído.
- Las escrituras fuera de las 13 lenguas declaradas no se leen desde imágenes.
- El formato `.binn` es propietario del motor: los pesos no se pueden cargar en librerías estándar sin pasar por el código del repositorio.
- Aunque la licencia MIT cubre código y pesos, varios conjuntos de datos de entrenamiento (por ejemplo, Mozhi, SROIE y otros) no declaran licencia en sus páginas; la model card advierte de revisar sus términos antes de un uso comercial.
- No se publican número de tokens de entrenamiento, composición exacta del dataset ni detalles de ajuste fino (RLHF/DPO), lo que dificulta evaluar sesgos y robustez.
- No se documenta uso como modelo generativo conversacional, tool calling ni agentes: es un pipeline de extracción.

## Enlaces

- Hugging Face: https://huggingface.co/starkprateek1/BiNN-OCR
- Repositorio de código y benchmarks: https://github.com/prateekstark/BiNN-OCR
- ParseBench-2 (dataset): https://huggingface.co/datasets/llamaindex/ParseBench-2
- olmOCR-bench (dataset): https://huggingface.co/datasets/allenai/olmOCR-bench
- Mozhi (dataset): https://huggingface.co/datasets/darknight054/indic-mozhi-ocr
- UniMER (dataset): https://huggingface.co/datasets/alephpi/UniMER-Train
- SROIE (dataset): https://rrc.cvc.uab.es/?ch=13
- LaTeX_OCR (dataset): https://huggingface.co/datasets/linxy/LaTeX_OCR
- latex-formulas (dataset): https://huggingface.co/datasets/OleehyO/latex-formulas
- DocLayNet (dataset): https://huggingface.co/datasets/docling-project/DocLayNet-v1.2
