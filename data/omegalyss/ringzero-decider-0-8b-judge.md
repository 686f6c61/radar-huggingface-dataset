# omegalyss/ringzero-decider-0.8b-judge

## Resumen

`ringzero-decider-0.8b-judge` es un ajuste fino mediante LoRA del modelo `Mapika/decider-0.8b`, desarrollado por el usuario omegalyss (vinculado al proyecto ringzero de tcsenpai). Su funcion es actuar como juez de fin de turno dentro del sistema operativo experimental ringzero, un SO x86-64 cuyo modelo de lenguaje se ejecuta en ring 0. El modelo lee un turno de agente (peticion del usuario, llamadas a herramientas con sus resultados y cualquier intercambio y/N, sin la respuesta final) y elige una de cinco categorias: `done`, `not run yet`, `wrong tool`, `looping` u `only asked or answered`.

Es relevante porque demuestra un caso de uso muy acotado de modelos pequenos (0,8B) como clasificadores de estado en bucles de agentes, con una mejora sustancial frente al modelo base en deteccion de turnos fallidos (AUROC de 0,92-0,96 frente a 0,56-0,70 del base). No es un modelo de proposito general: su entrenamiento y evaluacion se limitaron a trazas de turnos de ringzero en ingles e italiano, y su comportamiento fuera de ese entorno no ha sido probado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta `qwen3_5_text`), 24 bloques con capas lineales; ajuste fino LoRA sobre `Mapika/decider-0.8b` |
| Parametros totales | 0,8B (segun el nombre del modelo y el modelo base; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; la exportacion a Q8_0 se hace con `--max-seq-len 2048` |
| Tipos de cuantizacion | bf16 (pesos fusionados); Q8_0 en el formato del motor ringzero (`boot/judge.asmbin`) |
| Idiomas soportados | Ingles e italiano (aproximadamente mitad y mitad en los datos de entrenamiento) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (modelo fusionado bf16) y adaptador LoRA PEFT en `lora/` |

## Arquitectura y entrenamiento

El modelo parte de `Mapika/decider-0.8b` y se ajusta con LoRA de rango 16 y alpha 32 sobre las 186 matrices lineales de los 24 bloques (10,8 M de parametros entrenables). El entrenamiento usa AdamW con tasa de aprendizaje 2e-4, 30 pasos de calentamiento y decaimiento coseno, durante 3 epocas de 125 lotes de unos 8k tokens, con entropia cruzada sobre la letra de la opcion. El checkpoint seleccionado es la epoca 3, con el mejor AUROC de validacion (0,932).

Los datos constan de 3.768 filas de entrenamiento: 1.508 turnos reales de ringzero etiquetados a partir de sus veredictos de evaluacion y 2.260 sinteticos generados a partir de turnos correctos (accion eliminada, cambiada por otra herramienta o repetida) para equilibrar las cinco etiquetas. La validacion usa 408 turnos reales de otras familias de peticiones, con particion por familia de peticion. El adaptador LoRA incluido en `lora/` se recupero del modelo fusionado mediante SVD de rango 16 de la diferencia entre pesos fusionados y base, y se verifico contra el modelo fusionado.

## Capacidades

- Clasificacion de turnos de agente en cinco categorias: `done`, `not run yet`, `wrong tool`, `looping` y `only asked or answered`.
- Calculo de probabilidad de objetivo alcanzado como P(done) + P(only asked or answered).
- Lectura de estados estructurados que incluyen la peticion del usuario, las llamadas a herramientas con resultados y los intercambios y/N.
- Soporte bilingue ingles-italiano en el dominio de trazas de ringzero.
- Exportacion verificada al formato Q8_0 del motor ringzero (`boot/judge.asmbin`, SHA-256 `f03078dd0e8d3e45422708d6f168bd911e01b858a01933e1f8e8cde5a0107211`).
- No se documentan capacidades de generacion abierta, razonamiento general, codigo, matematicas, vision, tool calling ni agentes fuera del rol de juez descrito.

## Casos de uso

- Juez de fin de turno en bucles de agentes dentro de ringzero: tras un turno con llamadas a herramientas, el modelo puntua si el objetivo se alcanzo y, por debajo de un umbral por modelo (0,35 para el agente 4B, 0,75 para el 2B), el kernel muestra una pista y concede al agente como maximo 2 rondas adicionales de herramientas.
- Deteccion de bucles en agentes: la etiqueta `looping` permite identificar turnos que repiten la misma accion y cortar la iteracion antes de consumir recursos.
- Identificacion de herramienta incorrecta: la etiqueta `wrong tool` senala turnos donde el agente eligio una herramienta inadecuada, util para diagnostico y para disparar reintentos.
- Analisis offline de trazas de agentes: el modelo puede clasificar lotes de turnos historicos para medir tasas de fallo por familia de peticiones y comparar versiones del agente.
- Filtrado de conjuntos de datos de agentes: al etiquetar turnos como correctos o fallidos, sirve para depurar trazas antes de usarlas en entrenamiento o evaluacion.
- Verificacion de paridad entre implementaciones: el mismo modelo en Hugging Face y en el motor Q8_0 de ringzero produjo el mismo veredicto en 40 de 40 estados de paridad, lo que lo hace util como referencia de portabilidad.

## Benchmarks y rendimiento

Evaluacion sobre turnos retenidos del conjunto de evaluacion de produccion (195 por modelo de agente: 29 turnos fallidos del 4B y 57 del 2B). Recall de turnos fallidos juzgados como "no alcanzado" con un umbral que mantiene los falsos "no" en turnos correctos en torno al 5%:

| Modelo | AUROC, turnos 4B | AUROC, turnos 2B | Recall, turnos 4B | Recall, turnos 2B |
|---|---:|---:|---:|---:|
| decider-0.8b, stock | 0,56 | 0,70 | 7% | 26% |
| **este juez** | **0,92** | **0,96** | **55-57%** (5% falsos no) | **79%** (4-6% falsos no) |

Dentro del SO (Q8_0, 380 peticiones por modelo): mismo veredicto que el modelo de Hugging Face en 40 de 40 estados de paridad, unos 0,65 s por turno juzgado con 8 nucleos invitados, 16 de 23 turnos fallidos del 4B y 53 de 57 del 2B marcados. Como disparador de reintentos aun no compensa: los turnos totalmente correctos suben 0,3 puntos en cada modelo, porque el agente rara vez corrige un turno marcado; por eso se distribuye desactivado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 0,8B de parametros en bf16 el peso ocupa aproximadamente 1,6 GB, y el repositorio completo ocupa 1,5 GB.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer con 2-3 GB de VRAM libre deberia poder cargar los pesos en bf16 o cuantizados.
- Cabe en GPU consumer: si, por el tamano del modelo (0,8B), aunque el autor no publica pruebas de despliegue fuera de ringzero.
- Opciones de despliegue: transformers (carga como `DecisionModel` de decider), PEFT para el adaptador LoRA, y el motor propio de ringzero en formato Q8_0 (`boot/judge.asmbin`).
- Latencia y throughput: unos 0,65 s por turno juzgado en ringzero con 8 nucleos invitados (Q8_0, 380 peticiones por modelo). No hay datos de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (AUROC en turnos 4B/2B) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ringzero-decider-0.8b-judge | 0,8B | No disponible (exportacion a 2048) | 0,92 / 0,96 | Apache-2.0 | Hugging Face y ringzero (Q8_0) |
| Mapika/decider-0.8b (base) | 0,8B | No disponible | 0,56 / 0,70 | No disponible en la informacion | Hugging Face |
| Otros jueces de agentes de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la informacion disponible otros modelos comparables de la misma categoria (jueces de fin de turno para bucles de agentes).

## Limitaciones y advertencias

- Calibrado sobre turnos de los agentes Qwen3.5 stock; ringzero 0.1.2 y posteriores incluyen agentes systemist con menos fallos y posiblemente distintos, y no se ha vuelto a medir con ellos.
- Los turnos fallidos del 4B en ingles se detectan con menos frecuencia (4 de 11 o 12) que los italianos (12 de 17).
- Intervalos de recall amplios por el tamano de la muestra (29 y 57 turnos fallidos): el 55% en el 4B corresponde a un intervalo de 38 a 72%.
- Evaluacion con una sola ejecucion y una sola semilla.
- Comportamiento fuera de ringzero no probado; el modelo espera el diseno de estado y la lista de opciones de ringzero.
- Como disparador de reintentos no mejora de forma apreciable la tasa de exito (subida de 0,3 puntos), por lo que se distribuye desactivado por defecto (`!set judge on` para activarlo).
- Los datos de entrenamiento no estan publicados por ahora.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados; el modelo es un clasificador de cinco opciones, no un generador abierto.
- Licencia Apache-2.0, igual que el modelo base, sin restricciones adicionales documentadas para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omegalyss/ringzero-decider-0.8b-judge
- Modelo base: https://huggingface.co/Mapika/decider-0.8b
- Repositorio ringzero: https://github.com/tcsenpai/ringzero
- Exportacion Q8_0 en Pleistocene/ringzero: https://huggingface.co/Pleistocene/ringzero
