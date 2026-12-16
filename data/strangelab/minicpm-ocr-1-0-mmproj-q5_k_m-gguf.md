# strangelab/MiniCPM-OCR-1.0-mmproj-Q5_K_M-GGUF

## Resumen

MiniCPM-OCR-1.0-mmproj-Q5_K_M-GGUF es una cuantización en formato GGUF del proyector de visión (mmproj) del modelo MiniCPM-OCR-1.0 de OpenBMB, publicada por el usuario strangelab. El repositorio contiene exclusivamente el fichero mmproj cuantizado en Q5_K_M (525.857.280 bytes, unos 526 MB), pensado para emparejarse con el lector Q4_K_M de OpenBMB (529 MB) y ejecutarse en llama.cpp. El objetivo es reducir el peso del pipeline de OCR local en aproximadamente 375 MB respecto al proyector original en F16 (901 MB), manteniendo una calidad de lectura prácticamente idéntica.

El modelo base es un sistema de image-text-to-text especializado en reconocimiento óptico de caracteres, parsing de documentos y reconocimiento de tablas, con soporte declarado para chino e inglés. La relevancia de esta variante radica en que permite desplegar OCR de documentos escaneados en hardware con recursos limitados (por ejemplo, Apple Silicon o GPUs de consumo) sin renunciar al reconocimiento de tablas y texto impreso.

La ficha se centra en esta cuantización concreta; los datos de arquitectura interna, número de parámetros y longitud de contexto del modelo base no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: openbmb/MiniCPM-OCR-1.0, pipeline image-text-to-text) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M (este repositorio, solo mmproj); comparado con Q8_0 (mradermacher) y F16 (OpenBMB) |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (fichero mmproj para llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base MiniCPM-OCR-1.0 (tipo de transformer, número de capas, dimensión de embeddings, mecanismo de atención) ni sobre el proceso de entrenamiento (tokens, composición del dataset, RLHF/DPO). Lo que sí se detalla en la model card es la naturaleza de esta publicación: un proyector de visión (mmproj) cuantizado en Q5_K_M que actúa como puente entre el codificador visual y el modelo de lenguaje dentro del pipeline de llama.cpp.

La cuantización Q5_K_M reduce el fichero de visión de 901.017.536 bytes (F16) a 525.857.280 bytes, y el total combinado con el lector Q4_K_M de OpenBMB pasa de 1.430.124.352 bytes a 1.054.964.096 bytes. La model card indica que el proyector reducido se validó comparando sus salidas con las del proyector original en OmniDocBench, verificando que reproduce el mismo texto en pasajes impresos y tablas, con diferencias menores en notas manuscritas en chino y transcripciones fonéticas.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre documentos escaneados e imágenes.
- Parsing de documentos con extracción de texto estructurado.
- Reconocimiento de tablas y preservación de su disposición (layout) en la salida.
- Procesamiento image-text-to-text: recibe una imagen y devuelve texto.
- Soporte multilingüe limitado a chino (zh) e inglés (en).
- Integración con llama.cpp mediante fichero mmproj, lo que permite ejecución local.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modos de pensamiento en la información disponible.

## Casos de uso

- Digitalización de archivo administrativo: el pipeline puede procesar escaneos de documentos en lote y extraer el texto normalizado, con un coste de memoria de aproximadamente 1 GB combinando este mmproj con el lector Q4_K_M, adecuado para servidores modestos o estaciones de trabajo sin GPU dedicada.
- Extracción de tablas de informes financieros: el modelo está entrenado para reconocer disposiciones tabulares; en las pruebas declaradas recuperó 8 de 24 disposiciones exactas en el primer conjunto y 15 de 48 en el segundo, lo que lo hace útil como primer paso de un pipeline de parsing que luego valide la estructura.
- Procesamiento local en Apple Silicon: la model card incluye comparativas ejecutadas en un Apple M4, por lo que es una opción viable para aplicaciones de escritorio que lean documentos sin enviar datos a la nube.
- Indexación de corpus documental para búsqueda: el texto extraído por OCR puede alimentar un motor de búsqueda o un sistema RAG; la reducción de tamaño del proyector facilita mantener el pipeline en memoria junto con el índice.
- Lectura de formularios y notas impresas en inglés y chino: los pasajes impresos y las tablas se reproducen con fidelidad equivalente al proyector original según la model card, lo que permite usarlo en flujos de captura de datos estructurados.
- Integración en herramientas CLI basadas en llama.cpp: al ser un GGUF estándar, puede invocarse desde scripts de línea de comandos para tareas de OCR puntuales sin levantar un servidor completo.

## Benchmarks y rendimiento

Los datos siguientes provienen del model-index declarado por el autor en la model card y no están verificados. Se evaluaron tres configuraciones (este Q5_K_M, Q8_0 de mradermacher y F16 de OpenBMB) sobre dos conjuntos de OmniDocBench.

Conjunto `sample_first24` (24 regiones):

| Metrica | Q5_K_M (este) | Q8_0 | F16 |
|---|---|---|---|
| Bytes vision | 525.857.280 | 616.813.984 | 901.017.536 |
| Bytes combinados | 1.054.964.096 | 1.145.920.800 | 1.430.124.352 |
| Lecturas normalizadas exactas | 12 | 12 | 12 |
| Distancia de edicion media (%) | 1,1147 | 1,1322 | 1,0446 |
| Layouts de tabla exactos | 8 | 8 | 8 |
| Salidas truncadas | 0 | 0 | 0 |
| Tiempo por pasada (s) | 96,83 | 97,93 | 103,45 |

Conjunto `sample_next48` (48 regiones):

| Metrica | Q5_K_M (este) | Q8_0 | F16 |
|---|---|---|---|
| Bytes vision | 525.857.280 | 616.813.984 | 901.017.536 |
| Bytes combinados | 1.054.964.096 | 1.145.920.800 | 1.430.124.352 |
| Lecturas normalizadas exactas | 25 | 25 | 25 |
| Distancia de edicion media (%) | 2,7011 | 2,592 | 2,592 |
| Layouts de tabla exactos | 15 | 15 | 15 |
| Salidas truncadas | 0 | 0 | 0 |
| Tiempo por pasada (s) | 120,66 | 94,69 | 85,61 |

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio contiene solo el mmproj (unos 526 MB). Combinado con el lector Q4_K_M de OpenBMB (529 MB) suma aproximadamente 1.055 MB, según la model card.
- GPU recomendadas: no se especifican. La model card incluye mediciones en Apple M4, lo que sugiere que el pipeline funciona en hardware Apple Silicon.
- GPU de consumo: el tamaño total (en torno a 1 GB) es compatible con GPUs de consumo con 4 GB o más de VRAM, aunque no hay confirmación explícita en la información disponible.
- Opciones de despliegue: llama.cpp (formato GGUF con mmproj). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: la model card reporta tiempos de una sola pasada de 96,83 s (24 regiones) y 120,66 s (48 regiones) para Q5_K_M, y de 103,45 s y 85,61 s para F16, medidos en Apple M4.

## Comparativa con modelos similares

| Modelo | Tipo de fichero | Bytes vision | Bytes combinados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este Q5_K_M (strangelab) | mmproj GGUF | 525.857.280 | 1.054.964.096 (con lector Q4_K_M) | apache-2.0 | Hugging Face |
| Q8_0 (mradermacher) | GGUF | 616.813.984 | 1.145.920.800 | apache-2.0 | Hugging Face |
| F16 (OpenBMB) | GGUF | 901.017.536 | 1.430.124.352 | apache-2.0 | Hugging Face |

No se dispone de comparativas con otros modelos de OCR (por ejemplo, PaddleOCR, Tesseract o Donut) en la información proporcionada.

## Limitaciones y advertencias

- La model card advierte que igualar al proyector original puede reproducir también sus errores.
- Para escritura manual en chino o transcripciones fonéticas se recomienda el fichero de visión original si el espacio lo permite: la versión reducida modificó dos caracteres chinos en una nota y la puntuación en otras dos, y alteró símbolos fonéticos en una tabla de vocabulario del primer conjunto.
- Ninguna de las tres opciones recuperó dos nombres manuscritos en un ejemplo reportado en el issue 56 del repositorio de MiniCPM-OCR.
- Los resultados de benchmarks están declarados como no verificados en el model-index.
- El modelo solo declara soporte para chino e inglés; no hay información sobre otros idiomas.
- No se dispone de información sobre sesgos, riesgo de alucinación específico ni longitud de contexto máxima.
- El repositorio contiene únicamente el mmproj; es necesario descargar además el lector GGUF de OpenBMB para ejecutar el pipeline completo.
- La licencia apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base openbmb/MiniCPM-OCR-1.0.
- El recuento de parámetros y el tamaño de pesos no están verificados; no deben inferirse de la información del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strangelab/MiniCPM-OCR-1.0-mmproj-Q5_K_M-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-OCR-1.0
- Lector Q4_K_M de OpenBMB: https://huggingface.co/openbmb/MiniCPM-OCR-1.0-gguf
- Cuantización Q8_0 de mradermacher: https://huggingface.co/mradermacher/MiniCPM-OCR-1.0-GGUF
- Dataset OmniDocBench: https://huggingface.co/datasets/opendatalab/OmniDocBench/tree/aa1ee96d106dbe53d0ae59474d75c6e6d9b
- Issue reportado sobre nombres manuscritos: https://github.com/OpenBMB/MiniCPM-OCR/issues/56
