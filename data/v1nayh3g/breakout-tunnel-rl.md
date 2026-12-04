# v1nayh3g/breakout-tunnel-rl

## Resumen

breakout-tunnel-rl es un artefacto de investigación en aprendizaje por refuerzo profundo distribuido publicado por el usuario v1nayh3g en Hugging Face. No es un modelo de lenguaje: es un agente QR-DQN (Quantile Regression Deep Q-Network) entrenado sobre Atari Breakout con el entorno ALE, cuyo objetivo es estudiar por qué el Q-learning escalar se estanca antes del conocido "túnel" de Breakout y cómo el RL distribuido acelera ese descubrimiento. El repositorio incluye los pesos en PyTorch, resultados de ablaciones controladas y herramientas de interpretabilidad basadas en saliencia por perturbación.

El trabajo se presenta como un estudio minimalista de primeros principios (unas 450 líneas de código RL central, sin Ray ni TensorFlow) con una semilla fija (595), retornos multi-paso de n=3 y un buffer de repetición de 400k transiciones en uint8. La contribución técnica principal es la combinación de 32 cuantiles QR-DQN, LayerNorm estilo PQN y NoisyNets factorizadas, junto con la corrección de un comportamiento inesperado de `ale_py` que reiniciaba el muro de ladrillos en cada pérdida de vida.

El modelo es relevante ahora como material docente y de reproducibilidad: documenta de forma explícita una escalera causal de ablaciones, un fallo de implementación del entorno que invalidaba evaluaciones previas y una mejora de 2,35× en la mediana al corregirlo. Su tamaño de repositorio es de 0,1 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red Q dueling con cabezas factorizadas, 32 cuantiles QR-DQN, LayerNorm (PQN) y NoisyLinear; entrada de un solo frame uint8 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; observación de un frame por paso, retornos multi-paso n=3 |
| Tipos de cuantizacion | no disponible (pesos PyTorch en precisión de entrenamiento) |
| Idiomas soportados | no disponible (agente sobre Atari Breakout, sin entrada de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (checkpoint nativo); tamano del repo 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura es una red Q dueling con dos cabezas: valor de estado y ventaja por acción, con capas `NoisyLinear` factorizadas para exploración y `LayerNorm` inspirada en PQN para estabilidad. Sobre esa base se añade una cabeza de regresión por cuantiles que predice 32 cuantiles de la distribución de retorno Z(s,a) en lugar de un valor escalar, sin proyección C51 ni SumTree PER. La entrada es un único frame uint8, con retornos multi-paso de n=3 y un buffer de repetición de 400k transiciones (2,82 GB).

El entrenamiento se realizó con semilla fija 595 y evaluación inmutable de 100 episodios sin recorte sobre 5 vidas (`eval_seed=11037`). La escalera de ablaciones va de R0 (doble dueling 3-step con buffer de 100k) a R5, que reanuda desde R4 y cambia a `episodic_life=False, life_loss_info=True` con relanzamiento FIRE de 3 pasos, manteniendo los ladrillos intactos entre vidas y truncando el bootstrapping TD en la pérdida de vida. Los tiempos de GPU reportados son de 0,26 h a 1,44 h en una RTX 4070 para entre 1,75M y 5M pasos.

## Capacidades

- Juego de Atari Breakout con política entrenada para 5 vidas continuas y muro de ladrillos persistente.
- Descubrimiento del túnel: rendimiento máximo registrado de 343 en evaluación y 312 en la tabla de resultados.
- Razonamiento anticipatorio implícito: la política planifica trayectorias para colocar la bola por encima del muro.
- Interpretabilidad integrada: mapas de saliencia por perturbación (oclusión gaussiana por lotes en GPU), ventaja dueling A(s,a) y retorno futuro por cuantiles Z(s,a*).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible en el sentido de LLM; el agente opera sobre el entorno ALE.
- Capacidades multilingües: no disponible.
- Capacidades especiales: modo de evaluación continuo de 5 vidas, visualización de la distribución de retornos y reproducción de ablaciones.

## Casos de uso

- Docencia de RL distribuido: el repositorio sirve como ejemplo ejecutable de QR-DQN con 32 cuantiles en unas 450 líneas, adecuado para explicar por qué la media escalar falla en retornos bimodales.
- Investigación en interpretabilidad: los mapas de saliencia por perturbación y la ventaja dueling permiten analizar qué píxeles guían cada acción en un entorno visual clásico.
- Reproducción de ablaciones: la escalera R0–R5 con semilla fija y evaluación inmutable permite verificar la contribución de LayerNorm, NoisyNets y QR-DQN de forma aislada.
- Auditoría de entornos: el hallazgo sobre `ale_py.AtariVectorEnv(episodic_life=True)` documenta un fallo que reinicia el muro en cada vida, útil para revisar pipelines de evaluación propios.
- Base para extensiones: el agente puede reanudarse con `--total_steps 6000000` para explorar regímenes de 300–500 limpiezas de muro y estudiar la curva de aprendizaje.
- Demostración interactiva: el Space y la demo web permiten visualizar la evolución en cuatro etapas y el interior de la red sin entrenar nada.
- Comparación de algoritmos: sirve como referencia para contrastar DQN escalar, doble dueling y QR-DQN bajo el mismo presupuesto de pasos.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en `results.tsv` (no verificados de forma independiente):

| Run | Cambio clave | Protocolo | Pasos | Media | Mediana | Max | Tunel (>=200) | Tiempo GPU (RTX 4070) |
|---|---|---|---:|---:|---:|---:|---:|---:|
| R0_prior_100k | Baseline escalar con buffer de 100k | 5 vidas continuas | 1,75M | 45,18 | 40,0 | 249 | 2,0% | 1,44 h |
| R1_scalar | Buffer limpio de 400k, doble dueling 3-step | 1 vida x5 | 2,0M | 100,96 | 97,5 | 152 | 0,0% | 0,26 h |
| R2_stable | + LayerNorm (PQN) + NoisyLinear | 1 vida x5 | 2,0M | 103,07 | 101,5 | 159 | 0,0% | 0,38 h |
| R3_qrdqn | + QR-DQN de 32 cuantiles | 1 vida x5 | 2,0M | 110,21 | 110,5 | 174 | 0,0% | 0,36 h |
| R4_hero | QR-DQN extendido | 1 vida x5 | 5,0M | 148,46 | 148,0 | 193 | 0,0% | 0,97 h |
| R5_tunnel | ALE con ladrillos persistentes, 5 vidas | 5 vidas continuas | +2,0M | 96,09 | 94,0 | 312 (343 pico) | 4,0% | 0,34 h |

Hallazgos reportados: con el mismo presupuesto de 2M pasos, R3 alcanzó 22,9 a 250k pasos frente a 8,1 de R2, y 105,3 a 1,5M frente a 58,2 de R2 y 70,7 de R1. La corrección del protocolo de vidas llevó a R5 de 52,9 a 96,09 de media y 94,0 de mediana, con avances de túnel de 312–343 en 20 minutos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el buffer de repetición de 400k transiciones uint8 ocupa 2,82 GB de memoria del sistema, no de GPU.
- GPU recomendadas: RTX 4070 es la utilizada en los experimentos; cualquier GPU con soporte PyTorch y memoria suficiente para la red y el buffer debería servir.
- Cabe en GPU de consumo: sí, el entrenamiento completo se ejecutó en una RTX 4070 en menos de 1,5 h por ejecución.
- Opciones de despliegue: PyTorch nativo; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un agente RL).
- Latencia y throughput: no disponibles; los tiempos de entrenamiento reportados van de 0,26 h a 1,44 h según la ejecución.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| breakout-tunnel-rl (R5) | QR-DQN sobre Atari Breakout | no disponible | no aplica | Media 96,09; mediana 94,0; max 343 | MIT | Hugging Face y demo web |
| DQN escalar (R0) | DQN doble dueling 3-step | no disponible | no aplica | Media 45,18; mediana 40,0; max 249 | MIT (misma familia) | Incluido en el estudio |
| DQN con LayerNorm y NoisyNets (R2) | DQN estabilizado | no disponible | no aplica | Media 103,07; mediana 101,5; max 159 | MIT (misma familia) | Incluido en el estudio |
| QR-DQN extendido (R4) | QR-DQN 5M pasos | no disponible | no aplica | Media 148,46; mediana 148,0; max 193 | MIT (misma familia) | Incluido en el estudio |

No se dispone de comparación con agentes externos de referencia (por ejemplo, implementaciones de CleanRL o Dopamine) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el agente está especializado exclusivamente en Breakout; no generaliza a otros juegos ni tareas.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero la política puede fallar en estados poco representados, como vidas 2–5 con muro parcialmente destruido.
- Limitaciones de contexto o idioma: sin entrada de texto ni capacidades multilingües; la observación es un único frame uint8.
- Restricciones de licencia: MIT permite uso comercial y modificación, pero el autor no ofrece garantías ni verificación independiente de los resultados.
- Caveat de producción: el hallazgo sobre `episodic_life=True` en `ale_py 0.12` invalida evaluaciones previas (R1–R4) y debe revisarse en cualquier pipeline que use ese parámetro.
- Los benchmarks están declarados como no verificados (`verified: false`) y proceden de una sola semilla; la varianza entre semillas no se documenta.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/v1nayh3g/breakout-tunnel-rl
- Demo interactiva: https://v1nayh3g.github.io/breakout-tunnel-rl/
- Space interactivo: https://huggingface.co/spaces/v1nayh3g/breakout-tunnel-mind
- Resultados de ablaciones: `results.tsv` en el repositorio del modelo
- Referencia de saliencia por perturbación: Greydanus et al. (2018), "Visualizing and Understanding Atari Agents" (citado en la model card; enlace no disponible)
