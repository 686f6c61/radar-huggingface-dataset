# tak633b/inkling2-mini-memt

## Resumen

Inkling2-mini-memt es un sidecar de memoria externa persistente y reescribible inspirado en MemT, acoplado al modelo base thinkingmachines/Inkling-2-Mini (un MoE con bucle de 26.4B parametros en cuantizacion 3-bit MLX). Lo desarrolla el usuario tak633b y se distribuye bajo licencia Apache 2.0. El sidecar anade 294.15M parametros en BF16 (mem_heads=24) que se conectan exclusivamente a las 8 visitas logicas de atencion global del modelo base, lo que permite consolidar y recuperar informacion sin arrastrar historial de tokens en el contexto.

El problema que resuelve es la gestion de memoria a largo plazo en conversaciones y tareas de agente: en lugar de depender de una ventana de contexto creciente, el modelo escribe y reescribe un estado de memoria portable de 12.58 MB (fichero .safetensors) que puede transportarse entre sesiones. La fase 4 incorpora "reflective sleep" (consolidacion offline en dos pasadas) y un mecanismo de write-gate basado en sorpresa, ademas de transferencia conductual on-policy.

Es relevante ahora porque demuestra inferencia nativa en Apple Silicon de 24 GB (M4 MacBook Air a 15.4-18.2 tok/s, M5 MacBook Pro a 44.5-46.5 tok/s) con un pico de 12.60 GiB de RAM Metal, y porque reporta mejoras medibles en benchmarks de memoria sin historial (94.5% en dev-200 y 98.2% en la categoria mixed mas dificil). Todo el sistema se sirve mediante un servidor compatible con la API de OpenAI lanzado con uvx.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucle (looped MoE) en el modelo base; sidecar de memoria externa con 24 cabezas conectadas a 8 visitas de atencion global |
| Parametros totales | 26.4B en el modelo base; 294.15M en el sidecar MemT (BF16) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el diseno elimina la necesidad de historial de tokens) |
| Tipos de cuantizacion | 3-bit MLX (oQ3e-mtp) en el modelo base; BF16 en el sidecar |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un MoE con bucle de 26.4B parametros, distribuido en cuantizacion 3-bit MLX (oQ3e-mtp) por mlx-community. El sidecar MemT anade 294.15M parametros en BF16 con mem_heads=24 que se conectan unicamente a las 8 visitas logicas de atencion global (5_p0, 11_p0, 17_p0, 11_p1, 17_p1, 11_p2, 17_p2, 23_p0) de un total de 48 visitas de capa. Esta conexion selectiva limita el coste computacional y de memoria del mecanismo de memoria externa.

El entrenamiento del sidecar se organiza en fases. La fase 3 introduce "2-pass Sleep" y un write-gate basado en sorpresa. La fase 4 (v0.4) incorpora "Reflective Sleep" con consolidacion en dos canales y transferencia conductual on-policy, lo que permite al modelo aprender lecciones reflectivas no vistas y aplicarlas a tareas no vistas. El estado de memoria es un fichero .safetensors portable de 12.58 MB que se evalua sin historial de tokens, es decir, todos los benchmarks se obtienen unicamente a partir del estado de memoria.

## Capacidades

- Memoria externa persistente y reescribible: el modelo escribe y actualiza un estado de 12.58 MB que sobrevive entre sesiones.
- Consolidacion "reflective sleep": proceso offline en dos pasadas que reorganiza la memoria y mejora la recuperacion de hechos multi-fact.
- Write-gate basado en sorpresa: decide que informacion merece escribirse en memoria segun su novedad.
- Transferencia conductual on-policy: aplica lecciones reflectivas aprendidas a tareas no vistas (87.5% en behav_basic, igualando al teacher con contexto completo).
- Recuperacion de hechos con interferencia multi-fact: 98.2% en la categoria mixed del benchmark dev-200.
- Sobrescritura de hechos y habitos fallidos: 75.0% en behav_overwrite.
- Control de interferencia: 100% en behav_cond_neg (sin sangrado en tareas no relacionadas).
- Servidor compatible con la API de OpenAI en http://127.0.0.1:8855/v1.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.
- Idiomas: japones e ingles.

## Casos de uso

- Asistentes conversacionales con memoria entre sesiones: el estado portable de 12.58 MB permite recordar preferencias y hechos del usuario sin reenviar el historial completo, reduciendo el coste en tokens y la latencia en conversaciones largas.
- Agentes personales en Apple Silicon: el sistema se ejecuta nativamente en un M4 MacBook Air de 24 GB con un pico de 12.60 GiB, lo que permite desplegar un agente con memoria persistente en portatiles de consumo.
- Gestion de conocimiento personal: el write-gate basado en sorpresa prioriza informacion nueva, adecuado para un cuaderno o wiki personal que se actualiza incrementalmente.
- Atencion al cliente multi-turno con hechos que cambian: la capacidad de sobrescritura (43/45 en overwrite) permite actualizar datos como direcciones o estados de pedido sin que el modelo arrastre valores obsoletos.
- Investigacion en memoria de modelos: el sidecar es un banco de pruebas reproducible para estudiar consolidacion offline, write-gates y transferencia conductual sobre un MoE cuantizado.
- Evaluacion de interferencia multi-fact: la categoria mixed (98.2%) lo hace util para tareas donde muchos hechos compiten entre si, como resumen de reuniones o seguimiento de proyectos con multiples entidades.
- Prototipado rapido de APIs compatibles con OpenAI: el comando uvx levanta un servidor en un solo paso, util para integrar en pipelines de desarrollo sin infraestructura adicional.

## Benchmarks y rendimiento

Resultados en inferencia 3-bit MLX en vivo, sin historial de tokens (zero history):

| Benchmark | Fase 3 | Fase 4 (v0.4) | Notas |
|---|---|---|---|
| dev-200 overall | 175/200 (87.5%) | 189/200 (94.5%) | +7.0 pt |
| mixed (interferencia multi-fact) | 39/55 (70.9%) | 54/55 (98.2%) | +27.3 pt |
| basic / overwrite / unrelated / empty | 52/60, 44/45, 20/20, 20/20 | 52/60, 43/45, 20/20, 20/20 | Preservado |
| behavior-40 (lecciones reflectivas no vistas) | 24/40 (60.0%) | 29/40 (72.5%) | Base 50.0% / Teacher 85.0% / brecha de cuantizacion 0.0% |
| behav_basic (leccion no vista a tarea no vista) | 11/16 (68.8%) | 14/16 (87.5%) | Iguala al teacher con contexto completo (14/16) |
| behav_overwrite (actualizar habito fallido) | 5/8 (62.5%) | 6/8 (75.0%) | H100 PyTorch: 7/8 |
| behav_cond_neg (sin sangrado en tareas no relacionadas) | 8/8 (100.0%) | 8/8 (100.0%) | Interferencia cero |
| freeform-40 | 28/40 (70.0%) | 27/40 (67.5%) | mixed_hetero 15/20 (75.0%) |

Rendimiento en vivo: 15.4-18.2 tok/s en M4 MacBook Air y 44.5-46.5 tok/s en M5 MacBook Pro, con un pico de 12.60 GiB de RAM Metal (11.55 GiB activos).

## Requisitos de hardware

- VRAM/RAM unificada estimada: pico de 12.60 GiB (11.55 GiB activos) en Metal.
- Cabe en Apple Silicon de 24 GB: M4 MacBook Air (15.4-18.2 tok/s) y M5 MacBook Pro (44.5-46.5 tok/s).
- GPU recomendadas: Apple Silicon (M4, M5); no se documenta soporte para A100, H100 ni RTX 4090.
- Despliegue: libreria MLX, servidor compatible con OpenAI lanzado con uvx (inkling-memt-server) en http://127.0.0.1:8855/v1; sin dependencia de oMLX.app.
- Descarga automatica en el primer arranque del modelo base 3-bit MLX y del sidecar BF16 (561 MiB).
- Latencia y throughput: los valores anteriores son los unicos publicados; no se dispone de datos para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria externa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling2-mini-memt (este) | 26.4B base + 294.15M sidecar | no disponible | si, 12.58 MB portable | Apache 2.0 | MLX / Apple Silicon |
| Inkling-2-Mini (base) | 26.4B | no disponible | no | no disponible | MLX / Apple Silicon |
| MemT (referencia conceptual) | no disponible | no disponible | si | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a japones e ingles; no se documenta soporte de castellano.
- Solo se distribuye el sidecar MemT; los pesos del modelo base se alojan en thinkingmachines/Inkling-2-Mini y mlx-community/Inkling-2-Mini-oQ3e-mtp bajo sus propias condiciones.
- Orientado exclusivamente a Apple Silicon con MLX; no hay soporte documentado para CUDA, vLLM, llama.cpp ni TGI.
- El rendimiento en behav_overwrite (6/8) queda por debajo del resultado en H100 PyTorch (7/8), lo que sugiere una brecha por cuantizacion en esa tarea concreta.
- freeform-40 empeora ligeramente en fase 4 (27/40 frente a 28/40 en fase 3), lo que indica una posible regresion en tareas de formato libre.
- Riesgo de alucinacion y sesgos: no documentado en la informacion proporcionada.
- La memoria es un estado entrenado; no se especifican mecanismos de borrado selectivo ni de auditoria del contenido almacenado, lo que es relevante para privacidad en produccion.
- Licencia Apache 2.0 permite uso comercial, pero debe revisarse el NOTICE y las licencias del modelo base antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/tak633b/inkling2-mini-memt
- Codigo y servidor uvx: https://github.com/tak633b/inkling2-mini-memt
- Modelo base 3-bit MLX: https://huggingface.co/mlx-community/Inkling-2-Mini-oQ3e-mtp
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
