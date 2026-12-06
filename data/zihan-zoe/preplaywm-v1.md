# Zihan-Zoe/preplaywm-v1

## Resumen

PreplayWM v1 es un conjunto de checkpoints de dinámica inversa (inverse dynamics) de tipo post-hoc, desarrollado por el autor Zihan-Zoe, que se acoplan sobre modelos del mundo JEPA preentrenados y completamente congelados (`quentinll/lewm-*` e `INTACT-JEPA`) para mejorar la planificación en entornos de robótica y control. En lugar de entrenar un modelo del mundo desde cero, el repositorio aporta únicamente los pesos ligeros del módulo `BlockLatentIDM` (6,0 MB en total) más las estadísticas de normalización de acciones y los umbrales de calibración `err_q99`, de modo que no es necesario descargar los 250 GB de vídeo bruto para reproducir los resultados.

El modelo resuelve un problema concreto: los planificadores basados en optimización como CEM (Cross-Entropy Method) requieren cientos o miles de evaluaciones del modelo del mundo (NFE) para producir una acción, lo que resulta caro en robótica. PreplayWM v1 propone un módulo de dinámica inversa que, dado un estado latente actual y un objetivo latente, predice directamente la acción, reduciendo el número de evaluaciones del modelo del mundo en torno a 1.400 veces en promedio (de 50 NFE a 1 en el mejor caso) manteniendo o mejorando la tasa de éxito.

La relevancia actual reside en su carácter plug-and-play: funciona sobre cuatro entornos de `stable-worldmodel` (`TwoRoom-v1`, `ReacherDMControl-v0`, `PushT-v1` y el UR5e 3D de 6 grados de libertad `OGBCube-v0`) sin modificar un solo peso del modelo del mundo subyacente, y con una licencia MIT que facilita su reutilización comercial. No es un modelo de lenguaje, sino un componente de planificación para políticas robóticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modulo de dinamica inversa `BlockLatentIDM` post-hoc sobre modelos del mundo JEPA congelados |
| Parametros totales | No disponible (pesos de 1,5 MB por checkpoint, 6,0 MB en total) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre estados latentes de 192 dimensiones) |
| Tipos de cuantizacion | No disponible (checkpoints PyTorch en coma flotante, sin variantes GGUF) |
| Idiomas soportados | No aplica (modelo de control robotic; no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

PreplayWM v1 no entrena un modelo del mundo propio, sino un modulo de dinamica inversa que se inserta sobre los checkpoints oficiales congelados de LeWM e INTACT-JEPA. Cada `BlockLatentIDM` mapea un estado latente de 192 dimensiones a una accion de 10 dimensiones (25 en el caso de `OGBCube-v0`, que corresponde a un brazo UR5e de 6 grados de libertad). El repositorio incluye cuatro checkpoints, uno por entorno, de 1,5 MB cada uno.

El entrenamiento es de tipo post-hoc y cycle-consistent: el modulo se entrena para predecir la accion que, al aplicarse sobre el modelo del mundo congelado, reproduce el estado latente objetivo. El repositorio aporta ademas `action_scalers_and_stats.json`, que almacena las medias y escalas exactas del `StandardScaler`, el valor `\bar{\delta}` y los umbrales automaticos `err_q99` para los cuatro entornos, lo que permite reproducir las tablas de resultados sin descargar el video bruto de 250 GB. No se dispone de informacion sobre el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO, dado que no es un modelo de lenguaje.

## Capacidades

- Planificacion de acciones en entornos de control continuo y discreto: `TwoRoom-v1`, `ReacherDMControl-v0`, `PushT-v1` y `OGBCube-v0`.
- Prediccion directa de acciones a partir de pares de estados latentes (dinamica inversa) sin necesidad de optimizacion iterativa.
- Acoplamiento plug-and-play sobre modelos del mundo JEPA congelados (`quentinll/lewm-*` e `INTACT-JEPA`) sin reentrenar ni modificar pesos del modelo base.
- Reduccion drastica del coste de planificacion: hasta 1.756 veces menos evaluaciones del modelo del mundo que CEM en `ReacherDMControl-v0`.
- Soporte de planificacion multi-paso mediante el parametro `P` (por ejemplo, `P=3` o `P=10`), que mejora la tasa de exito en entornos dificiles.
- Calibracion automatica de umbrales de error (`err_q99`) y normalizacion de acciones incluidas en el repositorio.
- No soporta generacion de texto, codigo, vision general ni tool calling: es un componente especifico de control robotic.

## Casos de uso

- Planificacion en robotica de manipulacion: el modulo predice acciones directamente sobre el espacio latente del modelo del mundo, adecuado para tareas como `PushT-v1` donde se requiere empujar un objeto a una posicion objetivo con precision.
- Control de brazos roboticos de 6 grados de libertad: el checkpoint `ogbcube_block_idm.pt` mapea estados latentes de 192 dimensiones a acciones de 25 dimensiones para el UR5e en `OGBCube-v0`, util en tareas de alcance y posicionamiento 3D.
- Navegacion en entornos con habitaciones: `tworoom_block_idm.pt` permite planificar trayectorias en `TwoRoom-v1` alcanzando el 100 % de exito con `P=0`, apropiado para agentes moviles en espacios interiores.
- Aceleracion de pipelines de evaluacion: al sustituir CEM por la prediccion directa de acciones, se reducen las evaluaciones del modelo del mundo en mas de 1.400 veces, lo que abarata la evaluacion a gran escala de politicas sobre modelos JEPA congelados.
- Investigacion en modelos del mundo: sirve como modulo de referencia para comparar planificadores basados en optimizacion frente a dinamica inversa aprendida, sin necesidad de reentrenar el modelo base.
- Reproducibilidad de experimentos: las estadisticas de calibracion incluidas permiten reproducir las tablas del paper con solo 6 MB de pesos y los checkpoints oficiales congelados, util para validacion independiente en laboratorios con recursos limitados.
- Despliegue en entornos con restricciones de computo: al no requerir el video bruto ni reentrenamiento, el modulo puede integrarse en flujos de evaluacion sobre GPU de consumo.

## Benchmarks y rendimiento

Resultados publicados en la model card (tasas de exito y reduccion de NFE del modelo del mundo frente a CEM):

| Benchmark | Suite 1A (LeWM+CEM → Ours P=0) | Suite 1B (CEM / INTACT → LeWM+Ours P=0) | INTACT congelado (Native → INTACT+Ours P=0) | Reduccion NFE vs. CEM |
|---|---|---|---|---|
| `TwoRoom-v1` | 78,0 % → 100,0 % | 0 % / 4 % → 94,0 % (100 % con P=3) | 4,0 % → 68,0 % | 1.241× (58) |
| `ReacherDMControl-v0` | 84,0 % → 100,0 % | 0 % / 12 % → 100,0 % | 12,0 % → 98,0 % | 1.756× (41) |
| `PushT-v1` | 88,0 % → 82,0 % (92 % con P=10) | 4 % / 34 % → 54,0 % (40 ms) | 34,0 % → 46,0 % | 1.440× (50) |
| `OGBCube-v0` (UR5e 3D) | 68,0 % → 100,0 % | 26 % / 56 % → 92,0 % (51 mm) | 52,0 % → 54,0 % (171× menos NFE) | 1.358× (53) |
| Media macro 4 entornos | 79,5 % → 95,5 % | 7,5 % / 25,0 % → 85,0 % (11,3× CEM) | 25,0 % → 66,5 % (+41,5 pp) | 1.440× (50) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los checkpoints suman 6,0 MB, por lo que el modulo cabe holgadamente en cualquier GPU moderna. El coste dominante es el modelo del mundo JEPA congelado subyacente, cuyos requisitos no se detallan en la informacion disponible.
- GPU recomendadas: no disponible. Dado el tamano reducido del modulo, cualquier GPU con soporte PyTorch es suficiente para el componente de dinamica inversa; el modelo del mundo base determinara el requisito real.
- Cabe en GPU de consumo: si, el modulo de 6 MB cabe en cualquier GPU de consumo; el modelo JEPA congelado debe evaluarse por separado.
- Opciones de despliegue: PyTorch nativo (los checkpoints son `.pt`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma agregada; la model card menciona 40 ms en `PushT-v1` y 51 mm de error en `OGBCube-v0`, y una reduccion de NFE del modelo del mundo de entre 1.241× y 1.756× frente a CEM.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PreplayWM v1 (este) | Dinamica inversa post-hoc sobre JEPA | 1,5 MB por checkpoint | No aplica | Media macro 95,5 % (Suite 1A), 85,0 % (Suite 1B) | MIT | Hugging Face |
| CEM (planificador clasico) | Optimizacion sobre modelo del mundo | No aplica | No aplica | Media macro 79,5 % (Suite 1A), 7,5 % (Suite 1B) | No aplica | Implementado en `stable-worldmodel` |
| INTACT-JEPA (congelado) | Modelo del mundo JEPA | No disponible | No disponible | Media macro 25,0 % (nativo) | No disponible en la informacion | Hugging Face |
| LeWM (`quentinll/lewm-*`) | Modelo del mundo JEPA | No disponible | No disponible | Base sobre la que se acopla el modulo | No disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Es un modulo de control robotic, no un modelo de lenguaje: no genera texto, codigo ni respuestas conversacionales.
- Depende de los checkpoints oficiales congelados `quentinll/lewm-*` e `INTACT-JEPA`; no incluye los pesos del modelo del mundo, que deben descargarse por separado.
- Los cuatro checkpoints estan especializados por entorno; no se documenta capacidad de generalizacion a entornos no vistos.
- En `PushT-v1` la tasa de exito con `P=0` baja del 88,0 % al 82,0 % respecto a CEM, por lo que la mejora no es uniforme en todos los entornos.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma, dado que no es un modelo generativo de lenguaje.
- La licencia MIT permite uso comercial, pero el uso de los modelos del mundo subyacentes queda sujeto a sus propias licencias, no cubiertas por este repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.
- No se documentan resultados de benchmarks fuera de los cuatro entornos de `stable-worldmodel`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Zihan-Zoe/preplaywm-v1
- Checkpoints oficiales LeWM: https://huggingface.co/quentinll/lewm-tworooms, https://huggingface.co/quentinll/lewm-reacher, https://huggingface.co/quentinll/lewm-pusht, https://huggingface.co/quentinll/lewm-cube
- Dataset PreplayWM-OOD: mencionado en la model card como repositorio de menos de 1 MB (no se proporciona URL directa)
- No se han encontrado papers, blogs, repos de codigo ni demos adicionales en la informacion disponible.
