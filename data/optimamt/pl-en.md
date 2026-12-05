# OptimaMT/pl-en

## Resumen

OptimaMT/pl-en es una reexportación optimizada del modelo de traducción automática Xenova/opus-mt-pl-en, que a su vez deriva del OPUS-MT pl-en de la Universidad de Helsinki. Se trata de un modelo Marian (transformer encoder-decoder) especializado en traducción de polaco a inglés, distribuido en formato ONNX para su uso con ONNX Runtime y con la librería transformers.js, lo que permite ejecutarlo tanto en Node.js como en el navegador sin dependencias de Python.

La aportación concreta de esta versión es la reconstrucción del decoder fusionado en modo rápido de ONNX Runtime (con `disable_quant_qdq = 1`), que según el autor reduce el consumo de memoria entre un 46 % y un 49 % en Linux y Windows respectivamente, y acelera la inferencia entre 2,3 y 2,5 veces, manteniendo exactamente los mismos tokens de salida que el modelo original. El resto de ficheros son copia byte a byte del export de Xenova en la revisión `aeaf0e003b04`.

El modelo forma parte del proyecto OptimaMT, que publica 51 pares de traducción con el esquema de nombres `OptimaMT/<src>-<tgt>`. Está pensado para despliegues ligeros en cliente (escritorio, navegador) donde el espacio en memoria y la latencia importan más que la calidad bruta de traducción. El vocabulario es de 63.430 tokens y el tamaño total del repositorio es de aproximadamente 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (q8) en el decoder fusionado; pesos ONNX cuantizados |
| Idiomas soportados | polaco (pl) → inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`onnx/decoder_model_merged_quantized.onnx` y resto de ficheros del export original) |

## Arquitectura y entrenamiento

El modelo es un Marian de traducción, la arquitectura estándar de la familia OPUS-MT de Helsinki-NLP: un transformer encoder-decoder con atención multi-cabeza convencional, entrenado originalmente por la Universidad de Helsinki sobre datos paralelos de OPUS. No se dispone de información en la documentación proporcionada sobre el número exacto de tokens de entrenamiento, la composición del corpus ni si hubo fases de fine-tuning con RLHF o DPO; estos detalles corresponden al modelo original de Helsinki-NLP y no se detallan aquí.

La innovación técnica de esta reexportación es puramente de despliegue: se reconstruye únicamente el decoder fusionado (`decoder_model_merged_quantized.onnx`) moviendo la proyección de salida fuera de sus dos ramas (cambio exclusivamente de grafo) y activando el modo rápido de ONNX Runtime mediante `disable_quant_qdq = 1`. Esto permite que el runtime evite las operaciones de cuantización/decuantización intermedias, con la consiguiente reducción de memoria y ganancia de velocidad, sin alterar los pesos ni los tokens generados. El vocabulario es de 63.430 tokens.

## Capacidades

- Traducción de texto de polaco a inglés, en modo texto a texto (pipeline `translation`).
- Decodificación greedy determinista: el autor reporta tokens idénticos a los del modelo original.
- Ejecución en navegador y en Node.js mediante transformers.js, y en Python mediante onnxruntime + sentencepiece + numpy.
- Inferencia en CPU con 4 hilos (resultados reportados en Linux nativo y Windows en máquina virtual).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No dispone de capacidades de visión, audio ni multimodalidad.
- Multilingüismo limitado al par pl → en; no traduce otros pares.

## Casos de uso

- Traducción de pantalla en escritorio: el modelo se integra en OpenCircle, un traductor de pantalla para Windows y Linux que lo usa desde la versión v0.1.4; su bajo consumo de memoria (261–286 MiB tras la carga) lo hace adecuado para ejecutarse en segundo plano junto a otras aplicaciones.
- Traducción en el navegador sin backend: al estar exportado a ONNX y consumible con transformers.js, puede ejecutarse íntegramente en el cliente, evitando enviar texto del usuario a un servidor y reduciendo costes de infraestructura.
- Preprocesado de documentación técnica polaca: traducción por lotes de manuales, README o documentación de proyectos antes de su revisión humana, aprovechando el modo rápido de ONNX Runtime para procesar volumen en CPU.
- Localización de interfaces de usuario: traducción de cadenas cortas y etiquetas de UI en pipelines de build, donde la latencia baja y el determinismo de la decodificación greedy facilitan pruebas reproducibles.
- Traducción de correspondencia y correo electrónico: integración en clientes de correo o herramientas de escritorio para traducir mensajes entrantes en polaco, con un modelo de 0,1 GB que cabe en cualquier instalación.
- Herramientas de accesibilidad y lectura: subtitulado o lectura asistida de contenido polaco en aplicaciones de escritorio, donde el reducido uso de memoria permite mantener el modelo cargado de forma permanente.
- Prototipado e investigación en traducción automática: como baseline ligero y reproducible para comparar variantes de exportación ONNX o técnicas de cuantización, dado que el autor publica el método y los resultados en un repositorio abierto.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| FLORES-200 devtest (1.012 frases), BLEU | 23,7 |
| FLORES-200 devtest, chrF | 53,09 |
| Modo de decodificacion | greedy |
| Memoria tras carga, Linux, `disable_quant_qdq = 1` | 534 → 286 MiB (−46 %) |
| Memoria tras carga, Windows, `disable_quant_qdq = 1` | 509 → 261 MiB (−49 %) |
| Memoria tras carga, Linux, valores por defecto de ONNX Runtime | 285 → 224 MiB (−22 %) |
| Memoria tras carga, Windows, valores por defecto de ONNX Runtime | 200 → 169 MiB (−16 %) |
| Aceleracion reportada | 2,3–2,5× |
| Tokens de salida | idénticos al modelo original |

Entorno de medida: ONNX Runtime 1.31.1, CPU, 4 hilos (Linux nativo; Windows en máquina virtual). No se han publicado comparaciones con otros modelos de traducción en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 261–286 MiB tras la carga con `disable_quant_qdq = 1`; 169–224 MiB con los valores por defecto de ONNX Runtime.
- GPU: no se requiere GPU; el modelo está pensado para CPU. No se documentan requisitos de GPU.
- Cabe holgadamente en cualquier GPU de consumo e incluso en entornos sin GPU dedicada, dado su tamaño de repositorio de 0,1 GB.
- Opciones de despliegue: ONNX Runtime (Python, vía `onnxruntime` + `sentencepiece` + `numpy`), transformers.js en Node.js y navegador; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor reporta una aceleración de 2,3–2,5× frente al export original, pero no publica cifras absolutas de latencia ni de tokens por segundo en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| OptimaMT/pl-en | no disponible | no disponible | pl → en | CC BY 4.0 | ONNX | Decoder fusionado optimizado; BLEU 23,7 en FLORES-200 |
| Xenova/opus-mt-pl-en | no disponible | no disponible | pl → en | CC BY 4.0 | ONNX | Modelo base del que deriva; mismos tokens, mayor memoria |
| Helsinki-NLP/opus-mt-pl-en | no disponible | no disponible | pl → en | CC BY 4.0 | PyTorch (safetensors/bin) | Pesos originales de OPUS-MT; requiere stack Python |

## Limitaciones y advertencias

- Modelo unidireccional: solo traduce de polaco a inglés; no soporta el par inverso ni otros idiomas.
- Sesgos: al derivar de OPUS-MT, hereda los sesgos y la distribución del corpus OPUS original, que no se documenta en esta ficha.
- Riesgo de alucinación y errores en dominios especializados (legal, médico, técnico) no evaluados en los benchmarks publicados.
- Calidad medida únicamente con BLEU 23,7 y chrF 53,09 en FLORES-200 devtest con decodificación greedy; no hay evaluación en otros conjuntos ni con decodificación por búsqueda.
- No se documentan la longitud máxima de contexto ni el comportamiento con secuencias largas.
- Licencia CC BY 4.0: permite uso comercial con atribución; es necesario citar a los autores originales (Universidad de Helsinki) y al export de Xenova.
- La optimización depende de ONNX Runtime 1.31.1 y de la opción `disable_quant_qdq`; versiones distintas del runtime pueden no ofrecer las mismas ganancias de memoria y velocidad.
- Solo se reconstruye el decoder fusionado; el resto de ficheros son copia byte a byte del export de Xenova, por lo que cualquier limitación del export original se mantiene.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OptimaMT/pl-en
- Modelo base (export ONNX): https://huggingface.co/Xenova/opus-mt-pl-en
- Pesos originales OPUS-MT: https://huggingface.co/Helsinki-NLP/opus-mt-pl-en
- Repositorio del proyecto OptimaMT: https://github.com/AmerAlreyahi/OptimaMT
- Informe del método: https://github.com/AmerAlreyahi/OptimaMT/blob/main/REPORT.md
- Script de traducción en Python: https://github.com/AmerAlreyahi/OptimaMT/blob/main/scripts/translate.py
- Resultados interactivos: https://huggingface.co/spaces/OptimaMT/results
- Colección de los 51 pares: https://huggingface.co/collections/OptimaMT/optimamt-lighter-opus-mt-onnx-models-6af228dc9cd91f015e56e869
- Aplicación OpenCircle: https://github.com/AmerAlreyahi/OpenCircle
