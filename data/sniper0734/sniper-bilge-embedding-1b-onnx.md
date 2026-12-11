# Sniper0734/Sniper-Bilge-embedding-1B-ONNX

## Resumen

Sniper-Bilge-embedding-1B-ONNX es una cuantizacion comunitaria del modelo de embeddings BILGEM-AI/Bilge-embedding-1B, desarrollado originalmente por TUBITAK BILGEM. Se trata de un encoder bidireccional basado en la arquitectura LlamaModel (16 capas, GQA 32Q/8KV, hidden_size 2048), con 1.268 millones de parametros y un vocabulario nativo turco de 144K tokens. El modelo original produce embeddings de 2048 dimensiones mediante mean pooling y normalizacion L2, orientados a similitud semantica, recuperacion y RAG.

Esta version ONNX resuelve el problema de desplegar el modelo en produccion sin GPU dedicada: reduce el checkpoint BF16 de 2.418,6 MiB a un unico fichero ONNX de 1.578,3 MiB (W8A16), manteniendo una fidelidad coseno media de 0,999913 frente al original en PyTorch BF16. Ademas elimina la dependencia de trust_remote_code y preserva el tokenizer turco original, incluyendo el tratamiento correcto de apostrofos en sufijos turcos.

La relevancia actual radica en que ofrece inferencia en CPU a 58,8 ms/consulta con la variante QUInt8 per-channel, unas 9,7 veces mas rapida que PyTorch BF16 en CPU, sin GPU y con un solo fichero portatil. Esta pensado para pipelines de recuperacion en turco e ingles donde el coste de infraestructura GPU es un limitante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional (LlamaModel, is_causal=False), 16 capas, GQA 32Q/8KV |
| Parametros totales | 1.268.058.112 (1,27B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 8.192 tokens (entrenamiento contrastivo a 2.048 tokens) |
| Tipos de cuantizacion | W8A16 (MatMulNBits 8-bit asimetrico, block_size=32), W8A32, QUInt8 per-channel dinamico |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (other) |
| Formato de pesos | ONNX (opset 18, fichero unico, sin sidecar .onnx_data) |
| Dimension de embedding | 2048 (mean pooling + L2 normalize, sin MRL/Matryoshka) |
| Vocabulario | 144K tokens nativo turco |
| hidden_size / intermediate_size | 2048 / 8192 |
| Parametros cuantizados | 112 matrices lineales (973,08M, 76,74%): 64 atencion Q/K/V/O + 48 MLP Gate/Up/Down |
| Parametros sin cuantizar | Embeddings turcos 144K (294,91M, 23,26%) + 33 RMSNorm + 16 Softmax en FP32 |
| Tamano de checkpoint | 1.578,3 MiB (W8A16), 2.199,0 MiB (W8A32), 2.056,3 MiB (QUInt8) |
| Hardware minimo | CPU x86 con onnxruntime, ~2,5-3,5 GB RAM, sin GPU |
| Libreria | onnx / onnxruntime |

## Arquitectura y entrenamiento

El modelo base es un encoder bidireccional derivado de LlamaModel con atencion no causal (is_causal=False), adaptado para producir embeddings de frase en lugar de generacion autoregresiva. Consta de 16 capas con atencion GQA (32 cabezas de query, 8 de key/value), hidden_size de 2048 e intermediate_size de 8192. La salida se obtiene mediante mean pooling sobre la ultima capa oculta seguido de normalizacion L2, generando vectores de 2048 dimensiones comparables por similitud coseno.

El modelo original fue entrenado por TUBITAK BILGEM con objetivos contrastivos a una longitud de 2.048 tokens, con un tokenizer turco nativo de 144K tokens que elimina la regex de contracciones inglesas de Llama-3 para preservar sufijos turcos con apostrofo (por ejemplo, TCMB'nin, BIST'te, 2026'da). Esta cuantizacion no realizo entrenamiento ni fine-tuning: solo transformo los pesos. La innovacion tecnica principal es la preservacion de la tabla de embeddings en FP16/FP32 mientras se cuantizan solo las 112 matrices lineales a 8 bits asimetricos, junto con la fijacion de RMSNorm y Softmax en FP32 para mantener la fidelidad. La atencion bidireccional queda integrada en el grafo ONNX, eliminando la necesidad de trust_remote_code.

## Capacidades

- Generacion de embeddings de frase de 2048 dimensiones para similitud semantica y recuperacion.
- Busqueda semantica y dense retrieval en turco e ingles.
- Soporte para pipelines RAG (retrieval-augmented generation).
- Clasificacion y agrupamiento de textos mediante similitud coseno.
- Procesamiento de secuencias de hasta 8.192 tokens con batch y longitud dinamicos.
- Prompts instruction-aware (el tokenizer y el modelo soportan prefijos de instruccion).
- Tokenizacion turca exacta con manejo correcto de apostrofos y sufijos.
- Inferencia en CPU sin GPU mediante onnxruntime, con ejecucion opcional en CUDA, DirectML o CoreML.
- No soporta generacion de texto, tool calling ni razonamiento multi-paso: es un modelo exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica en corpus turcos: el modelo indexa documentos y consultas en el mismo espacio de 2048 dimensiones, permitiendo recuperacion por similitud coseno con latencia de 58,8 ms por consulta en CPU de 12 hilos, sin necesidad de GPU.
- RAG sobre documentacion financiera turca: su margen de recuperacion frente a BAAI/bge-m3 (hasta 5,6 veces en analisis financiero turco) lo hace adecuado para recuperar fragmentos normativos o informes del sector.
- Deduplicacion y agrupamiento de textos: genera embeddings normalizados que permiten clustering por similitud coseno en pipelines de limpieza de datos, aprovechando el procesamiento por lotes dinamico.
- Clasificacion de tickets de soporte en turco: al convertir cada ticket en un vector de 2048 dimensiones, se puede entrenar un clasificador ligero encima o usar vecinos mas cercanos, con inferencia en CPU de bajo coste.
- Motor de busqueda en aplicaciones moviles o edge: el fichero unico de 1,54 GiB y los ~2,5-3,5 GB de RAM permiten desplegarlo en servidores sin GPU o en entornos con onnxruntime y Execution Providers como CoreML o DirectML.
- Filtrado y ranking en pipelines de moderacion de contenido: comparar embeddings de mensajes contra una base de ejemplos etiquetados para detectar contenido similar, con la variante QUInt8 por su velocidad en CPU AVX2.
- Recuperacion bilingue turco-ingles: el modelo soporta ambos idiomas, permitiendo consultas cruzadas en un corpus mixto, util en documentacion tecnica o legal con terminologia en ingles.

## Benchmarks y rendimiento

Los datos disponibles en la informacion proporcionada son mediciones de fidelidad y velocidad de la cuantizacion, no benchmarks estandar (MMLU, HumanEval, etc.).

| Metrica | Valor |
|---|---|
| Fidelidad coseno media vs PyTorch BF16 (W8A16) | 0,999913 |
| Fidelidad coseno minima (W8A16) | 0,999460 |
| Error maximo de similitud (W8A16) | 0,0046 |
| Latencia QUInt8 per-channel (12 hilos CPU) | 58,8 ms/consulta |
| Latencia QUInt8 per-channel (4 hilos CPU) | 120,9 ms/consulta |
| Latencia PyTorch BF16 CPU (referencia) | 569 ms/consulta |
| Aceleracion vs PyTorch BF16 CPU | 9,7x |
| Top-1 retrieval (QUInt8) | 10/10 |
| Margen de recuperacion medio vs BAAI/bge-m3 | 0,2834 vs 0,1900 (+49%) |
| Margen maximo vs bge-m3 (analisis financiero turco) | hasta 5,6x |
| Fidelidad coseno INT8 per-tensor estandar (referencia) | ~0,973 (cos_min ~0,917) |
| Fidelidad coseno QInt8 firmado en AVX2 | 0,542 (saturacion de acumulador, descartado) |

No se han publicado resultados de benchmarks estandar (MMLU, MTEB, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; en CPU consume ~2,5-3,5 GB de RAM.
- GPU recomendadas (opcional): cualquier GPU compatible con CUDA, DirectML o CoreML Execution Providers de onnxruntime; no se especifican modelos concretos.
- Cabe en GPU consumer: si, mediante Execution Providers de onnxruntime, aunque el diseno objetivo es CPU.
- Opciones de despliegue: onnxruntime (CPU, CUDA, DirectML, CoreML), text-embeddings-inference (tag endpoints_compatible), integracion en pipelines Python personalizados.
- Latencia: 58,8 ms/consulta (12 hilos) y 120,9 ms/consulta (4 hilos) con QUInt8 per-channel; 569 ms/consulta con PyTorch BF16 en CPU.
- Throughput: no disponible de forma explicita; el soporte de batch dinamico permite procesar lotes, pero no se publican cifras de consultas por segundo.
- Nota: la variante QInt8 firmado queda descartada por saturacion del acumulador AVX2 VPMADDUBSW en CPUs sin VNNI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|---|
| Sniper-Bilge-embedding-1B-ONNX (esta ficha) | 1,27B | 8.192 | 2048 | tr, en | bilge-community-1.0 | ONNX |
| BILGEM-AI/Bilge-embedding-1B (original) | 1,27B | 8.192 | 2048 | tr, en | bilge-community-1.0 | safetensors (BF16) |
| BAAI/bge-m3 | no disponible en la informacion | no disponible | no disponible | multilingue | MIT (segun conocimiento general, no verificado aqui) | safetensors, ONNX, GGUF |

Segun la model card, esta cuantizacion supera a BAAI/bge-m3 en margen de recuperacion medio (0,2834 frente a 0,1900, +49%) y hasta 5,6 veces en analisis financiero turco. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion no oficial: no ha sido creada, probada, respaldada ni soportada por TUBITAK ni TUBITAK BILGEM.
- No se realizo entrenamiento ni fine-tuning; cualquier sesgo del modelo base se hereda intacto.
- Riesgo de alucinacion no aplica en el sentido generativo (no genera texto), pero la similitud semantica puede producir recuperaciones erroneas en dominios muy especializados.
- El contexto maximo es de 8.192 tokens, aunque el entrenamiento contrastivo fue a 2.048; secuencias mas largas pueden degradar la calidad del embedding.
- Soporte limitado a turco e ingles; otros idiomas no estan garantizados.
- La licencia bilge-community-1.0 es de tipo "other" y debe revisarse antes de uso comercial; no se detallan sus terminos en la informacion disponible.
- La variante QInt8 firmado no es segura en CPUs AVX2 sin VNNI (fidelidad coseno de 0,542); usar QUInt8 per-channel o W8A16.
- Los GGUF estandar de llama.cpp alteran la tokenizacion de apostrofos turcos hasta que se integre la regla pre-tokenizer bilge en upstream.
- El modelo no soporta generacion de texto, tool calling ni razonamiento multi-paso.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion de la comunidad.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Sniper0734/Sniper-Bilge-embedding-1B-ONNX
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Licencia Bilge: https://bilge.gov.tr/license
- Repositorio del modelo base en Hugging Face (commit fe3d333f): https://huggingface.co/BILGEM-AI/Bilge-embedding-1B/tree/fe3d333f
