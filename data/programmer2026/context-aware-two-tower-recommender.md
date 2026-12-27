# programmer2026/context-aware-two-tower-recommender

## Resumen

`context-aware-two-tower-recommender` es un proyecto experimental de recomendacion de productos publicado por el usuario `programmer2026` en Hugging Face. No es un modelo de lenguaje: es un conjunto de codigo, checkpoints y resultados para un sistema de recomendacion secuencial que predice el siguiente producto que un usuario marcara como "me gusta", a partir del producto anteriormente valorado y, en algunos casos, de su identificador de usuario.

El proyecto implementa y compara cuatro enfoques: factorizacion matricial, filtrado colaborativo neuronal (NCF), item-to-item basado solo en contenido y una arquitectura two-tower con contexto. El modelo destacado, `TwoTowerModel`, combina el ID de usuario y el producto previamente liked en un vector de consulta, y lo compara contra vectores de catalogo construidos con IDs y metadatos de producto. El entrenamiento se realiza sobre un dataset sintetico de 100.000 interacciones, 2.000 usuarios y 1.000 productos.

Su relevancia es metodologica y educativa: sirve como referencia reproducible de pipeline completo (split cronologico, pares secuenciales, metricas de ranking, cohortes de cold-start y baselines de popularidad) para evaluar recomendadores en datos sinteticos. El propio autor advierte de que los resultados no deben interpretarse como evidencia de rendimiento con clientes reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Two-tower (consulta usuario+producto previo vs. items de catalogo), implementada en PyTorch |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica como modelo de texto; la "contexto" es el ultimo producto liked del usuario |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoints serializados con `joblib`; definicion de modelo en `model.py` (PyTorch) |

## Arquitectura y entrenamiento

La arquitectura context-aware two-tower construye dos torres. La torre de consulta combina el ID de usuario y el producto anteriormente liked en un vector de consulta. La torre de items construye vectores de catalogo a partir de IDs de producto y metadatos (categoria, marca, precio y texto del titulo en el enfoque content-only). La puntuacion se obtiene por similitud entre consulta y candidatos, y el catalogo se ordena para devolver las Top-K recomendaciones.

El entrenamiento usa pares secuenciales derivados de interacciones positivas ordenadas por timestamp: el producto liked anterior es la "contexto" y el siguiente liked es el objetivo. El pipeline aplica un split cronologico 70/15/15 (entrenamiento/validacion/test), retiene un 10% de usuarios y productos del periodo de entrenamiento para medir comportamiento cold-start, y evalua 5.085 consultas secuenciales contra un catalogo de 1.000 productos (excluyendo el producto seleccionado). El script standalone usa semilla 42, hasta 15 epocas, early stopping, batch size 128 y seleccion automatica de CUDA o CPU. No se documenta RLHF, DPO ni datos de entrenamiento mas alla del dataset sintetico.

## Capacidades

- Prediccion del siguiente producto liked a partir del producto anteriormente likeado y (en variantes que lo usan) del ID de usuario.
- Ranking Top-K sobre un catalogo de 1.000 productos, con exclusion del producto de consulta.
- Representacion de productos frios mediante features de contenido (categoria, marca, precio, titulo), aunque los resultados de cold-start guardados muestran Hit@3 igual a 0.00000 en 451 consultas del cohorte de targets no vistos.
- Integracion de features tabulares/contextuales (metadatos de producto) junto con embeddings de IDs.
- Mapping de usuarios desconocidos a un indice de usuario desconocido.
- Soporte de cuatro modelos alternativos (MF, NCF, content-only item-to-item y two-tower) con checkpoints y relevancia comparativa.
- Evaluacion con metricas de ranking: Hit@3, NDCG@3, Hit@10, Recall@3 y Precision@3.
- No se documentan capacidades de generacion de lenguaje, tool calling, agentes, vision, audio ni multilingue.

## Casos de uso

- Recomendacion de siguiente producto en entornos e-commerce sinteticos o de laboratorio: el two-tower puntua todo el catalogo y devuelve Top-3 como referencia para validar pipelines de rec momendacion antes de escalar a datos reales.
- Evaluacion de metodos de recomendacion: el proyecto incluye cuatro modelos y dos baselines de popularidad (global y condicionada por categoria) con un pipeline compartido, util para comparar enfoques en condiciones controladas.
- Analisis de cold-start: el codigo separa cohortes de usuarios y productos no vistos durante el entrenamiento y reporta metricas especificas para assessar estrategias de contenido frente a embeddings de ID.
- Prototipado de ranking secuencial: el pipeline de pares (producto previo -> producto siguiente) sirve como plantilla para sistemas de recomendacion basados en historial de interacciones positivas.
- Reproduccion de experimentos: el script `model_comparison.py` y los notebooks permiten reproducir el split cronologico, el entrenamiento y los resultados con semilla fija (42) y opciones configurables.
- Docencia y formacion en sistemas de recomendacion: el material cubre desde inspeccion de datos hasta metricas de ranking, baselines y ejemplos Top-3, adecuado para practicas guiadas.
- Validacion de infraestructura de inferencia: `inference.py` y `verify.py` permiten comprobar carga de checkpoints, preprocesado y Top-K en local (CUDA o CPU).

## Benchmarks y rendimiento

Resultados guardados en `individual_model_outputs/` sobre test (5.085 consultas secuenciales, catalogo de 1.000 productos, producto seleccionado excluido). Advertencia del autor: los datos son sinteticos y no prueban rendimiento con clientes reales.

| Modelo | Tipo | Hit@3 | NDCG@3 | Hit@10 |
|---|---|---:|---:|---:|
| Context-Aware Two-Tower | Entrenado | 0,01121 | 0,00789 | 0,03186 |
| Content-Only Item-to-Item | Entrenado | 0,01003 | 0,00729 | 0,02930 |
| Category-Conditioned Popularity | Baseline | 0,00944 | 0,00650 | 0,03029 |
| Global Popularity | Baseline | 0,00747 | 0,00530 | 0,02753 |
| Neural Collaborative Filtering | Entrenado | 0,00688 | 0,00505 | 0,01967 |
| Matrix Factorization | Entrenado | 0,00256 | 0,00182 | 0,00865 |

En el cohorte de cold-start con target no visto (451 consultas), el two-tower obtuvo Hit@3 de 0,00000. El script standalone (`model_comparison.py`) produce puntuaciones distintas a las de los notebooks, ya que constituye una ejecucion separada con pipeline compartido; sus resultados exactos se registran en `model_comparison_output/model_comparison.csv`, no incluido en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el tamano del repositorio es de 0,0 GB y el entrenamiento usa batch size 128 en CPU o CUDA.
- GPU recomendadas: no especificadas por el autor; el script selecciona automaticamente CUDA o CPU, por lo que cabe en GPU consumer y en CPU.
- Cabe en consumer GPU: si, segun la configuracion por defecto (no se requiere GPU obligatoria).
- Opciones de despliegue: ejecucion local con Python (`requirements.txt`, `model_comparison.py`, `inference.py`, `verify.py`, `test.py`) y notebooks; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Context-Aware Two-Tower | Content-Only Item-to-Item | Neural Collaborative Filtering | Matrix Factorization |
|---|---|---|---|---|
| Hit@3 | 0,01121 | 0,01003 | 0,00688 | 0,00256 |
| NDCG@3 | 0,00789 | 0,00729 | 0,00505 | 0,00182 |
| Hit@10 | 0,03186 | 0,02930 | 0,01967 | 0,00865 |
| Usa IDs de usuario | Si | No | Si | Si |
| Usa metadata de producto | Si | Si | No | Parcial (solo IDs) |
| Licencia | no disponible | no disponible | no disponible | no disponible |

El two-tower lidera en Hit@3 y NDCG@3 entre los modelos entrenados; la popularidad condicionada por categoria obtiene el mayor Hit@10 del conjunto de resultados de notebooks (0,03029).

## Limitaciones y advertencias

- Los datos son sinteticos y los resultados no deben interpretarse como evidencia de rendimiento con clientes reales.
- Cold-start fallido: 0,00000 de Hit@3 en 451 consultas del cohorte de targets no vistos; las features de contenido no bastaron para recuperar items frios en Top-3.
- Requiere que el producto de consulta exista en el catalogo guardado del run correspondiente; los usuarios desconocidos se mapean a un indice unknown.
- Las puntuaciones del script standalone y de los notebooks difieren porque son ejecuciones independientes; no deben mezclarse.
- No se documenta licencia, lo que impide asumir uso comercial permitido sin consultar al autor.
- No hay informacion de sesgos, idioma, cuantizacion ni requisitos de hardware; no se puede evaluar su robustez en produccion con datos reales.
- Al ser un proyecto de experimentacion (0 descargas, 1 like en el momento de la consulta), no hay evidencia de mantenimiento ni soporte.

## Enlaces

- [Hugging Face: programmer2026/context-aware-two-tower-recommender](https://huggingface.co/programmer2026/context-aware-two-tower-recommender)
- Notebooks y scripts referenciados en la model card: `Matrix_Factorization_Model.ipynb`, `Neural_Collaborative_Filtering_Model.ipynb`, `Content_Only_Item_to_Item_Model.ipynb`, `Deep_Learning_Context_Aware_Two_Tower_Architecture.ipynb`, `Compare_Independent_Recommendation_Models.ipynb`, `model.py`, `inference.py`, `model_comparison.py`, `verify.py`, `test.py` (todos dentro del repositorio del autor; no se proporcionan enlaces directos adicionales)
- No se encontraron papers, blogs, demos ni repositorios externos en la informacion disponible.
