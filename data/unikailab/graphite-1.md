# UnikAILab/graphite-1

## Resumen

Graphite 1 es un modelo de pesos abiertos desarrollado por UnikAILab que implementa la arquitectura BIB-3 (Organismic AI), un diseno que elimina por completo la retropropagacion: no hay `requires_grad=True`, no se usa `.backward()`, no hay `torch.optim` ni transporte de pesos en la asignacion de credito. En su lugar emplea plasticidad local de tres factores con compuerta dopaminergica, trazas de elegibilidad y alineamiento de retroalimentacion.

El modelo es multimodal en sentido amplio pero no generativo-visual: cubre cinco dominios entrenados (conversacion byte-level, Pong, dron 6-DoF, Humanoid-v5 y ajedrez) y expone tres sockets de aprendizaje en vivo (computer, minecraft, npc) que el autor declara sin entrenar. Segun los metadatos del Hub, los pesos completos suman 130.971.926 parametros, con 56.129.508 parametros activos en el checkpoint `model.safetensors` (524 MB en fp32). Se entreno en 39,9 minutos sobre una unica Tesla T4 de Kaggle con un pico de 2,10 GB de VRAM.

Su relevancia reside en demostrar que un sistema multi-dominio con aprendizaje local puede entrenarse en hardware consumer y publicarse con auditoria verificable de cero retropropagacion, lo que lo convierte en un caso de estudio para investigacion en plasticidad local y aprendizaje continuo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BIB-3 (Organismic AI): plasticidad local dopaminergica de tres factores, trazas de elegibilidad, feedback alignment, nucleo compartido 8x768 y cortex de lenguaje 4x768 byte-level |
| Parametros totales | 130.971.926 (metadatos del Hub) |
| Parametros activos | 56.129.508 (checkpoint `model.safetensors`, 524,0 MB en fp32) |
| Longitud de contexto | No disponible (cortex `TalkBody` con `memory=8` a nivel de byte) |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Libreria | graphite1 |
| Tamano del repositorio | 0,5 GB |
| Pipeline | reinforcement-learning |

## Arquitectura y entrenamiento

BIB-3 combina varios mecanismos de aprendizaje local: plasticidad local de tres factores con compuerta dopaminergica, trazas de elegibilidad, paso acotado de factor unico de Elsayed, alineamiento de retroalimentacion `B_l` de Akrout, ganancias por neurona con `NeuronGain` y `GainReplay`, lecciones episodicas en un modulo `Hippocampus`, Q-learning en un `Striatum` que solo actua durante el sueno y un `Cerebellum` que mantiene un modelo del mundo hacia delante con lookahead MPPI.

La arquitectura separa dos componentes: un nucleo sensorimotor compartido de 8x768 con credito local, reutilizado por Pong, dron, Humanoid-v5, ajedrez y los tres sockets pendientes de entrenar; y un cortex de lenguaje dedicado de 4x768 byte-level (vocabulario UTF-8 de 258 tokens, `memory=8`) que se mantiene aislado para que la prediccion MSE de control y la prediccion cross-entropy de bytes no interfieran en la misma capa oculta.

El entrenamiento del dominio de lenguaje mezclo al 50/50 TinyStories y TinyShakespeare con particion 90/10 de bytes. La auditoria de cero retropropagacion verifico 0 tensores con `requires_grad=True` y 0 tensores no finitos (NaN/Inf) en los cuatro nucleos, los ocho sockets, las copias separadas del `Striatum`, el `Cerebellum` y el cortex `Talk`. No se reporta numero total de tokens de entrenamiento ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto a nivel de byte en ingles mediante el cortex `TalkBody` (vocabulario UTF-8 de 258 tokens).
- Control de politica en entornos de refuerzo: Pong, dron 6-DoF (hover y waypoints), Humanoid-v5 de MuJoCo (17 grados de libertad, 348 observaciones, 17 acciones).
- Juego de ajedrez con politica directa y con busqueda de 1 ply usando critico propio.
- Aprendizaje en vivo: tres sockets (`computer`, `minecraft`, `npc`) adjuntos a 0 ticks, entrenables localmente tras la descarga; no se reclaman como entrenados.
- Aprendizaje local sin retropropagacion, con plasticidad activable o desactivable (`learn=False` durante evaluacion).
- Modelo del mundo hacia delante con lookahead MPPI en el modulo `Cerebellum` (confianza reportada de 0,994 en el dominio de dron).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: no disponible como capacidad documentada.
- Capacidades multilingues: solo ingles.
- Vision, audio y modo de razonamiento explicito: no disponibles.

## Casos de uso

- Investigacion en aprendizaje local sin retropropagacion: el modelo sirve como referencia reproducible para estudiar plasticidad dopaminergica de tres factores y feedback alignment, con auditoria publica de cero `requires_grad` y pesos verificables.
- Control de robots y vehiculos simulados: el nucleo sensorimotor de 8x768 controla un cuadricoptero 6-DoF con 0,90 m de distancia media al objetivo en hover (frente a 2,19 m de la politica aleatoria) y 1,26 m en seguimiento de waypoints, lo que lo hace util como punto de partida para tareas de navegacion en simulacion.
- Locomocion en MuJoCo: Humanoid-v5 con retorno medio de 327,3 y longitud de episodio de 62,2, aproximadamente 3,3x el retorno aleatorio, adecuado para experimentos de control continuo con 17 actuadores.
- Agentes de juego de tablero: politica de ajedrez sin busqueda que gana el 90,0% de las partidas contra un jugador aleatorio (40 partidas, diferencia material media +21,25), util para prototipos de evaluacion de politicas con `python-chess`.
- Aprendizaje continuo en entornos personalizados: los sockets `computer`, `minecraft` y `npc` permiten entrenar localmente dominios nuevos sobre el nucleo compartido sin reentrenar desde cero, lo que encaja en flujos de investigacion con presupuesto de computo reducido.
- Modelado de lenguaje a nivel de byte en corpus pequenos: con 2,641 bpc en TinyShakespeare held-out frente a 3,468 de un bigrama, es adecuado para experimentos educativos de modelado de secuencias con vocabulario UTF-8 de 258 tokens.
- Prototipado en hardware consumer: el entrenamiento completo cupo en 2,10 GB de VRAM de una Tesla T4 en 39,9 minutos, por lo que el modelo es viable para laboratorios con una sola GPU de gama media.

## Benchmarks y rendimiento

Evaluaciones con aprendizaje desactivado (`learn=False`, `eval_scope()` aislado) y presupuestos de pasos identicos a las lineas base.

| Dominio | Entorno | Metrica | Graphite 1 | Baseline |
|---|---|---|---:|---:|
| Talk | TinyShakespeare (90/10 bytes) | bpc held-out | 2,641 (46,6% acc) | Bigram 3,468 / Random 8,000 |
| Pong (vs tracker) | BatchedPong | Win / Return rate | 100,0% / 100,0% | Random 9,8% / 30,6% |
| Pong (vs random) | BatchedPong | Win / Return rate | 79,4% / 79,1% | Random 48,4% / 30,8% |
| Dron 6-DoF (hover) | BatchedQuadrotor | Rew / dist / tilt / crashes | +0,916 / 0,90 m / 0,32 rad / 1,97 | +0,695 / 2,19 m / 0,39 rad / 1,06 |
| Dron 6-DoF (waypoints) | BatchedQuadrotor | Rew / dist / tilt / crashes | +0,749 / 1,26 m / 0,30 rad / 1,84 | +0,605 / 2,46 m / 0,36 rad / 0,91 |
| Humanoid-v5 | MuJoCo 17-DoF | Retorno medio / longitud | 327,3 / 62,2 | 99,8 / 21,4 |
| Ajedrez (politica vs random) | python-chess (40 partidas) | W / D / L (dif. material) | 90,0% / 2,5% / 7,5% (+21,25) | aleatorio |
| Ajedrez (1-ply vs random) | python-chess (40 partidas) | W / D / L (dif. material) | 55,0% / 20,0% / 25,0% (+3,30) | aleatorio |
| Ajedrez (1-ply vs greedy) | python-chess (20 partidas) | W / D / L (dif. material) | 0,0% / 100,0% / 0,0% (-0,50) | capturador greedy |
| Ajedrez (politica vs greedy) | python-chess (20 partidas) | W / D / L (dif. material) | 0,0% / 100,0% / 0,0% (-16,50) | capturador greedy |

Notas del autor: la comparacion de Talk no es equiparable al informe de referencia de BIB-3 Base (2,682 bpc con vocabulario de 65 caracteres sobre 300k caracteres), que se excluye deliberadamente. En Pong contra tracker, `n = 5` puntos decididos es una muestra pequena; la metrica mas solida es 210/210 devoluciones sin fallos. En ajedrez con 1-ply contra greedy, las 20 partidas terminaron en tablas por `FIVEFOLD_REPETITION`.

## Requisitos de hardware

- VRAM de entrenamiento reportada: pico de 2,10 GB en una Tesla T4 de Kaggle, con 39,9 minutos (2.394,5 s) para el entrenamiento completo.
- VRAM de inferencia: no disponible de forma explicita; el checkpoint `model.safetensors` ocupa 524,0 MB en fp32 y el repositorio completo 0,5 GB, por lo que cabe con holgura en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: Tesla T4 (entrenamiento verificado); cualquier GPU consumer con al menos 4 GB de VRAM es suficiente para inferencia.
- Opciones de despliegue: la libreria propia `graphite1` y el codigo del repositorio de GitHub; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con modelos de la misma categoria (plasticidad local o aprendizaje sin retropropagacion). Los unicos datos comparativos son frente a lineas base internas (politica aleatoria, bigrama, capturador greedy) recogidas en la seccion de benchmarks.

## Limitaciones y advertencias

- El cortex de lenguaje solo soporta ingles y opera a nivel de byte con vocabulario UTF-8 de 258 tokens; no hay datos de calidad en otros idiomas.
- La longitud de contexto no esta documentada; el parametro `memory=8` del `TalkBody` sugiere una ventana muy corta a nivel de byte.
- Los sockets `computer`, `minecraft` y `npc` estan adjuntos a 0 ticks y el autor declara explicitamente que no deben considerarse entrenados.
- En ajedrez, la politica directa y la busqueda de 1 ply empatan el 100% de las partidas contra un capturador greedy (20/20 por repeticion quintuple), con diferencia material negativa (-16,50 y -0,50); el rendimiento frente a jugadores no triviales no esta evaluado.
- El resultado de Pong contra tracker se apoya en `n = 5` puntos decididos, muestra pequena que el propio autor senala como debil.
- Riesgo de alucinacion en generacion de texto: no evaluado en la informacion disponible; el modelo es byte-level y de dominio mixto (TinyStories + TinyShakespeare), no un modelo de lenguaje de proposito general.
- La licencia MIT permite uso comercial sin restricciones declaradas, pero la ausencia de evaluaciones de seguridad, sesgo o robustez en produccion supone un caveat relevante.
- El ecosistema de despliegue es propio (`graphite1`); no hay integracion documentada con servidores de inferencia estandar.
- El modelo tiene 50 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/UnikAILab/graphite-1
- Codigo y tests en GitHub: https://github.com/tgakathunderr/graphite-1
- Release v0.2: https://github.com/tgakathunderr/graphite-1/releases/tag/v0.2
- Informe tecnico (Markdown): https://github.com/tgakathunderr/graphite-1/blob/main/TECHNICAL_REPORT.md
- Informe tecnico (PDF): https://huggingface.co/UnikAILab/graphite-1/blob/main/GRAPHITE_1_TECHNICAL_REPORT.pdf
