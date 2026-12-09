# PiterQ/mmlw-retrieval-roberta-large-v2-ONNX-int8

## Resumen

`PiterQ/mmlw-retrieval-roberta-large-v2-ONNX-int8` es una conversión a ONNX Runtime del modelo de embeddings `sdadas/mmlw-retrieval-roberta-large-v2`, desarrollado originalmente por Sławomir Dadas (OPI PIB) y cuantizado por PiterQ para inferencia en dispositivo (on-device) en la aplicación AudioTranscriber para Android. El modelo resuelve el problema de recuperación de información (retrieval) y similitud semántica sobre documentos, notas y transcripciones del propio usuario, ejecutándose en CPU de teléfonos móviles sin conexión.

Se trata de una variante de RoBERTa-large adaptada al polaco y al inglés, con un espacio vectorial de 1024 dimensiones, ventana máxima de 512 tokens y pooling CLS con normalización L2 ya incorporada en el grafo. La cuantización int8 reduce el tamaño de 1655 MB (fp32) a 541 MiB (variante q8) o 577 MiB (variante w8), manteniendo una similitud coseno respecto al modelo original de 0,9977 de media (q8) y 0,99995 (w8).

Su relevancia actual radica en que demuestra que un encoder de retrieval de 355M de parámetros puede ejecutarse en un Galaxy S23 a ~0,33 s por pasaje con 5 hilos, habilitando búsqueda semántica local y privada en aplicaciones móviles. Es la contraparte Android de la versión CoreML para iPhone/Mac, con vectores intercambiables entre ambas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa-large), exportado a ONNX opset 17 |
| Parametros totales | no disponible (modelo base RoBERTa-large, aproximadamente 355M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (n ≤ 512 en `input_ids`) |
| Tipos de cuantizacion | int8 dinamico (q8, `MatMulInteger` per channel); weight-only 8-bit `MatMulNBits` bloque 32 (w8); tabla de embeddings en float16 |
| Idiomas soportados | polaco (pl), ingles (en) |
| Licencia | Gemma (Gemma Terms of Use + Gemma Prohibited Use Policy) |
| Formato de pesos | ONNX (`model.q8.onnx` + `model.q8.onnx.data`; `model.onnx` + `model.w8.onnx.data`) |
| Dimension del embedding | 1024 (float32, CLS pooling, L2-normalizado) |
| Tamano del repo | 1.2 GB |
| Libreria | onnx (ONNX Runtime ≥ 1.17 para w8; 1.28 probado) |

## Arquitectura y entrenamiento

El modelo base es un encoder transformer RoBERTa-large adaptado por Sławomir Dadas (OPI PIB) para retrieval multilingüe polaco-inglés, entrenado sobre el corpus MMLW (Polish Massive Language Words) y publicado originalmente en el contexto del trabajo PIRB presentado en LREC-COLING 2024. La model card del derivado no detalla el número exacto de tokens de entrenamiento ni la composición del dataset, aunque indica que los datos de entrenamiento se prepararon con un reranker basado en Gemma, motivo por el cual la licencia original es Gemma.

La conversión realizada por PiterQ no incluye entrenamiento ni fine-tuning: únicamente exporta el modelo PyTorch fp32 a ONNX (opset 17, batch y longitud dinámicos, pooling CLS y normalización L2 dentro del grafo, máscara de atención aditiva explícita) y aplica dos esquemas de cuantización. La variante q8 usa cuantización dinámica int8 de ONNX Runtime (`quantize_dynamic`, pesos QInt8 per channel solo en MatMul, activaciones cuantizadas en tiempo de ejecución); la variante w8 usa cuantización weight-only con `MatMulNBits` (simétrica, bloque 32) manteniendo activaciones en float32. En ambos casos la tabla de embeddings se almacena en float16 y se castea a float32 en el grafo.

Una innovación práctica destacable es la inclusión de las herramientas de conversión reutilizables (`tools/embed_onnx.sh` con etapas export/variants/q8/verify/pack y `tools/embed_onnx_convert.py`) en el repositorio AudioTranscriber, que permiten replicar el proceso para otros encoders de Hugging Face.

## Capacidades

- Generación de embeddings de frases y pasajes para similitud semántica y recuperación de información (information retrieval).
- Búsqueda semántica sobre documentos propios del usuario (notas, transcripciones, grabaciones) en modo on-device.
- Soporte bilingüe polaco-inglés en el mismo espacio vectorial.
- Codificación de queries con prefijo obligatorio `[query]: ` y pasajes sin prefijo.
- Salida con pooling CLS y normalización L2 ya aplicada, de modo que la similitud coseno equivale al producto escalar.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking: es un encoder de embeddings, no un modelo generativo.
- No soporta visión ni audio de forma nativa; su uso en AudioTranscriber es sobre texto transcrito.
- Inferencia en CPU Android arm64 y macOS con ONNX Runtime.

## Casos de uso

- Búsqueda semántica local en aplicaciones Android: el modelo indexa las notas y transcripciones del usuario y permite consultas en lenguaje natural sin enviar datos a la nube, gracias a sus 512 tokens de contexto y a su ejecución en CPU a ~0,33 s por pasaje.
- Recuperación aumentada (RAG) en el dispositivo: se usa como retriever para seleccionar los pasajes más relevantes de un corpus local antes de pasarlos a un LLM pequeño o a un servicio remoto, reduciendo el tráfico y preservando la privacidad.
- Deduplicación y agrupación de documentos: calculando similitud coseno entre embeddings de pasajes se pueden detectar duplicados o agrupar notas relacionadas en la app.
- Búsqueda híbrida (léxica + semántica): la model card reporta una coincidencia top-10 del 96,7% (q8) y 99,2% (w8) con la versión CoreML en una prueba de 21 pasajes y 12 queries, lo que la hace apta para combinar con BM25 en pipelines híbridos.
- Sistemas de recomendación de contenido textual: el encoder permite calcular afinidad entre artículos, noticias o apuntes y el historial del usuario en aplicaciones móviles con recursos limitados.
- Moderación o clasificación de similitud de textos cortos: comparación de mensajes contra una lista de referencia mediante coseno, aprovechando la normalización L2 incluida en el grafo.
- Prototipado multiplataforma: al compartir espacio vectorial con la versión CoreML, permite desarrollar en Android y desplegar en iPhone/Mac sin recalcular índices.

## Benchmarks y rendimiento

La model card no reporta resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.), ya que es un modelo de embeddings y no generativo. Sí incluye métricas de fidelidad y velocidad frente al modelo original:

| Metrica | q8 | w8 |
|---|---|---|
| Similitud coseno vs PyTorch fp32 (Mac, 20 textos pl/en) | min 0,9969 / media 0,9977 | min 0,99994 / media 0,99995 |
| Similitud coseno vs PyTorch fp32 (Galaxy S23) | min 0,987 / media 0,991 | min 0,99994 |
| Solapamiento top-10 retrieval hibrido vs CoreML (21 pasajes / 12 queries) | 96,7% | 99,2% |
| Relevancia top-10 en la app (Galaxy S23, 10 docs, 1155 pasajes, 42 preguntas) | 100% | 100% |
| Velocidad (Galaxy S23, CPU, pasajes ~240 tokens) | 0,33 s/pasaje (5 hilos), 0,40 s (4 hilos) | 1,83 s/pasaje |
| Tamano | 541 MiB | 577 MiB |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~541 MiB (q8) o ~577 MiB (w8) de pesos, más overhead de activaciones y tokenizer; en la práctica cabe holgadamente en la memoria de un móvil de gama alta.
- GPU recomendadas: no requiere GPU; está pensado para CPU. En escritorio puede ejecutarse en cualquier CPU x86-64 o Apple Silicon.
- Cabe en GPU consumer: sí, cualquier GPU con ≥1 GB de VRAM puede cargarlo, aunque no es su objetivo.
- Opciones de despliegue: ONNX Runtime (≥ 1.17 para w8 por el operador contrib `MatMulNBits`; probado con 1.28), Android arm64 y macOS. Compatible con `text-embeddings-inference` y endpoints según los tags del repositorio.
- Latencia y throughput: ~0,33 s por pasaje de ~240 tokens en Galaxy S23 con 5 hilos (q8); ~1,83 s por pasaje con w8. El throughput escala con el número de hilos y con el tamaño del lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Despliegue |
|---|---|---|---|---|---|
| PiterQ/mmlw-retrieval-roberta-large-v2-ONNX-int8 (q8) | ~355M | 512 | 1024 | Gemma | ONNX Runtime, Android CPU |
| sdadas/mmlw-retrieval-roberta-large-v2 (original) | ~355M | 512 | 1024 | Gemma | PyTorch, GPU/CPU |
| PiterQ/mmlw-retrieval-roberta-large-v2-CoreML | ~355M | 512 | 1024 | Gemma | CoreML, iPhone/Mac |
| Modelos de embeddings multilingües tipo multilingual-e5-large | ~560M | 512 | 1024 | MIT | PyTorch, ONNX, GPU/CPU |

La comparativa con `multilingual-e5-large` se ofrece como referencia de categoría; no se dispone de datos de benchmark cruzados en la información proporcionada para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Licencia Gemma: el uso y la redistribución están sujetos a los Gemma Terms of Use y a la Gemma Prohibited Use Policy; las restricciones de la sección 3.2 aplican a cualquier usuario o redistribuidor.
- El modelo base declara licencia Gemma porque sus datos de entrenamiento se prepararon con un reranker basado en Gemma; esto puede condicionar el uso comercial.
- Ventana de contexto limitada a 512 tokens: los documentos largos deben trocearse en pasajes.
- Solo soporta polaco e inglés; el rendimiento en otros idiomas no está garantizado.
- Es un encoder de embeddings, no un modelo generativo: no responde preguntas ni genera texto.
- Riesgo de alucinación no aplica en sentido generativo, pero sí puede producir recuperaciones irrelevantes si los pasajes no están bien troceados o si la query no se prefija con `[query]: `.
- La variante q8 presenta pequeñas diferencias de similitud entre plataformas (min 0,987 en Android frente a 0,9969 en Mac) por diferencias en los kernels int8.
- La variante w8 requiere ONNX Runtime ≥ 1.17 por el operador `MatMulNBits`; no funciona en runtimes antiguos.
- El archivo de datos externo (`model.q8.onnx.data` / `model.w8.onnx.data`) no debe renombrarse y debe permanecer en la misma carpeta que el grafo.
- No se han publicado datos de sesgos específicos en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PiterQ/mmlw-retrieval-roberta-large-v2-ONNX-int8
- Modelo base: https://huggingface.co/sdadas/mmlw-retrieval-roberta-large-v2
- Version CoreML (iPhone/Mac): https://huggingface.co/PiterQ/mmlw-retrieval-roberta-large-v2-CoreML
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
