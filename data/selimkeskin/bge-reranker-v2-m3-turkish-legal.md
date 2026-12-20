# SelimKeskin/bge-reranker-v2-m3-turkish-legal

## Resumen

`SelimKeskin/bge-reranker-v2-m3-turkish-legal` es un modelo de reranking (cross-encoder) especializado en texto juridico en turco, desarrollado por Selim Keskin como ajuste fino del conocido `BAAI/bge-reranker-v2-m3`. Su tarea es puntuar pares consulta-documento para reordenar resultados de recuperacion, un paso clave en pipelines RAG (Retrieval-Augmented Generation) sobre normativa, legislacion y jurisprudencia turca.

El modelo parte de la arquitectura XLM-RoBERTa del reranker original de BAAI y se publica en formato safetensors bajo la libreria `sentence-transformers`, con pipeline `text-ranking`. Cuenta con aproximadamente 567,7 millones de parametros y un tamano de repositorio de 2,3 GB. Su relevancia radica en que la mayoria de rerankers multilingues genericos no estan optimizados para el vocabulario y la estructura del lenguaje juridico turco (mevzuat, hukuk), por lo que un ajuste especifico puede mejorar la precision en dominios legales.

Es un modelo muy reciente (creado en diciembre de 2026 segun los metadatos del Hub) y con traccion incipiente (4 descargas, 0 likes), por lo que debe considerarse una propuesta experimental mas que un componente consolidado en produccion. El acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (cross-encoder) |
| Parametros totales | 567.755.777 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | BAAI/bge-reranker-v2-m3 |
| Libreria / pipeline | sentence-transformers / text-ranking |
| Tamano del repositorio | 2,3 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en XLM-RoBERTa, la misma familia arquitectonica que el reranker `BAAI/bge-reranker-v2-m3` del que deriva. En un cross-encoder, la consulta y el documento se concatenan y se procesan conjuntamente por el transformer, produciendo una puntuacion de relevancia; esto lo diferencia de los bi-encoders (embeddings) y suele ofrecer mayor precision a costa de un coste computacional mayor por par evaluado.

El ajuste fino se ha realizado sobre el checkpoint base de BAAI con datos del dominio juridico turco, segun indican los tags (`turkish`, `legal`, `hukuk`, `mevzuat`). No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas como DPO o RLHF, ni hiperparametros del fine-tuning. Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio ajuste de dominio.

## Capacidades

- Reranking de documentos: puntua pares consulta-documento para reordenar resultados de busqueda o recuperacion.
- Especializacion en dominio juridico turco: orientado a normativa, legislacion y textos legales en turco.
- Integracion con pipelines RAG: pensado para la fase de reranking tras una recuperacion inicial (retrieval).
- Compatibilidad con `sentence-transformers` y `text-embeddings-inference` (segun tags del Hub).
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`).
- Soporte multilingue: limitado al turco segun el tag de idioma; no se documenta cobertura de otros idiomas.
- Tool calling / function calling: no disponible (no es un modelo generativo).
- Capacidades de agente o razonamiento multi-paso: no aplica; es un modelo de scoring, no de generacion.
- Vision, audio o modo thinking: no disponible.

## Casos de uso

- RAG sobre legislacion turca: el modelo reordena los fragmentos recuperados por un retriever (por ejemplo, un bi-encoder multilingue) antes de pasarlos al LLM generador, mejorando la precision de las respuestas legales.
- Busqueda juridica interna en despachos: se integra como etapa de reranking en un buscador de jurisprudencia o normativa, priorizando los documentos mas relevantes para la consulta del abogado.
- Asistentes legales para ciudadanos: en un chatbot que responde dudas sobre mevzuat, el reranker filtra los articulos mas pertinentes antes de la generacion, reduciendo alucinaciones por contexto irrelevante.
- Cumplimiento normativo (compliance): para localizar clausulas o articulos aplicables en grandes corpus regulatorios turcos, el cross-encoder puntua cada fragmento frente a la consulta de cumplimiento.
- Evaluacion de recuperacion en investigacion: como baseline o componente en experimentos de IR juridica en turco, comparando su precision frente a rerankers genericos.
- Filtrado de resultados en motores de busqueda documental: en un sistema con cientos de candidatos recuperados, el reranker reduce a los top-k mas relevantes antes de la presentacion al usuario.
- Ajuste de pipelines de atencion al cliente legal: para enrutar consultas a la seccion normativa correcta dentro de un sistema de soporte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 567,7 millones de parametros en precision FP32 se requieren aproximadamente 2,3 GB solo para pesos; en FP16/BF16 alrededor de 1,1-1,2 GB, mas memoria para activaciones y batches.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en FP16 con batches pequenos; GPUs de datacenter como A100 o H100 no son necesarias pero aceleran el throughput en lotes grandes.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060, RTX 4090, entre otras, con margen amplio.
- Opciones de despliegue: `sentence-transformers` (CrossEncoder), `text-embeddings-inference` (segun tags), endpoints de Hugging Face; no se documentan conversiones a GGUF para llama.cpp ni soporte en Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al ser un cross-encoder, el coste escala con el numero de pares consulta-documento a puntuar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| SelimKeskin/bge-reranker-v2-m3-turkish-legal | 567,7 M | no disponible | turco | MIT | Ajuste juridico turco de bge-reranker-v2-m3 |
| BAAI/bge-reranker-v2-m3 | no disponible en la info | no disponible | multilingue | no disponible en la info | Modelo base original, multilingue generico |
| Otros rerankers legales en turco | no disponible | no disponible | turco | no disponible | No se identifican alternativas publicas equivalentes en la informacion disponible |

El principal punto de comparacion es su propio modelo base, `BAAI/bge-reranker-v2-m3`, que es multilingue y generico; el ajuste de Selim Keskin anade especializacion al dominio legal turco a cambio de un alcance linguistico mas restringido.

## Limitaciones y advertencias

- Modelo muy reciente y con traccion minima (4 descargas, 0 likes): no hay evidencia publica de validacion en produccion.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar, lo que puede complicar la integracion automatizada en CI/CD.
- Especializacion estrecha: entrenado para turco juridico; su rendimiento fuera de ese dominio o idioma no esta documentado y probablemente sea inferior al del modelo base multilingue.
- No es un modelo generativo: no produce texto, solo puntuaciones de relevancia; no soporta tool calling, agentes ni razonamiento multi-paso.
- Riesgo de sesgo heredado: al derivar de XLM-RoBERTa y de un dataset legal turco no documentado, puede reflejar sesgos del corpus de entrenamiento.
- Ausencia de benchmarks publicados: no hay numeros verificables de MMLU, nDCG, MRR ni metricas de IR que permitan comparar objetivamente con alternativas.
- Longitud de contexto no documentada: aunque XLM-RoBERTa soporta ventanas de 512 tokens, no se confirma en la ficha del modelo; documentos legales largos requeriran troceado.
- Licencia MIT: permisiva para uso comercial, pero conviene verificar las condiciones del acceso gated y los terminos del modelo base BAAI.

## Enlaces

- Hugging Face: https://huggingface.co/SelimKeskin/bge-reranker-v2-m3-turkish-legal
- Modelo base: https://huggingface.co/BAAI/bge-reranker-v2-m3
- No se han encontrado en la informacion proporcionada otros enlaces (papers, blogs, repos, demos).
