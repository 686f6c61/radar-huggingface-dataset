# prady-saligram/codegraphnn-checkpoints

## Resumen

CodeGraphNN checkpoints es una coleccion de pesos entrenados en PyTorch Geometric que implementa un sistema de aprendizaje profundo sobre grafos para decidir si dos grafos de compilador (RVSDG, region-based value-state dependence graph) calculan la misma funcion. El proyecto lo firma el usuario prady-saligram como trabajo de la asignatura Stanford CS224W (otoño 2026), y se distribuye bajo licencia MIT junto con el dataset CodeGraphNN-RVSDG.

El sistema combina encoders de grafos heterogeneos (HGT, RGCN y GIN) con cabezas de par (pair heads) que comparan dos grafos y producen una puntuacion de equivalencia semantica. El objetivo es resolver el problema de equivalencia de programas a nivel de compilador, donde dos variantes optimizadas o mutadas de un mismo codigo deben clasificarse como equivalentes o no equivalentes. El mejor modelo reportado alcanza un 0,897 de exactitud y un AUC de 0,961 en pares cross-level, superando a un clasificador gradient-boosted sobre los mismos embeddings.

El repositorio ocupa 3,2 GB e incluye multiples checkpoints, logs de entrenamiento, resultados de evaluacion y el codigo fuente del generador, el conversor a PyG y el entrenador. No es un modelo de lenguaje: es un conjunto de modelos de grafos para una tarea concreta de analisis estatico de programas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph Neural Networks (HGT, RGCN, GIN) + pair heads con atencion cruzada entre grafos |
| Parametros totales | No disponible de forma agregada; la pair head `gmn_head_cat50k` tiene 0,93M de parametros; los encoders se describen por anchura (128, 256) y capas (8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre grafos de programa) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pt`) dentro de archivos `.tar.gz`; codigo en `CodeGraphNN-code.zip` |

## Arquitectura y entrenamiento

El sistema se compone de dos niveles. En el primer nivel, encoders de grafos basados en PyTorch Geometric (HGT, RGCN y GIN) procesan grafos RVSDG de programas individuales y producen representaciones por nodo. En el segundo nivel, una pair head lee los estados de nodo de dos grafos, aplica atencion intra-grafo y atencion cruzada entre grafos, y combina los resumenes mediante pooling (mean, max y gated-attention) para alimentar un MLP que corrige el promedio de cinco cosenos. La pair head `gmn_head_cat50k` tiene 0,93M de parametros y se entreno 50.000 pasos sobre los 111.782 programas de entrenamiento, con 256 pares por paso, mitad positivos y mitad negativos duros, durante 4,1 horas en una A100.

El entrenamiento se realizo sobre el dataset CodeGraphNN-RVSDG, que contiene programas compilados a RVSDG con variantes equivalentes y mutantes de una edicion. Se exploraron escalados de datos (17.722, 35.461 y 111.782 programas), anchuras de 128 y 256, y ablaciones (`*_untyped`, `*_noregions`, `hgt_nocon*`). La variante `gmn_head_xl50k` sobremuestrea negativos cross-level de mutantes de constante, comparacion o cota de bucle (`--tgt-frac 0.5`), lo que mejora la exactitud cross-level en 0,0052 puntos respecto a `gmn_head_cat50k` con un intervalo de confianza del 95% de 0,0014 a 0,0095.

## Capacidades

- Clasificacion de equivalencia semantica entre dos grafos de compilador (RVSDG).
- Deteccion de equivalencia entre variantes de optimizacion y mutantes de una edicion.
- Representaciones de grafo mediante HGT, RGCN y GIN entrenadas especificamente para grafos de programa.
- Pair heads con atencion cruzada entre grafos para comparacion directa.
- Ensemble de encoders (promedio de cinco cosenos) y stacking de pair heads (dos cabezas apiladas).
- Evaluacion con intervalos de confianza bootstrap pareados.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Verificacion de optimizaciones de compilador: el modelo permite comprobar automaticamente si una transformacion de optimizacion (por ejemplo, desenrollado de bucles o plegado de constantes) produce un grafo equivalente al original, usando la pair head sobre los dos RVSDG.
- Deteccion de mutantes en testing de software: dado un programa y un mutante de una edicion, el sistema clasifica si son equivalentes, lo que ayuda a filtrar mutantes equivalentes en pipelines de mutation testing.
- Analisis de regresiones entre versiones de compilador: comparando los grafos RVSDG generados por dos versiones distintas del mismo compilador sobre el mismo codigo fuente, el modelo senala posibles cambios semanticos.
- Clasificacion de equivalencia cross-level: cuando los dos grafos provienen de niveles de optimizacion distintos (por ejemplo, -O0 frente a -O2), el modelo entrenado con negativos cross-level (`gmn_head_xl50k`) mantiene un 0,894 de exactitud y 0,960 de AUC.
- Investigacion en aprendizaje sobre grafos de programa: los checkpoints y el codigo permiten reproducir los experimentos de CS224W y servir de base para trabajos sobre GNN aplicadas a compiladores.
- Filtrado de candidatos en sintesis de programas: el modelo puede puntuar pares de programas candidatos y descartar los no equivalentes antes de una verificacion formal mas costosa.
- Evaluacion de modelos de representacion de codigo: el dataset y los baselines (modelo de orden, NAI, modelos de lenguaje) permiten comparar enfoques de representacion de programas.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre 985 programas de test (pares duros: variantes equivalentes frente a mutantes de una edicion). Cross-level elimina los negativos duros que comparten nivel de optimizacion (aproximadamente el 22%).

| Modelo | Cross-level acc. | AUC | Official acc. | AUC | Archivo |
|---|---|---|---|---|---|
| RGCN, width 256, dropout, 4 mutantes | 0,852 | 0,925 | 0,849 | 0,918 | `pyg_dropout` |
| Promedio de cinco encoders width 256 | 0,860 | 0,930 | 0,857 | 0,923 | `pyg_dropout`, `pyg_best` |
| Clasificador gradient-boosted sobre los cinco | 0,874 | 0,943 | 0,886 | 0,950 | `gmn_head` |
| Pair head `gmn_head_cat50k` | 0,889 | 0,956 | 0,900 | 0,963 | `gmn_head` |
| Dos pair heads apiladas | 0,892 | 0,958 | 0,905 | 0,966 | `gmn_head_v3` |
| Pair head con hard edits sobremuestreados, `gmn_head_xl50k` | 0,894 | 0,960 | 0,902 | 0,964 | `gmn_head_xl` |
| Mismo, segunda semilla, `gmn_head_xl50k_seed2` | 0,894 | 0,960 | 0,902 | 0,965 | `gmn_head_xl_seed2` |
| Promedio de logits de dos cabezas sobremuestreadas | 0,897 | 0,961 | 0,904 | 0,966 | `gmn_head_xl`, `gmn_head_xl_seed2` |

Intervalos de confianza del 95% para la pair head en pares cross-level: 0,880 a 0,898 de exactitud y 0,950 a 0,961 de AUC. La pair head supera al clasificador gradient-boosted en 1,1 a 1,9 puntos de exactitud (bootstrap pareado con 1.000 remuestreos de programas de test).

## Requisitos de hardware

- Entrenamiento de la pair head `gmn_head_cat50k`: 4,1 horas en una A100, 256 pares por paso, 50.000 pasos.
- Inferencia: no se reportan cifras de VRAM ni latencia en la informacion disponible.
- Los checkpoints de encoders se describen por anchura (128 o 256) y capas (8); el tamano exacto de cada `model.pt` no esta disponible.
- Al ser modelos de grafos sobre RVSDG, el consumo depende del tamano de los grafos de entrada, no de una ventana de contexto fija.
- Opciones de despliegue: PyTorch y PyTorch Geometric; el codigo incluye `demo.pyg.pair_head` para recalcular resultados. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de grafos).
- No se indica si cabe en GPU de consumo; los encoders de anchura 256 y 8 capas son pequenos, pero no hay datos de VRAM.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CodeGraphNN (pair head `gmn_head_xl50k`) | GNN + pair head | 0,93M en la cabeza; encoders de anchura 256 | No aplica (grafos) | 0,894 acc. / 0,960 AUC cross-level | MIT | Hugging Face |
| CodeGraphNN (RGCN width 256) | GNN encoder | No disponible | No aplica (grafos) | 0,852 acc. / 0,925 AUC cross-level | MIT | Hugging Face |
| Clasificador gradient-boosted sobre embeddings | ML clasico | No disponible | No aplica | 0,874 acc. / 0,943 AUC cross-level | MIT (mismo repo) | Hugging Face |
| Baselines (modelo de orden, NAI, modelos de lenguaje) | Varios | No disponible | No disponible | Reportados en `results/` del repo | No disponible | Repo |

No se han identificado en la informacion proporcionada otros modelos publicos comparables de prediccion de equivalencia de programas sobre RVSDG.

## Limitaciones y advertencias

- El modelo no es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingues.
- Los resultados cross-level excluyen aproximadamente el 22% de los negativos duros que comparten nivel de optimizacion; la model card recomienda tratar cross-level como la cifra principal.
- La evaluacion se realiza sobre 985 programas de test; los intervalos de confianza son amplios (0,880 a 0,898 en exactitud).
- El rendimiento depende de la calidad y del formato de los grafos RVSDG de entrada; no se documentan resultados fuera del dataset CodeGraphNN-RVSDG.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y procede de un proyecto academico (CS224W), sin evidencia de uso en produccion.
- No se reportan sesgos conocidos ni tasas de alucinacion (no aplica a un clasificador de grafos).
- La licencia MIT permite uso comercial, pero no se documentan garantias ni soporte.
- El tamano del repo es de 3,2 GB, lo que puede ser relevante para descarga y almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/prady-saligram/codegraphnn-checkpoints
- Dataset: https://huggingface.co/datasets/prady-saligram/codegraphnn-rvsdg
- Notebook de Colab: https://colab.research.google.com/gist/prady-saligram/74a24eaeadb158485239153429ce619e/CodeGraphNN.ipynb
- Codigo fuente: https://huggingface.co/prady-saligram/codegraphnn-checkpoints/blob/main/CodeGraphNN-code.zip
