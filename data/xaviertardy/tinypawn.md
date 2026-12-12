# xaviertardy/tinypawn

## Resumen

TinyPawn es una familia de dos transformadores de ajedrez de tipo "searchless" (sin busqueda) disenados para ejecutarse en microcontroladores de bajo coste. El modelo elige jugada mediante un unico forward pass, sin arbol de busqueda ni evaluacion posterior, y esta optimizado para caber en chips con recursos muy limitados como el ESP8266 (80 KB de RAM, sin FPU) o el ESP32-S3. Lo desarrolla xaviertardy y se publica bajo licencia MIT.

La arquitectura deriva del proyecto pawn de Deven Joshi: un token por casilla y una cabeza de politica que puntua cada par origen-destino. TinyPawn anade mascaras de atencion de linea de vision. Hay dos variantes: David (0,88 M parametros, d=96, 8 capas) y Goliath (6,2 M parametros, d=192, 16 capas). David se destilo a partir de Goliath.

El modelo es relevante como demostracion de que un transformer de ajedrez funcional puede desplegarse en hardware de menos de un euro, con perdida minima al cuantizar a int8 (77,5 % frente a 77,1 % en David; 83,7 % frente a 83,6 % en Goliath sobre 10 000 puzzles de DeepMind). No es un checkpoint de la libreria `transformers` y requiere herramientas propias de carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer searchless (un token por casilla, cabeza de politica origen-destino, mascaras de atencion de linea de vision) |
| Parametros totales | David: 0,88 M (d=96, 8 capas); Goliath: 6,2 M (d=192, 16 capas) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada fija de tablero, sin historial de jugadas) |
| Tipos de cuantizacion | float32 e int8 |
| Idiomas soportados | no disponible (dominio ajedrez, sin lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | float32 raw little-endian (`weights.bin` + `manifest.json` + `config.json`), blobs int8 (`int8/david.bin`, `int8/goliath.bin`) |

## Arquitectura y entrenamiento

La arquitectura sigue el diseno pawn: cada casilla del tablero se representa como un token y una cabeza de politica puntua todos los pares origen-destino posibles, seleccionando la jugada de mayor puntuacion en un solo forward pass. TinyPawn incorpora mascaras de atencion de linea de vision que restringen la atencion segun la visibilidad entre casillas. Existe una cabeza de valor que, segun la model card, solo se usa para evitar repeticiones.

Ambos modelos se entrenaron sobre la base de evaluaciones de Lichess (418 M posiciones, licencia CC0). David se obtuvo por destilacion de Goliath. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos no estan disponibles. La innovacion principal es la eficiencia: cuantizacion int8 practicamente sin perdida de precision y ejecucion en microcontroladores sin FPU.

## Capacidades

- Seleccion de jugada de ajedrez en un unico forward pass, sin busqueda.
- Soporte de reglas de tablero: enroque y captura al paso mediante derechos codificados en la entrada.
- Cabeza de valor para evitar repeticiones de posiciones.
- Inferencia en microcontroladores ESP8266 y ESP32-S3 mediante motor en C.
- Inferencia en PC mediante herramientas de referencia en NumPy (`tools/tinypawn_ref.py`) y PyTorch (`train/model.py`).
- Integracion con Lichess como bot (cuentas David8266 y GoliathS3).
- No soporta tool calling, agentes, vision, audio ni procesamiento de lenguaje natural.

## Casos de uso

- Bot de ajedrez en Lichess: el modelo ya opera cuentas bot con Elo aproximado de 1730 (David) y 1840 (Goliath) en blitz, adecuado para partidas automatizadas de nivel intermedio.
- Dispositivo de ajedrez autonomo: ejecutar el motor int8 en un ESP8266 o ESP32-S3 dentro de un tablero electronico que calcule la jugada localmente sin conexion a servidor.
- Juguete o kit educativo de ajedrez: el bajo coste del hardware y la licencia MIT permiten integrar el modelo en productos didacticos que ensenen ajedrez con un oponente embebido.
- Pruebas de motores de ajedrez en entornos con restricciones extremas de memoria: sirve como referencia para validar ports a nuevas plataformas con `golden.json` como salida de control.
- Investigacion en TinyML: caso de estudio de cuantizacion int8 y destilacion de conocimiento en un dominio discreto y verificable como el ajedrez.
- Benchmark de eficiencia de transformers: comparar latencia y precision entre variantes float e int8 en chips sin FPU (2,82 s por jugada en ESP8266).
- Generacion de puzzles y analisis offline: usar el modelo en PC para resolver puzzles de DeepMind y medir su tasa de acierto como evaluador rapido.

## Benchmarks y rendimiento

| Benchmark | David (float) | David (int8) | Goliath (float) | Goliath (int8) |
|---|---|---|---|---|
| DeepMind 10k puzzles (aciertos) | 77,5 % | 77,1 % | 83,7 % | 83,6 % |
| Lichess blitz (Elo aproximado) | ~1730 | no disponible | ~1840 | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no esta orientado a tareas de lenguaje.

## Requisitos de hardware

- VRAM estimada: David ocupa aproximadamente 3,5 MB en float32 y 0,88 MB en int8; Goliath aproximadamente 25 MB en float32 y 6,2 MB en int8.
- GPU recomendadas: no requiere GPU; la inferencia esta pensada para CPU y microcontroladores. Cualquier GPU moderna sirve para entrenamiento o evaluacion en PC.
- Cabe en consumer GPU y en cualquier CPU moderna; el objetivo real es caber en ESP8266 (80 KB de RAM) y ESP32-S3.
- Opciones de despliegue: motor en C del repositorio GitHub (`engine/pawn_int8.c`), herramientas de referencia en NumPy y PyTorch. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 2,82 s por jugada en ESP8266; aproximadamente 3,0 s por jugada en ESP32-S3. El throughput en PC no esta documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| TinyPawn David | 0,88 M | tablero fijo | searchless, int8 | MIT | ESP8266 |
| TinyPawn Goliath | 6,2 M | tablero fijo | searchless, int8 | MIT | ESP32-S3 |
| pawn (d3xvn) | no disponible | tablero fijo | searchless | no disponible | PC |
| Stockfish (referencia) | no disponible | no aplica | busqueda alfa-beta | GPL | PC |

La model card solo cita pawn como base arquitectonica y Stockfish como rival en partidas de prueba; no se proporcionan datos comparativos de rendimiento frente a otros modelos searchless en la informacion disponible.

## Limitaciones y advertencias

- Al no usar busqueda, el modelo falla en tacticas que requieren calculo de variantes.
- Solo emplea el tablero y los derechos de enroque y captura al paso; no dispone de historial de jugadas.
- La cabeza de valor solo se usa para evitar repeticiones, no como evaluador general.
- No es un checkpoint de `transformers`; requiere las herramientas propias del repositorio para cargar los pesos.
- El rendimiento Elo (~1730 y ~1840) corresponde a cuentas bot en blitz y no debe extrapolarse a otros ritmos o condiciones.
- No hay datos publicados sobre sesgos, tasas de alucinacion en otros dominios ni soporte multilingue, porque el modelo no procesa lenguaje.
- La licencia MIT permite uso comercial, pero conviene verificar la procedencia del dataset de Lichess (CC0) y de la arquitectura base pawn en el repositorio original.

## Enlaces

- Hugging Face: https://huggingface.co/xaviertardy/tinypawn
- Repositorio GitHub: https://github.com/Xtardy/tinypawn
- Proyecto pawn (arquitectura base): https://github.com/d3xvn/pawn
- Base de evaluaciones de Lichess: https://database.lichess.org/#evals
- Bot David en Lichess: https://lichess.org/@/David8266
- Bot Goliath en Lichess: https://lichess.org/@/GoliathS3
