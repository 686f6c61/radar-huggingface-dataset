# rxavier/spica-ranker

## Resumen

Spica ranker es un modelo de ranking para recomendación musical de siguiente pista (*next-track ranking*), desarrollado por el usuario rxavier. No es un modelo generativo: recibe hasta seis pistas recientes como contexto y devuelve una puntuación por candidato, eligiendo la de mayor valor como continuación. Está entrenado sobre 2.567.166 filas de contexto y 1.299.103 filas de grabación fuente (599.541 MBID distintos) procedentes de 40 emisoras del corpus `rxavier/spica-transitions`.

La arquitectura es un transformer ligero de 1.785.137 parámetros: un codificador compartido sin contexto que proyecta cada pista a un vector de 256 dimensiones a partir de 377 descriptores de bajo nivel de Essentia, 133 medias de bloques vectoriales (MFCC, GFCC, barkbands, erbbands y melbands) y el año de publicación; un transformer de dos capas sobre las seis pistas de contexto con embeddings posicionales; y una cabeza de cross-attention más un MLP que combina candidato, resumen del contexto y su producto elemento a elemento.

Su relevancia práctica radica en que el embedding del candidato es independiente del contexto, de modo que un catálogo completo puede codificarse una sola vez y puntuarse por consulta con una proyección de 256×256 y un único producto matricial. Además, el repositorio incluye un runner en NumPy con paridad de ~3e-6 frente a PyTorch, lo que permite puntuar sin cargar torch ni onnxruntime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de ranking: codificador de pista compartido (256-d) + transformer de 2 capas sobre contexto de 6 pistas + cross-attention y MLP de puntuación |
| Parametros totales | 1.785.137 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 6 pistas recientes |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo no linguistico; entradas acusticas y año) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch), con runner alternativo en NumPy |

## Arquitectura y entrenamiento

El modelo procesa cada pista mediante un codificador compartido que combina tres entradas: 377 descriptores numéricos de bajo nivel de Essentia (estandarizados con mediana y dispersión q84−q16 robustas y recortados a ±10), 133 medias de bloques vectoriales de Essentia (13 MFCC, 13 GFCC, 27 barkbands, 40 erbbands y 40 melbands) y el año de publicación en MusicBrainz codificado como `[z, known]`. Las seis pistas de contexto pasan por un transformer de dos capas con embeddings posicionales y se resumen mediante *mean pooling*; el candidato se puntúa con cross-attention sobre los tokens de contexto y un MLP sobre `[candidate, summary, candidate * summary]`.

El entrenamiento emplea un objetivo multi-positivo: cada contexto se puntúa contra todos los positivos del lote y cada sucesor registrado del mismo ancla presente en el lote recibe también masa objetivo, de forma que otras continuaciones reales no se penalizan como respuestas incorrectas. Se descartaron las 71 probabilidades de clasificadores de alto nivel de Essentia como entrada, con una pérdida de solo 1,4 % relativo en R@1 de validación (.0812 frente a .0823 en las mismas filas), lo que elimina la etapa Gaia/SVM del analizador. El corpus se construyó con desambiguación de MBID sensible a la edición de lanzamiento para corregir elecciones de directos, recopilatorios y desempates de MBID.

## Capacidades

- Ranking de candidatos musicales: devuelve una puntuación por candidato y selecciona el máximo como siguiente pista.
- Condicionamiento por historial: aprovecha hasta seis pistas recientes con embeddings posicionales.
- Codificación de catálogo sin contexto: el embedding del candidato se calcula una vez y se reutiliza en todas las consultas.
- Cross-attention entre candidato y tokens de contexto para capturar dependencias con pistas concretas del historial.
- Inferencia en dos backends: PyTorch (`SpicaRanker`) y NumPy puro (`numpy_runner.py`), con paridad numérica de ~3e-6.
- Entrada de metadatos temporales: año de lanzamiento oficial de MusicBrainz con indicador de valor desconocido.
- No dispone de generación de texto, tool calling, razonamiento multi-paso, visión, audio directo ni capacidades multilingües.

## Casos de uso

- Recomendación de siguiente pista en radios en streaming: dado el historial reciente de la emisora, el modelo puntúa el catálogo disponible y elige la continuación más probable, con una ventana de seis pistas suficiente para capturar el hilo del programa.
- Generación de listas de reproducción automáticas: se encadena la puntuación de forma iterativa, añadiendo cada pista elegida al contexto hasta completar la lista; el coste por paso es un único producto matricial sobre los embeddings precalculados.
- Sistemas de descubrimiento musical en catálogos grandes: al ser el embedding del candidato independiente del contexto, se codifica el catálogo una sola vez y se reordena por consulta con una proyección de 256×256, lo que hace viable puntuar cientos de miles de pistas.
- Personalización de emisoras por fuente: el modelo se entrenó con 40 fuentes distintas y muestra R@1 por fuente entre .019 y .366, por lo que puede calibrarse o filtrarse por emisora para reproducir su estilo de programación.
- Recomendación con arranque en frío de artista: las filas de artistas no vistos obtienen R@1 de .0698 frente a .0755 en filas cálidas, lo que permite seguir recomendando pistas nuevas sin historial del artista.
- Puntuación en el trabajador de análisis sin dependencias pesadas: el runner en NumPy lee `model.safetensors` y `config.json` directamente, de modo que el proceso de análisis no necesita cargar torch.
- Filtrado y ordenación de candidatos en pipelines de curación musical: el modelo actúa como etapa de reordenación sobre una lista preliminar generada por recuperación por similitud acústica, que por sí sola obtiene R@1 cercano a .01.

## Benchmarks y rendimiento

Evaluación agrupada sobre 256 candidatos en el conjunto de validación retenido y separado por fuente (733.242 filas, 40 fuentes); el azar es 1/256 = .0039.

| Metodo | R@1 |
|---|---:|
| Aleatorio | .0039 |
| Similitud coseno de Essentia con el contexto | ~.01 |
| Este modelo | .0750 |
| Media macro por fuentes (≥1k filas) | .0888 |

Conjunto de test retenido (364.303 filas): R@1 .0726, hit@10 .2598, NDCG@10 .1531, R@1 macro .0835.

R@1 por fuente en validación (selección): wwfm .366, kpoo .214, kuyi .174, kpr .167, kkup .157, kcsm .129, wdcb .122, wevl .120, ksds .119, kzum .116, nts .113, wmbr .113, ktuh .112, bffm .104, kexp .094, kbem .091, wemu .088, ksvr .075, bbc1 .068, wzrd .067, wqsv .066, srf3 .064, krcb .063, virus .060, wdet .059, wrti .056, kuaa .053, wxyc .047, weaa .043, thenorth .043, wfmu .042, abc .035, ksut .033, abcdoublej .033, bbc6 .030, wyep .023, srf1 .021, bbc2 .021, kutx .019, wbgo .019.

Por longitud de historial disponible: una pista .0673, dos .0786, tres o más .0952. Filas de arranque en frío (artista no visto) .0698, cálidas .0755, disjuntas por pista .1302.

Comparación con el checkpoint anterior de `spica-ranker`, entrenado sobre el corpus antiguo de 42 fuentes: .0669 en esta misma validación reconstruida, es decir, +12,1 % relativo en filas idénticas. Su valor anterior de .0941 se midió sobre la validación antigua de 464k filas y no es directamente comparable.

Ablaciones publicadas en construcciones previas del corpus (seleccionadas por R@1 de validación):

| Cambio | Efecto |
|---|---|
| Objetivo multi-positivo sobre sucesores registrados (adoptado) | hit@10 de catálogo .0848 → .0982; hit@32 .1448 → .1668 en las mismas filas |
| Bloque vectorial de timbre de 133 dimensiones (adoptado) | hit@10 .0982 → .1138; hit@32 .1668 → .1850; +3,5 % en R@1 agrupado |
| Desambiguación de MBID sensible al lanzamiento (adoptado) | Corrige elecciones de directos, recopilatorios y desempates de MBID |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB para los pesos en precisión completa (1.785.137 parámetros, ~7 MB en fp32) más el catálogo codificado, que ocupa 256 floats por pista (unos 1 KB por pista en fp32; ~600 MB para un millón de pistas).
- GPU recomendadas: no disponible; el modelo es lo bastante pequeño para ejecutarse en CPU y en cualquier GPU consumer.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos unos pocos cientos de MB libres, incluida una GTX 1060 o superior; también en CPU sin aceleración.
- Opciones de despliegue: módulo PyTorch `SpicaRanker` y runner NumPy `numpy_runner.py` incluidos en el repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. El coste por consulta se describe como una proyección de 256×256 y un producto matricial sobre el catálogo codificado.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos de ranking musical en la información disponible. La única referencia interna es el checkpoint anterior de `spica-ranker`, que obtiene R@1 .0669 frente a .0750 de esta versión en la misma validación (733.242 filas), y la línea base de similitud coseno de Essentia, con R@1 cercano a .01.

| Modelo | Parametros | Contexto | R@1 (validación 733k) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| spica-ranker (este) | 1.785.137 | 6 pistas | .0750 | MIT | Hugging Face, safetensors + PyTorch + NumPy |
| spica-ranker (checkpoint anterior) | no disponible | 6 pistas | .0669 | MIT | Hugging Face |
| Similitud coseno de Essentia | no aplica | no aplica | ~.01 | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo de ranking, no generativo: no produce texto, explicaciones ni justificaciones de la recomendación.
- El rendimiento varía mucho por fuente: R@1 oscila entre .019 (wbgo) y .366 (wwfm), por lo que un uso global sin calibración por emisora puede degradar la calidad en fuentes poco representadas.
- La ventana de contexto está limitada a seis pistas; con historiales más largos solo se usan las seis más recientes.
- El arranque en frío de artista reduce el rendimiento (.0698 frente a .0755 en filas cálidas).
- Requiere como entrada obligatoria el bloque vectorial de 133 dimensiones; un modelo con `vector_dim: 0` no lo acepta.
- Los descriptores de Essentia son de bajo nivel y no incorporan clasificadores semánticos de alto nivel; la información de género o instrumentación no se usa explícitamente.
- Los datos de entrenamiento provienen de 40 fuentes de radio, con posible sesgo hacia los estilos y repertorios de esas emisoras.
- La licencia MIT permite uso comercial, pero el corpus subyacente (`rxavier/spica-transitions`) y los datos de AcousticBrainz y MusicBrainz tienen sus propias condiciones que deben verificarse por separado.
- No se documentan tipos de cuantización ni requisitos de idioma; el modelo no procesa texto.
- El año de lanzamiento es un metadato de MusicBrainz y puede faltar (codificado como desconocido), lo que afecta a pistas sin esa información.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rxavier/spica-ranker
- Corpus de transiciones: https://huggingface.co/datasets/rxavier/spica-transitions
- AcousticBrainz: https://acousticbrainz.org
- MusicBrainz: https://musicbrainz.org
- Essentia: https://essentia.upf.edu
