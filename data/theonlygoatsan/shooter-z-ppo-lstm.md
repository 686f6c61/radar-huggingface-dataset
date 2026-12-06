# TheOnlyGoatsan/shooter-z-ppo-lstm

## Resumen

Shooter Z es un agente de aprendizaje por refuerzo entrenado para jugar a un shooter de arena 1v1 de código abierto, desarrollado por el usuario independiente TheOnlyGoatsan en el contexto de la serie BULSHY.FM. No es un modelo de lenguaje: es una política neuronal recurrente que percibe el entorno como 256 rayos etiquetados (la misma información que tendría un jugador humano, sin acceso a muros) y emite una decisión compuesta de 9 partes a 20 Hz. El modelo se publica en formato Stable-Baselines3 y ONNX, con licencia MIT, y sirve como oponente único de todos los bots del juego.

Técnicamente se trata de un RecurrentPPO (sb3-contrib 2.9.2) con un encoder de 2874 a 256 a 256, una capa LSTM de 256 unidades y cabezas separadas de actor y crítico de 128 unidades, sumando aproximadamente 1,9 millones de pesos. El entrenamiento siguió un currículo progresivo (objetivos estáticos cercanos, luego lejanos, objetivos móviles y finalmente bots heurísticos Easy, Normal y Hard) y alcanzó 34.007.040 decisiones en el checkpoint principal.

Su relevancia es acotada pero clara: es un ejemplo reproducible y ligero de entrenamiento por refuerzo con memoria recurrente en un entorno de juego, exportado a ONNX para inferencia en producción, con artefactos de benchmark y recompensa incluidos. No compite con modelos fundacionales ni procesa lenguaje natural; su interés está en el pipeline de RL, el self-play y la exportación portable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RecurrentPPO con encoder MLP (2874 -> 256 -> 256), LSTM de 256 y cabezas actor/crítico de 128 |
| Parámetros totales | ~1,9 M pesos |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (estado recurrente LSTM de 256; sin ventana de tokens) |
| Tipos de cuantización | no disponible (export ONNX en float32) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (`policy.onnx`), SB3 (`final.zip`), JSON auxiliares (`policy.json`, `reward.json`, `bench.json`) |

## Arquitectura y entrenamiento

La política es un RecurrentPPO implementado con sb3-contrib 2.9.2. La observación de entrada tiene 2874 dimensiones float32 (los 256 rayos etiquetados más el resto del estado del juego) y pasa por un encoder de dos capas de 256 unidades. La memoria de la partida la aporta una LSTM de 256 unidades, cuyos estados `h` y `c` deben inicializarse a cero al comienzo de cada partida y realimentarse en cada decisión. Las cabezas de actor y crítico tienen 128 unidades cada una y la salida son 40 logits que codifican 9 partes de acción consecutivas. El total de pesos ronda 1,9 millones.

El entrenamiento usó un currículo por fases: primero objetivos estáticos cercanos, después lejanos, luego móviles y finalmente bots heurísticos en orden Easy, Normal y Hard. La función de recompensa suma ±10 por victoria o derrota, ±0,01 por cada punto de vida infligido o recibido, y pequeñas penalizaciones por disparos desperdiciados y por periodos largos de inactividad (detalladas en `reward.json`). No se menciona uso de RLHF ni DPO, algo esperable en un agente de RL puro. El checkpoint principal acumula 34.007.040 decisiones; el nivel Easy usa un checkpoint anterior con 28.006.400 decisiones.

## Capacidades

- Percepción del entorno a partir de 256 rayos etiquetados, equivalente a la visión de un jugador humano sin acceso a información oculta.
- Memoria de partida mediante estado recurrente LSTM, que permite mantener información entre decisiones.
- Toma de decisiones a 20 Hz con acciones compuestas de 9 partes codificadas en 40 logits.
- Combate 1v1 en un shooter de arena: apuntado, movimiento, disparo y gestión de enfrentamientos.
- Comportamiento de self-play frente a checkpoints anteriores y frente a bots heurísticos de dificultad Easy, Normal y Hard.
- Inferencia portable vía ONNX con entradas `obs`, `h` y `c` y salidas `logits`, `h_out` y `c_out`.
- No soporta tool calling, function calling, agentes multi-paso, multilingüismo, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Oponente integrado en el juego Shooter Z: el modelo es el único rival de todas las partidas, con dos niveles de dificultad (Hard en la raíz del repo y Easy en `easy/`), lo que permite ofrecer dificultad ajustable sin diseñar IA adicional.
- Benchmark de referencia para investigación en RL: los artefactos `bench.json` y `reward.json` permiten reproducir y comparar el rendimiento de nuevas políticas contra una línea base fija con 100 partidas por oponente y semillas 5000-5099.
- Estudio de currículos de entrenamiento: el historial de fases (estáticos, móviles, heurísticos) sirve como caso práctico para diseñar currículos en entornos de combate.
- Inferencia embebida en motores de juego: el export ONNX con estado recurrente explícito (`h`, `c`) se integra en un bucle de simulación a 20 Hz sin dependencias de Python en tiempo de ejecución.
- Generación de datos de entrenamiento por self-play: la política puede usarse como generador de trayectorias para entrenar otros agentes o para análisis de comportamiento.
- Docencia y divulgación sobre RL recurrente: el tamaño reducido (~1,9 M pesos, repo de 0,1 GB) y la licencia MIT lo hacen adecuado para ejemplos reproducibles en cursos y talleres.
- Pruebas de robustez de motores de juego: al ser un agente determinista con acciones "best only", sirve para validar la estabilidad de la física y la lógica de daño del shooter bajo presión constante.

## Benchmarks y rendimiento

Los datos publicados corresponden a 100 partidas fijas por oponente (semillas 5000-5099), solo acciones "best", primeras 10 eliminaciones y límite de 3 minutos. Los bots heurísticos existen únicamente como vara de medir; el juego no los incorpora.

| Oponente | Tasa de victoria | Rango 95% | Kill share | K/D | Headshots |
|---|---|---|---|---|---|
| Easy bots | 52% | 42%-62% | 73% | 2,73 | 30% |
| Normal bots | 25% | 18%-34% | 61% | 1,56 | 29% |
| Hard bots | 26% | 18%-35% | 62% | 1,63 | 26% |
| vs A-curriculum@28.0M | no disponible (límite de tiempo) | no disponible | 59% | no disponible | no disponible |

El kill share se define como las eliminaciones del modelo divididas entre todas las eliminaciones de la partida (50% implica empate). El checkpoint principal (Hard) es el evaluado en esta tabla; el del nivel Easy está en `easy/bench.json`. La model card menciona además que Hard gana al checkpoint de 28.0M con un 59% de kill share y que frente a bots Normal logra un 57% de victorias con K/D de 1,61, cifra que no coincide con la tabla anterior y debe tratarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, por debajo de 1 GB; el modelo tiene ~1,9 M pesos en float32 (unos 8 MB) y el repo completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 4090 o A100 están sobredimensionadas. Una GPU integrada o incluso CPU es viable.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU reciente.
- Opciones de despliegue: ONNX Runtime (recomendado para el export `policy.onnx`), Stable-Baselines3 con PyTorch para cargar `final.zip`, o cualquier runtime compatible con ONNX.
- Latencia y throughput: no se publican cifras. Dado el tamaño y la frecuencia de decisión del juego (20 Hz), la inferencia debería ser holgadamente más rápida que el paso de simulación, pero es una estimación, no un dato medido.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shooter Z PPO+LSTM | RecurrentPPO para shooter 1v1 | ~1,9 M | LSTM de 256 | MIT | Hugging Face, ONNX y SB3 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros agentes de RL publicados para este mismo juego o para shooters 1v1 con características equivalentes, por lo que no se puede establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Ámbito muy restringido: solo funciona en el entorno Shooter Z, con la codificación de observación de 2874 dimensiones y las 9 partes de acción del juego; no es transferible a otras tareas sin reentrenamiento.
- No es un modelo de lenguaje ni procesa texto, imágenes o audio; cualquier uso fuera del juego requiere adaptar la interfaz de observación y acción.
- El estado recurrente debe gestionarse correctamente: inicializar `h` y `c` a cero al inicio de cada partida y realimentar `h_out` y `c_out` en cada decisión; un manejo incorrecto degrada el comportamiento.
- Los benchmarks publicados son internos, con 100 partidas y semillas fijas, y presentan inconsistencias entre la tabla y el texto de la model card (por ejemplo, el 57% de victorias frente a bots Normal no aparece en la tabla); deben interpretarse con cautela.
- El modelo se entrenó contra bots heurísticos y checkpoints propios, no contra jugadores humanos, por lo que su rendimiento frente a personas es desconocido.
- Riesgo de explotación de comportamientos aprendidos: al ser una política de RL, puede exhibir conductas degeneradas o repetitivas en situaciones no vistas durante el entrenamiento.
- La licencia MIT permite uso comercial y modificación, pero no se ofrece ninguna garantía sobre el comportamiento del agente en producción.
- No se documentan sesgos ni evaluación de robustez fuera del entorno de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheOnlyGoatsan/shooter-z-ppo-lstm
- Repositorio de código: https://github.com/GOATsann/goatsan-lab (carpeta `shooter-z-fps/`)
- Perfil del autor: @_goatsan
- Serie de referencia: BULSHY.FM (sin enlace proporcionado)
- Paper, blog o demo adicionales: no disponible
