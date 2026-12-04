# prady-saligram/codegraphnn-checkpoints

## Resumen

CodeGraphNN checkpoints es una coleccion de pesos de codificadores de grafos neuronales (GNN) entrenados con PyTorch Geometric para la tarea de equivalencia de programas. El modelo lo desarrolla el usuario prady-saligram en el marco de un proyecto del curso CS224W (otoño de 2026) de la Universidad de Stanford. No se trata de un modelo de lenguaje generativo, sino de un conjunto de encoders especializados que operan sobre representaciones de grafos de programas, en concreto sobre RVSDG (Regionalized Value State Dependency Graph), un IR basado en grafos que captura flujo de datos y de control.

El problema que resuelve es el de decidir si dos programas son semanticamente equivalentes, una tarea central en compiladores (optimizacion, verificacion, deteccion de redundancias) y en analisis de codigo. El repositorio incluye varias arquitecturas (HGT, RGCN, GIN y sus ablaciones) entrenadas sobre el dataset CodeGraphNN-RVSDG, con anchura 128, 4 capas (8 en las variantes `hgt_l8`) y 6.000 pasos de entrenamiento. La relevancia actual reside en que ofrece un punto de partida reproducible y con resultados publicados para investigacion en aprendizaje sobre grafos de programas, no en generacion de texto.

El tamano del repositorio es de 0,3 GB, contiene checkpoints en formato PyTorch (`.pt`) y se distribuye bajo licencia MIT. No es un transformer ni un modelo de lenguaje: no tiene ventana de contexto en tokens ni capacidades de generacion, razonamiento conversacional ni tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph Neural Networks (HGT, RGCN, GIN) sobre PyTorch Geometric |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo sobre grafos, no sobre secuencias de tokens) |
| Tipos de cuantizacion | no disponible (checkpoints en precision de entrenamiento PyTorch) |
| Idiomas soportados | no disponible (opera sobre grafos de programas, no sobre texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (empaquetados en `pyg_data_20k.tar.gz`) |

## Arquitectura y entrenamiento

El repositorio contiene encoders de grafos neuronales de tres familias: HGT (Heterogeneous Graph Transformer), RGCN (Relational Graph Convolutional Network) y GIN (Graph Isomorphism Network), implementados con PyTorch Geometric. Las variantes principales usan anchura 128 y 4 capas, salvo las `hgt_l8*` que emplean 8 capas. El entrenamiento se realizo durante 6.000 pasos por ejecucion, y se incluyen dos semillas (`_s1` marca la segunda) para medir estabilidad. Tambien se incluyen ablaciones: variantes sin tipado (`*_untyped`), sin regiones (`*_noregions`) y `hgt_nocon*`.

Los datos de entrenamiento provienen del dataset CodeGraphNN-RVSDG, que representa programas como grafos RVSDG. No se especifica en la informacion disponible el numero de tokens ni la composicion detallada del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no procede en esta tarea). La innovacion tecnica principal es el uso de RVSDG como representacion canonica para la tarea de equivalencia, junto con la evaluacion mediante precision en pares dificiles, AUC y recuperacion top-1.

## Capacidades

- Codificacion de grafos de programas RVSDG en representaciones vectoriales.
- Clasificacion de pares de programas como equivalentes o no equivalentes.
- Recuperacion (retrieval) de programas equivalentes mediante similitud de embeddings (top-1 reportado).
- Soporte de grafos heterogeneos con multiples tipos de nodo y arista (HGT, RGCN).
- Ablaciones para analizar el efecto del tipado y de las regiones en el rendimiento.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento (thinking mode), vision ni audio.

## Casos de uso

- Deteccion de codigo duplicado semanticamente equivalente: el encoder puede comparar pares de funciones y senalar equivalencia aunque difieran en sintaxis, util para deduplicacion en repositorios grandes.
- Optimizacion de compiladores: integrado en un pipeline que compara el IR antes y despues de una transformacion para verificar que la semantica se preserva.
- Verificacion de refactorizaciones: comprobar que una reescritura de codigo mantiene el comportamiento mediante la puntuacion de equivalencia del modelo.
- Recuperacion de implementaciones equivalentes: usar los embeddings para buscar en una base de codigo funciones que resuelven el mismo problema, con la metrica top-1 reportada.
- Investigacion en aprendizaje sobre grafos de programas: base reproducible para comparar HGT, RGCN y GIN en tareas de equivalencia.
- Docencia y experimentacion: el notebook de Colab y el codigo incluido permiten reproducir los resultados y extender el trabajo.
- Analisis de plagio academico o de codigo: comparar soluciones de programacion mediante similitud semantica en lugar de textual.

## Benchmarks y rendimiento

Resultados sobre el split de test (985 programas), segun la model card:

| Run | Precision en pares dificiles | AUC | Recuperacion top-1 |
|---|---|---|---|
| `hgt_l8` / `hgt_l8_s1` | 0,734 / 0,733 | 0,802 / 0,802 | 0,666 / 0,668 |
| `rgcn` / `rgcn_s1` | 0,723 / 0,727 | 0,790 / 0,794 | 0,647 / 0,659 |
| `hgt` / `hgt_s1` | 0,716 / 0,719 | 0,784 / 0,784 | 0,635 / 0,635 |
| `gin` / `gin_s1` | 0,657 / 0,652 | 0,701 / 0,697 | 0,488 / 0,475 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio completo ocupa 0,3 GB, por lo que cada checkpoint individual es pequeno y cabe en GPUs de consumo.
- GPU recomendadas: cualquier GPU con soporte CUDA suficiente para PyTorch Geometric; no se especifican modelos concretos en la informacion.
- Cabe en GPU de consumo: si, dado el reducido tamano de los checkpoints.
- Opciones de despliegue: PyTorch y PyTorch Geometric; el proyecto incluye un notebook de Colab y scripts de evaluacion (`demo/pyg/evaluate.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CodeGraphNN checkpoints | GNN sobre RVSDG (HGT/RGCN/GIN) | no disponible | no aplica | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni mantiene conversaciones.
- Los resultados se limitan al dataset CodeGraphNN-RVSDG y al split de test de 985 programas; la generalizacion a otros IR o lenguajes no esta documentada.
- Riesgo de sesgo ligado a la distribucion del dataset de entrenamiento (posible sobrerrepresentacion de ciertos patrones de programa).
- Riesgo de falsos positivos y negativos en la clasificacion de equivalencia; la precision en pares dificiles ronda 0,65-0,73, por lo que no es adecuado como unico mecanismo de verificacion en produccion.
- Las ablaciones muestran que el tipado y las regiones afectan al rendimiento; su omision puede degradar los resultados.
- Licencia MIT permite uso comercial, pero no se ofrecen garantias ni soporte.
- No hay informacion sobre idiomas ni sobre soporte de otros formatos de programa distintos de RVSDG.

## Enlaces

- Hugging Face: https://huggingface.co/prady-saligram/codegraphnn-checkpoints
- Dataset CodeGraphNN-RVSDG: https://huggingface.co/datasets/prady-saligram/codegraphnn-rvsdg
- No se han encontrado en la busqueda web papers, blogs, repositorios o demos adicionales.
