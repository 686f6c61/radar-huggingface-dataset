# strangelab/MiniCPM-OCR-1.0-mmproj-Q5_K_M-GGUF

## Resumen

MiniCPM-OCR-1.0-mmproj-Q5_K_M-GGUF es una redistribución cuantizada del modelo de OCR multimodal MiniCPM-OCR-1.0 desarrollado por OpenBMB, publicada por el usuario strangelab para su uso con llama.cpp. El paquete combina el proyector de visión (mmproj) cuantizado a Q5_K_M junto con el lector OCR cuantizado a Q4_K_M, reduciendo el tamaño total a 1.054.964.096 bytes (aproximadamente 1,05 GB) frente a los 1,43 GB del paquete F16 original de OpenBMB, lo que supone un ahorro de unos 375 MB.

El modelo está orientado a la extracción de texto y el reconocimiento de estructuras tabulares a partir de imágenes de documentos, con el pipeline image-text-to-text. Con 752.167.744 parámetros en los pesos (metadatos del Hub), licencia Apache 2.0 y soporte declarado de chino e inglés, es relevante porque ofrece una solución de OCR local cuantizada, ejecutable con llama.cpp sin GPU dedicada, que según los benchmarks reportados mantiene una distancia de edición normalizada media de 1,11 % en 24 regiones de OmniDocBench, prácticamente igual que la versión F16 (1,04 %).

La ficha se centra en este artefacto GGUF concreto, no en el modelo base original de OpenBMB, aunque se referencia la relación cuantizada con el modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimodal de tipo vision-encoder + lector, según etiquetas "vision-encoder", "image-text-to-text"; la arquitectura interna del transformer no está especificada en la información proporcionada) |
| Parámetros totales | 752.167.744 (metadatos del Hub) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF: Q5_K_M (proyector de visión) y Q4_K_M (lector); referenciados también Q8_0 (mradermacher) y F16 (OpenBMB) como comparativas |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp); incluye mmproj de visión |

## Arquitectura y entrenamiento

El artefacto se describe en su model card como "MiniCPM OCR 1.0 for llama.cpp with a smaller 4x vision projector", es decir, un paquete GGUF con un proyector de visión denominado "4x" junto al lector OCR. Las etiquetas del repositorio indican visión (vision-encoder), reconocimiento de tablas (table-recognition) y análisis de documentos (document-parsing), y el pipeline es image-text-to-text. No se proporcionan en la información disponible detalles sobre el número de capas, dimensiones ocultas, número de cabezas de atención, datos de entrenamiento, número de tokens vistos ni si hubo fases de RLHF o DPO.

Los benchmarks reportados por el autor muestran que la cuantización Q5_K_M del proyector (525.857.280 bytes) y el lector Q4_K_M (total combinado 1.054.964.096 bytes) tienen un comportamiento de precisión muy cercano al F16 original (901.017.536 bytes de visión y 1.430.124.352 bytes combinados): la distancia de edición normalizada media pasa de 1,0446 % a 1,1147 % en el split de 24 regiones, y de 2,592 % a 2,7011 % en el de 48 regiones. No se declara truncamiento de salidas en ninguno de los casos (0 salidas truncadas).

## Capacidades

- Extracción de texto OCR a partir de imágenes de documentos.
- Reconocimiento de tablas y layouts tabulares (etiqueta table-recognition; los benchmarks miden "Exact table layouts").
- Análisis de documentos (document-parsing) con salida en texto y estructura.
- Entrada de imagen y texto combinados (image-text-to-text) y modo conversacional según las etiquetas del Hub.
- Soporte de dos idiomas: chino e inglés.
- Compatibilidad con llama.cpp para inferencia local en GGUF.
- No se documenta en la información disponible el soporte de tool calling, function calling, agentes, modo thinking, audio ni visión más allá de la de documentos.

## Casos de uso

- Digitalización de escaneos de documentos en local: el paquete GGUF de unos 1,05 GB puede ejecutarse con llama.cpp en equipos sin GPU, extrayendo texto de escaneos con una distancia de edición normalizada media reportada del 1,11 % en el conjunto de 24 regiones.
- Reconocimiento de tablas en informes: según el benchmark de OmniDocBench, el modelo acierta 8 de los layouts tabulares exactos en el ensayo de 24 regiones y 15 en el de 48, útil para convertir tablas de PDF a estructuras procesables.
- Extracción de texto de PDF rasterizados con Haystack: el autor demuestra OCR local de un informe del USGS de dos páginas rasterizadas con resultados idénticos entre el paquete compacto (1,05 GB) y el paquete estándar (1,43 GB), incluyendo 24/24 celdas y 8/8 encabezados correctos.
- Pipelines de ingesta documental en entornos con limitaciones de memoria: al reducir el proyector de visión de 901 MB a 526 MB, encaja en equipos con menos RAM/VRAM que los necesarios para el F16.
- Extracción bilingüe chino-inglés en documentos técnicos: los idiomas soportados permiten procesar documentación mixta sin modelos adicionales.
- Procesamiento por lotes de documentos escaneados en servidores modestos: el modelo declara 0 salidas truncadas y tiempos de una sola pasada de 96,83 a 120,66 segundos según el conjunto, apto para lotes no interactivos.
- Integración en herramientas de línea de comandos basadas en llama.cpp: distribución GGUF autónoma con mmproj incluido, adecuada para scripts de conversión de archivos.

## Benchmarks y rendimiento

Los datos siguientes son los declarados por el autor del artefacto (no verificados por el Hub, verified: false). Comparan este Q5_K_M de visión + Q4_K_M de lector con un Q8_0 de mradermacher y el F16 de OpenBMB sobre conjuntos de OmniDocBench.

| Conjunto | Variante | Bytes visión | Bytes combinados | Lecturas exactas | Error de edición medio (%) | Layouts tabulares exactos | Salidas truncadas | Segundos por pasada |
|---|---|---|---|---|---|---|---|---|
| OmniDocBench sample_first24 (24 regiones) | Este Q5_K_M | 525.857.280 | 1.054.964.096 | 12 | 1,1147 | 8 | 0 | 96,83 |
| OmniDocBench sample_first24 (24 regiones) | mradermacher Q8_0 | 616.813.984 | 1.145.920.800 | 12 | 1,1322 | 8 | 0 | 97,93 |
| OmniDocBench sample_first24 (24 regiones) | OpenBMB F16 | 901.017.536 | 1.430.124.352 | 12 | 1,0446 | 8 | 0 | 103,45 |
| OmniDocBench sample_next48 (48 regiones) | Este Q5_K_M | 525.857.280 | 1.054.964.096 | 25 | 2,7011 | 15 | 0 | 120,66 |
| OmniDocBench sample_next48 (48 regiones) | mradermacher Q8_0 | 616.813.984 | 1.145.920.800 | 25 | 2,592 | 15 | 0 | 94,69 |
| OmniDocBench sample_next48 (48 regiones) | OpenBMB F16 | 901.017.536 | 1.430.124.352 | 25 | 2,592 | 15 | 0 | 85,61 |

Prueba de OCR de PDF local con Haystack (USGS 2026 Aluminum, dos páginas rasterizadas de un informe):

| Métrica | Valor |
|---|---|
| Bytes del lector y proyector compacto (GGUF) | 1.054.964.096 |
| Bytes del lector y proyector estándar (GGUF) | 1.430.124.352 |
| Bytes del modelo de layout compartido | 136.837.160 |
| Páginas en orden en ambos brazos (de 2) | 2 |
| Encabezados de referencia correctos en ambos brazos (de 8) | 8 |
| Celdas de referencia correctas en ambos brazos (de 24) | 24 |
| Páginas con salida idéntica (de 2) | 2 |

No se proporcionan resultados de benchmarks como MMLU, HumanEval o GSM8K; los únicos datos son los de OCR y tablas anteriores.

## Requisitos de hardware

- Tamaño del paquete: 1.054.964.096 bytes (proyector Q5_K_M de 525.857.280 bytes + lector Q4_K_M); el repo pesa 1,1 GB.
- El artefacto está cuantizado a Q4_K_M/Q5_K_M, lo que permite ejecutarse en CPU con llama.cpp sin GPU; con tan solo ~1,05 GB de pesos cabe fácilmente en memorias de 4-8 GB de RAM.
- VRAM estimada para inferencia: no disponible en la información proporcionada; con los pesos combinados de ~1,05 GB es holgada en GPU de consumo de 8 GB o superiores (RTX 3060 8 GB, RTX 4060, RTX 4090, etc.) dejando margen para activaciones y KV cache.
- GPU profesionales (A100, H100): compatibles, aunque el modelo es pequeño y no las aprovechará a fondo.
- Opciones de despliegue: llama.cpp (etiqueta library_name gguf, tag llama.cpp); integración con Haystack documentada en la model card; no se detallan vLLM, Ollama ni TGI en la información disponible.
- Latencia/throughput reportados: 96,83 s y 120,66 s por pasada completa sobre los conjuntos de 24 y 48 regiones respectivamente (dependientes del hardware, no especificado).

## Comparativa con modelos similares

| Modelo / artefacto | Parámetros | Contexto | Rendimiento (error medio, OmniDocBench 24) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| strangelab/MiniCPM-OCR-1.0-mmproj-Q5_K_M-GGUF (este) | 752.167.744 | No disponible | 1,1147 % | Apache 2.0 | Hugging Face, GGUF, 2019 descargas |
| mradermacher Q8_0 de MiniCPM-OCR-1.0 | No disponible | No disponible | 1,1322 % | Apache 2.0 (base) | Hugging Face, GGUF (1,15 GB) |
| OpenBMB/MiniCPM-OCR-1.0 F16 | 752.167.744 (base) | No disponible | 1,0446 % | Apache 2.0 | Hugging Face, F16 (1,43 GB) |

No se dispone de datos de otros modelos OCR comparables (tipo PaddleOCR, Surya, Nanonets-OCR) en la información proporcionada; no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al estar entrenado principalmente en chino e inglés, el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación: no documentado; en OCR, la cuantización introduce pequeñas diferencias (error medio de edición 1,11 % frente a 1,04 % en F16), que conviene validar en documentos críticos.
- Limitaciones de contexto: la longitud de contexto no está disponible; las pruebas reportadas son sobre regiones y páginas individuales, no sobre documentos largos.
- Licencia Apache 2.0 con uso comercial permitido, pero es una redistribución cuantizada por un tercero; los datos de benchmark están marcados como no verificados.
- Los benchmarks se ejecutaron sobre conjuntos reducidos (24 y 48 regiones de OmniDocBench, dos páginas de un PDF), por lo que la generalización a otros dominios no está demostrada.
- El tag de pipeline image-text-to-text y el tag "conversational" no implican necesariamente capacidades de razonamiento o tool calling; no se documentan.
- Al ser un artefacto GGUF de terceros, la exactitud del proceso de cuantización no está auditada por OpenBMB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strangelab/MiniCPM-OCR-1.0-mmproj-Q5_K_M-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-OCR-1.0
- Dataset de benchmark OmniDocBench: https://huggingface.co/datasets/opendatalab/OmniDocBench
- PDF usado en la prueba Haystack (USGS 2026 Aluminum): https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf
