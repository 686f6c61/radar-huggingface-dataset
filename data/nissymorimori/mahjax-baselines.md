# nissymorimori/mahjax-baselines

## Resumen

MahJax baselines es un repositorio de pesos entrenados para MahJax, un entorno de mahjong riichi implementado en JAX. Lo desarrolla nissymorimori y contiene un agente entrenado mediante PPO (Proximal Policy Optimization) en auto-juego puro para la modalidad `red_4p`: mahjong riichi a cuatro jugadores con cincos rojos y partidas Este-Sur (hanchan). El modelo resuelve el problema de proporcionar un oponente de referencia reproducible y de código abierto para investigación en aprendizaje por refuerzo sobre juegos de información imperfecta, un dominio donde los pesos de los agentes más fuertes (como Mortal) no suelen publicarse.

El agente es una red ResNet con cabeza de política y cabeza de valor de 5,6 millones de parámetros, que recibe una representación de 889 canales sobre los 34 tipos de ficha. Se entrenó durante unos 18 millones de partidas en 16 horas sobre 8 GPU NVIDIA A100. El repositorio tiene un tamaño de 0,0 GB (los pesos se almacenan en un único fichero `.msgpack`), no registra descargas ni likes, y se publica bajo licencia Apache-2.0.

Es relevante ahora porque ofrece una línea base abierta y verificable para comparar algoritmos de RL en mahjong, con resultados medidos frente a Mortal y Epsilon-Prism v760 sobre 20.000 partidas por configuración, y porque su integración con el entorno MahJax (versión 0.3.6 o superior) permite cargarlo y evaluarlo con una sola llamada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet con cabeza de política y cabeza de valor (`ActorCritic`) |
| Parametros totales | 5,6 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; la observación se codifica en 889 canales sobre 34 tipos de ficha) |
| Tipos de cuantizacion | no disponible (pesos en precisión original dentro de `.msgpack`) |
| Idiomas soportados | no disponible (no aplica; agente de juego) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.msgpack` serializado con `flax.serialization.to_bytes` |

## Arquitectura y entrenamiento

La red es un ResNet con dos cabezas, una de política y otra de valor, implementada como `ActorCritic` en `examples/ppo/network.py` del repositorio MahJax. La entrada son las `features` definidas en `examples/ppo/feature.py`: 889 canales sobre los 34 tipos de ficha, construidos a partir de una observación del entorno. El fichero de pesos contiene los parámetros serializados con `flax.serialization.to_bytes`.

El entrenamiento emplea PPO estándar en auto-juego puro partiendo de pesos aleatorios: una única red juega los cuatro asientos. No se usaron partidas humanas, ni búsqueda, ni GRP (global reward prediction). Se completaron aproximadamente 18 millones de partidas en 16 horas sobre 8 GPU NVIDIA A100. La función de recompensa combina el cambio de puntuación a lo largo de la partida con los puntos de colocación de Tenhou: +35.000 por el primer puesto, +5.000 por el segundo, −15.000 por el tercero y −25.000 por el cuarto.

## Capacidades

- Juego de mahjong riichi a cuatro jugadores con cincos rojos, en partidas Este-Sur (hanchan).
- Toma de decisiones con política determinista: en la evaluación todos los jugadores eligen siempre su mejor movimiento.
- Control de los cuatro asientos con una sola red (auto-juego simétrico).
- Integración directa con el entorno MahJax 0.3.6 o superior mediante `mahjax.make_baseline_model("red_4p_ppo_v0")`.
- Uso como oponente en la interfaz de MahJax (seleccionando PPO como rival).
- No soporta tool calling, function calling, agentes multi-paso, multilingüismo ni modos de razonamiento extendido: es un agente de juego, no un modelo de lenguaje.

## Casos de uso

- Evaluación de nuevos algoritmos de RL en mahjong: cargar `red_4p_ppo_v0` como oponente fijo permite medir de forma reproducible la mejora de un agente propio frente a una línea base pública con resultados de referencia ya publicados.
- Investigación en juegos de información imperfecta: el agente sirve para estudiar estrategias emergentes de PPO en un dominio con información oculta, sin depender de pesos propietarios como los de Mortal.
- Desarrollo de entornos JAX: al integrarse con MahJax, se usa para validar el pipeline de observaciones, recompensas y serialización de pesos en nuevas versiones del entorno.
- Demostraciones interactivas: mediante la UI de MahJax (`uvicorn mahjax.ui.app:create_app --factory`) se puede jugar contra el agente en `http://localhost:8000`, útil para divulgación o pruebas manuales.
- Comparación de funciones de recompensa: el agente está optimizado para puntuación más puntos de colocación de Tenhou, por lo que sirve como referencia al diseñar recompensas alternativas orientadas a rangos.
- Reproducción de experimentos: el código en `examples/ppo/` y los pesos publicados permiten replicar el entrenamiento y auditar los resultados reportados.

## Benchmarks y rendimiento

Resultados sobre 20.000 partidas (hanchan) por fila, con todos los jugadores tomando siempre su mejor movimiento. El símbolo ± indica un error estándar.

| Un agente | Tres oponentes | Puntos por partida | Puntos de ranking por partida | Puesto medio |
|---|---|---|---|---|
| Este agente | Mortal | +1.430 ± 240 | +1,8 ± 0,6 | 2,477 ± 0,007 |
| Mortal | Este agente | −1.770 ± 250 | −1,9 ± 0,6 | 2,529 ± 0,007 |
| Este agente | Epsilon-Prism v760 | +450 ± 250 | −5,0 ± 0,6 | 2,534 ± 0,008 |
| Epsilon-Prism v760 | Este agente | −830 ± 230 | +4,0 ± 0,5 | 2,480 ± 0,007 |

Los puntos por partida incluyen los puntos de colocación indicados en la sección de entrenamiento. Los puntos de ranking corresponden a un jugador de 7 dan de Tenhou: +90 por el primer puesto, +45 por el segundo, 0 por el tercero y −135 por el cuarto. Un puesto medio de 2,5 equivale a resultados neutros.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,6 millones de parámetros, los pesos ocupan del orden de decenas de MB en precisión original, por lo que cualquier GPU consumer reciente es suficiente.
- GPU recomendadas: no se especifican requisitos mínimos; el entrenamiento se realizó sobre 8 NVIDIA A100, pero la inferencia no necesita hardware de ese nivel.
- Cabe en GPU consumer: sí, con amplio margen, dado el reducido número de parámetros.
- Opciones de despliegue: el propio entorno MahJax con Flax (la carga requiere Flax), la UI integrada de MahJax mediante `uvicorn mahjax.ui.app:create_app --factory`, o scripts propios que importen `mahjax.make_baseline_model`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento frente a este agente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MahJax baselines (`red_4p_ppo_v0`) | 5,6 M | no aplica | línea base | Apache-2.0 | pesos públicos en Hugging Face |
| Mortal (pesos `haor/Mortal-S42`) | no disponible | no aplica | +1.430 ± 240 puntos por partida a su favor cuando este agente es el único distinto | no disponible (el autor no publica pesos; se usaron los de un tercero) | pesos de terceros en Hugging Face |
| Epsilon-Prism v760 | no disponible | no aplica | +450 ± 250 puntos por partida a su favor cuando este agente es el único distinto | no disponible | release público en GitHub |

## Limitaciones y advertencias

- No debe usarse en Tenhou ni en otros servicios en línea: los jugadores esperan rivales humanos.
- No es óptimo para los rangos de Tenhou, porque su función de recompensa prioriza puntuación y colocación, no los puntos de ranking.
- El entrenamiento es PPO puro en auto-juego, sin partidas humanas, sin búsqueda y sin GRP, lo que puede limitar la calidad estratégica frente a agentes con métodos adicionales.
- Solo cubre la modalidad `red_4p` (cuatro jugadores, cincos rojos, hanchan); no hay pesos para otras reglas.
- La carga requiere Flax y MahJax 0.3.6 o superior; versiones anteriores no son compatibles.
- No se han documentado sesgos, tasas de alucinación ni limitaciones idiomáticas porque no es un modelo de lenguaje.
- Licencia Apache-2.0: permite uso comercial y modificación con las obligaciones habituales de atribución y aviso de cambios.

## Enlaces

- Hugging Face: https://huggingface.co/nissymorimori/mahjax-baselines
- Repositorio MahJax: https://github.com/nissymori/mahjax
- Red del agente: https://github.com/nissymori/mahjax/blob/main/examples/ppo/network.py
- Features: https://github.com/nissymori/mahjax/blob/main/examples/ppo/feature.py
- Código de entrenamiento: https://github.com/nissymori/mahjax/tree/main/examples/ppo
- Resultados detallados: https://github.com/nissymori/mahjax/blob/main/examples/ppo/README.md
- Mortal: https://github.com/Equim-chan/Mortal
- Pesos Mortal-S42: https://huggingface.co/haor/Mortal-S42
- Epsilon: https://github.com/KoutaChan/Epsilon
- Release Epsilon-Prism v760: https://github.com/KoutaChan/Epsilon/releases/tag/epsilon-prism-v760
- Flax: https://github.com/google/flax
