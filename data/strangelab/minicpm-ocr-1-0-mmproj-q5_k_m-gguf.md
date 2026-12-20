# strangelab/MiniCPM-OCR-1.0-mmproj-Q5_K_M-GGUF

## Resumen

MiniCPM-OCR-1.0-mmproj-Q5_K_M-GGUF es una cuantización en formato GGUF del modelo MiniCPM-OCR-1.0 de OpenBMB, preparada por el usuario strangelab para su uso con llama.cpp. Se trata de un modelo de visión-lenguaje especializado en OCR y parsing de documentos que combina un lector de texto cuantizado a Q4_K_M (sin modificar respecto al repositorio oficial de OpenBMB) con un proyector de visión (mmproj) cuantizado a Q5_K_M de menor tamaño que el original.

El modelo resuelve la extracción de texto, tablas y estructuras documentales a partir de imágenes escaneadas, con soporte para chino e inglés. Su relevancia radica en que reduce el espacio en disco necesario para ejecutar OCR local: el paquete completo ocupa aproximadamente 1.055 MB frente a los 1.430 MB del proyector original en F16 o los 1.146 MB de la versión Q8_0 de mradermacher, un ahorro de unos 375 MB.

Con 752 millones de parámetros totales, el modelo está pensado para despliegue en hardware de consumo y entornos con recursos limitados, manteniendo una precisión cercana al modelo original según las mediciones del autor en OmniDocBench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (image-text-to-text) con proyector de visión; arquitectura interna del transformer no detallada en la información disponible |
| Parametros totales | 752.167.744 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q5_K_M (proyector de visión); el lector de texto se distribuye en Q4_K_M |
| Idiomas soportados | Chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base MiniCPM-OCR-1.0 de OpenBMB es un modelo de visión-lenguaje orientado a OCR y parsing de documentos, con un codificador de visión acoplado a un modelo de lenguaje mediante un proyector multimodal (mmproj). La información disponible no detalla la arquitectura interna del transformer, el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO.

La contribución específica de esta cuantización es un proyector de visión reducido a Q5_K_M (525.857.280 bytes) que se combina con el lector Q4_K_M oficial de OpenBMB (529 MB). El autor reporta que esta mezcla reproduce el texto del modelo original en la mayoría de los casos evaluados, aunque puede heredar sus errores y muestra pequeñas diferencias en caracteres chinos manuscritos, transcripciones fonéticas y puntuación.

## Capacidades

- Extracción de texto OCR a partir de imágenes de documentos escaneados.
- Reconocimiento y reconstrucción de estructuras de tablas.
- Parsing de documentos con salida en formato texto estructurado.
- Procesamiento de contenido en chino e inglés.
- Pipeline image-text-to-text compatible con llama.cpp.
- Capacidad conversacional (etiqueta conversational en el repositorio).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento en la información disponible.

## Casos de uso

- Digitalización de archivos escaneados en local: el modelo procesa imágenes de documentos y devuelve el texto extraído sin enviar datos a servicios externos, lo que resulta adecuado para documentos sensibles y entornos sin conexión.
- Extracción de tablas de informes y facturas: el modelo reconoce la disposición de tablas (8 de 24 regiones con layout exacto en la primera muestra de OmniDocBench) y puede integrarse en pipelines de contabilidad o auditoría documental.
- Procesamiento por lotes en hardware de consumo: con 1.055 MB de pesos totales, cabe en equipos con GPU modesta o incluso en CPU, permitiendo ejecutar OCR masivo en estaciones de trabajo sin aceleradores dedicados.
- Indexación de documentación técnica bilingüe chino-inglés: al soportar ambos idiomas, es útil para digitalizar manuales o normativas mixtas y alimentar sistemas de búsqueda o RAG.
- Automatización de entrada de datos en entornos Apple Silicon: el autor reporta pruebas en Apple M4, por lo que encaja en flujos de trabajo con llama.cpp en macOS.
- Preprocesado de documentos para pipelines de IA: la salida estructurada puede alimentar etapas posteriores de extracción de información o clasificación documental.

## Benchmarks y rendimiento

Resultados declarados por el autor en OmniDocBench (no verificados):

Muestra inicial de 24 regiones (sample_first24):

| Metrica | Q5_K_M (este repo) | Q8_0 (mradermacher) | F16 (OpenBMB) |
|---|---|---|---|
| Bytes de visión | 525.857.280 | 616.813.984 | 901.017.536 |
| Bytes combinados | 1.054.964.096 | 1.145.920.800 | 1.430.124.352 |
| Lecturas normalizadas exactas | 12 | 12 | 12 |
| Distancia de edición media (%) | 1,1147 | 1,1322 | 1,0446 |
| Layouts de tabla exactos | 8 | 8 | 8 |
| Salidas truncadas | 0 | 0 | 0 |
| Tiempo por pasada (s) | 96,83 | 97,93 | 103,45 |

Muestra de confirmación de 48 regiones (sample_next48):

| Metrica | Q5_K_M (este repo) | Q8_0 (mradermacher) | F16 (OpenBMB) |
|---|---|---|---|
| Lecturas normalizadas exactas | 25 | 25 | 25 |
| Distancia de edición media (%) | 2,7011 | 2,592 | 2,592 |
| Layouts de tabla exactos | 15 | 15 | 15 |
| Salidas truncadas | 0 | 0 | 0 |
| Tiempo por pasada (s) | 120,66 | 94,69 | 85,61 |

El autor indica además que, en 48 páginas adicionales, la versión reducida devolvió el mismo texto que el original en los 16 pasajes impresos, las 16 tablas y 13 de las 16 notas en chino.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB para los pesos combinados en Q5_K_M + Q4_K_M; con overhead de contexto y activaciones, el consumo real será algo mayor (no se especifica en la información disponible).
- GPU recomendadas: no se detallan GPU concretas; el autor reporta pruebas en Apple M4.
- Cabe en GPU de consumo: sí, por el tamaño reducido de los pesos es viable en GPU de gama media y baja, así como en CPU.
- Opciones de despliegue: llama.cpp (formato GGUF nativo); el repositorio incluye el proyector mmproj y el lector Q4_K_M.
- Latencia y throughput: el autor reporta tiempos de pasada de 96,83 s (24 regiones) y 120,66 s (48 regiones) en su entorno de prueba, sin especificar el hardware exacto de esas mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Proyector de visión | Tamaño combinado | Licencia | Formato |
|---|---|---|---|---|---|
| MiniCPM-OCR-1.0-mmproj-Q5_K_M-GGUF (este) | 752 M | Q5_K_M (526 MB) | 1.055 MB | Apache 2.0 | GGUF |
| mradermacher/MiniCPM-OCR-1.0-GGUF (Q8_0) | 752 M | Q8_0 (617 MB) | 1.146 MB | Apache 2.0 | GGUF |
| openbmb/MiniCPM-OCR-1.0-gguf (Q4_K_M + F16) | 752 M | F16 (901 MB) | 1.430 MB | Apache 2.0 | GGUF |

Las tres variantes comparten el mismo modelo base y licencia; la diferencia principal es el tamaño del proyector y su impacto en precisión y espacio en disco. En la muestra de 48 regiones, la versión Q8_0 y la F16 obtuvieron una distancia de edición media ligeramente mejor (2,592 %) que la Q5_K_M (2,7011 %), mientras que en la muestra de 24 regiones la F16 fue la mejor (1,0446 %).

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y están marcados como no verificados.
- El autor advierte de que la cuantización reducida puede reproducir los errores del modelo original y que, para escritura china manuscrita o transcripciones fonéticas, conviene usar el proyector original si el espacio lo permite.
- Se reportan diferencias en dos caracteres chinos de una nota y en la puntuación de otras dos, así como cambios en símbolos fonéticos de una tabla de vocabulario en la primera muestra.
- Ninguna de las tres variantes recuperó dos nombres manuscritos en un ejemplo reportado en el issue 56 del repositorio de OpenBMB.
- El soporte de idiomas se limita a chino e inglés.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no detalladas en la información disponible.
- No se documentan longitudes de contexto ni comportamiento en documentos de gran tamaño.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/MiniCPM-OCR-1.0-mmproj-Q5_K_M-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-OCR-1.0
- Versión GGUF oficial de OpenBMB: https://huggingface.co/openbmb/MiniCPM-OCR-1.0-gguf
- Versión Q8_0 de mradermacher: https://huggingface.co/mradermacher/MiniCPM-OCR-1.0-GGUF
- Dataset OmniDocBench: https://huggingface.co/datasets/opendatalab/OmniDocBench/tree/aa1ee96d106dbe53d0
- Issue reportado sobre nombres manuscritos: https://github.com/OpenBMB/MiniCPM-OCR/issues/56
