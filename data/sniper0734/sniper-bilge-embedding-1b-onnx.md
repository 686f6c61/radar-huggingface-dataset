# Sniper0734/Sniper-Bilge-embedding-1B-ONNX

## Resumen

Sniper-Bilge-embedding-1B-ONNX es una cuantización comunitaria en formato ONNX del modelo de embeddings BILGEM-AI/Bilge-embedding-1B, desarrollado originalmente por TÜBİTAK BİLGEM. Se trata de un encoder bidireccional basado en LlamaModel de 1.270 millones de parámetros, especializado en generar representaciones vectoriales de 2048 dimensiones para tareas de similitud semántica, recuperación de información y RAG, con especial énfasis en el idioma turco.

La contribución principal de esta versión es ofrecer variantes cuantizadas en un único archivo ONNX, desde 4 bits (699,9 MiB) hasta 8 bits con activaciones en FP32, manteniendo el tokenizador turco original de 144.000 tokens. El objetivo es permitir la inferencia en CPU sin GPU, eliminando la dependencia de PyTorch y de `trust_remote_code`, y reduciendo el tiempo de consulta de 569 ms (BF16 en CPU x86) a 94,8–102,2 ms con la variante de 4 bits.

Es relevante ahora porque demuestra que es posible cuantizar a 4 bits un modelo de embeddings de 1.270 millones de parámetros con una pérdida de fidelidad coseno de solo 0,0128 respecto al original en BF16, lo que facilita el despliegue de sistemas RAG en turco en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaModel bidireccional (encoder) |
| Parametros totales | 1.270 millones (1.268.058.112) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 8.192 tokens (entrenamiento contrastivo a 2.048) |
| Tipos de cuantizacion | W4A16, W8A16, W8A32, QUInt8 (int8/int4) |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (other) |
| Formato de pesos | ONNX (archivo único por variante) |

## Arquitectura y entrenamiento

El modelo base es un encoder bidireccional derivado de LlamaModel con 16 capas, GQA con 32 cabezas de consulta y 8 de clave/valor, `hidden_size=2048` e `intermediate_size=8192`. La atención bidireccional está integrada en el grafo ONNX. El vocabulario nativo turco es de 144.000 tokens y el tokenizador elimina la expresión regular de contracciones inglesas de Llama-3 para preservar sufijos turcos con apóstrofo (por ejemplo, `TCMB'nin`, `BIST'te`).

Esta versión no ha realizado entrenamiento ni fine-tuning: es una cuantización del checkpoint `fe3d333f` de BILGEM-AI/Bilge-embedding-1B. La cuantización aplica `MatMulNBits` de 4 u 8 bits con grupo de 32 a las 112 capas lineales `MatMul`, y `GatherBlockQuantized` de 4 bits a la tabla de embeddings de 144.000 tokens en la variante `model_w4a16_full.onnx`. Todos los RMSNorm (33), las operaciones Softmax (16), el enmascaramiento de atención y la salida `last_hidden_state` se mantienen en FP32 en todas las variantes. El pooling es mean pooling seguido de normalización L2, sin truncamiento Matryoshka (MRL).

## Capacidades

- Generación de embeddings de 2048 dimensiones en float32 para similitud semántica y recuperación.
- Recuperación de información y búsqueda semántica sobre corpus en turco e inglés.
- Soporte para RAG (generación aumentada por recuperación) con contexto de hasta 8.192 tokens.
- Clasificación de texto y clustering (evaluado en News-Cat y 75Haber).
- Prompts conscientes de instrucciones.
- Batch dinámico y longitud de secuencia dinámica en el grafo ONNX.
- Ejecución sin `trust_remote_code` y con `tokenizer.json` exacto de Hugging Face.
- Compatible con CUDA, DirectML y CoreML como execution providers de ONNX Runtime.

## Casos de uso

- Búsqueda semántica en turco en producción: el modelo genera embeddings de 2048 dimensiones con atención bidireccional y contexto de 8.192 tokens, adecuado para indexar y recuperar documentos largos en turco con baja latencia en CPU (94,8–102,2 ms por consulta con la variante de 4 bits).
- Sistemas RAG en entornos sin GPU: la variante `model_w4a16_full.onnx` ocupa 699,9 MiB y requiere aproximadamente 1,2 GB de RAM, lo que permite desplegar un pipeline de recuperación completo en portátiles o servidores sin acelerador.
- Clasificación de noticias y documentos: el modelo se ha evaluado en tareas de clasificación (News-Cat) y clustering (75Haber), por lo que puede usarse para categorizar contenido turco mediante embeddings y un clasificador ligero posterior.
- Deduplicación y agrupamiento de documentos: los embeddings normalizados L2 permiten calcular similitud coseno para detectar duplicados o agrupar documentos similares en corpus turcos.
- Atención al cliente con recuperación de conocimiento: integrado en un sistema de FAQ o base de conocimiento, el modelo recupera respuestas relevantes en turco e inglés gracias a su soporte bilingüe.
- Filtrado de contenido y moderación semántica: comparando embeddings de consultas o mensajes contra patrones predefinidos, se puede detectar contenido similar a casos conocidos con inferencia en CPU.
- Indexación de corpus legales o financieros en turco: el tokenizador preserva sufijos con apóstrofo habituales en textos turcos (por ejemplo, referencias a instituciones como `TCMB'nin`), lo que mejora la calidad de la recuperación en dominios especializados.

## Benchmarks y rendimiento

Los datos de benchmarks provienen de la model card del autor de la cuantización y comparan las variantes ONNX con el modelo original en BF16:

| Benchmark / metrica | Original BF16 | model_w4a16_full | model_w8a16 | BAAI/bge-m3 |
|---|---|---|---|---|
| Media en 7 benchmarks turcos | 87,62 | 87,58 (-0,04) | 87,67 (+0,05) | 83,41 |
| Fidelidad coseno vs BF16 | 1,000 | 0,987169 | 0,999921 | no disponible |
| Coincidencia NN@1 | 100% | no disponible | 100,0% | no disponible |
| Latencia CPU (ms) | 569 (PyTorch BF16) | 94,8–102,2 | no disponible | no disponible |
| Throughput batch-8 | no disponible | 484,6 tok/s | no disponible | no disponible |

Los 7 benchmarks citados son XQuAD-TR, TQuADv1, SciFact-TR (5.183 documentos), BILGEM-AI/EA-MT-Benchmark-1375, STSb-TR, News-Cat (clasificación) y 75Haber y News-Cat (clustering). La variante `model_quint8_pc.onnx` alcanza 58,8–66,5 ms en CPU AVX2, siendo la más rápida en bruto.

## Requisitos de hardware

- VRAM estimada: 0 GB en CPU; en GPU, la variante de 4 bits requiere aproximadamente 700 MiB de pesos más activaciones.
- RAM mínima en CPU: aproximadamente 1,2 GB para `model_w4a16_full.onnx`.
- GPU recomendadas: no se especifican modelos concretos; el modelo puede ejecutarse en GPU mediante CUDA, DirectML o CoreML execution providers de ONNX Runtime.
- Cabe en GPU de consumo: sí, cualquier GPU con al menos 1 GB de memoria libre puede ejecutar la variante de 4 bits.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML, CoreML), text-embeddings-inference (compatible con endpoints), y cualquier runtime que soporte ONNX.
- Latencia y throughput: 94,8–102,2 ms por consulta en CPU con `model_w4a16_full.onnx`; 484,6 tok/s en batch de 8; 58,8–66,5 ms con `model_quint8_pc.onnx` en CPU AVX2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media 7 benchmarks TR) | Licencia | Formato |
|---|---|---|---|---|---|
| Sniper-Bilge-embedding-1B-ONNX (w4a16_full) | 1.270 M | 8.192 | 87,58 | bilge-community-1.0 | ONNX |
| BILGEM-AI/Bilge-embedding-1B (original BF16) | 1.270 M | 8.192 | 87,62 | bilge-community-1.0 | safetensors |
| BAAI/bge-m3 | no disponible | no disponible | 83,41 | MIT (no confirmado en la informacion) | no disponible |

La comparativa se limita a los datos proporcionados en la model card. No se dispone de información sobre otros modelos comparables en la misma categoría.

## Limitaciones y advertencias

- Cuantización comunitaria no oficial: no está creada, probada, respaldada ni soportada por TÜBİTAK ni TÜBİTAK BİLGEM.
- La variante `model_w4a16_full.onnx` presenta una pérdida de fidelidad coseno de 0,0128 respecto al BF16 original; para aplicaciones que requieran máxima precisión se recomienda `model_w8a16.onnx` (fidelidad 0,999921).
- La cuantización dinámica `QInt8` firmada se descartó porque provoca saturación del acumulador de 16 bits en AVX2 (`VPMADDUBSW`) en CPU sin VNNI, degradando la fidelidad coseno a 0,542.
- Los GGUF estándar de `llama.cpp` alteran la tokenización de apóstrofos en turco hasta que se integre el pre-tokenizador `bilge` en upstream.
- El modelo está orientado principalmente al turco; el soporte de inglés está declarado pero no se detallan métricas específicas para inglés.
- No se ha realizado entrenamiento ni fine-tuning en esta versión; cualquier sesgo del modelo base se hereda.
- La licencia `bilge-community-1.0` es de tipo "other"; deben revisarse las condiciones de uso comercial en el enlace de licencia antes de desplegar en producción.
- No se dispone de información sobre riesgos de alucinación en tareas generativas, ya que el modelo es un encoder de embeddings y no genera texto.

## Enlaces

- Hugging Face: https://huggingface.co/Sniper0734/Sniper-Bilge-embedding-1B-ONNX
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Licencia: https://bilge.gov.tr/license
- Benchmark oficial: https://huggingface.co/BILGEM-AI/EA-MT-Benchmark-1375
