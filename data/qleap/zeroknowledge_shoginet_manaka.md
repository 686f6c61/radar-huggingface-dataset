# qleap/ZeroKnowledge_ShogiNet_Manaka

## Resumen

ZeroKnowledge_ShogiNet_Manaka es un conjunto de pesos NNUE (red neuronal para evaluacion de posiciones en shogi) desarrollado por qleap para el motor de shogi Manaka. El modelo se entrena desde cero mediante aprendizaje por refuerzo y auto-juego, partiendo de una inicializacion aleatoria, sin emplear partidas humanas ni motores maestros externos. Esa restriccion de "zero-knowledge" es precisamente su rasgo diferencial: demuestra que un evaluador de shogi competitivo puede emerger de puro self-play.

El checkpoint publicado corresponde a la generacion 106 del entrenamiento (ejecucion `rl-qs-warmstart-5000n-50kg`), con arquitectura Arm P1 basada en `HalfKA-1024 + FEX-64` y cuantizacion QAT en formato `.mnk1`. El fichero de pesos ocupa aproximadamente 75 MB y el repositorio completo unos 0,1 GB.

Es relevante ahora por su enfoque metodologico: sirve como referencia reproducible para investigacion en RL puro aplicado a juegos de tablero complejos (shogi, con tablero 9x9 y piezas que se reclutan al capturarlas) y como evaluador open source bajo licencia MIT para integrar en pipelines propios de analisis o entrenamiento de motores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NNUE con `HalfKA-1024 + FEX-64` (Arm P1), cuantizacion QAT |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (evaluador de posiciones estáticas, no modelo de lenguaje) |
| Tipos de cuantizacion | QAT cuantizada en formato `.mnk1` (precisiones concretas no disponibles) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.mnk1` (formato nativo de Manaka; fichero `manaka-p1-fex64-gen0106.mnk1`) |

## Arquitectura y entrenamiento

Se trata de una red NNUE orientada a la evaluacion de posiciones de shogi, integrada en el motor Manaka. El modelo emplea la variante `HalfKA-1024` (codificacion de features tipo HalfKP/HalfKA con 1024 entradas) combinada con `FEX-64`, y se distribuye en formato `.mnk1` cuantizado mediante QAT (quantization-aware training). No es un transformer ni un modelo de lenguaje: no procesa secuencias de texto ni tiene ventana de contexto.

El entrenamiento se realizo exclusivamente por refuerzo y auto-juego desde inicializacion aleatoria, sin partidas humanas y sin profesores de motores externos. La ejecucion corresponde a la generacion 106 (`rl-qs-warmstart-5000n-50kg`), con un arranque en caliente y un esquema que sugiere 5000 nodos y 50 kg de datos de entrenamiento (el significado exacto de esos sufijos no se detalla en la model card). El archivo incluye un `manifest.json` con metadatos legibles por maquina y un SHA-256 verificable: `cc81a7a2341feb2d449815d1d623f394e17a7b6c82a86c50dbd72996e6542f39`.

## Capacidades

- Evaluacion de posiciones de shogi mediante red NNUE.
- Integracion como evaluador en el motor Manaka (formato `.mnk1`).
- Entrenamiento reproducible por RL puro y self-play, sin datos humanos ni maestros.
- Verificacion de integridad de pesos mediante SHA-256 y metadatos en `manifest.json`.
- Soporte de tool calling / function calling: no aplica.
- Capacidades multilingues: no aplica.
- Capacidades de vision, audio o generacion de texto: no aplica.

## Casos de uso

- Analisis de partidas de shogi: cargar `manaka-p1-fex64-gen0106.mnk1` en Manaka para obtener evaluaciones y sugerencias de jugada sobre posiciones propias, con un evaluador open source bajo MIT.
- Investigacion en aprendizaje por refuerzo: usar el checkpoint como punto de partida o como referencia para reproducir un flujo de self-play desde cero y validar el efecto de la generacion 106 en fuerza de juego.
- Benchmarking de esquemas de cuantizacion: comparar el rendimiento del formato `.mnk1` QAT frente a versiones no cuantizadas de la misma arquitectura en latencia y calidad de evaluacion.
- Desarrollo de motores derivados: integrar los pesos en forks o clientes compatibles con Manaka para construir motores de shogi personalizados.
- Educacion y demostracion: ilustrar en cursos o articulos como un evaluador competitivo surge de RL sin conocimiento humano previo.
- Extraccion de features y estudios de representacion: inspeccionar las codificaciones `HalfKA-1024` y `FEX-64` para analizar que caracteristicas aprende el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El evaluador NNUE pesa aproximadamente 75 MB; la inferencia es ligera y no requiere GPU dedicada.
- La carga en memoria de los pesos es inferior a 0,2 GB, apta para CPU de escritorio, portatiles y entornos embebidos.
- GPU recomendadas: no aplica; el modelo corre tipicamente en CPU dentro de Manaka.
- Cabe en cualquier GPU consumer (no requiere VRAM significativa) y en CPUs sin aceleracion.
- Opciones de despliegue: el motor Manaka con el fichero `.mnk1` en su directorio de evaluadores; no se ha documentado soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada.

| Modelo | Enfoque | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|
| ZeroKnowledge_ShogiNet_Manaka | NNUE HalfKA-1024 + FEX-64 | RL puro, self-play | MIT | Hugging Face |
| Otros evaluadores NNUE de shogi | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta especializado en shogi: no realiza generacion de texto, codigo ni otras tareas.
- Al entrenarse solo por self-play y desde cero, no hay documentacion sobre sesgos derivados de datos humanos (no hay datos humanos), pero tampoco sobre cobertura de aperturas o estilos.
- Riesgo de evaluaciones suboptimas en aperturas poco visitadas durante el self-play; no se aportan metricas que lo cuantifiquen.
- No se han publicado resultados de fuerza (Elo, SPRT) ni de benchmarks en la informacion disponible, por lo que no es posible comparar su rendimiento con otros evaluadores.
- La licencia MIT permite uso comercial y modificacion, pero exige conservar el aviso de copyright y la licencia; el autor no ofrece garantias.
- El formato `.mnk1` y las convenciones de la arquitectura `HalfKA-1024 + FEX-64` estan ligados a Manaka; su portabilidad a otros motores puede requerir conversion.
- Los detalles de entrenamiento (5000n-50kg) no estan explicados en la model card; conviene consultar `manifest.json` y el repositorio del motor para interpretarlos.

## Enlaces

- Hugging Face: https://huggingface.co/qleap/ZeroKnowledge_ShogiNet_Manaka
- Repositorio del motor Manaka: https://github.com/rshogi/manaka
- Manifest de metadatos: https://huggingface.co/qleap/ZeroKnowledge_ShogiNet_Manaka/blob/main/manifest.json
