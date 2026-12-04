# subhashbylaiah/scoresheet-hybrid-maia3

## Resumen

Scoresheet hybrid with Maia-3 es un modelo especializado en la reconstruccion de jugadas no registradas en planillas de ajedrez (scoresheets). Lo desarrolla Subhash Bylaiah y se presenta como el modelo final del trabajo *Reading Between the Lines: Recovering Unrecorded Moves from Chess Scoresheets*, ademas de ser el motor detras de la aplicacion Sheetmate. El problema que aborda es concreto: cuando una planilla manuscrita o una retransmision tiene huecos (jugadas ilegibles u omitidas), el modelo propone y ordena las jugadas legales candidatas en cada ply afectado.

Tecnicamente no es un modelo de lenguaje general, sino un sistema hibrido de 46,1 millones de parametros que fusiona un modelo de scoresheet con Maia-3 23M, un modelo preentrenado de prediccion de jugadas humanas, mediante cross-attention con compuertas (gated cross-attention). El resultado es un cabezal de ranking sobre el conjunto de jugadas legales en cada posicion, no un generador de texto libre.

Su relevancia actual es de nicho pero muy marcada: cubre una tarea de recuperacion de informacion en ajedrez de competicion con una precision top-2 superior al 80 % en partidas de torneo y del 74-75 % en planillas manuscritas, con tiempos de inferencia de unos 19 ms por sugerencia sin busqueda. El repositorio es pequeno (0,2 GB) y la licencia es AGPL-3.0 por herencia de Maia-3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: modelo de scoresheet fusionado con Maia-3 23M mediante gated cross-attention; cabezal de ranking sobre jugadas legales |
| Parametros totales | 46,1 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en PyTorch, formato `best.pt`) |
| Idiomas soportados | no disponible (dominio ajedrez, sin procesamiento de lenguaje natural general) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`, claves `model`, `model_cfg`, `step`) |

## Arquitectura y entrenamiento

El modelo combina dos componentes: un modelo de scoresheet (desarrollado por el autor en el repositorio de investigacion) y Maia-3 23M, un modelo preentrenado de prediccion de jugadas humanas de la Universidad de Toronto (CSSLab). La fusion se realiza mediante cross-attention con compuertas, de modo que la representacion de la planilla condiciona la prediccion de jugadas de Maia-3. La salida es una ordenacion de las jugadas legales en cada ply sin registrar, no una distribucion de texto.

El ajuste fino se realizo sobre 1,08 millones de partidas de retransmisiones presenciales (over-the-board) entre enero de 2020 y agosto de 2026, mezcladas con 400.000 partidas de Lichess. Los datos de entrenamiento proceden de la base de datos abierta de Lichess (CC0) y de las retransmisiones de Lichess (CC BY-SA 4.0). La model card no detalla el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; en un modelo de este tipo esas tecnicas no resultan aplicables en el sentido habitual. La innovacion destacable es la fusion gated cross-attention entre un modelo de dominio especifico (scoresheet) y un prior de comportamiento humano (Maia-3), que permite superar a Maia-3 con busqueda en planillas manuscritas sin necesidad de busqueda.

## Capacidades

- Reconstruccion de jugadas no registradas: identifica y ordena las jugadas legales candidatas en cada ply con hueco de una planilla o retransmision.
- Ranking de jugadas legales: produce una ordenacion (top-k) de las jugadas posibles en la posicion, no texto libre.
- Prediccion de jugadas humanas: hereda de Maia-3 el sesgo hacia jugadas plausibles para jugadores humanos, no hacia la jugada optima de motor.
- Integracion con busqueda: admite un modo de evaluacion con busqueda y filtros (`--search`, `--max-dist`, `--penalty`, `--first-moves`, `--width`) que mejora la precision top-2.
- Procesamiento de planillas manuscritas: evaluado especificamente sobre scoresheets escritas a mano (HCS).
- No soporta tool calling, function calling, agentes, vision, audio ni capacidades multilingues; es un modelo de dominio cerrado.

## Casos de uso

- Digitalizacion de planillas manuscritas en torneos: dado un scoresheet con jugadas ilegibles, el modelo propone las jugadas mas probables en cada ply, reduciendo el trabajo manual de arbitros y organizadores. Su precision top-2 del 74,2 % sin busqueda en HCS lo hace adecuado para asistencia, no para sustitucion total.
- Reconstruccion de retransmisiones con cortes: en retransmisiones over-the-board con jugadas perdidas por fallos de transmision, el modelo rellena los huecos usando la secuencia de jugadas y el prior de Maia-3.
- Verificacion de partidas en bases de datos: permite detectar y corregir discrepancias entre el registro de una partida y las jugadas legales, integrable en pipelines de limpieza de bases tipo Lichess.
- Herramienta de arbitraje: asistencia a arbitros en la resolucion de reclamaciones sobre jugadas no anotadas, con sugerencias ordenadas y tiempos de respuesta de unos 19 ms por sugerencia en CPU (Apple M2 Pro).
- Aplicacion de consumo (Sheetmate): el modelo es el motor de una app que asiste a jugadores y clubes en la transcripcion de partidas; el despliegue en CPU es viable por el tamano reducido (46,1 M de parametros).
- Investigacion en modelado de comportamiento humano: al fusionar un prior de jugadas humanas con contexto de planilla, sirve como banco de pruebas para estudiar como se desvia la prediccion cuando falta informacion.
- Analisis post-partida en clubes: reconstruccion de partidas incompletas para su posterior analisis con motores, sin necesidad de GPU dedicada.

## Benchmarks y rendimiento

Resultados publicados en la model card (precision top-2, jugadas ocultadas artificialmente en las tres evaluaciones):

| Modelo | Partidas octubre 2026 | Planillas manuscritas (HCS) | Partidas de torneo |
|---|---|---|---|
| Maia-3 + busqueda | 81,4 | 70,0 | 79,2 |
| Este modelo, sin busqueda | 80,9 | 74,2 | 80,4 |
| Este modelo + busqueda | 82,0 | 75,0 | 81,8 |

Sin busqueda, el modelo tarda unos 19 ms por sugerencia en un Apple M2 Pro. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible, ni resultan aplicables a este dominio.

## Requisitos de hardware

- VRAM estimada: muy baja; con 46,1 M de parametros en precision completa el modelo ocupa del orden de 0,2 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; la model card reporta inferencia en CPU (Apple M2 Pro) a ~19 ms por sugerencia. Cualquier GPU moderna (RTX 3060 en adelante) acelera la inferencia, pero no es necesaria.
- Cabe en GPU consumer: si, en practicamente todas, e incluso en CPU.
- Opciones de despliegue: el modelo se carga con el codigo de investigacion (`recon.model.train.load("best.pt", "cpu")`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: ~19 ms por sugerencia sin busqueda en Apple M2 Pro; el modo con busqueda anade coste computacional no cuantificado en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Precision top-2 (HCS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Scoresheet hybrid + Maia-3 (este) | 46,1 M | Reconstruccion de jugadas en planillas | 74,2 (sin busqueda) / 75,0 (con busqueda) | AGPL-3.0 | Hugging Face |
| Maia-3 23M (UofTCSSLab) | 23 M | Prediccion de jugadas humanas | 70,0 (con busqueda) | AGPL-3.0 | Hugging Face |
| Modelo de scoresheet base (sin fusion) | no disponible | Reconstruccion de planillas | no disponible | no disponible | repositorio del autor |

La comparativa directa con alternativas genericas no es posible: no existen en la informacion disponible otros modelos publicos especializados en reconstruccion de planillas de ajedrez. Frente a Maia-3, el modelo mejora la precision en planillas manuscritas (74,2 frente a 70,0) y en partidas de torneo (80,4 frente a 79,2) sin busqueda, y mantiene una precision comparable en partidas de octubre de 2026.

## Limitaciones y advertencias

- Dominio cerrado: solo funciona sobre ajedrez y requiere el codigo de investigacion para cargarse; no es un modelo de proposito general.
- Precision top-2, no top-1: incluso en el mejor caso acierta la jugada correcta entre las dos primeras en el 82 % de los casos; en produccion requiere verificacion humana o busqueda adicional.
- Sesgo hacia jugadas humanas: al heredar Maia-3, el modelo favorece jugadas plausibles para humanos, lo que puede fallar en posiciones con jugadas poco intuitivas o errores graves.
- Dependencia de datos de Lichess: el entrenamiento se apoya en partidas de Lichess y retransmisiones, lo que puede introducir sesgos de nivel de juego y estilo de la poblacion de esa plataforma.
- Riesgo de alucinacion en el sentido de proponer jugadas legales pero incorrectas cuando el contexto es ambiguo; la model card no cuantifica este riesgo fuera de los conjuntos evaluados.
- Licencia AGPL-3.0: el uso comercial o la integracion en servicios en red obliga a liberar el codigo derivado bajo la misma licencia; es una restriccion relevante para productos propietarios.
- Idiomas y contexto: no disponible; el modelo no procesa lenguaje natural ni tiene ventana de contexto en el sentido de los LLM.
- Modelo con cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de mantenimiento fuera del autor.

## Enlaces

- Hugging Face: https://huggingface.co/subhashbylaiah/scoresheet-hybrid-maia3
- Modelo base Maia-3 23M: https://huggingface.co/UofTCSSLab/Maia3-23M
- Codigo de investigacion: https://github.com/subhashbylaiah/chess-game-reconstruction
- Aplicacion Sheetmate: https://sheetmate.tournamentsignup.com
- Paper (enlace pendiente de anuncio segun la model card): Bylaiah, S. *Reading Between the Lines: Recovering Unrecorded Moves from Chess Scoresheets.* arXiv, 2026.
