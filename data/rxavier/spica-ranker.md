# rxavier/spica-ranker

## Resumen

Spica next-track ranker es un modelo de ranking musical desarrollado por rxavier que, dado un contexto de hasta seis pistas recientes, puntua cada pista candidata y selecciona la de mayor puntuacion como continuacion. No es un modelo generativo: produce una puntuacion escalar por candidato. Se entrena sobre 604.264 filas de contexto (405.030 grabaciones) procedentes de ocho fuentes de radio, listas de reproduccion y sesiones de DJ.

El modelo es deliberadamente compacto: 1.785.137 parametros (1,78M). Combina un encoder compartido de pistas basado en descriptores acusticos de Essentia (low-level y vectores) con un transformer de dos capas sobre el contexto y una cabeza de cross-attention que puntua candidatos. La innovacion principal es que el embedding de candidato es independiente del contexto, lo que permite codificar el catalogo una sola vez y reutilizar la cabeza por consulta.

Es relevante para quienes construyen sistemas de recomendacion musical: demuestra que un modelo de menos de 2M de parametros, sin clasificadores high-level de Essentia y con descriptores acusticos crudos, supera ampliamente a la similitud coseno de Essentia sobre el mismo conjunto de validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de contexto (2 capas) + encoder compartido de pistas + cabeza de cross-attention y MLP |
| Parametros totales | 1.785.137 (1,78M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 6 pistas recientes |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no linguistico; opera sobre descriptores acusticos) |
| Licencia | MIT |
| Formato de pesos | safetensors (con runner alternativo en numpy) |

## Arquitectura y entrenamiento

El modelo procesa cada pista mediante un encoder compartido que transforma 377 descriptores low-level de Essentia, 133 dimensiones de medias de vectores (mfcc, gfcc, barkbands, erbbands y melbands: 13 + 13 + 27 + 40 + 40) y el ano de publicacion en un vector de 256 dimensiones. El contexto de hasta seis pistas se pasa por un transformer de dos capas con embeddings posicionales y se resume mediante mean pooling. El candidato se procesa con cross-attention sobre los tokens de contexto y la puntuacion final se obtiene con un MLP que combina candidato, resumen y su producto elemento a elemento.

El entrenamiento usa un objetivo multi-positivo: cada contexto se puntua contra todos los positivos del batch y cada sucesor registrado del mismo ancla presente en el batch recibe masa objetivo, evitando tratar continuaciones reales como respuestas incorrectas. Las 71 probabilidades de clasificadores high-level de Essentia se excluyen deliberadamente del input (coste de 1,4% relativo en R@1). El bloque de vectores de timbre aporta +3,5% de R@1 agrupado; eliminar el ano cuesta un 33% y eliminar las features low-level un 25%.

## Capacidades

- Ranking de pistas candidatas como continuacion de una secuencia musical.
- Puntuacion de catalogo completo con embedding de candidato independiente del contexto (codificacion unica del catalogo).
- Manejo de contextos de una a seis pistas, con rendimiento creciente segun longitud (R@1 de .0687 con una pista a .1136 con tres o mas).
- Inferencia sin torch mediante runner en numpy con paridad de ~3e-6 frente al modulo de PyTorch.
- Integracion con descriptores acusticos de Essentia (low-level y vectores).
- No soporta generacion de texto, tool calling, agentes, vision ni audio en sentido generativo.

## Casos de uso

- Recomendacion de siguiente pista en emisoras de radio: el modelo puntua el catalogo de la emisora contra las ultimas seis pistas emitidas y selecciona la continuacion, con R@1 de .1024 en KEXP y .1148 en NTS en validacion.
- Generacion automatica de listas de reproduccion: dado un conjunto semilla, encadenar pistas seleccionando iterativamente la de mayor puntuacion como siguiente candidata.
- Sistemas de DJ asistido: sugerir continuaciones coherentes con la sesion en curso a partir de descriptores acusticos, sin depender de metadatos de genero o artista.
- Motor de recomendacion embebido en aplicaciones moviles o de bajo consumo: el modelo de 1,78M de parametros y el runner numpy permiten inferencia sin GPU ni torch.
- Analisis de catalogo offline: codificar una biblioteca completa una sola vez (256 dimensiones por pista) y reutilizar la cabeza de atencion por consulta.
- Investigacion en sistemas de recomendacion secuencial: servir como baseline compacto y reproducible sobre descriptores acusticos crudos frente a enfoques de similitud coseno.

## Benchmarks y rendimiento

Evaluacion agrupada de 256 candidatos sobre el conjunto de validacion completo separado por fuente (170.930 filas); el azar es 1/256 = .0039.

| Metodo | R@1 |
|---|---:|
| Azar | .0039 |
| Coseno de Essentia al contexto | ~.01 |
| **Este modelo** | **.0826** |
| Media macro por fuente | .0672 |

R@1 por fuente (filas de validacion): kexp .1024, nts .1148, bbc1 .0937, deezer .0770, wxyc .0464, abc .0426, bbc6 .0348, bbc2 .0261.

R@1 por longitud de contexto: una pista .0687, dos .0923, tres o mas .1136.

Ranking contra todas las continuaciones observadas por ancla (mediana de 11 por ancla, 5.000 filas, catalogo completo): hit@1 3,4%, hit@10 12,4%, hit@32 20,0%, hit@100 29,1%.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 (1,78M de parametros); el repo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU moderna es sobredimensionada; el modelo cabe en CPU sin problema.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU; el runner numpy elimina la dependencia de torch.
- Opciones de despliegue: modulo Python `spica_ranker` (PyTorch) o `numpy_runner` (numpy puro, lee safetensors y config.json directamente).
- Latencia y throughput: no disponibles de forma explicita; la codificacion del catalogo se realiza una sola vez y por consulta solo se ejecuta una proyeccion 256x256 y un matmul sobre el catalogo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| spica-ranker | 1,78M | 6 pistas | Ranking con descriptores acusticos | MIT |
| Coseno de Essentia | 0 (baseline) | no aplica | Similitud de descriptores | no aplica |
| Modelos de recomendacion secuencial neuronales | no disponible | variable | Secuencias de interaccion | no disponible |

No se dispone de comparativas publicadas con otros rankers neuronales de recomendacion musical en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de ranking, no generativo: no produce texto ni recomendaciones explicables.
- Depende de descriptores acusticos de Essentia (377 low-level + 133 vectores); requiere ese pipeline de extraccion.
- El rendimiento varia mucho por fuente: R@1 de .1148 en NTS frente a .0261 en BBC2.
- La metrica de ranking contra continuaciones observadas es sensible al corpus y al pool de candidatos; solo es comparable dentro de una misma build.
- El ano de publicacion es un input critico: eliminarlo cuesta un 33% de rendimiento.
- No hay datos publicados sobre sesgos, alucinacion (no aplica al no ser generativo) ni comportamiento multilingue.
- La licencia MIT permite uso comercial, pero no se documentan garantias ni limitaciones de responsabilidad mas alla de la propia licencia.
- El modelo no incorpora features de artista ni genero de forma util (neutras a 256 candidatos), por lo que no captura preferencias por artista.

## Enlaces

- Hugging Face: https://huggingface.co/rxavier/spica-ranker
