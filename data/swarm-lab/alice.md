# SWARM-Lab/ALICE

## Resumen

ALICE (Amortized Learning for Invariance-aware Causal Estimation) es un modelo de descubrimiento causal para datos tabulares desarrollado por SWARM-Lab. A diferencia de los LLM generativos, su tarea es estimar la estructura causal subyacente en un conjunto de variables tabulares: recibe una matriz de datos y devuelve puntuaciones de aristas dirigidas junto a una matriz de adyacencia decodificada en el orden de las columnas de entrada.

El checkpoint contiene 5.851.544 parametros empaquetados en `model.safetensors` junto con la configuracion de arquitectura y el decodificador ajustado. Se distribuye a traves de la libreria propia `alice-causal` y se invoca mediante la API `ALICE.from_pretrained("SWARM-Lab/ALICE")` y el metodo `predict(X)`, con soporte para 64 subconjuntos aleatorios y hasta 30 variables.

Es relevante porque plantea el descubrimiento causal como un problema amortizado: en lugar de ejecutar un algoritmo de busqueda por cada conjunto de datos, un modelo entrenado sobre datos sinteticos predice directamente las relaciones causales, lo que reduce el coste de inferencia en pipelines de analisis exploratorio. No obstante, el propio autor advierte de que las predicciones no constituyen garantias de identificabilidad causal sobre datos reales arbitrarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de descubrimiento causal amortizado; se infiere que es una red neuronal entrenada sobre datos sinteticos, sin detalle de capas) |
| Parametros totales | 5.851.544 (metadatos del Hub; la model card indica 5.851.544 y el campo de parametros de pesos completos 5.851.543) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; opera sobre un maximo de 30 variables y 64 subconjuntos aleatorios segun los ejemplos de la model card |
| Tipos de cuantizacion | no disponible (solo se distribuye `model.safetensors` en precision de entrenamiento) |
| Idiomas soportados | no disponibles (modelo numerico/tabular, no linguistico) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`), con configuracion de arquitectura y decodificador ajustado incluidos en el bundle |

## Arquitectura y entrenamiento

La model card describe ALICE como un modelo de estimacion causal amortizada ("Amortized Learning for Invariance-aware Causal Estimation") entrenado sobre datos sinteticos y orientado a entrada tabular. El bundle incluye el checkpoint en `model.safetensors`, la configuracion de arquitectura y un decodificador ajustado. No se detalla en la documentacion disponible el tipo de red (transformer, MLP, grafo neuronal, etc.), el numero de capas, la dimension de las representaciones ni el volumen o composicion del dataset sintetico de entrenamiento.

Un aspecto tecnico destacable es el decodificador: su umbral se adapta a la matriz de puntuaciones y elimina aristas reciprocas, aunque, segun el autor, no impone aciclicidad global. La inferencia se expone mediante cinco modos: objetivo nulo, objetivo especificado, permutacion de objetivo, permutacion del subgrafo con objetivo nulo y permutacion del subgrafo consciente del objetivo (modo por defecto). La salida combina puntuaciones de aristas dirigidas y una adyacencia decodificada en el orden de las columnas de entrada. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo no generativo.

## Capacidades

- Descubrimiento causal sobre datos tabulares: estima relaciones dirigidas entre variables de una matriz `X` y devuelve la adyacencia decodificada.
- Puntuacion de aristas: genera puntuaciones por cada arista dirigida candidata, no solo una estructura binaria.
- Cinco modos de inferencia: objetivo nulo, objetivo especificado, permutacion de objetivo, permutacion del subgrafo con objetivo nulo y permutacion del subgrafo consciente del objetivo (por defecto).
- Escalado a subconjuntos: en el ejemplo de la model card procesa 64 subconjuntos aleatorios de hasta 30 variables.
- Decodificacion con umbral adaptativo que elimina aristas reciprocas.
- No dispone de generacion de texto, razonamiento conversacional, codigo, vision, audio, tool calling, agentes, capacidades multilingues ni modo de pensamiento.

## Casos de uso

- Analisis exploratorio de datos tabulares: ejecutar `model.predict(X)` sobre un dataset de hasta 30 variables para obtener una primera hipotesis de grafo causal que oriente el analisis posterior. Es adecuado porque amortiza el coste frente a tecnicas de busqueda por muestra.
- Priorizacion de caracteristicas en modelos predictivos: usar las puntuaciones de aristas para ordenar variables candidatas a intervenir o a eliminar en un proceso de seleccion de caracteristicas.
- Generacion de hipotesis en investigacion observacional: obtener estructuras candidatas sobre encuestas o registros tabulares y contrastarlas con conocimiento de dominio antes de disenar experimentos.
- Integracion en pipelines de ciencia de datos: la API `ALICE.from_pretrained` y `predict(X)` con salida en forma de matriz de adyacencia en el orden de columnas facilita su incorporacion en cuadernos y scripts de analisis reproducibles.
- Evaluacion de sensibilidad en analisis de invarianza: aprovechar los modos de permutacion (objetivo y subgrafo) para comparar la estructura estimada bajo distintas permutaciones y detectar variables cuya conexion sea inestable.
- Filtrado previo a modelos mas costosos: usar ALICE como etapa rapida que descarte aristas improbables antes de aplicar metodos de inferencia causal mas pesados, dado su tamano reducido de 5,85 millones de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Con 5.851.544 parametros, el checkpoint en punto flotante de 32 bits ocupa aproximadamente 23 MB de pesos, por lo que la huella de memoria es muy reducida, aunque el consumo real depende de los tensores intermedios de la entrada tabular.
- GPU recomendadas: no disponibles. La documentacion no especifica requisitos de GPU.
- Compatibilidad con GPU de consumo: el tamano de pesos (del orden de decenas de MB) es compatible con cualquier GPU de consumo moderna, siempre que el framework `alice-causal` y PyTorch esten instalados; no se detallan configuraciones probadas.
- Opciones de despliegue: la unica ruta documentada es la libreria `alice-causal` con `ALICE.from_pretrained` sobre PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI, algo coherente con un modelo tabular y no generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han encontrado modelos comparables en la informacion proporcionada. Los metodos clasicos de descubrimiento causal (algoritmos de busqueda como los basados en tests de independencia condicional o en score) no son modelos con pesos publicados en el Hub, y la model card no referencia alternativas ni establece comparaciones.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ALICE (SWARM-Lab) | 5.851.544 | no disponible (hasta 30 variables) | no disponible | no disponible | Hugging Face: SWARM-Lab/ALICE |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las predicciones se aprenden sobre datos sinteticos y no suponen garantias de identificabilidad causal sobre datos reales arbitrarios, segun advierte el propio autor.
- El decodificador elimina aristas reciprocas, pero no impone aciclicidad global: los grafos de salida pueden no ser DAG validos.
- El umbral de decodificacion se adapta a la matriz de puntuaciones, por lo que la estructura binaria final puede variar entre ejecuciones o conjuntos de datos.
- El alcance esta limitado a entradas tabulares de hasta 30 variables en los ejemplos documentados; el comportamiento con mas variables no esta descrito.
- La licencia no esta declarada, por lo que no se puede asumir uso comercial sin consultar al autor.
- Modelo con 0 descargas y 0 likes en el Hub en el momento de la ficha: no hay validacion de la comunidad ni evidencia publica de uso en produccion.
- No se publican benchmarks, configuracion de arquitectura detallada ni datos de entrenamiento (tamano del dataset sintetico, semillas, criterios de generacion).
- No se documentan sesgos conocidos; al trabajar con datos tabulares, cualquier sesgo del dataset de entrada puede reflejarse en las relaciones estimadas.
- Riesgo de interpretacion erronea: las puntuaciones de aristas son estimaciones estadisticas, no relaciones causales confirmadas, y requieren contraste con conocimiento de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SWARM-Lab/ALICE
- Paper, articulo de blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
