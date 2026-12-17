# rxavier/spica-ranker

## Resumen

`rxavier/spica-ranker` es un modelo de ranking (no generativo) desarrollado por el usuario rxavier para la tarea de recomendacion musical secuencial: dado un contexto de hasta seis pistas recientes, puntua cada pista candidata y selecciona la de mayor puntuacion como continuacion. El modelo se entrena sobre 1.624.446 filas de contexto procedentes de 1.091.481 grabaciones y 42 fuentes de radio, playlists y sesiones de DJ.

Con apenas 1,78 millones de parametros, la arquitectura combina un codificador compartido de pistas (descriptores acusticos Essentia de bajo nivel mas un bloque vectorial de 133 dimensiones y el ano de lanzamiento) con un transformer de dos capas sobre las seis pistas de contexto y una cabeza de atencion cruzada para puntuar candidatos. Es relevante porque demuestra que una tarea de recomendacion musical de catalogo completo puede resolverse con un modelo diminuto, sin dependencias de clasificadores de alto nivel (Gaia/SVM), y con un runner en NumPy puro para entornos sin PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de pistas (377 descriptores low-level + 133 vectoriales + ano) + transformer de 2 capas sobre contexto de 6 pistas + atencion cruzada sobre candidatos + MLP de puntuacion |
| Parametros totales | 1.785.137 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 6 pistas recientes como contexto secuencial |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo no linguistico); no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,1 GB) |

## Arquitectura y entrenamiento

El modelo procesa cada pista mediante un codificador compartido que combina 377 descriptores numericos de bajo nivel de Essentia (estandarizados con media y desviacion tipica incluidas en el repositorio y recortados a ±10), 133 medias vectoriales de Essentia (mfcc, gfcc, barkbands, erbbands y melbands, en orden definido en `config.json`) y el ano de lanzamiento mas antiguo en MusicBrainz (codificado como `[z, known]`). El vector resultante de 256 dimensiones se pasa por un transformer de dos capas con embeddings posicionales sobre las hasta seis pistas de contexto, se resume con una media y se combina con cada candidato mediante atencion cruzada y un MLP que recibe `[candidate, summary, candidate * summary]`.

El entrenamiento emplea un objetivo multi-positivo: cada contexto se puntua contra todos los positivos del lote y cada sucesor registrado del mismo ancla presente en el lote tambien recibe masa objetivo, evitando tratar continuaciones reales alternativas como respuestas incorrectas. Se descartaron deliberadamente las 71 probabilidades de clasificadores de alto nivel de Essentia (Gaia/SVM): eliminarlas supone una perdida de 1,4% relativo en R@1 de validacion (.0812 frente a .0823 en filas identicas), considerado ruido, y elimina por completo la etapa Gaia/SVM del analizador. El bloque vectorial de timbre de 133 dimensiones fue el cambio mas rentable: hit@10 paso de .0982 a .1138 y hit@32 de .1668 a .1850 en las mismas filas.

## Capacidades

- Ranking de pistas candidatas: devuelve una puntuacion por candidato y selecciona el de mayor valor como continuacion.
- Procesamiento de contexto secuencial de hasta seis pistas recientes con embeddings posicionales.
- Codificacion de catalogo independiente del contexto: el embedding de cada candidato es libre de contexto, por lo que una biblioteca completa puede codificarse una sola vez y solo re-ejecutar la cabeza por consulta (proyeccion 256×256 y un matmul sobre el catalogo).
- Inferencia en NumPy puro mediante `numpy_runner.py`, sin PyTorch ni onnxruntime, leyendo directamente `model.safetensors` y `config.json` (paridad con el modulo torch: error absoluto maximo ~3e-6).
- Soporte de ano de lanzamiento como senal adicional (su eliminacion degrada el rendimiento un 33%).
- No es un modelo generativo: no produce texto, codigo ni respuestas; solo puntuaciones.
- No dispone de tool calling, capacidades de agente ni soporte multilingue (no aplica).

## Casos de uso

- Recomendacion de siguiente pista en radios en linea: el modelo puntua el catalogo completo contra las ultimas seis pistas emitidas y elige la continuacion mas coherente; su evaluacion por fuente incluye emisoras reales como wwfm (.543 R@1), kpoo (.281) o kkup (.174), lo que indica que el entrenamiento cubre el dominio de radio.
- Generacion automatica de playlists: dada una secuencia semilla, se itera el ranking para construir una lista de reproduccion coherente, recodificando el catalogo una sola vez gracias a que el embedding de candidato es libre de contexto.
- Continuacion de sesiones de DJ: el modelo se entreno con fuentes de DJ-show y puede sugerir transiciones que mantengan coherencia timbrica y armonica (el bloque vectorial de timbre aporto +3,5% en R@1 agrupado).
- Sistemas de descubrimiento musical en streaming: integrado como capa de re-ranking sobre un recuperador inicial, usando la puntuacion del modelo para ordenar los candidatos devueltos por un indice aproximado.
- Analisis de transiciones en archivos de radio: el modelo permite estudiar que sucesiones son mas probables en un corpus de emisoras, util para investigacion sobre programacion musical.
- Despliegue en entornos sin PyTorch: el runner en NumPy permite ejecutar la puntuacion en workers de analisis ligeros que no quieren cargar torch ni onnxruntime, con paridad numerica de ~3e-6 frente al modulo torch.
- Arranque en frio con artistas no vistos: el modelo mantiene R@1 .0920 en filas de arranque en frio frente a .0943 en filas calidas, por lo que es viable para catalogos con artistas nuevos.

## Benchmarks y rendimiento

Evaluacion agrupada con 256 candidatos sobre el conjunto de validacion completo separado por fuente (464.106 filas, 40 fuentes); el azar es 1/256 = .0039.

| Metodo | R@1 |
|---|---:|
| Aleatorio | .0039 |
| Coseno de Essentia contra el contexto | ~.01 |
| **Este modelo** | **.0941** |
| Media macro sobre fuentes | .1008 |

En el conjunto de test separado (229.474 filas, 36 fuentes): R@1 .0912, ndcg@10 .1807, macro .0977.

Rendimiento por historial disponible: una pista .0853, dos .0996, tres o mas .1261. Filas de arranque en frio (artista no visto) .0920, calidas .0943, disjuntas por pista .1290. La ablacion de truncamiento en filas de test con al menos dos pistas de historial satura entre tres y cuatro pistas: R@1 .0869 con una, .1025 con dos, .1053 con tres, .1066 con cuatro, .1070 con seis.

Ranking contra todas las continuaciones observadas en el corpus para un ancla (mediana de 9 por ancla, 5.000 filas de validacion, catalogo completo de 1.091.481 grabaciones): hit@1 7,2%, hit@10 14,0%, hit@32 20,5%, hit@100 26,9%. La version anterior, entrenada con 796.937 grabaciones y evaluada en el mismo conjunto, obtiene .0793 R@1 agrupado y 5,9% / 9,2% / 12,9% / 19,5% en las mismas filas de sucesores: el corpus de 42 fuentes aporta aproximadamente +19% en R@1 y +52% en hit@10.

Ablaciones realizadas en versiones anteriores del corpus (seleccionadas por R@1 de validacion):

| Cambio | Efecto |
|---|---|
| Objetivo multi-positivo sobre sucesores registrados (adoptado) | hit@10 .0848 → .0982, hit@32 .1448 → .1668 en las mismas filas |
| Bloque vectorial de timbre de 133 dimensiones (adoptado) | hit@10 .0982 → .1138, hit@32 .1668 → .1850; +3,5% en R@1 agrupado |
| Bloque vectorial armonico (hpcp + thpcp, 72 dims) | neutro |
| Eliminar el ano | −33% |
| Eliminar descriptores low-level | no disponible (texto truncado en la model card) |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB para los pesos en precision completa (1,78M parametros en fp32 ≈ 7 MB); el cuello de botella es el catalogo codificado, no el modelo. Con 1.091.481 grabaciones codificadas a 256 dimensiones en fp32 se necesitan aproximadamente 1,1 GB de memoria para los embeddings del catalogo.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100. Tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con mas de 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: modulo PyTorch `spica_ranker` (clase `SpicaRanker`), runner en NumPy puro (`numpy_runner.py`) sin dependencias de torch ni onnxruntime. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de ranking de este tipo.
- Latencia y throughput estimados: no disponibles. La model card indica que la codificacion del catalogo se realiza una sola vez y que por consulta solo se ejecuta una proyeccion 256×256 y un matmul sobre el catalogo.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoria en la informacion disponible. Como referencias internas de la propia model card, el modelo supera ampliamente a la linea base de similitud coseno de Essentia contra el contexto (~.01 R@1 frente a .0941) y a la version anterior del propio modelo entrenada con 796.937 grabaciones (.0793 R@1 agrupado frente a .0941). No se dispone de datos de otros sistemas de recomendacion musical comparables.

## Limitaciones y advertencias

- Es un modelo de ranking, no generativo: solo produce una puntuacion por candidato; no genera texto ni explicaciones.
- El rendimiento varia mucho por fuente: va de .543 en wwfm a .005 en jazz24, lo que indica sesgo hacia las fuentes mejor representadas en el corpus de entrenamiento.
- La metrica hit@10 se mueve con el tamano del conjunto de candidatos, por lo que las comparaciones solo son validas dentro de una misma configuracion de evaluacion.
- El modelo requiere el bloque vectorial de 133 dimensiones (`vectors`) como entrada obligatoria; un modelo con `vector_dim: 0` en su configuracion no lo acepta.
- El ano de lanzamiento es una senal importante: eliminarlo degrada el rendimiento un 33%, por lo que catalogos sin anos fiables pueden ver reducida su calidad.
- El contexto util satura entre tres y cuatro pistas; pasar de seis no aporta mejora significativa.
- Riesgo de alucinacion: no aplica en el sentido habitual (modelo no generativo), pero las puntuaciones pueden ser poco fiables en generos o fuentes poco representadas.
- Licencia MIT: permite uso comercial sin restricciones significativas, con la obligacion habitual de incluir el aviso de copyright.
- No se han publicado datos sobre sesgos de genero, idioma o cultura en el corpus de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rxavier/spica-ranker
- Corpus de transiciones citado en la model card: `rxavier/spica-transitions@8b2fc299` (referencia interna; no se proporciona URL directa en la informacion disponible)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
