# onesnzeros-lab/pawn-5m

## Resumen

Pawn-5M (`onesnzeros-lab/pawn-5m`) es un transformer de ajedrez de 4,96 millones de parametros (4.959.671 exactamente) que juega partidas en un unico forward pass, sin busqueda en arbol ni lookahead. Lo desarrolla el usuario onesnzeros-lab y se presenta como una version ampliada del proyecto `d3xvn/pawn` (0,94M de parametros), con el que comparte arquitectura base. Resuelve el problema de la evaluacion y seleccion de jugadas en ajedrez mediante un enfoque "searchless": en lugar de explorar variantes con un motor como Stockfish, el modelo predice directamente la jugada y el resultado esperado a partir de la posicion.

Su relevancia actual radica en que demuestra que un modelo de menos de 5 millones de parametros, entrenado sobre evaluaciones de Lichess generadas por Stockfish, alcanza un rendimiento estimado de ~2299 Elo UCI frente a Stockfish 16 con fuerza limitada, superando a su linea base en todas las bandas de rating evaluadas. El modelo se distribuye en formato safetensors con licencia MIT, lo que facilita su uso experimental y su integracion en proyectos de investigacion sobre ajedrez y aprendizaje automatico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer pre-norm de 12 bloques (`dim=192`, `heads=6`, QK-RMSNorm, SwiGLU 2x) |
| Parametros totales | 4.959.671 (4,96M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre una posicion de tablero, no sobre secuencias de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo especializado en ajedrez, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (bloques en bfloat16, cabezas en float32) |

## Arquitectura y entrenamiento

El modelo emplea un backbone de 12 bloques transformer pre-norm con dimension 192, 6 cabezas de atencion, QK-RMSNorm y activacion SwiGLU con expansion 2x. La geometria de atencion incorpora un sesgo de posicion relativa estatico en 2D `(Δrank, Δfile)` junto con una compresion GAB aprendida por casilla (`gab_pool=6`, `gab_hidden=48`, 24 plantillas compartidas). Dispone de dos cabezas en float32: una cabeza de politica bilineal (`policy_dim=48`, 4096 logits `(from, to)`) y una cabeza de valor WDL de 3 clases (Win / Draw / Loss).

El entrenamiento se realizo durante 240.000 pasos totales con `batch=2048`, muestreando aproximadamente 491 millones de posiciones extraidas de 416,3 millones de evaluaciones unicas de Lichess generadas con Stockfish. Se usaron bloques en bfloat16 y cabezas en float32, optimizadores Muon + AdamW, EMA y un esquema de ponderacion por agudeza tactica (`alpha=1.0`). La innovacion principal es el enfoque searchless: el modelo predice la jugada optima directamente sin necesidad de arbol de busqueda, lo que reduce drasticamente el coste computacional por jugada en comparacion con motores clasicos.

## Capacidades

- Generacion de jugadas de ajedrez en un unico forward pass, sin busqueda ni lookahead.
- Evaluacion de posiciones mediante cabeza de valor WDL (victoria, tablas, derrota).
- Prediccion de politica sobre 4096 movimientos posibles `(from, to)`.
- Razonamiento tactico implicito aprendido de evaluaciones de Stockfish.
- Capacidad de jugar partidas completas de forma autonoma.
- No soporta tool calling, function calling ni agentes multi-paso.
- No dispone de capacidades multilingues ni de procesamiento de texto natural.
- No dispone de modo de razonamiento explicito ni vision ni audio.

## Casos de uso

- Entrenamiento de agentes de ajedrez: el modelo puede usarse como politica base en algoritmos de refuerzo o como oponente en entornos de simulacion, gracias a su bajo coste por jugada al no requerir busqueda.
- Analisis de posiciones en tiempo real: al predecir la jugada en un solo forward pass, es adecuado para aplicaciones interactivas como tableros de analisis o entrenadores de ajedrez con requisitos de baja latencia.
- Generacion de puzzles y estudios: la cabeza de valor WDL permite filtrar posiciones con resultado esperado interesante y la politica puede sugerir soluciones.
- Investigacion sobre modelos searchless: sirve como referencia reproducible (codigo y notebooks publicos) para estudiar el escalado de transformers de ajedrez sin busqueda.
- Evaluacion comparativa de arquitecturas: su tamano reducido (4,96M) y su linea base documentada (0,94M) lo convierten en un banco de pruebas controlado para experimentos de arquitectura.
- Bot de ajedrez en aplicaciones educativas: con ~2299 Elo UCI estimado frente a Stockfish limitado, puede ofrecer un nivel intermedio-avanzado adecuado para jugadores en formacion.
- Demo interactiva en Spaces: el modelo ya cuenta con una demo publica en Hugging Face Spaces para pruebas rapidas sin infraestructura propia.

## Benchmarks y rendimiento

| Modelo | Parametros | DeepMind 10K Puzzles | Stockfish Best-Move (Val) | Stockfish UCI_Elo |
|---|---:|---:|---:|---:|
| `d3xvn/pawn` (Baseline) | 0,94M | 74,61% | 53,90% | ~2109 |
| `onesnzeros-lab/pawn-5m` (v3) | 4,96M | 83,15% | 59,35% | ~2299 |

Precision en los 10.000 puzzles de DeepMind por banda de rating:

| Banda de rating | Resueltos (v3) | Baseline (0,94M) | Cantidad |
|---|---:|---:|---:|
| 0–399 | 100,00% | 100,00% | 1 |
| 400–799 | 99,65% | 98,24% | 850 |
| 800–1199 | 96,95% | 94,14% | 2.886 |
| 1200–1599 | 92,03% | 84,27% | 2.485 |
| 1600–1999 | 78,37% | 64,74% | 1.923 |
| 2000–2399 | 55,17% | 36,88% | 1.372 |
| 2400–2799 | 24,63% | 13,15% | 479 |

Partidas contra Stockfish 16 (`UCI_LimitStrength`, 50 ms/movimiento, 50 partidas por nivel):

| Stockfish UCI_Elo | Victorias | Tablas | Derrotas | Puntuacion | Rendimiento |
|---:|---:|---:|---:|---:|---:|
| 1600 | 48 | 1 | 1 | 0,970 | 2204 |
| 1900 | 39 | 8 | 3 | 0,860 | 2215 |
| 2200 | 29 | 12 | 9 | 0,700 | 2347 |

Nota del autor: tal como se documenta en `d3xvn/pawn`, las valoraciones `UCI_Elo` de Stockfish pueden estar ligeramente infladas por tablas por triple repeticion contra Stockfish con fuerza limitada.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de 4,96M de parametros (~20 MB en float32 y ~10 MB en bfloat16), la inferencia cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU de forma interactiva. Cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100) ejecutaria la inferencia con latencias minimas.
- Cabe en consumer GPU: si, en cualquier modelo, incluida una RTX 3050 o integradas.
- Opciones de despliegue: el quickstart oficial usa PyTorch (`pawn.model_torch.load` y `pawn.engine.Engine`) con soporte de `device="cpu"`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera una latencia por jugada en el orden de milisegundos en CPU y sub-milisegundo en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | DeepMind 10K | Stockfish UCI_Elo | Licencia |
|---|---:|---|---:|---:|---|
| `d3xvn/pawn` | 0,94M | Searchless transformer | 74,61% | ~2109 | No disponible |
| `onesnzeros-lab/pawn-5m` | 4,96M | Searchless transformer | 83,15% | ~2299 | MIT |
| Motores Stockfish (clasicos) | No aplica | Busqueda alfa-beta + NNUE | No comparable | Variable segun nivel | GPLv3 |

El unico comparable directo documentado es `d3xvn/pawn`, del que hereda arquitectura y metodologia. Frente a motores de busqueda como Stockfish, la comparacion no es directa: Pawn-5M no realiza busqueda, por lo que su rendimiento depende de la posicion y no escala con tiempo de computo.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre evaluaciones de Stockfish en Lichess, hereda los sesgos del motor y del estilo de juego del dataset; puede infravalorar posiciones atipicas poco representadas.
- Riesgo de alucinacion: no aplica en el sentido de lenguaje natural, pero puede predecir jugadas suboptimas o ilegales si no se filtra la salida de la politica; el quickstart usa `best_moves`, que presumiblemente garantiza legalidad, pero no se detalla.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; no procesa texto ni mantiene contexto conversacional. Opera sobre una posicion de tablero aislada.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, con obligacion de incluir el aviso de copyright y la licencia.
- Caveats para produccion: el rendimiento estimado (~2299 Elo) procede de partidas contra Stockfish con fuerza limitada y puede estar inflado por tablas por triple repeticion, segun advierte el propio autor. No hay datos de cuantizacion, throughput ni latencia publicados. El modelo tiene 0 descargas y 0 likes en Hugging Face, sin validacion externa de la comunidad. El repositorio pesa 0,0 GB segun la ficha, lo que puede indicar que los pesos no estan disponibles o que el tamano es inferior al umbral de redondeo.

## Enlaces

- Hugging Face: https://huggingface.co/onesnzeros-lab/pawn-5m
- Codigo y notebooks de entrenamiento: https://github.com/onesnzeros-lab/pawn
- Demo interactiva en Spaces: https://huggingface.co/spaces/onesnzeros-lab/pawn-5m-demo
- Proyecto base: https://github.com/d3xvn/pawn
