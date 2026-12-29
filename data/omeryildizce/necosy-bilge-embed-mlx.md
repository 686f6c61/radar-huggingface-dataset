# omeryildizce/Necosy-Bilge-Embed-MLX

## Resumen

Necosy-Bilge-Embed-MLX es una conversión no oficial al formato MLX de Bilge-embedding-1B, un modelo de embeddings de 1.000 millones de parámetros desarrollado por TÜBİTAK BİLGEM para búsqueda semántica en documentos en turco (con soporte secundario de inglés). El modelo no es generativo: transforma cada fragmento de texto en un vector de 2048 dimensiones que permite comparar similitudes semánticas mediante similitud del coseno, de modo que una consulta puede recuperar el fragmento de documento más relevante aunque no comparta vocabulario literal.

El paquete lo publica Ömer Yıldız (Necosy) y ofrece dos pesos cuantizados del modelo original: una versión de 4 bits (713 MB) y otra de 8 bits (1,35 GB), ambas con cuantización por grupos de 64 y capas de normalización mantenidas en alta precisión. La conversión se hizo con MLX 0.33.0 y el modelo funciona en Apple Silicon sin necesidad de conexión a internet una vez descargado.

Su relevancia radica en que cubre un nicho poco servido: embeddings de calidad para turco con un tamaño manejable, ejecutables en portátiles Mac. Es importante señalar que no se trata de un modelo oficial de TÜBİTAK ni de BİLGEM, y que no ha recibido entrenamiento ni ajuste adicional: solo se han comprimido y empaquetado los pesos originales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo Llama (bidireccional en la conversión MLX), según el modelo base Bilge-embedding-1B |
| Parametros totales | 1B (modelo base); no disponible el desglose por capas |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 512 tokens (límite de los modelos; los fragmentos de prueba usados ocupan hasta ~2 frases / 500 caracteres) |
| Tipos de cuantizacion | 4 bits y 8 bits, ambas con grupos de 64 (`mx.quantize`); capas de normalización en alta precisión |
| Idiomas soportados | Turco (primario) e inglés |
| Licencia | Bilge Community License 1.0 (`license: other`, enlace a https://bilge.gov.tr/license); el código de ejemplo de `examples/` es MIT |
| Formato de pesos | safetensors (MLX) |
| Dimension de embedding | 2048 |
| Biblioteca | MLX (Apple) |
| Tamano del repositorio | 2,1 GB |
| Revision del modelo base | `6bbb99d95649c27e6787f6fb1e54c2d059a3c41c` |

## Arquitectura y entrenamiento

El modelo base Bilge-embedding-1B es un encoder orientado a `sentence-similarity` con 1.000 millones de parámetros y 2048 dimensiones de salida. La conversión de este repositorio reempaqueta los pesos originales en un codificador MLX bidireccional de alta precisión (verificado frente al modelo de origen) y después aplica `mx.quantize` con grupos de 64 elementos en 4 o 8 bits; las capas de normalización se conservan en alta precisión para minimizar la degradación. El número de tokens de entrenamiento, la composición del dataset y si hubo RLHF/DPO o ajuste supervisado no están disponibles en la información proporcionada, ya que este repositorio no documenta el entrenamiento del modelo original ni realizó entrenamiento propio.

Las innovaciones destacables de la conversión son, por un lado, la preservación de la bidireccionalidad del encoder (condición habitual para que los embeddings de similitud funcionen correctamente respecto al modelo original) y, por otro, el control de calidad documentado: los vectores de 8 bits mantienen una similitud con los del modelo original de al menos 0,99985, mientras que la versión de 4 bits tiene un comportamiento algo más degradado en textos escaneados o ruidosos. Los SHA-256 de cada archivo pesado están publicados en el README y en `SHA256SUMS.txt`.

## Capacidades

- Generación de embeddings de 2048 dimensiones para texto, orientados a similitud semántica y recuperación de información.
- Búsqueda semántica sobre fragmentos de documentos largos (el uso documentado trabaja con fragmentos de bullets y hasta ~500 caracteres / 2 frases).
- Idiomas: turco como idioma principal e inglés como secundario.
- Similitud del coseno entre consulta y pasajes; salida determinista (no generativa).
- Ejecución offline tras la descarga: no consulta internet ni a servicios externos.
- No soporta tool calling ni function calling.
- No es un modelo de chat: no responde preguntas, no resume ni redacta texto.
- No tiene capacidades de visión, audio ni modo de razonamiento.

## Casos de uso

- Búsqueda semántica en contratos y documentos legales en turco: por ejemplo, localizar en un contrato de alquiler de 100 páginas la cláusula que regula el incremento de renta. El modelo convierte cada fragmento y la consulta en vectores de 2048 dimensiones, y la aplicación ordena por similitud del coseno y devuelve la página.
- Sistema de preguntas y respuestas sobre corpus internos (RAG): el vectorizador recupera los fragmentos relevantes y un modelo generativo aparte redacta la respuesta; Necosy-Bilge-Embed-MLX se encarga solo de la recuperación.
- Motor de búsqueda de bajo consumo en MacBook: con la variante de 4 bits (713 MB) cabe en portátiles Apple Silicon y permite indexación local sin servidor GPU.
- Indexación de documentos escaneados o con OCR: la versión de 8 bits (1,35 GB) fue evaluada específicamente sobre textos escaneados procedentes de cámara, con resultados de similitud nunca inferiores a 0,97 en 200 casos difíciles, lo que la hace preferible a la de 4 bits para esta tarea.
- Detección de duplicados y deduplicación de registros: comparar los embeddings de artículos, incidencias o correos para agrupar textos semánticamente equivalentes antes de almacenarlos.
- Clasificación y clúster de documentos en turco: usar los vectores como características de entrada para modelos downstream (k-NN, clustering con KMeans), útil para organizar expedientes o expedientes gubernamentales.
- Recomendación de contenido relacionado: calcular la similitud entre un contenido leído y un catálogo para sugerir lecturas parecidas, con latencia baja al estar en memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, MTEB u otros) en la información disponible. Los únicos datos de evaluación publicados son internos a la conversión: en 200 ejemplos difíciles de texto escaneado, la variante de 8 bits no baja de 0,97 de similitud; frente al modelo original, los embeddings de 8 bits tienen una similitud mínima de 0,99985, mientras que los de 4 bits se alejan más del original.

## Requisitos de hardware

- VRAM/memoria: al ser pesos MLX de 713 MB (4 bits) y 1,35 GB (8 bits), la inferencia cabe holgadamente en la memoria unificada de un Mac con 8 GB o 16 GB.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con MLX 0.33.0; no está documentado su uso en GPU NVIDIA o AMD.
- Cabe en GPU de consumo: en el entorno MLX de Apple Silicon sí; en GPU consumer NVIDIA no está confirmado (no hay款规定 conversión GGUF en este repositorio).
- Opciones de despliegue: MLX con `examples/embed.py` y `examples/mlx_encoder.py`; no se documentan vLLM, llama.cpp, Ollama ni TGI, y estos no son compatibles directamente con pesos MLX.
- Latencia y throughput: no disponibles; el README solo indica cualitativamente que la versión de 4 bits es más pequeña y rápida de cargar, y la de 8 bits más fiel al original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Observaciones |
|---|---|---|---|---|---|
| Necosy-Bilge-Embed-MLX | 1B (cuantizado 4/8 bits) | 512 tokens | Bilge Community License 1.0 | MLX en HF | Conversión no oficial; solo Apple Silicon; turco + inglés |
| BILGEM-AI/Bilge-embedding-1B | 1B | 512 tokens | Bilge Community License 1.0 | Pesos originales en HF | Modelo de origen, formato y despliegue diferentes (no cuantizado), más pesado |
| Multilingual-E5 u otros embeddings multilingües | 0,1B–0,5B | 512 tokens | MIT o similar | Varias librerías | No se incluyen datos comparativos en la información disponible; no disponible una comparación de rendimiento |

No se ha encontrado en la información proporcionada una comparativa cuantitativa entre este modelo y alternativas; las filas anteriores solo reflejan datos verificables o su ausencia.

## Limitaciones y advertencias

- No es un modelo de chat ni generativo: no responde preguntas, no resume y no redacta; solo produce vectores.
- Límite de contexto de 512 tokens impone fragmentos cortos; para documentos largos hay que trocear y gestionar la recuperación en la aplicación (en los tests se usan fragmentos de hasta 2 frases).
- La versión de 4 bits degrada la calidad entre un 5 y algo más respecto a la de 8 bits en textos escaneados o ruidosos; el propio autor recomienda cautela con 4 bits en texto escaneado.
- Es una conversión no oficial: TÜBİTAK y BİLGEM no la respaldan ni mantienen, y puede no reflejar mejoras del modelo original.
- Licencia Bilge Community License 1.0: hay que revisar sus restricciones comerciales y de redistribución antes de usarlo en producción; el código de ejemplo es MIT pero los pesos no.
- Diseñado para Apple Silicon/MLX: no hay formato GGUF ni compatibilidad documentada con GPU NVIDIA o servidores Linux estándar.
- Cobertura idiomática limitada a turco e inglés; el rendimiento en otros idiomas no está documentado.
- Repositorio sin descargas ni valoraciones en el momento de la consulta: no hay evidencia comunitaria de estabilidad en producción.
- Riesgo de alucinación: no aplica en sentido generativo, pero si la aplicación encadena un LLM sobre los fragmentos recuperados, los errores de recuperación pueden propagarse.

## Enlaces

- Hugging Face: https://huggingface.co/omeryildizce/Necosy-Bilge-Embed-MLX
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Licencia Bilge Community 1.0: https://bilge.gov.tr/license
- Web del autor: https://necosy.com
- Contacto: info@necosy.com
