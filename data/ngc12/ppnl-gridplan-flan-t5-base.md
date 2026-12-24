# NGC12/ppnl-gridplan-flan-t5-base

## Resumen

NGC12/ppnl-gridplan-flan-t5-base es un repositorio de checkpoints de modelos sequence-to-sequence ajustados para tareas de planificacion de rutas en rejillas (path planning), verificacion de planes y reparacion de planes defectuosos. Lo desarrolla el autor NGC12 (Grupo 5 del proyecto AIAA 4051, *Can Explicit Verification and Feedback Help a Small LM Fix Its Own Path Plans?*) y se construye sobre `google/flan-t5-base` y `facebook/bart-base`. El problema que aborda es la planificacion de rutas sobre mapas de rejilla de 6x6 en el entorno PPNL (single-goal), donde un modelo pequeno debe generar una ruta, verificar si es valida y, en caso contrario, repararla con feedback explicito.

El diseno separa tres roles: un generador que traduce la descripcion del mapa a una ruta con acciones `up`, `down`, `left` y `right`; un verificador que responde `valid` o `invalid | step=N | reason=TYPE` (con los tipos `obstacle`, `out_of_bounds`, `invalid_action` y `goal_not_reached`); y un reparador que recibe el mapa, la ruta fallida y el feedback para emitir una nueva ruta. El repositorio contiene 21 checkpoints (18 de Flan-T5-base y 3 de BART-base) que cubren las 32 combinaciones de cinco interruptores del sistema (`own_mistakes`, `step_tracking`, `doubt_feedback`, `review_then_fix` y `guard`). Es relevante ahora porque documenta de forma reproducible un flujo de generacion-verificacion-reparacion con resultados de ablacion, aunque con el caveat importante de que el baseline BART colapso durante el entrenamiento y no es utilizable.

El modelo base es transformer encoder-decoder de tipo T5 (Flan-T5-base) con 3 checkpoints por rol en el caso principal, y el repositorio pesa 19,5 GB. El contexto maximo y los parametros activos no se detallan en la informacion disponible; el entrenamiento se realizo con 4.000 filas de entrenamiento por sistema y tres epocas sobre una NVIDIA H100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Flan-T5-base; BART-base para los checkpoints BART) |
| Parametros totales | No disponible en la model card (heredado de Flan-T5-base) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (implicito por el tag `safetensors` del repositorio) |

## Arquitectura y entrenamiento

Se trata de un modelo sequence-to-sequence de tipo transformer encoder-decoder basado en `google/flan-t5-base`, con checkpoints adicionales sobre `facebook/bart-base` para comparar el baseline. El repositorio empaqueta 21 checkpoints organizados en carpetas que coinciden con los nombres de checkpoint de `config.py` en el paquete de entrega: generador, verificador y reparador, cada uno en variantes de baseline, `own-mistakes-tracking`, `own-mistakes-verdict`, `synthetic-tracking`, `doubt-feedback-review`, `doubt-feedback-plan`, `synthetic-review` y `synthetic-plan`. Los verificadores `own-mistakes-tracking` y `synthetic-tracking` trazan el movimiento paso a paso antes de emitir el veredicto; los reparadores `review-then-fix` revisan la ruta fallida antes de escribir la nueva, mientras que los `plan` solo escriben la ruta.

El entrenamiento usa tres epocas, tamano de lote 4, AdamW con learning rate 3e-4, weight decay 0.01 y gradient clipping en 1.0, conservando el ultimo epoch. Los generadores Flan-T5 y todos los roles BART emplean un 6 % de warmup con decaimiento lineal; los verificadores y reparadores Flan-T5 usan learning rate constante. Cada sistema se entrena con 4.000 filas: 2.000 para generacion, 1.200 para verificacion y 800 para reparacion, con particion de mapas por disposicion de obstaculos (las copias rotadas o reflejadas permanecen en el mismo split). El entrenamiento se ejecuto en una NVIDIA H100 con Python 3.11, torch 2.8.0 y transformers 4.57.6. El pipeline completo combina los tres modelos con interruptores de sistema y, opcionalmente, un "guard" que no es un modelo: lee el mapa verdadero y bloquea movimientos ilegales mientras el reparador escribe.

## Capacidades

- Generacion de rutas en rejillas 6x6 (y evaluacion sin reentrenamiento en 7x7) a partir de descripciones de mapa, usando las acciones `up`, `down`, `left` y `right`.
- Verificacion de planes: emite `valid` o `invalid | step=N | reason=TYPE` con tipologia de error (`obstacle`, `out_of_bounds`, `invalid_action`, `goal_not_reached`).
- Trazado explícito paso a paso de cada movimiento antes del veredicto en las variantes `tracking`.
- Reparacion de rutas fallidas a partir del mapa, la ruta y el feedback (veredicto del verificador o feedback exacto del ejecutor).
- Flujos de auto-correccion con interruptores configurables (32 combinaciones de cinco switches: `own_mistakes`, `step_tracking`, `doubt_feedback`, `review_then_fix`, `guard`).
- Capacidades multilingues: solo ingles (`en`).
- No se documentan capacidades de tool calling, agentes genericos, vision ni audio.

## Casos de uso

- Verificacion automatica de rutas de robot movil en rejillas: el verificador clasifica si una ruta generada por un planificador es valida y localiza el paso y el tipo de fallo, lo que permite integrar un bucle de rechazo antes de ejecutar el movimiento fisico.
- Reparacion de planes defectuosos en planificacion de trayectorias: el reparador recibe la ruta fallida y el feedback y emite una ruta corregida, util cuando el planificador aguas arriba produce errores de obstaculo u `out_of_bounds`.
- Investigacion en auto-correccion de modelos pequenos: el repositorio documenta ablaciones de verificacion y feedback (comparando feedback del verificador frente a feedback exacto del ejecutor) con codigo reproducible para studyar cuando el feedback explicito ayuda a un modelo pequeño.
- Prototipado de sistemas de agentes sobre entornos de planificacion: el pipeline de tres roles (generar, verificar, reparar) sirve como referencia para arquitecturas de bucle con criticos y validadores modulares.
- Generacion de datos sinteticos de errores de planificacion: los verificadores entrenados con `synthetic-tracking` y los reparadores `synthetic-review`/`synthetic-plan` pueden usarse para anotar rutas con tipos de fallo y pasos concretos en nuevos mapas.
- Evaluacion de robustez a cambios de dominio: el mismo modelo se evalua sin reentrenamiento en mapas 7x7; sirve para estudiar generalizacion de la localizacion y reparacion de errores al aumentar el tamano del mapa.
- Estudio de dinamicas de reparacion con guard: el interruptor `guard` bloquea movimientos ilegales durante la escritura; el repositorio cuantifica el efecto del guard sobre rutas resueltas y reparadas, util para ingenieria de restricciones en produccion.

## Benchmarks y rendimiento

Resultados publicados en la model card (200 mapas de test; `direct` es la ruta original, `self` usa feedback del verificador y `exec` feedback exacto del ejecutor; las rutas ID contienen un error y las OOD dos; las reparaciones usan feedback del ejecutor sobre 100 rutas invalidas por conjunto):

| Sistema | Resueltas direct / self / exec | Macro-F1 ID / OOD | Localizacion ID / OOD | Reparadas ID / OOD |
|---|---:|---:|---:|---:|
| `baseline_flan_t5` | 134 / 134 / 137 | 0.524 / 0.548 | 0.16 / 0.13 | 53 / 39 |
| `baseline_bart` | 0 / 0 / 0 | 0.333 / 0.333 | 0.00 / 0.00 | 0 / 0 |
| `baseline_with_guard` | 134 / 134 / 171 | 0.524 / 0.548 | 0.16 / 0.13 | 84 / 77 |
| `11111` (metodo completo) | 134 / 168 / 180 | 0.725 / 0.735 | 0.40 / 0.33 | 92 / 82 |
| `10101` (ablacion enfocada) | 134 / 169 / 184 | 0.465 / 0.496 | 0.05 / 0.05 | 85 / 85 |

Evaluacion zero-shot en mapas 7x7 sin reentrenamiento, con feedback del ejecutor, rutas invalidas reparadas de 100:

| Sistema | 7x7, un error | 7x7, dos errores |
|---|---:|---:|
| `baseline_flan_t5` | 30 | 23 |
| `baseline_with_guard` | 75 | 67 |
| `11111` | 80 | 73 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; al derivar de un transformer encoder-decoder base (Flan-T5-base y BART-base) el peso por checkpoint es pequeno, aunque el repositorio completo pesa 19,5 GB (21 checkpoints).
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA H100; para inferencia de un checkpoint individual no se especifica hardware recomendado.
- Encaje en GPU de consumo: no disponible explicitamente; por tamano del repositorio completo no cabe holgadamente en tarjetas de consumo, pero un checkpoint aislado (base-size) es de menor huella que el conjunto.
- Opciones de despliegue: la model card usa `transformers` (`AutoModelForSeq2SeqLM`, `AutoTokenizer`) y descarga con `hf download`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Roles | Licencia | Disponibilidad | Resultados clave |
|---|---|---|---|---|---|
| NGC12/ppnl-gridplan-flan-t5-base | Flan-T5-base / BART-base | Generador, verificador, reparador (21 checkpoints) | apache-2.0 | Hugging Face (0 descargas, 0 likes al momento de la ficha) | `11111`: 180 resueltas con feedback exec; reparadas 92/82 |
| baseline_flan_t5 (incluido) | Flan-T5-base | Verificador y reparador basicos | apache-2.0 | Incluido en el mismo repo | 137 resueltas con exec; reparadas 53/39 |
| baseline_bart (incluido) | BART-base | Verificador y reparador basicos | apache-2.0 | Incluido, colapsado | 0 resueltas; no utilizable |
| Modelos PPNL de referencia | No disponible | Planificacion en rejillas | No disponible | Repositorio de referencia citado | No disponible |

## Limitaciones y advertencias

- El baseline BART colapso durante el entrenamiento y repite una salida constante; se incluye solo para reproducir los resultados de baseline, no para uso real.
- Los resultados de test provienen de una unica semilla de entrenamiento (la semilla principal `20261124`; las semillas 1 y 2 solo miden variacion en el conjunto de desarrollo), por lo que la varianza entre ejecuciones no esta caracterizada en test.
- El idioma soportado es unicamente ingles; no hay capacidades multilingues documentadas.
- Los modelos estan especializados en mapas de rejilla 6x6 del entorno PPNL y en acciones cardinales; el rendimiento en 7x7 cae de forma notable (reparadas 80/73 frente a 92/82 en 6x6 con el metodo completo).
- Macro-F1 de localizacion bajo (0.40 / 0.33 en el mejor sistema; 0.05 / 0.05 en la ablacion `10101`), lo que indica que identificar el paso exacto del error es una tarea debil.
- El uso requiere prompts en el formato exacto de entrenamiento (definidas en `prompts.py`), y la inferencia via `transformers` con el subfolder correcto del checkpoint.
- Licencia Apache 2.0: permite uso comercial, pero no se documentan evaluaciones de sesgo ni de produccion.
- No se documentan riesgos de alucinacion especificos ni cuantizaciones compatibles; el guard depende de leer el mapa verdadero, por lo que en despliegue con mapas estimados su efecto no esta garantizado fuera de las condiciones evaluadas.

## Enlaces

- Hugging Face: https://huggingface.co/NGC12/ppnl-gridplan-flan-t5-base
- Repositorio PPNL de referencia: https://github.com/MohamedAghzal/llms-as-path-planners
- Modelo base Flan-T5-base: https://huggingface.co/google/flan-t5-base
- Modelo base BART-base: https://huggingface.co/facebook/bart-base
