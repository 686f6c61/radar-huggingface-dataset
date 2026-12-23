# Pawanpec/bge-m3-onnx-int8-mm

## Resumen

`Pawanpec/bge-m3-onnx-int8-mm` es una cuantización dinámica a INT8 del export ONNX oficial de `BAAI/bge-m3`, un modelo de embeddings de texto multilingüe basado en arquitectura XLM-RoBERTa. Lo publica el usuario Pawanpec como alternativa de 1,36 GB frente a los 2,27 GB del ONNX FP32 original, pensada para servir en CPU con `text-embeddings-inference` (TEI) 1.8. El modelo produce el mismo vector denso de 1.024 dimensiones (pooling CLS, normalizado) que BAAI/bge-m3.

La cuantización aplica INT8 por canal (`reduce_range`, `MatMulConstBOnly`) a las 144 matrices MatMul con peso constante, dejando en FP32 las tres tablas de embeddings y los 48 MatMul de atención entre activaciones. Según las mediciones del autor, la similitud coseno media frente al vector FP32 es de 0,9872 y el rendimiento de búsqueda (respuesta en top-5 sobre 177 preguntas) pasa de 154 a 152 aciertos.

Es relevante porque permite desplegar bge-m3 en entornos sin GPU con menor huella de memoria (1,62 GB de pico frente a 3,26 GB en FP32 con `--max-batch-tokens 2048`) y menor latencia (p50 de 71 ms frente a 162 ms), a costa de una pérdida pequeña pero medible de calidad. El autor recomienda en su lugar la variante `bge-m3-onnx-int8-ffn`, que conserva los 154 aciertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 dinamico por canal (pesos MatMul); embeddings y MatMul de atencion en FP32 |
| Idiomas soportados | multilingue, ingles, hindi (romanizado y devanagari) |
| Licencia | MIT |
| Formato de pesos | ONNX (`onnx/model.onnx` + `onnx/model.onnx.data`) |

## Arquitectura y entrenamiento

El modelo es una cuantización del export ONNX de `BAAI/bge-m3`, que a su vez es un encoder XLM-RoBERTa entrenado para generar embeddings densos de 1.024 dimensiones con pooling CLS y normalización L2. El grafo cuantizado tiene 3.023 nodos: 144 `MatMulInteger`, 96 `DynamicQuantizeLinear` y 48 `MatMul` en FP32. La cuantización se realizó con `onnxruntime.quantization.quantize_dynamic` (onnxruntime 1.20.1, onnx 1.17.0, numpy 2.2.6) sobre la revisión `5617a9f61b028005a4858fdac845db406aefb181` de BAAI/bge-m3.

No se ha realizado entrenamiento adicional: el tokenizer y los ficheros de configuración son los de BAAI sin cambios. El script `quantize.py` incluido en el repositorio reproduce los mismos bytes al ejecutarse de nuevo. No se dispone de información sobre el dataset de entrenamiento original de bge-m3 en la documentación proporcionada.

## Capacidades

- Generación de embeddings densos de 1.024 dimensiones para similitud semántica y recuperación.
- Salida `token_embeddings` además de `sentence_embedding` (las dos salidas que incluye el ONNX oficial de BAAI).
- Soporte multilingüe: inglés, hindi en devanagari y hindi romanizado (Hinglish).
- Compatible con `text-embeddings-inference` (TEI) 1.8 en CPU.
- Compatible con ONNX Runtime en Python, C# y Java.
- No incluye las cabeceras sparse ni ColBERT (`sparse_linear.pt`, `colbert_linear.pt`), que el ONNX oficial de BAAI tampoco trae.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Búsqueda semántica en CPU: el modelo genera vectores densos normalizados que se indexan en un motor vectorial (FAISS, Qdrant, pgvector) para recuperación por similitud coseno sin necesidad de GPU.
- RAG en entornos con recursos limitados: con 1,62 GB de pico de memoria a `--max-batch-tokens 2048`, cabe en contenedores pequeños y sirve como encoder de consultas y documentos en pipelines de recuperación aumentada.
- Clasificación y deduplicación de textos: la similitud coseno entre embeddings permite agrupar documentos duplicados o casi duplicados en corpus multilingües.
- Atención al cliente en hindi e inglés: el modelo está medido específicamente sobre textos de chat en inglés, Hinglish y devanagari, lo que lo hace adecuado para enrutamiento de consultas o búsqueda de respuestas frecuentes en esos idiomas.
- Serving con TEI en Docker: se despliega con la imagen `ghcr.io/huggingface/text-embeddings-inference:cpu-1.8` montando la carpeta local del modelo, con opciones `--max-batch-tokens` y `--auto-truncate`.
- Comparación y evaluación de cuantizaciones: el autor lo publica como referencia frente a `int8-ffn` y FP32, útil para medir el impacto de distintas estrategias de cuantización en calidad de recuperación.
- Indexación de corpus largos: se han medido textos de hasta unos 3.500 caracteres con coseno medio de 0,9772 frente a FP32, aceptable para indexación de documentos de longitud media.

## Benchmarks y rendimiento

Mediciones del autor con TEI `cpu-1.8` sobre 2 CPUs de un Intel Core i5-1340P (Docker sobre Windows), 23 de diciembre de 2026, con 4.512 textos de chat y preguntas en inglés, Hinglish y devanagari de hasta unos 3.500 caracteres:

| Metrica | FP32 | Este build | int8-ffn |
|---|---|---|---|
| Peso de los pesos | 2,27 GB | 1,36 GB | 0,87 GB |
| Coseno medio frente a FP32 (4.512 textos) | 1 | 0,9872 | 0,9914 |
| Coseno percentil 1 frente a FP32 | 1 | 0,9778 | 0,9838 |
| Coseno medio ingles / Hinglish / devanagari | 1 | 0,9876 / 0,9852 / 0,9884 | 0,9917 / 0,9898 / 0,9922 |
| Coseno medio en 10 textos de ~3.500 caracteres | 1 | 0,9772 | 0,9811 |
| Busqueda: respuesta en top-5 (177 preguntas) | 154 | 152 | 154 |
| Coincidencia media con top-5 de FP32 | 100% | 91% | 91% |
| Memoria pico, `--max-batch-tokens 2048` | 3,26 GB | 1,62 GB | 2,16 GB |
| Memoria pico, `--max-batch-tokens 4096` | 4,85 GB | 3,23 GB | 3,79 GB |
| Memoria pico, `--max-batch-tokens 6144` | 6,57 GB | 6,01 GB | no medido |
| `--max-batch-tokens 8192` con limite de 7 GB | terminado por OOM | terminado por OOM | no medido |
| Latencia texto corto p50 / p95 (200 textos, 4096 tokens) | 162 / 599 ms | 71 / 199 ms | 78 / 204 ms |

No medido: CPUs AMD, CPUs sin VNNI, runtimes distintos del backend ONNX Runtime de TEI.

## Requisitos de hardware

- VRAM: no aplica, el modelo está pensado para CPU; el autor no reporta requisitos de GPU.
- Memoria RAM: 1,62 GB de pico con `--max-batch-tokens 2048`; 3,23 GB con 4096; 6,01 GB con 6144; con 8192 y un límite de 7 GB el proceso es terminado por el sistema.
- GPU recomendadas: no disponible (no se han medido).
- Cabe en CPU de consumo: sí, medido en un Intel Core i5-1340P con 2 núcleos.
- Despliegue: TEI 1.8 (imagen `ghcr.io/huggingface/text-embeddings-inference:cpu-1.8`) y ONNX Runtime en Python, C# o Java.
- Latencia: p50 de 71 ms y p95 de 199 ms para un texto corto (200 textos, `--max-batch-tokens 4096`).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad de busqueda (top-5 de 177) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Pawanpec/bge-m3-onnx-int8-mm` (este) | no disponible | no disponible | 152 | MIT | ONNX INT8, 1,36 GB |
| `Pawanpec/bge-m3-onnx-int8-ffn` | no disponible | no disponible | 154 | MIT | ONNX INT8, 0,87 GB |
| `BAAI/bge-m3` (ONNX FP32) | no disponible | no disponible | 154 | MIT | ONNX FP32, 2,27 GB |

Los tres modelos producen el mismo vector denso de 1.024 dimensiones, pero los vectores no son idénticos: el autor advierte de que hay que reindexar al cambiar de build.

## Limitaciones y advertencias

- Perdida de calidad medible: coseno medio de 0,9872 frente a FP32 y 2 respuestas menos en top-5 sobre 177 preguntas; el autor recomienda `int8-ffn` para uso real.
- El vector de un texto depende ligeramente del lote: `DynamicQuantizeLinear` elige una escala de activación por llamada, por lo que otros textos en la misma llamada desplazan ligeramente cada vector (medido para `int8-ffn`: coseno mínimo 0,981 en llamadas de 8; no medido para este build).
- No se puede cargar directamente desde el Hub con TEI 1.8: TEI descarga `onnx/model.onnx_data` y este repositorio usa `onnx/model.onnx.data`; hay que descargar el repositorio y pasar la carpeta local con `--model-id /model`.
- No incluye las cabeceras sparse ni ColBERT de bge-m3.
- No medido en CPUs AMD, CPUs sin VNNI ni runtimes distintos del backend ONNX Runtime de TEI.
- Con `--max-batch-tokens 8192` y un límite de 7 GB de memoria el proceso es terminado.
- Licencia MIT: permite uso comercial citando BGE-M3 como pide BAAI en su model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación de comparación, no un modelo ampliamente validado.

## Enlaces

- Hugging Face: https://huggingface.co/Pawanpec/bge-m3-onnx-int8-mm
- Variante recomendada por el autor: https://huggingface.co/Pawanpec/bge-m3-onnx-int8-ffn
- Modelo base: https://huggingface.co/BAAI/bge-m3
- text-embeddings-inference: https://github.com/huggingface/text-embeddings-inference
