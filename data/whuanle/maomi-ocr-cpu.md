# whuanle/Maomi-OCR-CPU

## Resumen

Maomi-OCR-CPU es un repositorio de modelos OCR cuantizados en formato GGUF, publicado por el usuario whuanle, que agrupa seis variantes de reconocimiento de texto en imagen optimizadas para ejecución en CPU mediante llama.cpp. No es un modelo propio: se trata de una recopilación de conversiones y cuantizaciones de pesos de modelos upstream como PaddleOCR-VL, OvisOCR2/3, MiniCPM-OCR-1.0 y Sangfor-OCR, cada uno con su codificador visual emparejado y un manifiesto SHA-256.

El problema que resuelve es el despliegue de OCR de alta calidad sin GPU: cada subdirectorio incluye pesos de lenguaje y un `mmproj` visual que deben usarse en pareja, con instrucciones listas para `llama-server` con `-ngl 0` y `--no-mmproj-offload`. Los metadatos del Hub indican 752.167.744 parámetros de pesos completos y un tamaño de repositorio de 5,5 GB para el conjunto.

Es relevante porque ofrece una comparativa práctica de seis modelos OCR en un mismo entorno (Windows x64, Intel Core i5-13600KF, 8 hilos, llama.cpp b13304) midiendo tamaño, tasa de error de caracteres y latencia sobre 15 regiones de texto chino e inglés de OmniDocBench. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelos multimodales image-text-to-text; cada variante proviene de un upstream distinto) |
| Parametros totales | 752.167.744 (metadatos del Hub para el conjunto) |
| Parametros activos | No disponible |
| Longitud de contexto | 4096 tokens (valor usado en los comandos de `llama-server` de la model card) |
| Tipos de cuantizacion | Q4_K_M y Q5_K_M en pesos de lenguaje; Q8_0 en el `mmproj` visual; cuantización mixta de precisión con `llama-quantize` |
| Idiomas soportados | No disponible en metadatos; la evaluación cubre regiones de texto en chino e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos de lenguaje + `mmproj` visual, más manifiesto JSON con SHA-256) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna de cada modelo upstream en la documentación disponible. Lo que sí se detalla es el proceso de conversión: whuanle aplica `llama-quantize` sobre las matrices de lenguaje y las matrices visuales con precisión mixta, sin reentrenamiento. Los nombres de fichero indican el tipo de cuantización objetivo, pero algunos tensores conservan mayor precisión; la distribución exacta figura en el `manifest.json` de cada subdirectorio.

Cada variante requiere dos GGUF emparejados: el modelo de lenguaje y el `mmproj` del codificador visual. Los modelos base declarados son PaddlePaddle/PaddleOCR-VL-1.8, PaddlePaddle/PaddleOCR-VL-1.6, ATH-MaaS/OvisOCR2, ATH-MaaS/OvisOCR3, openbmb/MiniCPM-OCR-1.0 y Sangfor-OCR. No hay datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Reconocimiento de texto en imágenes (OCR) sobre regiones de texto ya recortadas, en chino e inglés según la evaluación publicada.
- Entrada multimodal imagen-texto mediante el `mmproj` visual y la API conversacional de `llama-server` (`/v1/chat/completions`).
- Ejecución íntegra en CPU con `--device none -ngl 0 --no-mmproj-offload`.
- Prompts específicos por modelo: `OCR:` para PaddleOCR-VL-1.8, MiniCPM-OCR-1.0 y PaddleOCR-VL-1.6; `Text Recognition:` para Sangfor-OCR; y una instrucción de lectura en orden natural para OvisOCR3 y OvisOCR2.
- Salida de texto plano en orden de lectura natural cuando se usa el prompt correspondiente.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión general más allá de OCR, audio ni modo de pensamiento.

## Casos de uso

- Digitalización de recortes de documentos: el modelo reconoce texto en regiones previamente segmentadas; encaja en pipelines donde un detector de layout separa primero los bloques y luego se llama al OCR por región.
- Extracción de texto en servidores sin GPU: al ejecutarse con llama.cpp en CPU, permite desplegar OCR en máquinas de oficina o contenedores sin acelerador, con latencias medidas entre 405 y 4006 ms según variante.
- Procesamiento por lotes de formularios escaneados: la API HTTP de `llama-server` con `temperature: 0` y `seed: 42` facilita resultados reproducibles en colas de trabajo.
- Indexación de archivos para búsqueda: convertir recortes de PDF o imágenes en texto plano para alimentar un índice o un sistema RAG.
- Selección de modelo según presupuesto de latencia: OvisOCR3 cuantizado ofrece la menor latencia medida (405 ms) y la mayor reducción de tamaño (62,7 %), adecuado para volúmenes altos.
- Validación de calidad OCR en entornos de desarrollo: la comparativa incluida permite elegir entre variantes según tasa de error de caracteres (1,87 % en Sangfor-OCR frente a 6,22 % en PaddleOCR-VL-1.6).
- Digitalización de documentos en chino e inglés: los seis modelos se evaluaron sobre regiones bilingües de OmniDocBench, por lo que son candidatos para corpus mixtos.

## Benchmarks y rendimiento

La model card publica una comparativa propia sobre 15 regiones de texto chino e inglés de OmniDocBench, con métrica de tasa de error de caracteres (distancia de edición total dividida entre caracteres de referencia, tras eliminar espacios) y latencia mediana en Windows x64 con Intel Core i5-13600KF, 8 hilos, llama.cpp b13304, temperatura 0 y máximo 96 tokens de salida.

| Modelo | Tamano (MB, sin cuantizar → cuantizado) | Reduccion | CER | Coincidencia exacta / 15 | Latencia mediana (ms) |
|---|---:|---:|---:|---:|---:|
| PaddleOCR-VL-1.8 | 1817,5 → 897,8 | 50,6 % | 2,28 % → 2,28 % | 9 → 9 | 1787 → 1803 |
| Sangfor-OCR | 2624,6 → 1209,2 | 53,9 % | 1,87 % → 1,87 % | 11 → 11 | 731 → 802 |
| OvisOCR3 | 1721,7 → 642,9 | 62,7 % | 2,07 % → 2,07 % | 10 → 10 | 848 → 405 |
| OvisOCR2 | 1724,1 → 645,2 | 62,6 % | 3,32 % → 2,90 % | 7 → 8 | 858 → 611 |
| MiniCPM-OCR-1.0 | 2417,3 → 1145,9 | 52,6 % | 2,28 % → 2,28 % | 9 → 9 | 3543 → 4006 |
| PaddleOCR-VL-1.6 | 1817,5 → 939,0 | 48,3 % | 6,22 % → 6,22 % | 11 → 11 | 1821 → 2497 |

Los propios autores advierten de que la muestra es pequeña, que selección y validación comparten muestras y que no hay evaluación de generalización independiente. No se probaron tablas, fórmulas ni layout de página completa. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica en el modo documentado; la ejecución es en CPU con `--device none -ngl 0 --no-mmproj-offload`.
- Tamaño en disco de los pesos cuantizados emparejados: entre 642,9 MB (OvisOCR3) y 1209,2 MB (Sangfor-OCR), según la tabla de la model card.
- CPU de referencia de las mediciones: Intel Core i5-13600KF con 8 hilos en Windows x64.
- GPU: no se documentan requisitos ni pruebas en GPU; el repositorio está orientado a CPU.
- Despliegue: llama.cpp b13304 mediante `llama-server`; el repositorio también menciona descarga directa desde ModelScope para usuarios de esa plataforma.
- Latencia medida: entre 405 ms (OvisOCR3 cuantizado) y 4006 ms (MiniCPM-OCR-1.0 cuantizado), de petición HTTP a respuesta completa, incluyendo procesamiento de imagen y excluyendo arranque y carga.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano cuantizado (MB) | CER | Latencia mediana (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| OvisOCR3 (en este repo) | 642,9 | 2,07 % | 405 | Apache 2.0 | Hugging Face (mradermacher/OvisOCR3-GGUF) y ModelScope |
| Sangfor-OCR (en este repo) | 1209,2 | 1,87 % | 802 | Apache 2.0 | ModelScope (zzxxhh0908/Sangfor-OCR) |
| PaddleOCR-VL-1.8 (en este repo) | 897,8 | 2,28 % | 1803 | Apache 2.0 | Hugging Face (PaddlePaddle/PaddleOCR-VL-1.8-GGUF) |
| MiniCPM-OCR-1.0 (en este repo) | 1145,9 | 2,28 % | 4006 | Apache 2.0 | Hugging Face (openbmb/MiniCPM-OCR-1.0-gguf) |

Sangfor-OCR obtiene la menor tasa de error de caracteres de la comparativa, mientras que OvisOCR3 destaca en latencia y tamaño tras cuantizar. MiniCPM-OCR-1.0 es el más lento con diferencia. Todas las variantes se distribuyen bajo Apache 2.0 en este repositorio.

## Limitaciones y advertencias

- Evaluación muy limitada: solo 15 regiones de texto, con selección y validación sobre las mismas muestras; no hay prueba de generalización independiente.
- No se han probado tablas, fórmulas matemáticas ni análisis de layout de página completa; el modelo está pensado para regiones de texto ya recortadas.
- Un flujo de página completa requiere pasos adicionales de detección de layout, orden de lectura y concatenación de resultados que no se incluyen.
- La cuantización reduce el tamaño de los ficheros, pero no el número de parámetros; el rendimiento en CPU depende de la máquina y de la entrada.
- Las mediciones se hicieron en una única configuración (Windows x64, i5-13600KF, 8 hilos, llama.cpp b13304) y pueden no trasladarse a otros entornos; tareas en segundo plano pueden afectar los tiempos.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser modelos generativos de OCR, existe riesgo de salida inventada o corrupta en imágenes de baja calidad.
- No hay información sobre idiomas soportados más allá del chino e inglés evaluados.
- La licencia Apache 2.0 se declara para el repositorio; los pesos originales y nombres pertenecen a sus autores upstream y el proyecto no tiene afiliación con ellos ni con los evaluadores.
- Sangfor-OCR se distribuye solo como modelo de reconocimiento: no se empaqueta su pipeline de inferencia externo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/whuanle/Maomi-OCR-CPU
- Dataset de evaluación OmniDocBench: https://huggingface.co/datasets/opendatalab/OmniDocBench/tree/aa1ee96d106dbe53d0ae59474d75c6e6d9b53fec
- Release de llama.cpp b13304: https://github.com/ggml-org/llama.cpp/releases/tag/b13304
- Pesos upstream PaddleOCR-VL-1.8 GGUF: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8-GGUF/tree/160d75aebaf1c56c6bd3b8b195e14d2a2b9b52a2
- Pesos upstream PaddleOCR-VL-1.6 GGUF: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.6-GGUF/tree/511b09642bb324401f15f97cc23bc67e8f0a291d
- Pesos upstream OvisOCR3 GGUF: https://huggingface.co/mradermacher/OvisOCR3-GGUF/tree/041e883c46e3fe2bbe0a8d7d9bdc73571f6f769a
- Pesos upstream OvisOCR2 GGUF: https://huggingface.co/bartowski/ATH-MaaS_OvisOCR2-GGUF/tree/ab22420f3d44201d3aa5a62ca49a665a46b507e9
- Pesos upstream MiniCPM-OCR-1.0 GGUF: https://huggingface.co/openbmb/MiniCPM-OCR-1.0-gguf/tree/0133ad8db635210441a55dcf421e25bfb9915142
- Upstream Sangfor-OCR en ModelScope: https://modelscope.cn/models/zzxxhh0908/Sangfor-OCR
- Repositorio GitHub de Sangfor-OCR: https://github.com/sg56442/Sangfor-OCR
