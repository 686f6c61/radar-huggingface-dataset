# SzczurekLab/jsi

## Resumen

JSI (Joint Self-Improvement) es un checkpoint de modelo generativo preentrenado para optimizacion molecular, publicado por el grupo SzczurekLab (Universidad de Varsovia) junto con el articulo "Sample Efficient Generative Molecular Optimization with Joint Self-Improvement", aceptado en NeurIPS 2026. El modelo genera cadenas SMILES de moleculas y esta disenado especificamente para tareas de optimizacion molecular guiada por objetivos, como la mejora de la afinidad de docking frente a dianas proteicas concretas.

A diferencia de un LLM de proposito general, JSI es un modelo de dominio quimico: se preentrena sobre el conjunto ZINC250k (248.954 moleculas en formato SMILES) y se emplea como punto de partida para experimentos de optimizacion molecular online y offline. El repositorio incluye tanto el checkpoint (`model.pt`) como los datos de entrenamiento y las particiones de docking para cinco dianas proteicas (5ht1b, braf, fa7, jak2, parp1) a lo largo de diez semillas.

La relevancia del modelo radica en su enfoque de "automejora conjunta": el articulo propone un metodo de optimizacion generativa con alta eficiencia de muestras, un problema central en descubrimiento de farmacos donde las evaluaciones (docking, sintetizabilidad, QED) son costosas. El checkpoint se distribuye con licencia BSD 3-Clause, lo que facilita su uso comercial y su reutilizacion en investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo generativo de secuencias SMILES; detalles en el paper) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio quimico: SMILES) |
| Licencia | BSD 3-Clause |
| Formato de pesos | PyTorch (`model.pt`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna (tipo de transformer, numero de capas, dimensiones ocultas ni mecanismo de atencion). Se trata de un modelo generativo de secuencias que opera sobre SMILES, con un vocabulario propio definido en el repositorio de codigo (`data/vocabularies/zinc250k.txt`). El checkpoint `model.pt` se preentrena sobre ZINC250k, con 248.954 moleculas en la particion de entrenamiento no supervisado.

El entrenamiento posterior se organiza en torno a experimentos de optimizacion molecular offline, usando particiones de docking para cinco dianas proteicas y diez semillas. Cada muestra incluye un vector objetivo de tres componentes: puntuacion de docking, accesibilidad sintetica (SA) y QED (drug-likeness). El metodo "Joint Self-Improvement" del articulo combina generacion y autoevaluacion para mejorar la eficiencia de muestras, aunque los detalles algoritmicos (funcion de perdida, uso de RL, DPO u otras tecnicas) no se especifican en la informacion disponible y deben consultarse en el paper de NeurIPS 2026.

## Capacidades

- Generacion de moleculas en formato SMILES, condicionada al preentrenamiento sobre ZINC250k.
- Optimizacion molecular guiada por objetivos multi-criterio: docking score, SA y QED.
- Optimizacion offline sobre particiones precalculadas para cinco dianas (5ht1b, braf, fa7, jak2, parp1).
- Optimizacion online (generacion y evaluacion iterativa) segun el diseno experimental del paper.
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento general.
- No se documenta soporte multilingue; el dominio es exclusivamente quimico.

## Casos de uso

- Descubrimiento de farmacos asistido por IA: usar el checkpoint como generador base para proponer moleculas candidatas con buena afinidad de docking frente a dianas como JAK2 o PARP1, partiendo de las particiones de entrenamiento incluidas.
- Optimizacion multi-objetivo: generar moleculas que equilibren docking score, sintetizabilidad (SA) y drug-likeness (QED) mediante el vector objetivo de tres componentes que acompania a cada muestra.
- Reproduccion de experimentos academicos: el checkpoint y los datos permiten replicar los resultados del paper de NeurIPS 2026 en entornos controlados con las diez semillas proporcionadas.
- Investigacion en eficiencia de muestras: comparar el metodo JSI frente a otras estrategias de optimizacion generativa usando las particiones de docking ya preparadas.
- Filtrado y priorizacion de librerias quimicas: generar variantes de moleculas conocidas y ordenarlas por los criterios de docking/SA/QED para reducir el espacio de busqueda antes de sintesis.
- Desarrollo de pipelines de quimica computacional: integrar el modelo como modulo generativo en flujos que conecten docking (por ejemplo, AutoDock o Vina) con metricas de drug-likeness, dado que el formato de datos ya es compatible con NumPy.
- Benchmarking de modelos generativos quimicos: usar ZINC250k y las particiones de docking como referencia estandar para evaluar nuevos metodos de optimizacion molecular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper de NeurIPS 2026 (OpenReview) para los resultados experimentales, pero no incluye tablas de metricas en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del tamano del modelo, que no se especifica; el repo ocupa 0,2 GB, lo que sugiere un checkpoint relativamente pequeno).
- GPU recomendadas: no disponible. Por el tamano del repositorio, es probable que quepa en GPU de consumo, pero no hay confirmacion en la informacion proporcionada.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el checkpoint es PyTorch (`model.pt`) y el codigo de referencia esta en el repositorio de GitHub del grupo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos generativos moleculares (por ejemplo, variantes de REINVENT, ChemVAE o modelos basados en transformers quimicos), ni datos de rendimiento que permitan establecer una comparacion rigurosa.

## Limitaciones y advertencias

- Modelo de dominio muy especifico (SMILES y docking): no es un LLM de proposito general y no debe emplearse fuera de tareas de quimica computacional.
- La model card no documenta sesgos, tasas de alucinacion ni limitaciones de contexto; se desconoce el comportamiento fuera de la distribucion de ZINC250k.
- El preentrenamiento se limita a ZINC250k (248.954 moleculas), lo que puede reducir la diversidad quimica frente a modelos entrenados en corpus mayores.
- Los resultados de docking dependen de la configuracion del software de docking empleado; las puntuaciones incluidas no son comparables entre dianas sin normalizacion.
- Licencia BSD 3-Clause: permite uso comercial y modificacion, pero exige conservar el aviso de copyright y no usar los nombres de los autores para promocionar derivados sin permiso.
- El checkpoint es un artefacto de investigacion; no se documenta validacion experimental (in vitro/in vivo) de las moleculas generadas.
- No hay garantia de mantenimiento ni soporte por parte del autor; las descargas y likes son cero en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/SzczurekLab/jsi
- Codigo: https://github.com/szczurek-lab/jsi
- Paper (OpenReview, NeurIPS 2026): https://openreview.net/forum?id=y7uiomPrHK
