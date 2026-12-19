# UnikAILab/graphite-1

## Resumen

Graphite 1 es un modelo de pesos abiertos desarrollado por UnikAILab que implementa la arquitectura BIB-3 (Organismic AI), un diseno que prescinde por completo de retropropagacion: no utiliza `requires_grad`, ni `.backward()`, ni optimizadores de PyTorch, ni transporte de pesos en la asignacion de credito. Con 130.971.926 parametros totales en el repositorio y 56.129.508 parametros activos, el modelo se entrena mediante plasticidad local con credito de tres factores, trazas de elegibilidad y mecanismos inspirados en neurociencia (hipocampo, estriado y cerebelo).

El modelo cubre cinco dominios entrenados (conversacion byte-level, Pong, dron 6-DoF, Humanoid-v5 y ajedrez) y expone tres sockets de aprendizaje en vivo (computer, minecraft, npc) que se entregan sin entrenar. Segun la model card, el entrenamiento completo se realizo en 39,9 minutos sobre una unica GPU Tesla T4 con un pico de 2,10 GB de VRAM, lo que resulta relevante como prueba de concepto de entrenamiento sin backpropagation en hardware de consumo.

Su interes actual reside en la linea de investigacion de aprendizaje local y credit assignment sin transporte de pesos, alternativa a la retropropagacion clasica. No es un modelo de lenguaje de proposito general: su modulo de lenguaje es un cortex byte-level de 4 capas x 768 con vocabulario de 258 tokens UTF-8 y memoria de 8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BIB-3 (plasticidad local con credito de tres factores, trazas de elegibilidad, feedback alignment `B_l`, nucleo residual local-credit, cerebelo con modelo del mundo y MPPI) |
| Parametros totales | 130.971.926 (metadatos del Hub) |
| Parametros activos | 56.129.508 |
| Longitud de contexto | No disponible (el cortex de lenguaje usa `memory=8` a nivel de byte) |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, 524,0 MB en fp32) |

## Arquitectura y entrenamiento

Graphite 1 se construye sobre BIB-3, una arquitectura de IA organismica que sustituye la retropropagacion por plasticidad local. El mecanismo central combina plasticidad local con compuerta de dopamina de tres factores, trazas de elegibilidad, paso acotado de factor unico de Elsayed, feedback alignment `B_l` de Akrout, ganancia por neurona con `NeuronGain`/`GainReplay`, lecciones episodicas de tipo hipocampo, Q-learning del estriado solo durante fases de sueno y un cerebelo que mantiene un modelo del mundo hacia delante con lookahead MPPI. La asignacion de credito no realiza transporte de pesos y no mantiene estado de optimizador por sinapsis.

La estructura se divide en dos componentes: un nucleo sensoriomotor compartido de 8 x 768 con credito local, compartido entre Pong, dron, Humanoid-v5, ajedrez y los tres sockets listos para entrenar; y un cortex de lenguaje dedicado de 4 x 768, byte-level (258 tokens UTF-8, `memory=8`), separado para evitar que la prediccion MSE de control y la prediccion cross-entropy de bytes interfieran en la misma capa oculta. La model card declara una auditoria de cero backpropagation con 0 tensores `requires_grad=True` y 0 tensores no finitos en los 4 nucleos, los 8 sockets de cuerpo, las copias separadas del estriado, el cerebelo y el cortex de lenguaje. El entrenamiento se realizo en 2.394,5 segundos (39,9 minutos) sobre una Tesla T4 con pico de 2,10 GB de VRAM.

## Capacidades

- Generacion de texto a nivel de byte en ingles mediante el cortex `TalkBody` (vocabulario de 258 tokens UTF-8), entrenado sobre una mezcla 50/50 de TinyStories y TinyShakespeare.
- Control de politicas en entornos de refuerzo: Pong (`BatchedPong`), dron 6-DoF (`BatchedQuadrotor`) y Humanoid-v5 de MuJoCo (17 grados de libertad, 348 observaciones, 17 acciones).
- Juego de ajedrez con politica sin busqueda y con evaluacion a 1 ply usando critico propio sobre `python-chess`.
- Aprendizaje en vivo mediante sockets conectables (`computer`, `minecraft`, `npc`), aunque en esta version se entregan a 0 ticks y no se reclaman como entrenados.
- Modelo del mundo hacia delante con planificacion MPPI en el cerebelo (confianza reportada de 0,994 en la tarea de hover del dron).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Investigacion en aprendizaje local sin retropropagacion: el modelo sirve como referencia reproducible para comparar plasticidad local con credito de tres factores frente a backpropagation clasica, con auditoria verificada de cero `requires_grad` y entrenamiento completo en una T4.
- Control de bajo nivel en simulacion robotica: el nucleo sensoriomotor compartido puede evaluarse en tareas de hover y seguimiento de waypoints en `BatchedQuadrotor`, donde reporta distancias medias de 0,90 m y 1,26 m frente a 2,19 m y 2,46 m de la politica aleatoria.
- Experimentos de locomocion en MuJoCo: Humanoid-v5 con 17 DoF y 348 observaciones sirve para estudiar politicas aprendidas con plasticidad local, con retorno medio de 327,3 frente a 99,8 de la linea base aleatoria.
- Evaluacion de politicas de ajedrez sin busqueda: util como banco de pruebas para medir politica bruta y critico propio sobre `python-chess`, con tasas de victoria del 90,0% frente a un jugador aleatorio.
- Modelado de lenguaje a nivel de byte en corpus pequenos: el cortex `TalkBody` permite experimentar con prediccion byte-level en flujos mixtos de narrativa corta y texto teatral, con 2,641 bpc en TinyShakespeare held-out.
- Prototipado de agentes con aprendizaje en vivo: los sockets `computer`, `minecraft` y `npc` estan pensados para entrenarse localmente tras la descarga, lo que permite estudiar aprendizaje continuo en entornos nuevos sin reentrenar el nucleo.
- Docencia y divulgacion de arquitecturas alternativas: el codigo y los tests publicados en GitHub, junto con el bundle `v0.2`, permiten reproducir el pipeline completo en hardware de consumo.

## Benchmarks y rendimiento

Resultados verificados con `learn=False` y evaluacion aislada mediante `eval_scope()`, segun la model card:

| Dominio | Entorno | Metrica | Graphite 1 | Baseline |
|---|---|---|---:|---:|
| Talk | TinyShakespeare (split 90/10 por bytes) | bpc held-out (menor es mejor) | 2,641 (46,6% acc) | Bigram 3,468 / Random 8,000 |
| Pong (vs tracker) | `BatchedPong` | Win / Return rate | 100,0% / 100,0% | Random 9,8% / 30,6% |
| Pong (vs random) | `BatchedPong` | Win / Return rate | 79,4% / 79,1% | Random 48,4% / 30,8% |
| Dron 6-DoF (hover) | `BatchedQuadrotor` | Rew / dist / tilt / crashes | +0,916 / 0,90 m / 0,32 rad / 1,97 | Random +0,695 / 2,19 m / 0,39 rad / 1,06 |
| Dron 6-DoF (waypoints) | `BatchedQuadrotor` | Rew / dist / tilt / crashes | +0,749 / 1,26 m / 0,30 rad / 1,84 | Random +0,605 / 2,46 m / 0,36 rad / 0,91 |
| Humanoid-v5 | MuJoCo 17-DoF (348 obs, 17 act) | Mean return / length | 327,3 / 62,2 | Random 99,8 / 21,4 |
| Chess (policy vs random) | `python-chess` (40 partidas) | W / D / L (dif. material) | 90,0% / 2,5% / 7,5% (+21,25) | Random |
| Chess (1-ply vs random) | `python-chess` (40 partidas) | W / D / L (dif. material) | 55,0% / 20,0% / 25,0% (+3,30) | Random |
| Chess (1-ply vs greedy) | `python-chess` (20 partidas) | W / D / L (dif. material) | 0,0% / 100,0% / 0,0% (-0,50) | Greedy capturer |
| Chess (policy vs greedy) | `python-chess` (20 partidas) | W / D / L (dif. material) | 0,0% / 100,0% / 0,0% (-16,50) | Greedy capturer |

Notas de la model card: la comparacion de Talk con el informe de referencia de BIB-3 Base (2,682 bpc con vocabulario de 65 caracteres sobre 300k caracteres) no es comparable y se excluye de la columna de baseline. En Pong frente al tracker, `n=5` puntos decididos es una muestra pequena; la metrica mas solida es `210/210` retornos sin fallo. En ajedrez se corrigio un bug del evaluador original de Kaggle que mapeaba `mat_diff > 2` a victoria de blancas incluso jugando con negras. No se han publicado resultados de benchmarks en la informacion disponible para tareas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en fp32 ocupan 524,0 MB; el entrenamiento reportado alcanzo un pico de 2,10 GB de VRAM en una Tesla T4.
- GPU recomendadas: Tesla T4 (entrenamiento completo en 39,9 minutos segun la model card); por tamano, cabe en cualquier GPU consumer con al menos 2-3 GB de VRAM libre, aunque no se publican requisitos minimos oficiales.
- Cabe en GPU consumer: si, dado el tamano del checkpoint en fp32 (0,5 GB) y el pico de 2,10 GB durante entrenamiento.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; la libreria declarada es `graphite1`, con codigo y tests en el repositorio de GitHub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Graphite 1 (UnikAILab) | 130,97 M totales / 56,13 M activos | No disponible (memoria byte = 8) | Plasticidad local sin backprop, multi-dominio RL + lenguaje byte-level | MIT | Hugging Face + GitHub |
| BIB-3 Base (referencia citada en la model card) | No disponible | No disponible | Misma familia BIB-3, cortex de lenguaje con vocabulario de 65 caracteres | No disponible | No disponible |
| Modelos de lenguaje byte-level de tamano similar | No disponible | No disponible | Transformers con backpropagation | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer comparativas cuantitativas con alternativas de la misma categoria. La unica referencia directa es BIB-3 Base, cuyo resultado de 2,682 bpc no es comparable por diferencias de vocabulario y flujo de datos.

## Limitaciones y advertencias

- El modulo de lenguaje es byte-level, solo en ingles y con memoria de 8 a nivel de byte; no es adecuado para generacion de texto de proposito general ni para contextos largos.
- Los sockets `computer`, `minecraft` y `npc` se entregan a 0 ticks y no se reclaman como entrenados; cualquier uso en esos dominios requiere entrenamiento local previo.
- En ajedrez, la politica bruta y la evaluacion a 1 ply empatan por repeticion quintuple contra un capturador greedy (20/20 tablas), con diferencia de material negativa (-16,50 en politica bruta); el modelo no juega ajedrez competitivo.
- La victoria del 100% en Pong frente al tracker se apoya en `n=5` puntos decididos; la metrica robusta es el retorno de 210/210 bolas.
- Riesgo de alucinacion en el cortex de lenguaje: no se documentan evaluaciones de factualidad ni mecanismos de RLHF/DPO; el entrenamiento es sobre TinyStories y TinyShakespeare.
- Sesgos conocidos: no se documentan analisis de sesgo; el corpus de entrenamiento es limitado y en ingles.
- Restricciones de licencia: MIT permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales en la model card.
- Caveats de produccion: no hay soporte documentado para tool calling, agentes, vision ni audio; no se publican latencias, throughput ni opciones de cuantizacion; el proyecto tiene 0 descargas y 0 likes en el Hub, sin senales de adopcion externa.
- La fecha de creacion del repositorio en el Hub es 2026-12-19, posterior a la fecha habitual de evaluacion, lo que conviene verificar antes de citar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/UnikAILab/graphite-1
- Codigo y tests (GitHub): https://github.com/tgakathunderr/graphite-1
- Release `v0.2`: https://github.com/tgakathunderr/graphite-1/releases/tag/v0.2
