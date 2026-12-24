# ruedtim/kraken-zh-kanzlei-v2

## Resumen

kraken-zh-kanzlei-v2 es un modelo de reconocimiento de texto manuscrito (HTR) para kraken, desarrollado por ruedtim en el marco de un proyecto del Staatsarchiv des Kantons Zürich (StAZH). Está especializado en las manos de la cancillería de Zúrich del periodo aproximado 1450–1550 y se ha ajustado específicamente para el volumen B VIII 87 (Abschiede, c. 1510–1530) y volúmenes similares.

El modelo parte de PP-OCRv6 (medium), un reconocedor multilingüe de texto manuscrito e impreso de Benjamin Kiessling (ALMAnaCH, Inria Paris, licencia Apache-2.0), y se ha afinado en dos rondas: la primera sobre datos de transcripción de archivos y ediciones, y la segunda añadiendo pseudo-etiquetas generadas por el propio conjunto de modelos sobre B VIII 87. El resultado es un lector de líneas que opera dentro del ecosistema kraken (segmentación por línea base + reconocimiento), con un error de caracteres (CER) moderado que lo convierte en una herramienta práctica para digitalización masiva de fondos archivísticos suizos de la época.

Su relevancia actual radica en que el HTR para escritura gótica administrativa alemana sigue siendo un cuello de botella en la digitalización de archivos históricos; este modelo demuestra que un ajuste fino ligero (12 horas en una GPU de portátil Apple M2 Max) sobre modelos base de código abierto puede reducir el CER a la mitad o menos en un corpus concreto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Reconocedor de líneas basado en PP-OCRv6 (medium), ejecutado dentro de kraken 7.1.1 (`PPOCRv6Model`), altura de línea de 96 px, normalización NFD |
| Parámetros totales | No disponible (el repositorio ocupa 0,1 GB, lo que sugiere un modelo de tamaño moderado, pero no se publica el recuento) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de imagen a texto por línea; no procesa secuencias de texto arbitrarias) |
| Tipos de cuantización | No disponible (pesos en safetensors para kraken; no se documentan variantes cuantizadas) |
| Idiomas soportados | Alemán (`de`), en grafías históricas de la cancillería de Zúrich (ss. XV–XVI) |
| Licencia | MIT para el repositorio (ajuste fino, model card y metadata.json); los pesos derivan de PP-OCRv6 (Apache-2.0), cuyos términos aplican a lo derivado |
| Formato de pesos | `safetensors` (`kraken-zh-kanzlei-v2.safetensors`, requiere kraken ≥ 7.1) |

## Arquitectura y entrenamiento

El modelo es un reconocedor de líneas de kraken construido sobre `PPOCRv6Model` (variante medium), la arquitectura de reconocimiento de PP-OCRv6 implementada en kraken 7.1.1. No procesa páginas completas de forma autónoma: kraken segmenta la página con un modelo de segmentación general para impreso y manuscrito (DOI 10.5281/zenodo.22879549, Apache-2.0), detecta las líneas base y este reconocedor lee cada línea a lo largo de la línea base, con imágenes normalizadas a 96 px de altura y texto en NFD.

El entrenamiento se hizo en dos rondas. La ronda 1 partió de PP-OCRv6 medium y se entrenó 2 épocas sobre A 62, QZH, Rats- und Richtebücher y Ratsmanuale del siglo XVI. La ronda 2 partió de esos pesos y se entrenó 5 épocas con todos los orígenes mezclados: 284 líneas de A 62 (peso ×3), 3.962 líneas de QZH (primera alineación), 4.245 líneas de las Rats- und Richtebücher XV–XVI (dataset `dh-unibe/image-text_rats-und-richtebuecher_xv-xvi`, MIT), 3.582 líneas de Ratsmanuale del siglo XVI (dataset `staatsarchiv-zh/image-text_zh-ratsmanuale_xvi-xviii-lines`, filtro `century == 1500er`), 15.364 líneas de SSRQ ZH (Rechtsquellen 1425–1560, CC BY-NC-SA 4.0) y 8.925 pseudo-etiquetas de B VIII 87 generadas por la ronda 1. Las pseudo-etiquetas se aceptaron cuando TrOCR v1, kraken v1 y el modelo Bullinger no se desviaban más del 8 % de la lectura del conjunto. Las 12 páginas dobles de referencia de B VIII 87 y las páginas de test de los demás orígenes quedaron excluidas del entrenamiento.

Los hiperparámetros usados fueron `ketos train` con `--resize union`, `-u NFD`, batch 8 con acumulación de 2, learning rate 1e-4, warmup 300 pasos, planificación coseno (máximo 5, mínimo 1e-6), 5 épocas y cuantización fija. La precisión de validación por época sobre 75 páginas retenidas fue 92,30 % / 92,45 % / 92,85 % / 93,27 % / 93,09 %, y se publicaron los pesos de la época 4. El entrenamiento completo llevó unas 12 horas en una Apple M2 Max (GPU de 38 núcleos, 64 GB).

## Capacidades

- Reconocimiento de texto manuscrito (HTR) de líneas en manos de la cancillería de Zúrich entre aproximadamente 1450 y 1550.
- Lectura de páginas completas cuando se combina con la segmentación de líneas base de kraken (`segment -bl ocr -m ...`).
- Lectura sobre la línea base (baseline reading), no sobre recortes rectangulares: sobre imágenes de línea precortadas el CER empeora notablemente (se reporta 16,68 % en una muestra de Rats- und Richtebücher, frente a ~6 % de los modelos TrOCR).
- Salida en texto en NFD, lo que facilita la normalización posterior a NFC para edición.
- Evaluación específica del corpus de archivo: B VIII 87, A 62, QZH y SSRQ ZH.
- Funciona como uno de los dos lectores kraken del conjunto (ensemble) del proyecto, junto a `ruedtim/kraken-zh-kanzlei-v3`.
- No se documentan capacidades de generación de texto libre, razonamiento, tool calling ni agentes: el modelo es exclusivamente de imagen a texto.

## Casos de uso

- Digitalización masiva de actas de cancillería (Abschiede) de principios del siglo XVI: el modelo está afinado sobre el volumen B VIII 87 (c. 1510–1530) del StAZH, por lo que puede procesar páginas escaneadas en lote con segmentación de líneas base y una tasa de errores de caracteres esperada cercana al 3–5 % en texto lemmatizado de forma laxa.
- Proyectos de investigación en historia administrativa suiza: permite a investigadores transcribir libros de consejo (Ratsmanuale) y libros de ordenanzas (Rats- und Richtebücher) de los siglos XV–XVI para construir corpus consultables en ediciones digitales.
- Integración en flujos de trabajo de ediciones críticas: la salida en NFD y la licencia MIT (con la restricción Apache-2.0 en los pesos derivados) permiten incorporar el modelo a pipelines propios de alguien que prepare ediciones electrónicas de fuentes jurídicas o diplomáticas.
- Lectura híbrida con otros modelos: el modelo se entrenó con pseudo-etiquetas consensuadas con TrOCR v1 y el modelo Bullinger, por lo que es utilizable como componente de un ensemble para reducir el CER por votación o comparación de salidas.
- Digitalización de fondos con alto peso de escritura gótica alemana: al estar ajustado sobre A 62, QZH y SSRQ ZH, su uso es adecuado en fondos comparables, con segmentación general (Apache-2.0) o propia, para generar borradores revisables por humanos.
- Cuantificación de errores en proyectos de OCR histórico: con métricas publicadas en lenient y strict sobre varios conjuntos, el modelo sirve como referencia para evaluar pipelines o para comparar la calidad de modelos base (PP-OCRv6) frente a modelos ajustados.

## Benchmarks y rendimiento

CER sobre conjuntos de test. "Lenient" pliega convenciones de transcripción (mayúsculas, puntuación, u/v, i/j, ß/sz, uͦ/uo, diacríticos, nn/n, ck/gk) y mide errores de lectura; "strict" compara el texto normalizado en NFC.

| Conjunto de test | Líneas | Lenient | Strict |
|---|---|---|---|
| B VIII 87, líneas aleatorias revisadas por una persona | 121 | 3,3 % (2,6–4,0) | 4,2 % |
| B VIII 87, lecturas de referencia | 111 | 5,27 % | 11,24 % |
| A 62, páginas 2r y 5v | 73 | 2,77 % | 4,21 % |
| QZH, piezas 061, 084, 100 | 193 | 2,92 % | 6,17 % |
| SSRQ ZH, 11 documentos 1465–1530 | 527 | 4,91 % | 6,76 % |

Notas del autor sobre los datos:

- El intervalo del 95 % aparece entre paréntesis para la primera fila.
- El revisor humano vio la propuesta del modelo y se saltaron 24 de las primeras 149 líneas (mayoritariamente números aislados, recortes vacíos y manos posteriores), por lo que las cifras son optimistas para el volumen en su conjunto.
- 74 de las 121 líneas aleatorias estaban también en el entrenamiento como pseudo-etiquetas; el CER lenient es 2,3 % en esas 74 líneas y 4,9 % en las otras 47.
- El CER esperado en un volumen nuevo no será tan bajo como el 3,3 % de B VIII 87.
- Comparación con la base PP-OCRv6 (CER lenient sobre B VIII 87 referencia / A 62 / QZH / SSRQ): 9,58 % / 4,92 % / 6,05 % / 8,13 %.
- Sobre imágenes de línea precortadas de Rats- und Richtebücher el CER lenient es 16,68 %, frente a ~6 % de los modelos TrOCR.

## Requisitos de hardware

- VRAM estimada: no se publica el número de parámetros ni la VRAM necesaria. El repositorio ocupa 0,1 GB, lo que indica un modelo pequeño (gestionable en GPU consumer con holgura), pero no hay cifras oficiales.
- GPU recomendadas: no disponibles. El entrenamiento completo se hizo en una Apple M2 Max (GPU de 38 núcleos, 64 GB RAM unificada) durante unas 12 horas. Para inferencia no se documentan GPU concretas.
- Cabe en GPU consumer: por el tamaño del repositorio (0,1 GB) parece viable en cualquier GPU consumer con soporte para kraken (PyTorch/MPS/CUDA), pero no hay datos de latencia o consumo.
- Opciones de despliegue: kraken ≥ 7.1 mediante `kraken -i page.jpg page.txt segment -bl ocr -m <ruta_safetensors>`, con descarga previa de `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de HTR de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | CER lenient (SSRQ ZH) | Contexto / tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kraken-zh-kanzlei-v2 | PP-OCRv6 medium | 4,91 % | HTR por línea (kraken) | MIT en el repo; Apache-2.0 en lo derivado | Hugging Face |
| PP-OCRv6 (medium) | Modelo base de Kiessling | 8,13 % | HTR/OCR multilingüe (kraken) | Apache-2.0 | Zenodo (DOI 10.5281/zenodo.21788410) |
| kraken-zh-kanzlei-v3 | PP-OCRv6 medium | No disponible en esta ficha (métricas en su propia model card) | HTR por línea (kraken) | No disponible en esta ficha | Hugging Face (`ruedtim/kraken-zh-kanzlei-v3`) |
| Modelos TrOCR (referencia) | TrOCR | ~6 % en líneas precortadas de Rats- und Richtebücher (no es SSRQ ZH) | OCR/HTR de línea | No disponible | No disponible en esta ficha |

La comparación no es homogénea: los modelos TrOCR se citan solo para el dato de líneas precortadas, y v3 no incluye sus cifras en la información de la ficha.

## Limitaciones y advertencias

- Dominio estrecho: el modelo está ajustado a las manos de la cancillería de Zúrich (c. 1450–1550) y, muy específicamente, al volumen B VIII 87. En un volumen nuevo el CER será mayor que el 3,3 % reportado; el propio autor lo advierte.
- Sesgo de evaluación: 74 de las 121 líneas aleatorias usadas para medir el 3,3 % estaban también en el entrenamiento como pseudo-etiquetas, y el revisor humano vio la propuesta del modelo. Las cifras son optimistas para el volumen en su conjunto.
- Dependencia de la segmentación: el rendimiento cae a 16,68 % de CER lenient sobre líneas precortadas rectangulares de Rats- und Richtebücher. Es imprescindible segmentar con kraken (por línea base) para obtener los resultados publicados.
- Diferencias lenient/strict: las métricas strict son considerablemente peores (4,2 % frente a 3,3 % en B VIII 87 aleatorio; 11,24 % frente a 5,27 % en referencia). Si la aplicación no puede normalizar convenciones históricas, el error real a nivel de carácter será mayor que el reportado en lenient.
- Licencias: el repositorio es MIT, pero los pesos derivan de PP-OCRv6 (Apache-2.0), cuyos términos aplican a lo derivado. Parte de los datos de entrenamiento (SSRQ ZH, Rechtsquellen 1425–1560) está bajo CC BY-NC-SA 4.0, lo que debe tenerse en cuenta al planificar uso comercial de los derivados.
- Idioma: solo alemán; no se documenta soporte de otros idiomas ni de latín o italiano presentes en fondos europeos comparables.
- No apto para tareas fuera de imagen a texto: no hay generación, razonamiento ni tool calling.
- Riesgo de alucinación en símbolos aislados: el propio autor señala que las líneas con números aislados, recortes vacíos y manos posteriores son casos problemáticos.
- No hay datos de throughput, latencia, ni requisitos de VRAM publicados, lo que dificulta dimensionar despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruedtim/kraken-zh-kanzlei-v2
- Modelo v3 del proyecto: https://huggingface.co/ruedtim/kraken-zh-kanzlei-v3
- Dataset Ratsmanuale: https://huggingface.co/datasets/staatsarchiv-zh/image-text_zh-ratsmanuale_xvi-xviii-lines
- Dataset Rats- und Richtebücher: `dh-unibe/image-text_rats-und-richtebuecher_xv-xvi` (referenciado en la model card)
- PP-OCRv6 medium (modelo base): https://doi.org/10.5281/zenodo.21788410
- Modelo de segmentación general para impreso y manuscrito: https://doi.org/10.5281/zenodo.22879549
- Licencia Apache-2.0 del derivado: archivo `LICENSE-Apache-2.0.txt` en el repositorio del modelo
- Metadatos del entrenamiento: `metadata.json` en el repositorio del modelo
