# tolo-one/tolo-wm-baselines

## Resumen

Tolo world model baselines es una coleccion de modelos de mundo (world models) de pequeno tamano entrenados para predecir el siguiente fotograma de episodios de video generados por el motor Tolo, condicionados por acciones. El repositorio lo publica el usuario tolo-one y contiene cinco variantes de modelos de prediccion de video (cuatro de ellas, en realidad, dos arquitecturas con distintas semillas y estrategias de entrenamiento) mas un modelo de dinamica inversa que infiere teclas y movimientos de raton a partir de cinco fotogramas. El objetivo es servir como linea base reproducible para investigacion en modelos de mundo, no como un modelo de lenguaje de proposito general.

La relevancia de esta publicacion es metodologica: ofrece puntos de referencia cuantitativos (LPIPS a 0,5 s y 2 s) frente a un baseline trivial de copiar el ultimo fotograma, con codigo de entrenamiento y evaluacion publicados. Los modelos son muy pequenos (entre 2,0 y 4,0 millones de parametros), trabajan sobre resolucion 128x72 a 10 fps y se distribuyen bajo licencia MIT. No dispone de pipeline declarado en Hugging Face ni de soporte multilingue, ya que no procesa texto.

Se trata, por tanto, de artefactos de investigacion orientados a la prediccion visual y a la estimacion de acciones, utiles para quien quiera reproducir o comparar arquitecturas de world modeling en un dominio acotado (el motor Tolo), no para tareas de generacion de lenguaje, codigo o dialogo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con modulacion FiLM de acciones (variantes regression); difusion EDM con planos de accion (variantes diffusion); red de dinamica inversa (idm) |
| Parametros totales | 3,9 M (regression-v1 y sus semillas), 4,0 M (diffusion-v2 y diffusion-v2-own-frame), 2,0 M (idm) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; ventana de prediccion evaluada de 0,5 s y 2 s a 10 fps (5 y 20 fotogramas); el modelo de dinamica inversa consume 5 fotogramas |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch), con fichero `SHA256SUMS` para verificacion de integridad |

## Arquitectura y entrenamiento

El repositorio agrupa tres familias de modelos. Las variantes `regression-v1` emplean una U-Net de 3,9 M de parametros con modulacion FiLM de las acciones y una perdida de regresion, y se publican tres ejecuciones (semilla original, semilla 11 y semilla 23) para medir variabilidad. Las variantes `diffusion-v2` (4,0 M) usan difusion EDM con planos de accion; una de ellas (`diffusion-v2-own-frame`) se entrena parcialmente sobre sus propias predicciones, una forma de exposicion a errores autoregresivos. El modelo `idm.pt` (2,0 M) resuelve dinamica inversa: estima teclas y movimientos de raton a partir de cinco fotogramas.

Todos los modelos se entrenan exclusivamente con el dataset `tolo-one/tolo-wm-episodes`, compuesto por episodios del motor Tolo. La evaluacion se realiza sobre 50 niveles reservados a resolucion 128x72 y 10 fps, con LPIPS como metrica (menor es mejor). No se documentan en la informacion disponible el numero de tokens o fotogramas de entrenamiento, la composicion exacta del dataset ni el uso de RLHF/DPO, que por otra parte no aplican a este tipo de modelo.

## Capacidades

- Prediccion del siguiente fotograma condicionada por acciones en un entorno de video 2D a 128x72 y 10 fps.
- Modelado de mundo para planificacion o simulacion dentro del motor Tolo.
- Prediccion a corto plazo (0,5 s) y a medio plazo (2 s) con metricas LPIPS publicadas.
- Dinamica inversa: inferencia de teclas y movimientos de raton a partir de cinco fotogramas consecutivos (`idm.pt`).
- Generacion por difusion (EDM) con planos de accion, con mayor nitidez pero menor fidelidad al control del raton.
- Entrenamiento con exposicion a predicciones propias (`diffusion-v2-own-frame`) para mitigar el error acumulado.
- No soporta tool calling, function calling, agentes de texto, razonamiento simbolico ni capacidades multilingues.

## Casos de uso

- Reproduccion de lineas base en investigacion de world models: el codigo y los informes de cada ejecucion permiten replicar los resultados LPIPS y comparar nuevas arquitecturas contra estos puntos de referencia.
- Evaluacion de modelos de prediccion de video: los scripts `wm_eval.py` permiten puntuar modelos propios sobre los 50 niveles reservados con la misma metrica y resolucion.
- Estudio de trade-offs regresion frente a difusion: las dos familias publicadas permiten analizar el compromiso entre nitidez y fidelidad al control (la regresion sigue los controles pero difumina; la difusion mantiene nitidez pero ignora en gran medida el raton).
- Analisis de variabilidad entre semillas: las tres ejecuciones de `regression-v1` permiten estimar la dispersion de resultados (LPIPS entre 0,312 y 0,319 a 0,5 s).
- Investigacion en dinamica inversa: `idm.pt` sirve para estudiar la recuperacion de acciones a partir de observaciones, util en aprendizaje por imitacion o etiquetado automatico de episodios.
- Entrenamiento con datos sinteticos: el modelo puede generar rollouts sinteticos del entorno Tolo para aumentar datos de entrenamiento de otros agentes, asumiendo las limitaciones de fidelidad documentadas.
- Docencia y prototipado: al caber en cualquier GPU consumer y pesar 0,1 GB el repositorio, es adecuado para experimentos rapidos en entornos con recursos limitados.

## Benchmarks y rendimiento

Resultados publicados en la model card (LPIPS, menor es mejor; 50 niveles reservados, 128x72, 10 fps):

| Modelo | Parametros | LPIPS a 0,5 s | LPIPS a 2 s |
|---|---|---|---|
| `regression-v1.pt` | 3,9 M | 0,312 | 0,425 |
| `regression-v1-seed11.pt` | 3,9 M | 0,319 | 0,413 |
| `regression-v1-seed23.pt` | 3,9 M | 0,317 | 0,425 |
| `diffusion-v2.pt` | 4,0 M | 0,391 | 0,490 |
| `diffusion-v2-own-frame.pt` | 4,0 M | 0,374 | 0,440 |
| `idm.pt` | 2,0 M | no disponible | no disponible |
| Baseline copiar ultimo fotograma | — | 0,376 | 0,464 |

Las variantes de regresion superan al baseline trivial en ambos horizontes; `diffusion-v2` queda por debajo del baseline a 0,5 s (0,391 frente a 0,376) y a 2 s (0,490 frente a 0,464), mientras que `diffusion-v2-own-frame` mejora ligeramente al baseline a 0,5 s (0,374) pero no a 2 s (0,440 frente a 0,464, donde si mejora). No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje, que no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para cualquiera de las variantes (3,9-4,0 M de parametros en `regression` y `diffusion`; 2,0 M en `idm`), sin contar el coste de activaciones a 128x72.
- GPU recomendadas: cualquier GPU consumer moderna sirve; no se requiere A100 ni H100. Una RTX 4090 o una RTX 3060 son mas que suficientes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con soporte CUDA, e incluso en CPU para inferencia puntual.
- Opciones de despliegue: scripts PyTorch propios del repositorio (`scripts/wm_eval.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Tamano del repositorio: 0,1 GB, por lo que el despliegue y la distribucion son triviales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tolo wm baselines (regression-v1) | 3,9 M | 0,5-2 s a 10 fps | LPIPS 0,312 / 0,425 | MIT | Hugging Face + GitHub |
| Tolo wm baselines (diffusion-v2-own-frame) | 4,0 M | 0,5-2 s a 10 fps | LPIPS 0,374 / 0,440 | MIT | Hugging Face + GitHub |
| Baseline copiar ultimo fotograma | 0 | — | LPIPS 0,376 / 0,464 | — | Referencia interna |
| Otros world models de video de proposito general | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de comparaciones con otros world models publicos (por ejemplo, modelos de prediccion de video de mayor escala), por lo que la comparativa se limita al baseline interno y a las variantes del propio repositorio.

## Limitaciones y advertencias

- Dominio muy acotado: entrenados solo con episodios del motor Tolo; no generalizan a otros entornos sin reentrenamiento.
- Resolucion y tasa de fotogramas bajas (128x72, 10 fps), insuficientes para aplicaciones de video de calidad.
- Las variantes de regresion difuminan la imagen; las de difusion mantienen nitidez pero ignoran en gran medida el control del raton, segun la propia model card.
- `diffusion-v2` rinde peor que el baseline trivial de copiar el ultimo fotograma en ambos horizontes evaluados.
- No es un modelo de lenguaje: no genera texto, codigo ni mantiene dialogos; no soporta tool calling ni agentes.
- Sin soporte multilingue declarado ni metadatos de idioma.
- Riesgo de alucinacion visual: al ser modelos generativos, pueden producir fotogramas plausibles pero incorrectos respecto a la dinamica real del entorno.
- Sin datos publicados sobre sesgos, composicion del dataset de entrenamiento ni evaluacion fuera de distribucion.
- Licencia MIT: permite uso comercial y modificacion, pero el repositorio no incluye garantias ni soporte; verificar los hashes de `SHA256SUMS` antes de usar los pesos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/tolo-one/tolo-wm-baselines
- Dataset de episodios: https://huggingface.co/datasets/tolo-one/tolo-wm-episodes
- Codigo de entrenamiento y evaluacion: https://github.com/tolodotone/tolo-wm
- Articulo de investigacion: https://tolo.one/research
- Informe run 1: https://github.com/tolodotone/tolo-wm/blob/main/results/wm-baseline-v1/README.md
- Informe run 2: https://github.com/tolodotone/tolo-wm/blob/main/results/wm-diffusion-idm-v1/README.md
- Informe run 3: https://github.com/tolodotone/tolo-wm/blob/main/results/wm-night-v1/README.md
