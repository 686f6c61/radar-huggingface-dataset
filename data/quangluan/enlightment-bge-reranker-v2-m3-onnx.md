# quangluan/enlightment-bge-reranker-v2-m3-onnx

## Resumen

`quangluan/enlightment-bge-reranker-v2-m3-onnx` es un cross-encoder de reordenamiento (reranker) para pares de textos, derivado de `BAAI/bge-reranker-v2-m3` y exportado a formato ONNX. Lo publica el usuario `quangluan` bajo la libreria `sentence-transformers` y la tuberia `text-ranking`, con una arquitectura `ORTModelForSequenceClassification` que ejecuta la inferencia mediante ONNX Runtime. El modelo puntua pares consulta-documento con un unico logit de salida, lo que permite reordenar resultados de recuperacion en pipelines de busqueda semantica y RAG.

La relevancia de este checkpoint radica en el formato ONNX, orientado a despliegues ligeros y compatibles con `text-embeddings-inference` (el repo incluye la etiqueta `endpoints_compatible`), y en su ventana de contexto de 8192 tokens heredada del modelo base. El repositorio ocupa 2,3 GB. No se dispone de informacion sobre la licencia, los idiomas soportados ni el conjunto de datos de ajuste empleado en este fork concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en transformer XLM-RoBERTa (`ORTModelForSequenceClassification`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible (el tag `base_model:quantized` sugiere cuantizacion del modelo base, sin detalle del esquema) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (tamano del repo: 2,3 GB) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder: recibe un par (consulta, documento) concatenado y devuelve un unico logit de relevancia (`Number of Output Labels: 1`). La arquitectura declarada en la model card es `CrossEncoder` con un modulo `ORTModelForSequenceClassification`, es decir, la version exportada a ONNX Runtime del clasificador de secuencias de `BAAI/bge-reranker-v2-m3`, que a su vez se apoya en XLM-RoBERTa. El ajuste se realizo con `sentence-transformers` 5.7.0 sobre Transformers 4.57.6, PyTorch 2.6.0+cu124 y Python 3.13.7.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo tecnicas de alineacion como RLHF o DPO. Tampoco se detalla el proceso de cuantizacion ni el esquema ONNX exacto (por ejemplo, precision de los pesos o si se aplico optimizacion de grafos).

## Capacidades

- Puntuacion de relevancia para pares de textos (consulta, documento) mediante un unico score.
- Reordenamiento de listas de candidatos (`model.rank`) para busqueda semantica y RAG.
- Manejo de secuencias de hasta 8192 tokens, adecuado para pasajes largos o documentos extensos.
- Integracion con la API `CrossEncoder` de `sentence-transformers` (`predict`, `rank`).
- Compatibilidad declarada con `text-embeddings-inference` y endpoints (tag `endpoints_compatible`).
- Ejecucion en ONNX Runtime, lo que facilita despliegues en CPU y entornos sin PyTorch.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision ni audio: es un modelo exclusivamente de ranking.

## Casos de uso

- Reordenamiento en pipelines RAG: tras recuperar los k candidatos con un modelo de embeddings, el reranker puntua cada par (pregunta, fragmento) y reordena para pasar solo los mas relevantes al LLM, mejorando la precision de la respuesta.
- Busqueda semantica en documentacion tecnica: indexar manuales y reordenar los resultados con el cross-encoder para priorizar los pasajes que responden directamente a la consulta.
- Atencion al cliente automatizada: reordenar articulos de una base de conocimiento antes de componer la respuesta, aprovechando la ventana de 8192 tokens para pasajes largos.
- Filtrado de resultados en motores de busqueda internos: combinar recuperacion lexical (BM25) con el reranker para reducir falsos positivos en corpus grandes.
- Evaluacion de calidad de conjuntos de datos: puntuar pares pregunta-respuesta para detectar ejemplos mal emparejados antes del entrenamiento.
- Deduplicacion y seleccion de contexto en agentes: elegir los fragmentos mas relevantes de una memoria documental antes de alimentar el contexto del modelo generativo.
- Despliegue en entornos con recursos limitados: al estar en ONNX y ser compatible con `text-embeddings-inference`, puede servirse en CPU o GPU modesta sin stack PyTorch completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 2,3 GB en ONNX, por lo que la huella en memoria sera del orden de esa cifra mas el overhead de activaciones para secuencias de hasta 8192 tokens.
- GPU recomendadas: no disponible; al ser un modelo de ~2 GB en ONNX, es viable en GPU consumer (RTX 3060, RTX 4090) y en CPU.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM para secuencias cortas; para secuencias cercanas a 8192 tokens la memoria de activaciones crece y conviene mas VRAM.
- Opciones de despliegue: `sentence-transformers` con backend ONNX Runtime, `text-embeddings-inference` (tag `endpoints_compatible`), y en general cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `quangluan/enlightment-bge-reranker-v2-m3-onnx` | no disponible | 8192 | ONNX | no disponible | Fork ONNX de bge-reranker-v2-m3 |
| `BAAI/bge-reranker-v2-m3` | no disponible en esta ficha | 8192 | safetensors/PyTorch | no disponible en esta ficha | Modelo base original |
| Otros rerankers de la familia BGE | no disponible | no disponible | varios | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Licencia no disponible: no puede confirmarse si el uso comercial esta permitido; debe verificarse antes de llevarlo a produccion.
- Idiomas soportados no documentados: aunque el modelo base XLM-RoBERTa es multilingue, este fork no declara cobertura linguistica.
- No se documenta el dataset de ajuste ni el proceso de cuantizacion, lo que dificulta evaluar posibles degradaciones respecto al modelo base.
- Al ser un cross-encoder, la latencia escala con el numero de pares a puntuar; no es adecuado para recuperacion sobre corpus completos sin una etapa previa de recuperacion.
- Riesgo de sesgos heredados del modelo base y de los datos de ajuste, no cuantificado en la informacion disponible.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria ni evidencia publica de calidad.
- El tag `base_model:quantized` sugiere perdida de precision respecto al original; no se especifica el esquema, por lo que conviene validar el rendimiento en el dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/quangluan/enlightment-bge-reranker-v2-m3-onnx
- Modelo base: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Documentacion de Sentence Transformers: https://sbert.net
- Documentacion de Cross Encoder: https://www.sbert.net/docs/cross_encoder/usage/usage.html
- Repositorio de Sentence Transformers: https://github.com/huggingface/sentence-transformers
- Cross Encoders en Hugging Face: https://huggingface.co/models?library=sentence-transformers&other=cross-encoder
- Guia de entrenamiento de rerankers: https://huggingface.co/blog/train-reranker
- Rerankers multimodales: https://huggingface.co/blog/multimodal-sentence-transformers
- Entrenamiento de cross encoders multimodales: https://huggingface.co/blog/train-multimodal-sentence-transformers
