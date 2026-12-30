# yus-e/ai-learns-balatro

## Resumen

`ai-learns-balatro` es un agente de aprendizaje por refuerzo de apenas 1,97 millones de parámetros que juega partidas completas de un roguelike de póker estilo Balatro: elige ciegas, juega manos, compra en la tienda y abre sobres. Lo desarrolla el usuario yus-e (Yusuf Ozdil) y lo publica en Hugging Face junto al código y el simulador en Rust en el repositorio `yusufozdil/Ai-Learns-Play-Balatro`. El problema que aborda es la automatización completa de un juego de decisiones secuenciales con observaciones estructuradas, horizonte largo y reglas complejas, sin usar modelos de lenguaje.

La relevancia práctica está en su eficiencia: entrena íntegramente en un simulador headless escrito en Rust, alcanza un 84,6 % de victorias en 10.000 partidas de retención con el mazo Red y apuesta White, frente al 19,5 % del agente heurístico incluido en el simulador como referencia. La arquitectura combina un Transformer de 4 capas (ancho 128, 4 cabezas) como codificador del estado, una GRU de 128 unidades como memoria entre fases y cuatro cabezas expertas (selección de ciega, juego, tienda y sobre) más una cabeza crítica de valor compartida.

El proyecto es un ejemplo reproducible de pipeline completo RL: clonado de comportamiento desde una heurística y posteriormente PPO recurrente en nueve fases. El checkpoint publicado es la última fase (`final200`), con 200 millones de pasos de entorno y entrenamiento en cinco mazos y las ocho dificultades. Su pequeño tamaño (7,9 MB) permite ejecutarlo en CPU, lo que lo hace útil como caso de estudio para quienes diseñan agentes RL sobre entornos propios.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 4 capas (ancho 128, 4 cabezas) como codificador + GRU de 128 unidades + 4 cabezas expertas (fase) + cabeza de valor compartida |
| Parametros totales | 1.968.585 (float32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (estado codificado como tokens: un token por run, carta, joker, consumible y oferta de tienda o sobre) |
| Tipos de cuantizacion | no disponible (checkpoint en float32) |
| Idiomas soportados | no disponible (modelo de RL sobre estado estructurado, sin texto) |
| Licencia | MIT |
| Formato de pesos | `final200.pt` (PyTorch, pickle-based; compatible con `torch.load(..., weights_only=True)`), 7,9 MB |

## Arquitectura y entrenamiento

La red es un codificador Transformer de 4 capas con ancho 128 y 4 cabezas de atención que recibe el estado del juego como secuencia de tokens: uno para el estado global de la partida y uno por cada carta de la mano, joker, consumible y oferta de tienda o sobre. Sobre esa representación se añade una memoria recurrente GRU de 128 unidades para conservar información entre las fases de la partida. El agente dispone de cuatro cabezas expertas —selección de ciega, juego de mano, tienda y sobre— de las que se elige una según la fase activa, y compone la acción paso a paso (tipo de acción, objetivo y cartas), enmascarando las jugadas ilegales. Una única cabeza de valor compartida actúa de crítico, y todas las partes optimizan una misma recompensa.

El entrenamiento se organiza en nueve etapas: primero clonado de comportamiento desde el agente heurístico incluido en el simulador y después PPO recurrente sobre un conjunto creciente de mazos y dificultades. En la fase final `final200` se usan 200 millones de pasos de entorno, 1.024 partidas en paralelo, mazos Red, Blue, Yellow, Green y Black, las ocho dificultades con currículo automático, tasa de aprendizaje 5e-5 con decaimiento hasta el 10 %, descuento 0,997 y GAE lambda 0,95. La fase final consumió unas 7,5 horas en una RTX 5060 Ti de 16 GB, y la cadena completa aproximadamente 17 horas de GPU. El entorno se ejecuta como reimplementación headless en Rust de las reglas del juego, y la compilación se realiza con `maturin`.

## Capacidades

- Juego completo de un roguelike de póker: selección de ciega, juego de manos, gestión de descartes, compra en tienda y apertura de sobres.
- Política determinista (modo `det`) para evaluación reproducible; el checkpoint también se evalúa con semillas fijas.
- Gestión de memoria entre fases mediante GRU, necesaria para arrastrar estado a lo largo de la partida.
- Enmascaramiento de acciones ilegales: la red solo emite acciones válidas según el estado.
- Desempeño multietapa: entrena sobre cinco mazos (Red, Blue, Yellow, Green, Black) y las ocho dificultades, aunque solo se reportan resultados del mazo Red.
- Modo sin fin (endless): las partidas ganadas en White Stake llegan de media al ante 10,2 y el 27 % supera el ante 11.
- No dispone de soporte de tool calling, agentes de propósito general, ni capacidades de texto, visión o audio: es un agente específico para su simulador.

## Casos de uso

- Investigación en RL aplicado a juegos de decisiones secuenciales: el agente y el simulador headless en Rust sirven como banco de pruebas reproducible para comparar PPO recurrente frente a baselines heurísticos (19,5 % frente a 84,6 % en Red Deat / White Stake).
- Política de referencia para curricula de dificultad: el modelo reporta tasas de victoria por stake (84,6 % en White hasta 2,9 % en Gold), útil como línea base al diseñar currículos automáticos.
- Estudio de arquitecturas recurrentes con Transformer + GRU en horizontes largos: el diseño de un solo codificador con cuatro cabezas expertas y una memoria GRU es un patrón reutilizable para entornos con fases.
- Enseñanza de PPO recurrente: las configuraciones de las nueve etapas están publicadas en `configs/final200` y la documentación de entrenamiento detalla hiperparámetros, lo que facilita reproducir la cadena completa en GPU de gama media.
- Prototipado de simuladores de juego en Rust: el repositorio incluye un simulador headless cuya puntuación de manos coincidió con el juego real en 4.009 de 4.010 manos deterministas, lo que lo convierte en una referencia para validar implementaciones de reglas.
- Generación de datos de partidas: ejecutando el checkpoint en modo determinista se pueden registrar trazas (estados, acciones, recompensas) para entrenar o depurar otros agentes.
- Evaluación de robustez mediante re-runs: la política se puede reevaluar con el comando `scripts/evaluate.py` sobre el conjunto holdout de 10.000 partidas o con `evaluate_model` desde Python.

## Benchmarks y rendimiento

Datos declarados por el autor (`final200`) sobre el simulador Balatro-style, mazo Red y apuesta White, 10.000 partidas de retención, política determinista. Las métricas no están verificadas (`verified: false`). El re-run se hizo sobre los primeros 1.000 juegos de la retención con el checkpoint publicado en una CPU Apple M3 (error estándar hasta ~1,6 puntos porcentuales).

| Stake | Win rate, 10.000 partidas | Re-run, primeros 1.000 |
|---|---:|---:|
| White | 84,6 % | 85,7 % |
| Red | 77,0 % | 74,6 % |
| Green | 46,1 % | 45,0 % |
| Black | 38,7 % | 41,6 % |
| Blue | 36,1 % | 37,1 % |
| Purple | 12,6 % | 13,1 % |
| Orange | 7,1 % | 7,7 % |
| Gold | 2,9 % | 3,1 % |

Referencias adicionales declaradas por el autor: la heurística escrita a mano del simulador gana el 19,5 % de partidas en Red Deck / White Stake; en modo endless (corte en ante 12), las partidas ganadas en White alcanzan de media el ante 10,2 y el 27 % supera el ante 11. No se han publicado benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Inferencia trivial en tamaño: el checkpoint está en float32 y pesa 7,9 MB (1.968.585 parámetros), por lo que cabe en cualquier CPU o GPU.
- Reproducción del re-run: se documenta ejecución en CPU Apple M3; también hay instrucciones para CUDA 12.8 con `make setup` y `make setup-train` en el repositorio.
- Entrenamiento: la fase final se ejecutó en una RTX 5060 Ti de 16 GB; la cadena completa de nueve etapas consumió ~17 horas de GPU.
- Despliegue: no es un modelo `transformers`; requiere el simulador y el código del repositorio `yusufozdil/Ai-Learns-Play-Balatro`, Rust (`rustup`) y `uv`. Se instala con `maturin develop --release` y se carga con `load_checkpoint` o `torch.load(..., weights_only=True)`.
- Latencia y throughput: no disponibles en la información proporcionada (se reporta tiempo de entrenamiento, no de inferencia).
- No aplican opciones como vLLM, llama.cpp, Ollama o TGI, porque no es un modelo de lenguaje sino un agente RL cargado mediante el código del simulador.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Entorno | Licencia | Rendimiento declarado |
|---|---|---|---|---|---|
| `yus-e/ai-learns-balatro` (`final200`) | RL (Transformer + GRU + PPO) | 1.968.585 | Balatro-style simulator (Red/White) | MIT | 84,6 % win rate en 10.000 partidas |
| Heurística del simulador (baseline del mismo repo) | Reglas escritas a mano | no disponible | Igual que el anterior | MIT (dentro del repo) | 19,5 % win rate en Red/White |

No se han encontrado otros modelos comparables en la información disponible.

## Limitaciones y advertencias

- Los resultados provienen del simulador: la puntuación de manos coincidió con el juego real en 4.009 de 4.010 manos deterministas, pero eso valida el cálculo de puntos, no la tasa de victoria; en el juego real las cifras pueden diferir.
- Solo se reportan resultados del mazo Red. El agente se entrenó sobre cinco de los quince mazos, por lo que en mazos no vistos se espera un rendimiento inferior.
- Alta dificultad: en Purple Stake o superior gana menos de 1 de cada 7 partidas; en Gold Stake, 2,9 %.
- Reproducibilidad del entrenamiento: recetas idénticas variaron alrededor de 3 puntos porcentuales de win rate entre semillas.
- Carga de pesos: `load_checkpoint` usa la carga pickle-based de PyTorch; solo debe aplicarse a archivos de confianza. El archivo también se abre con `torch.load(..., weights_only=True)`.
- Licencia MIT para el modelo y el repositorio; proyecto fan no oficial, sin afiliación ni respaldo de LocalThunk ni Playstack; Balatro es una marca de sus propietarios y el modelo no contiene activos, código ni texto del juego.
- Sin soporte multilingüe ni de texto: no es un modelo de lenguaje y no puede usarse fuera de su simulador.
- Aviso sobre la ficha original: las etiquetas think no aparecen en la model card y no aplican aquí.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yus-e/ai-learns-balatro
- Repositorio de código, simulador y receta de entrenamiento: https://github.com/yusufozdil/Ai-Learns-Play-Balatro
- Configuraciones de la fase final: https://github.com/yusufozdil/Ai-Learns-Play-Balatro/tree/main/configs/final200
- Notas de entrenamiento: https://github.com/yusufozdil/Ai-Learns-Play-Balatro/blob/main/docs/design/training.md
- Licencia MIT: https://github.com/yusufozdil/Ai-Learns-Play-Balatro/blob/main/LICENSE
- Instalador de Rust: https://rustup.rs
- Gestor de entornos y paquetes uv: https://github.com/astral-sh/uv
