# xinyunsunshine/simtooreal-stir-humNW-policies

## Resumen

`simtooreal-stir-humNW-policies` es una coleccion de checkpoints de politica robotica para una tarea de remover (stir) con cuchara, desarrollada por el usuario `xinyunsunshine`. No es un modelo de lenguaje: es una politica de imitacion con condicionamiento por objetivo (goal-conditioned) que consume observaciones visuales de camara de cabeza y muneca, junto con un clip de 12 fotogramas de objetivo, y produce acciones de control del brazo y la mano. El repositorio agrupa varias oleadas de entrenamiento (`zed1hrdl/`, `zed1hrdu/`, `v4/`) con distintos modelos de latencia y aleatorizacion de dominio.

El checkpoint mas reciente documentado es `circle_video_head_wrist_latdr_4p5cm_85k`, entrenado desde cero con latencia y domain randomization (DR), que reporta un exito estricto en simulacion de 198/262 (75,6 %) global y 153/212 (72,2 %) en conjunto retenido bajo latencia y DR. El modelo usa RGB y mascaras en vivo de cabeza y muneca, y un clip de 12 fotogramas de la vista de cabeza del profesor robotico como objetivo.

El interes actual reside en su enfoque de destilacion profesor-alumno desde un profesor de stir v4, con fisica realista (friccion dividida en la mano, cuchara de 24 g con masa y friccion aleatorizadas, empujones aleatorios) y un modelo explicito de latencia de camara. Es material de investigacion para transferencia simulacion-real, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | politica de imitacion goal-conditioned con encoder visual (cnn, dinofz, dinoe2e) y atencion cruzada sobre 12 fotogramas de objetivo; no disponible el detalle completo de la red |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 12 fotogramas de objetivo (clip fijo de condicionamiento); no disponible el horizonte de accion |
| Tipos de cuantizacion | no disponible (pesos `.pt` de PyTorch) |
| Idiomas soportados | no aplica (modelo robotico, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch); repositorio de 6,9 GB |

## Arquitectura y entrenamiento

La politica es goal-conditioned: recibe observaciones visuales (RGB y mascaras de las camaras de cabeza y, en el ultimo checkpoint, de muneca), estado propioceptivo y colas de acciones, y un clip fijo de 12 fotogramas RGB de objetivo extraido de videos de profesor humano o robotico. Sobre esas entradas aplica atencion cruzada entre la observacion y el objetivo, con distintos encoders visuales comparados en las tablas (CNN, DINOv2 congelado `dinofz`, DINOv2 end-to-end `dinoe2e`).

El entrenamiento es por destilacion desde un profesor de stir v4 sobre una pila de fisica realista: mano con friccion dividida (almohadillas 1,0-1,5; unas y carcasas 0,3-0,6 por entorno), cuchara de 24 g invertida en x con masa 20-40 g y friccion 0,3-0,7 por entorno, 16 iteraciones de solver de escena, empujones aleatorios sobre la cuchara levantada y un modelo de latencia de camara. La innovacion destacable es el modelado explicito de latencia (fija de 6 ± 1 pasos, ~100 ± 17 ms, o muestreada uniforme en 0-7 pasos) y el uso de colas de propiocepcion/accion, cuya desactivacion provoca el colapso de las metricas a lag 0.

## Capacidades

- Manipulacion robotica goal-conditioned: levantar una cuchara y remover en un bol a partir de un clip de objetivo de 12 fotogramas.
- Entrada visual multimodal: RGB y mascaras de camara de cabeza y, en el checkpoint mas reciente, de muneca.
- Tolerancia a latencia de camara: evaluada con retardo fijo de 6 ± 1 pasos y con ventana muestreada de 0-7 pasos.
- Robustez a domain randomization: variaciones de masa, friccion y empujones durante el rollout.
- Seleccion de encoder intercambiable: CNN, DINOv2 congelado y DINOv2 end-to-end.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Investigacion en transferencia simulacion-real: usar los checkpoints y las tablas de latencia/DR como linea base para estudiar el efecto del retardo de camara en politicas de imitacion.
- Destilacion profesor-alumno: reutilizar la configuracion y los pesos para entrenar alumnos desde un profesor de stir v4 con fisica realista.
- Evaluacion de encoders visuales: comparar CNN, DINOv2 congelado y DINOv2 end-to-end bajo las mismas condiciones de latencia y DR.
- Benchmark de robustez a domain randomization: emplear las variaciones de masa, friccion y empujones como suite de evaluacion reproducible.
- Desarrollo de integracion de camara de muneca: el checkpoint `circle_video_head_wrist_latdr_4p5cm_85k` sirve para probar la integracion de entrada de muneca en el nodo de politica existente, que actualmente la rechaza.
- Reproduccion de experimentos: los clips de condicionamiento, mascaras, indices de fotogramas y checksums incluidos permiten replicar la inferencia exacta del ejemplo `train_000`.

## Benchmarks y rendimiento

Resultados reportados en la model card (exito estricto en simulacion, no en hardware):

| Checkpoint / condicion | Encoder | Latencia de camara | Resultado |
|---|---|---|---|
| `circle_video_head_wrist_latdr_4p5cm_85k` (global) | no disponible | latencia + DR | 198/262 (75,6 %) |
| `circle_video_head_wrist_latdr_4p5cm_85k` (retenido) | no disponible | latencia + DR | 153/212 (72,2 %) |
| `v4_cnn_glob_xattn_fixed6_latest_60k.pt` | cnn | fija 6 ± 1 | 65,8 |
| `v4_dinofz_glob_xattn_fixed6_latest_40k.pt` | dinofz | fija 6 ± 1 | 65,0 |
| `v4_dinoe2e_glob_xattn_fixed6_latest_40k.pt` | dinoe2e | fija 6 ± 1 | 42,5 |
| `zed1hrdu` cnn RGB-only 80k | cnn | lag 0 / 3 / 6 | 89 / 97 / 88 |
| `zed1hrdu` cnn-xattn 80k | cnn | lag 0 / 3 | 72,5 / 75,8 |
| `zed1hrdu` dinofz RGB-only 60k | dinofz | lag 0 / 3 | 70,0 / 81,7 |

Las columnas sin latencia (todos los retardos desactivados) colapsan: por ejemplo, `v4_cnn_glob_xattn_fixed6_latest_60k.pt` pasa de 65,8 con latencia a 18,3 sin ella, y 15,0 con DR. La causa identificada es la desactivacion de las colas de propiocepcion/accion, no el retardo de camara.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 6,9 GB e incluye multiples checkpoints, no un unico modelo.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: pesos PyTorch (`.pt`) cargados por el nodo de politica de stir del autor; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a una politica robotica).
- Latencia y throughput: el pipeline fijo debe mantenerse en torno a 100 ms de antiguedad de imagen (piso de image-age); el modelo asume latencia de accion/propiocepcion de ~1-2 pasos en el robot real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `simtooreal-stir-humNW-policies` | no disponible | 12 fotogramas de objetivo | 75,6 % global / 72,2 % retenido (simulacion) | MIT | Hugging Face |
| Alternativas de politica robotica comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de modelos comparables de la misma categoria con datos verificables.

## Limitaciones y advertencias

- El checkpoint mas reciente no ha sido probado en hardware real; todos los resultados son de simulacion.
- El nodo de politica de stir existente solo acepta entrada de cabeza y rechaza checkpoints con muneca; requiere integracion de camara de muneca.
- Los checkpoints de `v4/` son intermedios (no los mejores) y se entrenaron desde la pose de inicio por defecto del brazo, no desde la pose de despliegue de las oleadas `zed1hr*`.
- Los clips de objetivo de `v4/` son de profesor humano y la cuchara empieza girada (inversion en x), lo que difiere de otras carpetas.
- A lag 0 con todas las latencias desactivadas, el agarre se invierte ~180° y la tarea no puntua; es un artefacto de evaluacion, pero invalida esas metricas como referencia de despliegue.
- Las armas de latencia fija dependen del retardo de camara (barrido 0/4/6/8 → 17/49/61/64 con colas activas), por lo que el pipeline debe mantenerse cerca de 100 ms.
- Sin capacidades linguisticas, de razonamiento general ni de tool calling; no aplica el uso como modelo de texto.
- Licencia MIT permite uso comercial, pero no hay evidencia de robustez fuera del entorno simulado descrito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xinyunsunshine/simtooreal-stir-humNW-policies
- Clip de condicionamiento de 12 fotogramas (`train_000`): https://huggingface.co/xinyunsunshine/simtooreal-stir-humNW-policies/resolve/2ccdec0051e6e9b98c6eaab0a5c2d4e23de20f61/circle_video_head_wrist_latdr_4p5cm_85k/assets/conditioning_videos/train_000_goal12_preview.mp4
- Fotogramas PNG y mascaras: https://huggingface.co/xinyunsunshine/simtooreal-stir-humNW-policies/tree/2ccdec0051e6e9b98c6eaab0a5c2d4e23de20f61/circle_video_head_wrist_latdr_4p5cm_85k/assets/global12/frames/train_000
- Orden e indices de fotogramas: https://huggingface.co/xinyunsunshine/simtooreal-stir-humNW-policies/blob/2ccdec0051e6e9b98c6eaab0a5c2d4e23de20f61/circle_video_head_wrist_latdr_4p5cm_85k/assets/global12/train_000_goal12.json
- README del checkpoint de muneca: https://huggingface.co/xinyunsunshine/simtooreal-stir-humNW-policies/blob/main/circle_video_head_wrist_latdr_4p5cm_85k/README.md
