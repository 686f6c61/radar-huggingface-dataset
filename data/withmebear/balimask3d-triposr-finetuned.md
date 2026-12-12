# Withmebear/balimask3d-triposr-finetuned

## Resumen

BaliMask3D TripoSR fine-tuned checkpoints es una publicacion de puntos de control (checkpoints) derivados del modelo TripoSR, resultado de la tesis de grado de Birhasani Raka Abiansyah. El repositorio, alojado por el usuario Withmebear, contiene cuatro checkpoints (T1 a T4) entrenados sobre el conjunto de datos BaliMask3D para la tarea de reconstruccion 3D a partir de una sola imagen (image-to-3D). No se trata de un modelo base nuevo, sino de pesos afinados que requieren la implementacion y los pesos oficiales de TripoSR para poder cargarse.

El interes de esta publicacion es acotado y eminentemente academico: se distribuyen unicamente los ficheros de estado del modelo (`model_state_dict`) y del optimizador, sin codigo, sin datos crudos ni pesos base. Cada checkpoint pesa entre aproximadamente 1,7 y 2,0 GB, y el repositorio completo ocupa 7,4 GB. La model card advierte de que la vinculacion exacta entre los resultados de evaluacion y cada checkpoint concreto no esta verificada.

No se dispone de informacion sobre arquitectura interna mas alla de su origen en TripoSR, ni sobre licencia, idiomas o benchmarks reproducidos. Cualquier uso en produccion exige consultar los terminos del proyecto TripoSR original y validar los pesos de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de TripoSR (reconstruccion 3D a partir de una imagen); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo image-to-3D, no linguistico) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (la model card remite a las condiciones de los componentes upstream de TripoSR) |
| Formato de pesos | `.pt` (PyTorch, `model_state_dict` con estado del optimizador) |

## Arquitectura y entrenamiento

Los checkpoints derivan de TripoSR, un modelo de reconstruccion 3D de una sola vista. La model card no describe la arquitectura interna ni el numero de parametros, y solo indica que cada fichero contiene el `model_state_dict` junto con el estado del optimizador, guardado por la funcion de entrenamiento de la investigacion. Para cargarlos se requiere la implementacion y configuracion compatibles de TripoSR, ademas de los pesos base oficiales.

El ajuste fino se realizo sobre el conjunto BaliMask3D en cuatro escenarios denominados T1 a T4, con variaciones en el decodificador y en el uso de profundidad y mascaras: T1 usa un decodificador ligero; T2 incorpora profundidad, mascara y normal; T3 amplia los ultimos bloques con profundidad y normal; T4 anade refinamiento consciente de topologia junto con profundidad y normal. No se especifican en la informacion disponible el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables a esta tarea). La seleccion de checkpoints se baso en una metrica de validacion de malla (`meshval`) combinada.

## Capacidades

- Reconstruccion 3D a partir de una unica imagen de entrada (image-to-3D).
- Generacion de mallas 3D mediante decodificadores con distintas configuraciones (ligero, con profundidad, con normal, con refinamiento topologico).
- Integracion de mapas de profundidad, mascaras y normales en las variantes T2, T3 y T4.
- Refinamiento consciente de topologia en la variante T4.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues.
- No se documentan capacidades adicionales (vision general, audio, thinking mode) en la informacion disponible.

## Casos de uso

- Investigacion academica en reconstruccion 3D de una sola vista: reproduccion de los experimentos de la tesis comparando los escenarios T1 a T4 sobre el dataset BaliMask3D.
- Digitalizacion de patrimonio cultural: reconstruccion de objetos escaneados o fotografiados desde un unico angulo, aprovechando el ajuste sobre objetos del dataset BaliMask3D.
- Prototipado de pipelines image-to-3D: uso de los checkpoints como punto de partida para evaluar variantes de decodificador (ligero frente a refinado) en entornos de investigacion.
- Estudio de incorporacion de profundidad y normales: analisis de como las variantes T2 y T3 mejoran la fidelidad geometrica frente a T1 en tareas controladas.
- Evaluacion de refinamiento topologico: comparacion de T4 frente al resto para casos donde la calidad de la malla (topologia) es critica.
- Reproduccion de resultados de tesis: verificacion de las tablas de evaluacion publicadas, teniendo en cuenta las advertencias sobre la vinculacion checkpoint-resultado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un fichero `evaluation.csv` con agregados de investigacion, pero advierte de que la vinculacion exacta entre la tabla calibrada de evaluacion y cada checkpoint no esta establecida, por lo que no se presentan cifras como resultados verificados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende de la implementacion de TripoSR y del tamano real del modelo base.
- GPU recomendadas: no especificadas; la model card indica que se requiere CUDA y PyTorch compatibles con las dependencias de TripoSR.
- Compatibilidad con GPU de consumo: no confirmada; el tamano de los checkpoints (1,7 a 2,0 GB cada uno) sugiere que podria caber en GPUs de consumo con VRAM suficiente, pero no se aporta confirmacion.
- Opciones de despliegue: carga mediante la implementacion oficial de TripoSR; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a esta tarea).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BaliMask3D TripoSR fine-tuned | no disponible | no aplica | image-to-3D | no disponible | Hugging Face (checkpoints) |
| TripoSR (base oficial) | no disponible en esta ficha | no aplica | image-to-3D | consultar proyecto original | Publico |
| Otros modelos image-to-3D | no disponible | no aplica | image-to-3D | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas; la informacion proporcionada no incluye metricas comparables.

## Limitaciones y advertencias

- Publicacion de caracter investigador: los checkpoints no constituyen un modelo listo para produccion.
- La vinculacion exacta entre los resultados de evaluacion y cada checkpoint no esta verificada.
- La evaluacion uso orientacion calibrada y posiblemente cajas delimitadoras ground-truth, lo que puede inflar los resultados frente a un uso real.
- La reproduccion exige CUDA y PyTorch compatibles, dependencias de TripoSR, pesos base oficiales y datos de entrada autorizados.
- No se realizo carga de tensores ni inferencia en GPU como parte de la publicacion.
- Licencia no disponible: la autorizacion del autor no otorga licencia global sobre componentes de terceros; deben respetarse los avisos upstream de TripoSR.
- No contiene pesos preentrenados oficiales, codigo, datos crudos, plantillas, renders ni caches.
- Riesgo de sesgos y alucinacion no documentado para esta tarea; la calidad depende del dataset BaliMask3D y de la configuracion de inferencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Withmebear/balimask3d-triposr-finetuned
- Codigo fuente de la investigacion (GitHub): https://github.com/Birhasani/balimask3d-single-view-reconstruction
- Dataset renderizado BaliMask3D: https://huggingface.co/datasets/Withmebear/balimask3d-rendered
- Resultados de reconstruccion y post-optimizacion: https://huggingface.co/datasets/Withmebear/balimask3d-reconstruction-results
- Objetos originales BaliMask3D (Figshare): https://doi.org/10.6084/m9.figshare.28730099
- Protocolo de evaluacion (GitHub): https://github.com/Birhasani/balimask3d-single-view-reconstruction/blob/main/docs/evaluation_protocols.md
- Auditoria de checkpoints (GitHub): https://github.com/Birhasani/balimask3d-single-view-reconstruction/blob/main/docs/checkpoints.md
