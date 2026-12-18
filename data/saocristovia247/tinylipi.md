# saocristovia247/TinyLipi

## Resumen
TinyLipi es un sistema OCR (reconocimiento óptico de caracteres) de código abierto desarrollado por el usuario saocristovia247, orientado a la lectura de documentos impresos en inglés, hindi, árabe y chino, con especial atención a páginas de finanzas y salud. El modelo se compone de tres etapas encadenadas: un detector de líneas DBNet-style (0,25 M de parámetros), un lector de líneas convolucional con CTC (2,83 M de parámetros) y un paso de corrección mediante modelos de n-gramas de caracteres por idioma con búsqueda en haz. En total suma unos 3,1 M de parámetros y los pesos ocupan 12,5 MB (41 MB con los modelos de lenguaje).

Su relevancia radica en que ofrece una alternativa de muy bajo coste computacional a Tesseract 5: funciona en CPU (0,4–1,8 s por página en 4 núcleos) y, según la model card, supera a Tesseract en todos los conjuntos de prueba reportados, tanto en tasa de error de carácter (CER) como en F1 de palabra a página completa. Además, incorpora un mecanismo de "bloqueo de cifras" que impide que el modelo de lenguaje altere dígitos detectados por el lector, algo crítico en documentos financieros o sanitarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR: DBNet-style detector (MobileNet-style + FPN) + lector CRNN convolucional 1D con CTC multi-cabeza + n-gramas de caracteres con beam search |
| Parametros totales | ~3,1 M (detector 0,25 M + lector 2,83 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa líneas de texto; alto de línea redimensionado a 48 px) |
| Tipos de cuantizacion | No disponible (pesos en PyTorch; el modelo es lo bastante pequeño para ejecutarse en CPU sin cuantización) |
| Idiomas soportados | Inglés (en), hindi (hi), árabe (ar), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`detector.pt`, `reader.pt`, modelos LM en `lm/`) |

## Arquitectura y entrenamiento
El sistema sigue un pipeline de tres fases. Primero, el detector (`detector.pt`) es un DBNet-style con backbone tipo MobileNet (escalas 1/2 a 1/32) y pirámide de características que predice un mapa de "texto aquí" y un mapa de bordes a escala 1/2, además de orientación de página y escritura (la salida de orientación aún no se usa). Está adaptado de Pleias-OCR DetFast (MIT). Segundo, el lector (`reader.pt`, configuración `lite_noattn`) redimensiona cada línea a 48 px de alto, aplica tres capas convolucionales 2D para reducir a 6 filas × W/4 columnas, apila las filas en un vector de 192 dimensiones por columna de 4 px y pasa por 10 bloques de convolución 1D depthwise (kernel 9, expansión 2×, squeeze-excite), sin capas de atención. Dispone de dos cabezas CTC: la cabeza "a" para latino, devanagari y árabe, y la cabeza "b", de bajo rango, para unos 4.000 caracteres CJK. Tercero, el paso de lenguaje (`lm/`) emplea modelos de n-gramas de caracteres Witten-Bell por idioma (orden 6; orden 4 para chino) construidos a partir de las etiquetas de entrenamiento, combinados con CTC prefix beam search (haz 8) y pesos ajustados por idioma (en 0,15; hi 0,3; ar 0,5 con bonus de longitud +0,7; zh 0,3 con bonus +1,5).

El entrenamiento se realizó desde cero usando únicamente datos con licencia que permite uso comercial: `saocristovia247/TinyLipi-lines`, `PleIAs/SYNTH-OCR`, `iamkushagratomar/devanagari-ocr-synthetic-80k` y `medyas/arabic-ocr-printed-500k`. La model card documenta explícitamente experimentos descartados (bandas de altura separadas, relectura con atención, pérdida auxiliar de partes de letra, reglas ortográficas de hindi en beam search, capa de atención en el lector) con semillas fijas y reglas de decisión predefinidas. El mecanismo de "number lock" garantiza que los fotogramas donde el lector detectó un dígito conservan la lectura del lector y que no pueden aparecer dígitos en otras posiciones, de modo que el modelo de lenguaje no puede alterar importes, dosis o identificadores.

## Capacidades
- Reconocimiento de texto impreso en inglés, hindi (devanagari), árabe y chino con un único lector compartido.
- Detección de líneas de texto a nivel de página mediante DBNet-style.
- Corrección lingüística mediante n-gramas de caracteres y búsqueda en haz CTC.
- Bloqueo de cifras ("number lock") que preserva dígitos detectados por el lector.
- Ejecución en CPU sin GPU, con tiempos de 0,4–1,8 s por página en 4 núcleos.
- Inferencia multilingüe por idioma configurable (pesos LM ajustados por idioma).
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades de audio o visión más allá del OCR.

## Casos de uso
- Digitalización de documentos financieros: el bloqueo de cifras impide que el modelo de lenguaje modifique importes, tipos de interés o números de cuenta, lo que lo hace adecuado para extraer datos de facturas y recibos (SROIE) con F1 de palabra de 0,790 frente a 0,650 de Tesseract 5.5.
- Procesamiento de formularios sanitarios: la combinación de lector CTC y corrección por n-gramas permite leer dosis e identificadores de paciente sin riesgo de alteración de dígitos, con rendimiento en CPU apto para despliegues en entornos sin GPU.
- Digitalización de formularios chinos (XFUND): el pipeline completo alcanza F1 de palabra de 0,931 frente a 0,786 de Tesseract, adecuado para extracción de campos en documentos administrativos en chino.
- OCR de libros históricos en hindi (escaneos de 1882–1950): CER de 7,08% con corrección lingüística frente a 13,51% de Tesseract, útil para proyectos de preservación digital de prensa y libros en devanagari.
- Digitalización de recibos y tickets en inglés: CER de 10,03% en SROIE con corrección, apto para pipelines de contabilidad automatizada en CPU.
- Procesamiento por lotes en servidores sin GPU: al ocupar 12,5 MB de pesos y ejecutarse en CPU, permite desplegar OCR multilingüe en contenedores ligeros o dispositivos embebidos con 4 núcleos.
- Extracción de texto en documentos árabes sintéticos: CER de 0,72% con corrección lingüística, adecuado para digitalización de documentos impresos en árabe con datos de entrenamiento controlados.

## Benchmarks y rendimiento

**Lectura de líneas, tasa de error de carácter (%), menor es mejor** (cada línea leída con la caja verdadera):

| Conjunto de prueba | Tesseract 5.5 | TinyLipi solo lector | TinyLipi + corrección |
|---|---|---|---|
| Libros en hindi 1882–1950, escaneos reales (629 líneas) | 13,51 | 10,22 | 7,08 |
| Libros en inglés, escaneos reales | 1,86 | 1,22 | 0,99 |
| Recibos SROIE, escaneos reales (EN) | 17,19 | 10,46 | 10,03 |
| Formularios XFUND, escaneos reales (ZH) | 15,23 | 5,63 | 4,93 |
| Árabe, líneas sintéticas | – | 1,09 | 0,72 |

**Páginas completas, F1 de palabra, mayor es mejor** (pipeline completo frente a Tesseract con su propio análisis de layout):

| Conjunto de páginas | Tesseract 5.5 | TinyLipi |
|---|---|---|
| Recibos SROIE (real, EN) | 0,650 | 0,790 |
| Formularios XFUND (real, ZH) | 0,786 | 0,931 |
| Páginas SYNTH-OCR held-out, EN | 0,768 | 0,938 |
| Páginas SYNTH-OCR held-out, AR | 0,690 | 0,937 |
| Páginas SYNTH-OCR held-out, ZH | 0,736 | 0,970 |
| Páginas SYNTH-OCR held-out, HI (solo 2 páginas) | 0,684 | 0,860 |

La model card indica que el benchmark completo frente a PP-OCR y otros sistemas OCR pequeños no se ha ejecutado todavía.

## Requisitos de hardware
- VRAM estimada: no requiere GPU; el modelo está diseñado para ejecutarse en CPU. Los pesos ocupan 12,5 MB (41 MB con los modelos de lenguaje).
- GPU recomendadas: no aplica; el autor indica explícitamente que no se necesita GPU.
- Cabe en cualquier CPU consumer: 0,4–1,8 s por página en 4 núcleos.
- Opciones de despliegue: inferencia directa con PyTorch en CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo OCR).
- Latencia y throughput: 0,4–1,8 s por página típica en 4 núcleos de CPU, comparable a Tesseract 5 (0,45–2,1 s en las mismas páginas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (CER línea, EN real) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyLipi | ~3,1 M | Línea 48 px de alto; página completa vía detector | 0,99% (con corrección) | Apache 2.0 | Hugging Face (saocristovia247/TinyLipi) |
| Tesseract 5.5 | No disponible | Página completa con layout propio | 1,86% | Apache 2.0 | Open source (motor clásico) |
| PP-OCR | No disponible | Página completa | No comparado en la model card | Apache 2.0 (según versión) | PaddleOCR |
| Pleias-OCR DetFast / RecFast | No disponible | Detección / lectura de líneas | No disponible | MIT (DetFast) | Hugging Face (PleIAs) |

La model card señala que el benchmark frente a PP-OCR y otros sistemas OCR pequeños no se ha ejecutado, por lo que la comparación con esos sistemas queda pendiente.

## Limitaciones y advertencias
- La fila de libros en hindi (1882–1950) debe tratarse como optimista, ya que los patrones de error se estudiaron durante el desarrollo.
- En árabe, el detector de líneas a veces fusiona líneas vecinas, lo que explica parte de la brecha entre lector y pipeline completo.
- El conjunto de páginas SYNTH-OCR en hindi contiene solo 2 páginas, por lo que esa cifra tiene poca significación estadística.
- La salida de orientación de página y escritura del detector aún no se utiliza.
- No se ha ejecutado el benchmark completo frente a PP-OCR ni otros sistemas OCR pequeños.
- El modelo está orientado a texto impreso; no se documentan capacidades para manuscrito.
- El rendimiento en idiomas distintos de en, hi, ar y zh no está soportado ni evaluado.
- La licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento deben cumplir sus propias licencias (la model card afirma que se usaron solo datos que permiten uso comercial).
- Riesgo de alucinación mitigado en cifras por el "number lock", pero el paso de corrección lingüística puede introducir sustituciones en texto no numérico.

## Enlaces
- Hugging Face: https://huggingface.co/saocristovia247/TinyLipi
- Dataset TinyLipi-lines: https://huggingface.co/datasets/saocristovia247/TinyLipi-lines
- Dataset PleIAs/SYNTH-OCR: https://huggingface.co/datasets/PleIAs/SYNTH-OCR
- Dataset iamkushagratomar/devanagari-ocr-synthetic-80k: https://huggingface.co/datasets/iamkushagratomar/devanagari-ocr-synthetic-80k
- Dataset medyas/arabic-ocr-printed-500k: https://huggingface.co/datasets/medyas/arabic-ocr-printed-500k
