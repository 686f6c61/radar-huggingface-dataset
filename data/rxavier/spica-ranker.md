# rxavier/spica-ranker

## Resumen

Spica ranker es un modelo de ranking para recomendacion musical de siguiente pista (next-track), desarrollado por rxavier. No es un modelo generativo: recibe un contexto de hasta seis pistas recientes y puntua cada pista candidata, eligiendo la de mayor puntuacion como continuacion. Se presenta como pieza de un sistema de recomendacion construido sobre caracteristicas acusticas de Essentia y metadatos de MusicBrainz (ano de lanzamiento).

El modelo tiene 1.785.137 parametros y combina un codificador compartido de pistas con un transformer de dos capas sobre el contexto reciente y un cabezal de atencion cruzada para los candidatos. Se entrena sobre 4.213.997 filas de contexto extraidas de 1.590.639 filas de grabaciones fuente (690.174 MBIDs distintos) repartidas en 46 emisoras o fuentes del conjunto `rxavier/spica-transitions`.

Su relevancia practica radica en dos aspectos: la puntuacion de candidatos es independiente del contexto, por lo que un catalogo puede codificarse una sola vez y reutilizarse en cada consulta con un simple producto matricial, y existe un runner en NumPy puro que reproduce el forward pass sin PyTorch ni ONNX Runtime (paridad de ~3e-6 en error maximo absoluto). Ademas, la model card documenta resultados de evaluacion publicados en R@1, hit@10 y NDCG@10 sobre particiones held-out, algo poco habitual en modelos de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador compartido por pista + transformer de 2 capas sobre contexto posicional + atencion cruzada de candidatos + MLP de puntuacion |
| Parametros totales | 1.785.137 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 6 pistas recientes |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo multimodal/acustico, sin texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch; tamano del repo 0,1 GB) |

## Arquitectura y entrenamiento

Cada pista se representa mediante tres bloques: 377 descriptores numericos de bajo nivel de Essentia (`lowlevel`), un bloque vectorial de 133 dimensiones (`vectors`) formado por medias vectoriales de `mfcc`, `gfcc`, `barkbands`, `erbbands` y `melbands` (13 + 13 + 27 + 40 + 40), y el ano de lanzamiento oficial mas temprano en MusicBrainz (`year`, con `0` = desconocido codificado como `[z, known]`). Estos dos bloques se proyectan a un vector de 256 dimensiones mediante un codificador compartido sin contexto, y la pista candidata se codifica una sola vez. Las seis pistas recientes pasan por embeddings posicionales, un transformer de dos capas y un resumen por media; el candidato se atiende cruzadamente con los tokens de contexto, y la puntuacion final se calcula con un MLP sobre la concatenacion `[candidate, summary, candidate * summary]`.

El entrenamiento emplea un objetivo multi-positivo: cada contexto se compara con todos los positivos del lote, y se asigna masa objetivo a los sucesores reales del mismo ancla presentes en el lote, de modo que las continuaciones reales alternativas no penalicen. Los descriptores de bajo nivel se estandarizan con estadisticas robustas (mediana y dispersion q84-q16) y se recortan a +-10. Los 71 clasificadores de alto nivel de Essentia no se usan como entrada: eliminarlos cuesta un 1,4 % relativo de R@1 en validacion (.0812 frente a .0823 en la misma fila) y evita la etapa Gaia/SVM del analizador. Entre los cambios adoptados que documenta la model card, el bloque vectorial de timbre de 133 dimensiones subio hit@10 de .0982 a .1138 y hit@32 de .1668 a .1850; el objetivo multi-positivo subio hit@10 de .0848 a .0982 y hit@32 de .1448 a .1668 en las mismas filas.

## Capacidades

- Puntuacion de candidatos para recomendacion de siguiente pista, devolviendo un score por candidato (no genera texto ni audio).
- Contexto limitado a las seis pistas recientes del historial, con embeddings posicionales.
- Uso de metadatos temporales (ano de lanzamiento) codificados como variable z y bandera de conocimiento.
- Codificacion del catalogo independiente del contexto: permite precalcular embeddings y puntuar contra ellos con un matmul.
- Runner en NumPy sin PyTorch ni ONNX Runtime (`numpy_runner.py`) con paridad de ~3e-6 frente al modulo de PyTorch.
- No soporta tool calling, agentes, razonamiento multilingue ni capacidades de vision o audio generativo.

## Casos de uso

- Recomendacion musical en streaming o reproductores: dado el historial recent (hasta 6 pistas), el modelo puntua un catalogo candidato y elige el mejor; el codificado previo del catalogo hace viable la consulta online.
- Sistemas de radio automatica o playlists continuas: la puntuacion por candidato permite encadenar decisiones pista a pista manteniendo coherencia acustica y temporal.
- Seleccion de continuaciones en emisoras con mucho catalogo: el modelo se entrena con 46 fuentes reales y puede ordenar candidatos amplios (256 por consulta en evaluacion) con una sola pasada de cabezal.
- Analisis offline de transiciones historicas: el runner NumPy permite puntuar en procesos sin GPU ni dependencias de PyTorch, integrandose en workers de analisis acustico.
- Evaluacion de audiencia o programacion: ordenar pistas candidatas por afinidad a un contexto de escucha reciente para estudios de programacion musical.
- Integracion en pipelines de recomendacion mixtos: al ser un componente ligero (1,78 M de parametros) puede convivir con otros modelos en un servicio donde la latencia y la ausencia de GPU son restricciones.

## Benchmarks y rendimiento

Evaluacion con un pool de 256 candidatos sobre el conjunto de validacion held-out con particion por fuente (842.779 filas, 46 fuentes). La probabilidad aleatoria es 1/256 = .0039.

| Modelo | R@1 |
|---|---|
| Aleatorio | .0039 |
| Coseno Essentia contra el contexto | ~.01 |
| rxavier/spica-ranker | .0779 |
| Media macro sobre fuentes (>= 1k filas) | .0882 |

Sobre la particion de test held-out (419.180 filas):

| Metrica | Valor |
|---|---|
| R@1 | .0756 |
| hit@10 | .2714 |
| NDCG@10 | .1600 |
| R@1 macro por fuente | .0845 |

Por cantidad de historia disponible: 1 pista .0707, 2 pistas .0809, 3 o mas .0967. Filas de arranque en frio (artista no visto) .0708; en caliente .0786; pistas sin solapamiento .1337. El checkpoint anterior `clean_v2` (40 fuentes) obtuvo .0750 en su propia validacion reconstruida; el salto +3,8 % relativo debe interpretarse como comparacion entre corpus, no sobre filas identicas.

## Requisitos de hardware

- Modelo de 1,78 M de parametros: inferencia en CPU es instantanea y no exige GPU; el codificado de un catalogo grande puede hacerse en CPU o en GPU sin restricciones practicas.
- No se especifica VRAM concreta en la informacion disponible, pero por tamano el modelo cabe sobradamente en cualquier GPU consumer (incluso RTX serie 30/40 o inferiores) y en CPU.
- Despliegue: la model card documenta dos caminos, el modulo Python `SpicaRanker.from_pretrained("rxavier/spica-ranker")` con PyTorch y el `numpy_runner.py` (solo NumPy + safetensors de lectura directa). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este modelo de ranking.
- Latencia y throughput no se publican de forma numerica; la arquitectura permite separar el coste del catalogo (una vez) del cabezal por consulta (proyeccion 256x256 y un matmul).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rxavier/spica-ranker | 1.785.137 | 6 pistas | Ranking de siguiente pista | MIT | Hugging Face |
| Checkpoint previo `spica-ranker` (`clean_v2`, 40 fuentes) | no disponible | no disponible | Ranking de siguiente pista | MIT | no disponible |
| Coseno Essentia contra el contexto (baseline) | 0 | no aplica | Baseline acustico | no aplica | Metodo documentado en la model card |

No se dispone de datos de otros rankers musicales de la misma categoria para comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Es un modelo de ranking, no generativo: no produce texto, audio ni explicaciones; solo un score por candidato.
- Contexto limitado a un maximo de 6 pistas recientes; no hay mecanismo para ventanas mas largas.
- R@1 en el entorno de .08 sobre 256 candidatos: el acierto exacto es bajo y se espera que se use como componente en un sistema que seleccione entre top-k, no como decisor unico.
- Depende de las caracteristicas acusticas de Essentia y del ano de MusicBrainz; pistas sin metadatos (`year = 0`) o con descriptores degradados pueden verse penalizadas.
- Rendimiento heterogeneo por fuente (desde .318 en wwfm hasta .015 en wbgo en validacion): la calidad del ranking varia fuertemente segun el catalogo.
- Las filas de arranque en frio (artista desconocido) rinden peor (.0708) que las de caliente (.0786).
- No hay evaluacion por idioma ni por tipo de repertorio; los datos de entrenamiento estan sesgados hacia las 46 fuentes del corpus.
- Licencia MIT sin restricciones para uso comercial, pero el modelo se apoya en features de Essentia y metadatos de MusicBrainz cuyas condiciones de uso externas conviene revisar.
- La comparacion con checkpoints previos utiliza particiones distintas, por lo que la mejora no es un test sobre filas identicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rxavier/spica-ranker
- Dataset de transiciones: `rxavier/spica-transitions` (referenciado en la model card; no se ha proporcionado URL directa)
- Enlaces a articulos, papers, repo de codigo o demos: no disponibles en la informacion proporcionada.
