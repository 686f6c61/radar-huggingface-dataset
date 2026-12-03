# SOTAagi2030/kestrel-reranker-v3

## Resumen

Kestrel Reranker v3 es un cross-encoder de reordenamiento (reranking) desarrollado por SOTAagi2030 y publicado en Hugging Face. Se trata de un modelo derivado por ajuste fino de `cross-encoder/ms-marco-MiniLM-L-6-v2`, la conocida arquitectura MiniLM de 6 capas de Microsoft, y su funcion es actuar como segunda etapa de un pipeline de busqueda: recibe pares consulta-pasaje y devuelve un unico logit de relevancia que permite reordenar los candidatos devueltos por un recuperador lexico.

El modelo esta pensado especificamente para el stack de busqueda de la base de conocimiento "Kestrel", reordenando los 50 mejores candidatos de articulos de soporte cortos en cinco idiomas (ingles, aleman, japones, portugues e hindi). No es un modelo generativo: no produce texto, solo una puntuacion de relevancia por par, lo que lo hace muy ligero y rapido (latencia p95 declarada de 47,2 ms).

Su relevancia practica esta en el contexto de sistemas RAG (generacion aumentada por recuperacion) y motores de busqueda documental: un reranker pequeno y rapido como este puede mejorar la precision del top-k sin disparar los costes de inferencia. La licencia Apache 2.0 y su tamano reducido lo hacen facilmente desplegable en infraestructura modesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (MiniLM-L6, cross-encoder), derivado de `cross-encoder/ms-marco-MiniLM-L-6-v2` |
| Parametros totales | 64 (segun safetensors del repositorio; dato anómalo, ver limitaciones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; la model card indica que fue ajustado con articulos de menos de 512 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), aleman (de), japones (ja), portugues (pt), hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria sentence-transformers) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en la arquitectura BERT MiniLM de 6 capas, heredada de `cross-encoder/ms-marco-MiniLM-L-6-v2`. En un cross-encoder, la consulta y el pasaje se concatenan en una unica secuencia de entrada y el modelo produce una representacion conjunta que se proyecta a un logit de relevancia, a diferencia de los bi-encoders, que codifican consulta y documento por separado. Esto permite una interaccion mas fina entre ambos textos a costa de no poder precalcular los embeddings de los documentos.

Los detalles de entrenamiento no estan documentados en la informacion disponible: no se especifica el numero de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO (poco habituales en un reranker). La model card menciona un "selected trial" denominado `amber-fox` y un checkpoint en el paso 15000, lo que sugiere un proceso de busqueda de hiperparametros o de seleccion de checkpoints sobre el conjunto de validacion. Las etiquetas de relevancia provienen de registros de clics (click logs), segun se indica en las limitaciones.

## Capacidades

- Reordenamiento de pares consulta-pasaje: devuelve un logit de relevancia por par, no texto generado.
- Segunda etapa de recuperacion: disenado para rescoring de los 50 mejores candidatos de un recuperador lexico.
- Soporte multilingue en cinco idiomas: ingles, aleman, japones, portugues e hindi.
- Optimizado para articulos de soporte cortos (por debajo de 512 tokens).
- Integracion nativa con la libreria `sentence-transformers` y el pipeline `text-ranking`.
- No soporta generacion de texto, tool calling, function calling, razonamiento multi-paso ni modo de pensamiento; no es un modelo de proposito general.

## Casos de uso

- Busqueda en bases de conocimiento de soporte: el modelo reordena los 50 candidatos devueltos por un recuperador lexico (por ejemplo, BM25) para que los articulos de ayuda mas utiles aparezcan en la parte superior de la pagina de resultados, con una latencia p95 declarada de 47,2 ms.
- Pipeline RAG de atencion al cliente: tras la recuperacion inicial de fragmentos documentales, el reranker filtra y ordena los pasajes antes de pasarlos al modelo generativo, reduciendo el ruido en el contexto inyectado.
- Busqueda multilingue en centros de ayuda: al cubrir en, de, ja, pt e hi, permite un unico modelo de reranking para bases de conocimiento con contenido en esos cinco idiomas.
- Filtrado de respuestas en sistemas de FAQ: dado que devuelve un logit de relevancia, se puede aplicar un umbral para descartar candidatos poco relevantes antes de mostrarlos al usuario.
- Evaluacion y monitorizacion de la calidad del recuperador: el modelo puede usarse como juez de relevancia en pruebas offline para medir la calidad del top-k de un motor de busqueda.
- Clasificacion ligera de pares consulta-documento en entornos con recursos limitados: su tamano reducido (MiniLM de 6 capas) permite desplegarlo en CPU o en GPUs de gama baja dentro de un servicio de busqueda existente.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card sobre el conjunto `kestrel-kb-holdout-v3` (no verificados de forma independiente):

| Idioma | NDCG@10 |
|---|---|
| en | 0.7422 |
| de | 0.7355 |
| ja | 0.7010 |
| pt | 0.7280 |
| hi | 0.6880 |
| Media ponderada | 0.7228 |

El model-index del repositorio registra un unico resultado global de NDCG@10 de 0.7228 (marcado como `verified: false`). Tambien se declara una latencia p95 de 47,2 ms, sin especificar el hardware empleado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por la arquitectura MiniLM-L6 (6 capas, oculto de 384), el modelo es muy pequeno y cabe holgadamente en cualquier GPU consumer, incluso en cuantizaciones de 8 bits o inferiores.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; tambien viable en CPU para cargas moderadas dada su baja latencia declarada.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas.
- Opciones de despliegue: `sentence-transformers` (CrossEncoder), `transformers` con una cabeza de clasificacion, y servidores de inferencia compatibles con modelos BERT (por ejemplo, Text Embeddings Inference o vLLM en modo embedding/reranking, segun soporte).
- Latencia y throughput: latencia p95 declarada de 47,2 ms por par; el throughput no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Kestrel Reranker v3 | 64 (dato del repo; ver limitaciones) | No disponible (entrenado con pasajes < 512 tokens) | Apache 2.0 | NDCG@10 de 0.7228 en `kestrel-kb-holdout-v3` (no verificado) |
| cross-encoder/ms-marco-MiniLM-L-6-v2 | ~22,7 M | 512 tokens | Apache 2.0 | Modelo base; reranker generalista entrenado con MS MARCO |
| cross-encoder/ms-marco-MiniLM-L-12-v2 | ~33,4 M | 512 tokens | Apache 2.0 | Version mas profunda del mismo linaje, mayor coste y calidad en MS MARCO |

No se dispone de datos de benchmarks comparativos directos entre Kestrel Reranker v3 y los modelos de su linaje sobre el mismo conjunto de evaluacion, por lo que la comparacion cuantitativa de rendimiento no esta disponible.

## Limitaciones y advertencias

- El campo "parametros totales" del repositorio indica 64, un valor incompatible con un MiniLM-L6 (que ronda los 22,7 millones de parametros). Es probable que el dato del repositorio sea erroneo o corresponda a otro conteo; conviene verificarlo antes de dimensionar el despliegue.
- El modelo fue ajustado con trafico de soporte mayoritariamente en ingles y con articulos de menos de 512 tokens; la calidad en documentos largos, busqueda de codigo y otros idiomas no ha sido medida.
- Las etiquetas de relevancia provienen de registros de clics, por lo que los sesgos de esos logs (posicion, popularidad, cobertura desigual por idioma) se heredan en las puntuaciones.
- Los resultados de NDCG@10 son declarados por el autor y no estan verificados de forma independiente; ademas, se evaluan sobre un conjunto propio (`kestrel-kb-holdout-v3`), lo que limita la comparabilidad con otros rerankers.
- Al ser un cross-encoder, no permite precalcular embeddings de documentos: cada par consulta-documento requiere una pasada completa, lo que limita su uso a la etapa de rescoring de un top-k acotado.
- No es un modelo generativo: no debe usarse para tareas de generacion, razonamiento o agentes.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda validar el rendimiento en el dominio propio antes de sustituir un reranker en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SOTAagi2030/kestrel-reranker-v3
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L-6-v2
- Libreria sentence-transformers: https://www.sbert.net/
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
