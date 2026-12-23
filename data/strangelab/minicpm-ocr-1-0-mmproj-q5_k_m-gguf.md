# strangelab/MiniCPM-OCR-1.0-mmproj-Q5_K_M-GGUF

## Resumen

MiniCPM-OCR-1.0-mmproj-Q5_K_M-GGUF es una cuantización en formato GGUF del modelo de visión-lenguaje openbmb/MiniCPM-OCR-1.0, publicada por el usuario strangelab. El objetivo es ofrecer un paquete listo para llama.cpp que incluye un proyector de visión (mmproj) reducido aproximadamente a la cuarta parte del original, de modo que el OCR de documentos escaneados y tablas pueda ejecutarse en local con un consumo de disco y memoria notablemente menor.

El repositorio combina dos artefactos: el lector de texto cuantizado en Q4_K_M (unos 529 MB) y un proyector de visión de 525.857.280 bytes (unos 502 MiB), frente a los 901.017.536 bytes del proyector F16 original. El total combinado es de 1.054.964.096 bytes (aproximadamente 1,0 GB), lo que supone un ahorro de unos 375 MB respecto al paquete F16 de OpenBMB. El modelo base declara 752.167.744 parámetros y una licencia Apache 2.0.

Su relevancia radica en que permite desplegar OCR de documentos con reconocimiento de tablas en equipos sin GPU dedicada o con VRAM limitada, manteniendo una calidad muy cercana a la del modelo en precisión completa: en la muestra de confirmación de OmniDocBench la distancia de edición normalizada media es del 2,7011 % frente al 2,592 % del F16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language (encoder de visión + lector de texto) en formato GGUF para llama.cpp; detalles internos del transformer no disponibles |
| Parametros totales | 752.167.744 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M para el lector de texto y proyector de visión reducido a ~4x (Q5_K_M mix); el repositorio compara con Q8_0 y F16 |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con artefacto mmproj separado |

## Arquitectura y entrenamiento

Se trata de una cuantización, no de un entrenamiento nuevo. El modelo base openbmb/MiniCPM-OCR-1.0 es un modelo de imagen-a-texto orientado a OCR y análisis de documentos, con un encoder de visión acoplado a un lector de texto mediante un proyector multimodal. En esta publicación el proyector se ha reducido a aproximadamente una cuarta parte de su tamaño original (525.857.280 bytes frente a 901.017.536 bytes en F16), mientras que el lector se distribuye en Q4_K_M.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas internas del modelo base. El autor de la cuantización documenta únicamente el proceso de compresión y una evaluación comparativa frente a las versiones Q8_0 y F16 en OmniDocBench y en un PDF rasterizado del USGS.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre texto escaneado e impreso en chino e inglés.
- Análisis de documentos con estructura: encabezados, párrafos y orden de lectura.
- Reconocimiento y reconstrucción de tablas, incluido el mantenimiento de la disposición de celdas.
- Generación de texto conversacional condicionada a imagen (pipeline image-text-to-text).
- Procesamiento local mediante llama.cpp, sin dependencia de servicios en la nube.
- Soporte de etiquetas think: no disponible en la información proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no disponible.
- Capacidades de audio o vídeo: no disponible.

## Casos de uso

- Digitalización de documentos escaneados en local: el paquete completo ocupa unos 1,0 GB, por lo que puede ejecutarse en portátiles sin GPU dedicada para convertir facturas, contratos o formularios en texto plano.
- Extracción de tablas de informes técnicos: el modelo mantiene la disposición de las celdas (15 de 15 tablas exactas en la muestra de confirmación de OmniDocBench), lo que permite volcar tablas a CSV o Markdown con fidelidad estructural.
- Procesamiento de PDF rasterizados en pipelines de datos: el autor valida el flujo con Haystack sobre dos páginas del informe USGS 2026 Aluminum, con 8 de 8 encabezados y 24 de 24 celdas de referencia correctos en ambos brazos de comparación.
- Indexación de archivo histórico en chino e inglés: al soportar ambos idiomas, es adecuado para digitalizar fondos documentales bilingües y alimentar motores de búsqueda o RAG.
- OCR en entornos con recursos restringidos: el ahorro de 375 MB frente al paquete F16 facilita el despliegue en contenedores, dispositivos edge o máquinas virtuales con cuotas de memoria ajustadas.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas de Q5_K_M, Q8_0 y F16 sobre las mismas muestras, útil para decidir el equilibrio entre tamaño y precisión antes de desplegar en producción.
- Preprocesado de documentación para modelos de lenguaje: la salida de texto estructurado puede alimentar etapas posteriores de resumen, extracción de entidades o generación de informes.

## Benchmarks y rendimiento

Resultados declarados por el autor de la cuantización (no verificados) sobre opendatalab/OmniDocBench. La muestra "sample_first24" evalúa 24 regiones y la "sample_next48" evalúa 48 regiones.

| Metrica | Q5_K_M (este repo) | Q8_0 (mradermacher) | F16 (OpenBMB) |
|---|---|---|---|
| Vision bytes (first24 / next48) | 525.857.280 | 616.813.984 | 901.017.536 |
| Total bytes (first24 / next48) | 1.054.964.096 | 1.145.920.800 | 1.430.124.352 |
| Lecturas normalizadas exactas (de 24) | 12 | 12 | 12 |
| Distancia de edición media % (first24) | 1,1147 | 1,1322 | 1,0446 |
| Tablas exactas (de 24 regiones) | 8 | 8 | 8 |
| Salidas truncadas | 0 | 0 | 0 |
| Segundos por pasada (first24) | 96,83 | 97,93 | 103,45 |
| Lecturas normalizadas exactas (de 48) | 25 | 25 | 25 |
| Distancia de edición media % (next48) | 2,7011 | 2,592 | 2,592 |
| Tablas exactas (de 48 regiones) | 15 | 15 | 15 |
| Salidas truncadas | 0 | 0 | 0 |
| Segundos por pasada (next48) | 120,66 | 94,69 | 85,61 |

Prueba adicional con Haystack sobre el informe USGS 2026 Aluminum (dos páginas rasterizadas):

| Metrica | Valor |
|---|---|
| Bytes del lector y proyector compactos | 1.054.964.096 |
| Bytes del lector y proyector originales | 1.430.124.352 |
| Bytes del modelo de layout compartido | 136.837.160 |
| Páginas ordenadas correctamente (de 2) | 2 |
| Encabezados de referencia correctos (de 8) | 8 |
| Celdas de referencia correctas (de 24) | 24 |
| Páginas con salida idéntica (de 2) | 2 |

## Requisitos de hardware

- VRAM estimada: el paquete combinado ocupa unos 1,0 GB en disco; en inferencia con llama.cpp se puede ejecutar íntegramente en CPU, y con GPU el consumo de VRAM se sitúa en torno a 1-2 GB sumando pesos y buffers de contexto (estimación orientativa, no publicada por el autor).
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, cualquier GPU con 2 GB o más de VRAM es suficiente; no se requieren A100 ni H100.
- Cabe en GPU de consumo: sí, en tarjetas de gama baja y media (por ejemplo, GTX 1650, RTX 3050 o superiores) y en equipos sin GPU mediante ejecución en CPU.
- Opciones de despliegue: llama.cpp (formato nativo del repositorio), servidores compatibles con GGUF y flujos de Haystack para lectura de PDF.
- Latencia y throughput: el autor reporta 96,83 s por pasada en la muestra de 24 regiones y 120,66 s en la de 48 regiones con Q5_K_M; no se indica el hardware empleado ni el throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM-OCR-1.0-mmproj-Q5_K_M-GGUF (este repo) | 752.167.744 | No disponible | Apache 2.0 | GGUF | Proyector de visión reducido ~4x; 1,0 GB totales |
| MiniCPM-OCR-1.0 Q8_0 (mradermacher) | 752.167.744 (base) | No disponible | Apache 2.0 | GGUF | 1,15 GB totales; distancia de edición 2,592 % en next48 |
| MiniCPM-OCR-1.0 F16 (OpenBMB) | 752.167.744 | No disponible | Apache 2.0 | GGUF / pesos originales | 1,43 GB totales; referencia de calidad |
| Otros modelos OCR de la misma categoría | No disponible | No disponible | No disponible | No disponible | No se han encontrado alternativas comparables en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al estar entrenado principalmente en chino e inglés, el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación: como todo modelo generativo aplicado a OCR, puede producir texto plausible pero incorrecto en documentos de baja calidad o con tipografías inusuales; la distancia de edición media del 2,7 % en la muestra de confirmación indica que persisten errores de transcripción.
- Limitaciones de contexto e idioma: la longitud de contexto no está publicada; el soporte lingüístico declarado se limita a zh y en.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base openbmb/MiniCPM-OCR-1.0 y de los componentes de terceros incluidos.
- Caveats para producción: los resultados de benchmarks están declarados por el autor y marcados como no verificados; las muestras son pequeñas (24 y 48 regiones, dos páginas de PDF), por lo que no constituyen una validación exhaustiva. El proyector de visión reducido puede degradar la precisión en imágenes de alta resolución o documentos densos.
- El repositorio tiene 0 likes y algo más de 1000 descargas en la fecha de consulta, lo que indica una adopción limitada y poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strangelab/MiniCPM-OCR-1.0-mmproj-Q5_K_M-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-OCR-1.0
- Dataset de evaluación OmniDocBench: https://huggingface.co/datasets/opendatalab/OmniDocBench
- Documento de prueba USGS 2026 Aluminum: https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf
