# Qubut/food-taste-model

## Resumen

Food taste model es un modelo de recomendacion de platos entrenado por Qubut con factorizacion matricial y Bayesian Personalised Ranking (BPR). Puntua 58.424 platos para un usuario a partir de los platos que le han gustado. Es la parte aprendida de "What to eat", una aplicacion de recomendacion de comida escrita en Rust.

La implementacion usa Burn, el framework de deep learning en Rust, y pesos en formato `.bpk` propio de Burn. Cada plato tiene un vector de 64 numeros como elemento gustado y otro de 64 como candidato; el perfil de un usuario se construye promediando los ultimos 20 platos que le gustaron, por lo que no requiere reentrenamiento por usuario nuevo. El repositorio ocupa 0,1 GB e incluye dos checkpoints: `taste.bpk` (entrenado con el 90 % inicial de las valoraciones por fecha) y `taste-tuned.bpk` (80 %, para ajustar hiperparametros).

Su relevancia es acotada: es un modelo de estudio sobre un dataset propio, con licencia desconocida y resultados discretos frente a un baseline de popularidad, por lo que su interes principal es como referencia tecnica de un sistema de recomendacion end-to-end en Rust con Burn.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Factorizacion matricial con BPR (no es un transformer; representaciones latentes de 64 dimensiones por plato en dos roles: gustado y candidato) |
| Parametros totales | No disponible (no se publica el recuento; 58.424 platos x 64 x 2 representaciones, mas la parte de usuario derivada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje generativo); el perfil se forma con los ultimos 20 platos gustados |
| Tipos de cuantizacion | No disponible (pesos en formato binario `.bpk` de Burn, sin variantes cuantizadas publicadas) |
| Idiomas soportados | No disponibles |
| Licencia | unknown |
| Formato de pesos | `.bpk` (formato nativo de Burn: `taste.bpk` y `taste-tuned.bpk`) |

## Arquitectura y entrenamiento

Se trata de un sistema de filtrado colaborativo por factorizacion matricial optimizado con Bayesian Personalised Ranking (Rendle et al., 2009; arXiv:1205.2618). Cada plato dispone de dos embeddings de 64 componentes: uno que representa el plato tal como gusta a un usuario y otro que lo representa como candidato a recomendar. El perfil de un usuario se obtiene promediando los embeddings "gustado" de los ultimos 20 platos que le gustaron, de modo que un usuario nuevo (o con pocas interacciones) obtiene una representacion sin entrenamiento adicional. La puntuacion de un plato candidato se calcula contra ese perfil.

El entrenamiento se realizo en Burn sobre el dataset `Qubut/food-recipes-and-ratings`, con dos particiones: `taste.bpk` a partir del primer 90 % de las valoraciones ordenadas por fecha (usado por la app y por `evaluate --on test`) y `taste-tuned.bpk` con el primer 80 % para seleccion de hiperparametros. No se indica en la model card el numero de epocas, la funcion de perdida exacta implementada, el regimen de regularizacion ni si hubo ajuste posterior a BPR. Los ficheros de pesos no contienen nombres de receta: la columna n del formato de salida de `prepare` corresponde a la fila n de la tabla generada desde el dataset, por lo que ambos recursos deben usarse conjuntamente.

## Capacidades

- Recomendacion de platos: puntua 58.424 platos para un usuario segun sus interacciones previas.
- Construccion de perfil por promedio de embeddings de los ultimos 20 platos gustados (cold start ligero, sin reentrenamiento).
- Filtrado colaborativo mediante embeddings latentes de 64 dimensiones por plato y rol.
- Integracion en el flujo de la aplicacion "What to eat" mediante los subcomandos `download`, `prepare` y `demo`.
- Evaluacion offline con el subcomando `evaluate` (metrica NDCG@3 sobre el 10 % final de valoraciones).
- No incluye generacion de texto, razonamiento, codigo, vision, tool calling, capacidades de agente ni modo thinking.
- No dispone de funcionalidades de dieta, alergias o restricciones alimentarias: la model card indica que la aplicacion elimina esos platos antes de consultar el modelo.

## Casos de uso

- Recomendador de comida en una aplicacion movil: el modelo puntua los 58.424 platos del catalogo para cada usuario y la app muestra las tres mejores sugerencias; la variacion del listado se delega en la aplicacion porque el modelo tiende a la popularidad.
- Integracion en un flujo escrito en Rust: al estar implementado en Burn y con pesos `.bpk`, la inferencia se puede ejecutar dentro del mismo proceso Rust que los datos y la API, sin servicio Python adicional.
- Prototipo de cold start: para usuarios con 5 o mas valoraciones, el perfil se deriva del promedio de los ultimos 20 platos gustados sin reentrenar; sirve para validar formulaciones de perfil basadas en promedio de embeddings.
- Estudio de referencia de BPR en Burn: los dos checkpoints (80 % y 90 % de datos) y el subcomando `evaluate` permiten reproducir la comparacion frente a baselines de popularidad, item kNN y similitud de ingredientes.
- Pipeline de investigacion de sistemas de recomendacion: como ejemplo reproducible de factorizacion matricial con datos de dominio alimentario, util para comparar metricas de ranking (NDCG@3) en catalogos grandes y dispersos.
- Extraccion de embeddings de platos para tareas de similitud: las representaciones de 64 dimensiones pueden usarse para agrupar o recuperar platos semejantes por gustos, siempre que se trate como uso de estudio hasta aclarar la licencia.

## Benchmarks y rendimiento

Metrica: calidad de las tres sugerencias (NDCG@3) sobre el 10 % final de las valoraciones, que no se uso para ajustar. Se evaluan como maximo 20.000 usuarios por grupo.

| Metodo | Cinco o mas valoraciones previas | De una a cuatro |
|---|---|---|
| Este modelo | 0,0128 | 0,0107 |
| Platos mas populares | 0,0117 | 0,0104 |
| Item kNN | 0,0081 | 0,0046 |
| Ingredientes similares | 0,0007 | 0,0008 |

Los valores son bajos porque la tarea es dificil (elegir tres platos entre 58.424 y acertar uno que el usuario valore positivamente despues). La ventaja sobre el baseline de popularidad es de 0,0011 en NDCG@3 con cinco o mas valoraciones y de solo 0,0003 con una a cuatro, lo que el propio autor califica de insuficiente para depender de ella. No se publican resultados adicionales (Precision@k, Recall@k, cobertura, novedad).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra publicada; el repositorio completo ocupa 0,1 GB en disco y contiene dos checkpoints `.bpk`, por lo que el conjunto de pesos es de decenas de megabytes.
- GPU recomendadas: no se especifican; por tamano, la inferencia cabe en cualquier GPU consumer, incluso integradas, y probablemente se ejecuta en CPU sin problema.
- Cabe en GPU consumer: si, previsiblemente cualquier modelo actual; no hay requisito minimo publicado.
- Opciones de despliegue: el proyecto original en Rust con Burn dentro de `devenv shell`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican, no es un LLM).
- Latencia y throughput: no disponibles. La puntuacion de 58.424 platos con vectores de 64 dimensiones es una operacion de producto matricial pequena, pero no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Parametros / representacion | Contexto | NDCG@3 (5+ valoraciones) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Food taste model (Qubut) | 58.424 platos x 64 x 2 | Ultimos 20 platos gustados | 0,0128 | unknown | Hugging Face, formato `.bpk` |
| Platos mas populares (baseline del autor) | Sin parametros | No aplica | 0,0117 | No aplica | Referencia en el mismo repo |
| Item kNN (baseline del autor) | Basado en vecinos de items | No aplica | 0,0081 | No aplica | Referencia en el mismo repo |
| Similitud de ingredientes (baseline del autor) | Basado en contenido | No aplica | 0,0007 | No aplica | Referencia en el mismo repo |

No se dispone de comparacion con otros modelos publicos de recomendacion alimentaria en la informacion proporcionada.

## Limitaciones y advertencias

- Con una a cuatro valoraciones previas la ventaja sobre recomendar los platos mas populares es demasiado pequena para confiar en ella.
- El modelo se mantiene cerca de los platos populares y muestra poca diversidad; la aplicacion varia los listados para paliar este efecto, lo que implica que el modelo por si solo no garantiza diversidad.
- No conoce alergias, dietas ni restricciones alimentarias: la aplicacion debe filtrar los platos antes de consultar el modelo.
- La licencia es `unknown` y el autor advierte de que las valoraciones no tienen licencia conocida, por lo que recomienda contactar con sus autores antes de cualquier uso mas alla del estudio. No debe asumirse uso comercial permitido.
- Los ficheros de pesos no contienen nombres de receta; usarlos sin el dataset y sin la tabla de `prepare` deja las recomendaciones sin referencia legible.
- Sesgos concretos no documentados, pero el comportamiento descrito (proximidad a la popularidad) implica un sesgo hacia platos muy valorados, con menor exposicion de platos minoritarios.
- Riesgo de alucinacion no aplica (no es un modelo generativo de lenguaje); el riesgo equivalente es recomendar platos poco pertinentes cuando el historial del usuario es escaso.
- No hay informacion sobre multilingue, cuantizacion, ni metricas fuera de NDCG@3.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Qubut/food-taste-model
- Dataset: https://huggingface.co/datasets/Qubut/food-recipes-and-ratings
- Repositorio del proyecto: https://github.com/Qubut/Food-Recipes-Recommender-System
- Wiki de evaluacion: https://github.com/Qubut/Food-Recipes-Recommender-System/wiki/Evaluation
- Burn: https://burn.dev
- Paper de BPR: https://arxiv.org/abs/1205.2618
