# TriPrism/triprism-minilm-reranker-scifact

## Resumen

TriPrism/triprism-minilm-reranker-scifact es un modelo cross-encoder de reordenamiento (reranker) publicado por TriPrism, derivado mediante fine-tuning de `cross-encoder/ms-marco-MiniLM-L-6-v2`. Su funcion es puntuar pares de consulta y pasaje para estimar su relevancia, lo que lo convierte en una pieza de segunda etapa dentro de pipelines de recuperacion de informacion (RAG, busqueda semantica, motores de busqueda). La model card lo denomina tambien MiniMLReranker-V1.

Arquitectura BERT con `BertForSequenceClassification` y una unica salida logit, 22,7 millones de parametros, longitud maxima de 256 tokens y entrenamiento sobre 3.104 pares consulta-documento con etiquetas binarias. El modelo se distribuye en formato safetensors mediante `sentence-transformers` y es compatible con Text Embeddings Inference (TEI) y endpoints de Hugging Face.

Su relevancia es limitada pero concreta: es un reranker pequeno y ligero (0,1 GB de repositorio) orientado a entornos con restricciones de VRAM o latencia, aunque la documentacion disponible es escasa y la licencia no esta declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder BERT (`BertForSequenceClassification`, 1 logit de salida) |
| Parametros totales | 22.713.601 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | ingles y ruso (segun la model card; metadatos del Hub los marcan como no disponibles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | `cross-encoder/ms-marco-MiniLM-L-6-v2` |
| Funcion de activacion | Identity (devuelve logits crudos, no probabilidades) |
| Libreria | sentence-transformers |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en BERT: procesa conjuntamente la consulta y el pasaje, y emite un unico logit de relevancia. Internamente se instancia como `CrossEncoder` con un `BertForSequenceClassification` de una sola etiqueta y activacion `Identity`, por lo que las puntuaciones son logits sin normalizar. La longitud maxima de secuencia es de 256 tokens.

El fine-tuning parte de `cross-encoder/ms-marco-MiniLM-L-6-v2` y se realizo con Sentence Transformers sobre 3.104 pares consulta-documento con etiqueta binaria (0,0 o 1,0), reservando 572 ejemplos de validacion. En los primeros 100 ejemplos de entrenamiento, las consultas tienen una media de 22,46 tokens (rango 11-33) y los documentos una media de 244,68 tokens (rango 112-256), con una media de etiqueta de 0,25. La configuracion fue: batch size 32, batch de evaluacion 64, 2 epocas, learning rate 3e-5, optimizador AdamW Fused, scheduler lineal con warmup de 0,1, weight decay 0, FP16 activado, seed 42 y funcion de perdida BinaryCrossEntropyLoss. El entrenamiento duro 1,6 minutos y el mejor checkpoint alcanzo una validation loss de 0,4036 en el paso 194.

## Capacidades

- Puntuacion de relevancia entre pares (consulta, documento) mediante un cross-encoder.
- Reordenamiento de listas de documentos ya recuperados (`model.rank`), pensado como segunda etapa de un pipeline de recuperacion.
- Clasificacion binaria de relevancia durante el entrenamiento (etiquetas 0,0 / 1,0), aunque en inferencia devuelve logits continuos.
- Integracion con `sentence-transformers` (`CrossEncoder`) y con Text Embeddings Inference.
- Compatible con endpoints de Hugging Face.
- Capacidad multilingue limitada a ingles y ruso segun la model card.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio: es exclusivamente un reranker de texto.

## Casos de uso

- RAG de segunda etapa: tras recuperar top-k documentos con un modelo bi-encoder, el cross-encoder reordena los candidatos puntuando cada par consulta-pasaje; su ventana de 256 tokens lo hace adecuado para pasajes cortos.
- Busqueda semantica en corpus documentales pequenos o medianos: con 22,7 millones de parametros y 0,1 GB de pesos, puede desplegarse junto al retriever en la misma maquina sin coste apreciable de VRAM.
- Filtrado de resultados en motores de busqueda internos: se usa para descartar pasajes irrelevantes antes de mostrarlos al usuario, aprovechando que la puntuacion es un logit ordenable.
- Pipelines de recuperacion en entornos con GPU consumer: al caber en cualquier GPU moderna (incluso con cuantizacion o en CPU), sirve para prototipos y despliegues de bajo presupuesto.
- Reordenamiento bilingue ingles-ruso: la model card declara soporte para ambos idiomas, por lo que puede emplearse en buscadores con contenido en esas dos lenguas.
- Evaluacion de sistemas de recuperacion: sus logits permiten comparar configuraciones de retriever y medir el impacto del reordenamiento en metricas de ranking.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta curvas de perdida de entrenamiento y validacion (mejor validation loss de 0,4036), sin metricas de recuperacion como MRR, nDCG o MAP.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (22,7 millones de parametros, aproximadamente 90 MB de pesos) mas el overhead del runtime; en FP16, alrededor de 45 MB de pesos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona sin problemas en RTX 3060, RTX 4090, A100, H100 y tambien en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para cargas moderadas.
- Opciones de despliegue: `sentence-transformers` (CrossEncoder), Text Embeddings Inference (TEI), endpoints de Hugging Face; no se documentan variantes GGUF para llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el entrenamiento completo duro 1,6 minutos sobre 3.104 ejemplos, lo que sugiere inferencia muy rapida, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TriPrism/triprism-minilm-reranker-scifact | 22,7 M | 256 tokens | Cross-encoder reranker | no disponible | Hugging Face |
| cross-encoder/ms-marco-MiniLM-L-6-v2 | ~22,7 M | 512 tokens | Cross-encoder reranker | Apache 2.0 (modelo base) | Hugging Face |
| cross-encoder/ms-marco-MiniLM-L-12-v2 | ~33 M | 512 tokens | Cross-encoder reranker | Apache 2.0 (modelo base) | Hugging Face |
| BAAI/bge-reranker-base | ~278 M | 512 tokens | Cross-encoder reranker | MIT (segun el autor) | Hugging Face |

El modelo aqui descrito reduce la ventana a 256 tokens respecto al modelo base y se ha fine-tuneado sobre un conjunto muy pequeno (3.104 ejemplos) sin benchmarks publicados, por lo que su rendimiento frente a los alternativas no puede compararse con datos.

## Limitaciones y advertencias

- Longitud maxima de 256 tokens: los documentos mas largos se truncan, lo que puede degradar la puntuacion.
- Entrenamiento sobre solo 3.104 pares y 2 epocas: riesgo alto de sobreajuste al dominio del dataset de fine-tuning y de generalizacion limitada.
- Las salidas son logits crudos (activacion Identity), no probabilidades; no deben interpretarse como porcentajes.
- Licencia no declarada: no queda claro si se permite uso comercial; conviene verificar antes de produccion.
- Idiomas limitados a ingles y ruso segun la model card; el comportamiento en castellano no esta documentado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente al modelo base ni frente a alternativas.
- Solo procesa pares de texto; no soporta generacion, tool calling ni otras modalidades.
- El modelo se creo y actualizo el mismo dia (13 de diciembre de 2026) y tiene 10 descargas y 0 likes, lo que indica un proyecto muy reciente y sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TriPrism/triprism-minilm-reranker-scifact
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L-6-v2
- Documentacion de Sentence Transformers: https://sbert.net/
- Repositorio referenciado en la model card (MiniMLReranker-V1): https://huggingface.co/TriPrism/MiniMLReranker-V1
