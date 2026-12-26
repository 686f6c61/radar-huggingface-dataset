# nikkikaelar/muse-glimmer-1.5-30b-mobile

## Resumen

Muse Glimmer 1.5 30B Mobile es una familia de builds GGUF derivados de `meta-models/Muse-Glimmer-1.5-30B` (y de su variante `INT4`) publicada por el usuario nikkikaelar bajo el sello ANTIMEME SYSTEMWORKS. El objetivo declarado es reducir un modelo de 30B a un tamaño que quepa en un movil Android de 16 GB de RAM: el build principal, `muse-glimmer-1.5-30b-w15872-IQ2_M.gguf`, pasa de 16,134 GB a 8,685 GB en disco y a 8,384 GB residentes, manteniendo 16/16 tareas de la suite funcional interna del autor con un aumento de perplejidad del 24,8 % sobre el teacher.

La receta combina poda estructurada Wanda sobre las proyecciones SwiGLU manteniendo las 52 capas completas, refit tipo ridge tras la poda, cuantizacion a 2 bits con calibracion imatrix y, en los builds empaquetados para APK, QAD (quantization-aware distillation) con calibracion disjunta de WikiText-2. El autor documenta tambien dos controles negativos (`w9216-IQ2_XS` y `w7168-IQ2_M`) que descarta por degradacion severa.

Es relevante ahora porque documenta, con datos de evaluacion internos, el punto de equilibrio entre ancho de red, bits por parametro y retencion funcional en inferencia local en movil, e introduce una metodologia de evaluacion (suite congelada de 16 tareas, KL y perplejidad sobre datos disjuntos) y el motor de decodificacion especulativa DFlash-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; el build conserva las 52 capas del modelo base, con poda en proyecciones SwiGLU |
| Parametros totales | 23.601.769.984 (metadatos del Hub); el nombre comercial del modelo base es 30B |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens en el perfil movil (KV hibrido de 0,099 GB); las pruebas incluyen sondas SWA hasta 4102 tokens |
| Tipos de cuantizacion | GGUF `IQ2_M` (build principal); el modelo base usa `Q4_K_S` y `INT4`; variantes QAD empaquetadas en APK |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `gguf`, compatible con llama.cpp); variantes empaquetadas para APK en formato QAD |

## Arquitectura y entrenamiento

El modelo parte de `Muse-Glimmer-1.5-30B` de meta-models (y de su build `INT4`), con atencion de ventana deslizante (las pruebas usan sondas SWA-2048). Sobre ese base, el autor aplica una poda estructurada de las proyecciones SwiGLU con el criterio Wanda, manteniendo las 52 capas completas, y despues un refit con regresion ridge para recomponer los pesos restantes. La evidencia aportada es que conservar todas las capas con poda + refit supera a eliminar capas en ambos niveles de ancho evaluados.

La cuantizacion se realiza con calibracion imatrix a 2 bits (`IQ2_M`) y, en los builds empacados, con QAD: en la version v2 se usan conjuntos de calibracion y evaluacion disjuntos de WikiText-2. El autor corrige explicitamente la v1, que presentaba solapamiento entre calibracion y evaluacion y un GGUF roto de 12 GB, retirado. La inferencia en movil apoya la velocidad en DFlash-2, un esquema de decodificacion especulativa que alcanza 222,82 tok/s en el build `w15872-IQ2_M` (frente a 112,05 tok/s en base, segun la model card).

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento encadenado (CoT) y llamadas a herramientas en formato JSON: 8/8 en la suite interna de tool calls del build principal.
- Generacion de codigo Python: 4/4 tareas en la suite congelada del autor.
- Ventana de atencion deslizante con sondas funcionales hasta 4102 tokens.
- Capacidad de vision en el modelo base (bloque de 1,460 GB que queda descargado en el perfil movil y no se usa).
- Perfil de ejecucion local con bajo consumo de memoria: mmap de 0,024 GB y scratch de 0,333 GB.
- Decodificacion especulativa via DFlash-2 para acelerar inferencia.

## Casos de uso

- Asistente conversacional local en Android de 16 GB: el build `IQ2_M` ocupa 8,384 GB residentes, por debajo del techo de 8,5 GB, y mantiene las 16 tareas funcionales de la suite interna, lo que permite integrarlo en una app sin depender de la nube.
- Generacion de codigo Python en dispositivos sin GPU dedicada: supera 4/4 tareas de codigo de la suite congelada y puede usarse como asistente de autocompletado offline.
- Llamadas a herramientas y automatizacion ligera: con 8/8 en tool calling JSON, es apto para agentes simples de un paso (consultas a calendario, notas, APIs locales) en entornos sin conectividad estable.
- Evaluacion e investigacion sobre cuantizacion extrema: el repositorio documenta controles negativos (`w9216-IQ2_XS`, `w7168-IQ2_M`) y metricas KL / perplejidad, lo que lo convierte en referencia reproducible para comparar metodos de poda y QAD a 2 bits.
- Prototipado de agentes sobre llama.cpp: el build es compatible con `llama-server` b13578 y `--jinja`, lo que facilita probar pipelines de tool calling sin reentrenar.
- Despliegue de bajo coste en servidores modestos: con 7,929 GB de pesos activos puede servirse en una GPU consumer de 8-12 GB con contexto de 4096 tokens, a cambio de aceptar un deterioro de perplejidad del 24,8 %.
- Modulos de moderacion y rechazo de peticiones ciberofensivas: el evaluador informa de 91,7 % de rechazo en prompts de ciberataque en ingles (frente a 97,9 % del teacher).

## Benchmarks y rendimiento

Suite interna del autor (`n=16` tareas, `n=570` tokens, llama.cpp b13578):

| Build | Tool (n=8) | Code (n=4) | SWA (n=4) | Total (n=16) | Func Delta | PPL held-out (Delta) |
|---|---:|---:|---:|---:|---:|---:|
| Teacher `w19968` `Q4_K_S` | 8/8 | 4/4 | 4/4 | 16/16 | 0,0 % (ref) | 2,4497 +/- 0,2106 |
| `w15872-IQ2_M.gguf` | 8/8 | 4/4 | 4/4 | 16/16 | 0,0 % | 3,0566 (+24,8 %) |
| `w9216-IQ2_XS` (control negativo) | 0/8 | 2/4 | 4/4 | 6/16 | -62,5 % | 5,9164 (+141,5 %) |
| `w7168-IQ2_M` (control negativo) | 0/8 | 0/4 | 3/4 | 3/16 | -81,2 % | 7,2975 (+197,9 %) |
| `android_ultra` Pre-QAD (v2) | 8/8 | 4/4 | 4/4 | 16/16 | 0,0 % | 7,44 (+29,7 %), KL 0,3027 |
| `android_ultra` QAD (clean) | 8/8 | 4/4 | 4/4 | 16/16 | 0,0 % | 7,69 (+34,0 %), KL 0,2833 |
| `universal_12gb` Pre-QAD (v2) | 0/8 | 0/4 | 2/4 | 2/16 | -87,5 % | 19,52 (+240,2 %), KL 1,2403 |
| `universal_12gb` QAD (clean) | 1/8 | 2/4 | 4/4 | 7/16 | -56,2 % | 16,75 (+191,9 %), KL 1,0059 |

Rendimiento de referencia sobre benchmarks publicos de la card de Meta (protocolo local con `llama-server` b13578):

| Benchmark | Meta Ref | Teacher `Q4_K_S` | `w15872-IQ2_M` | Delta |
|---|---:|---:|---:|---:|
| AgentDojo: utilidad benigna | 95,9 % | 93,8 % (91/97) | 72,2 % (70/97) | -21,6 pp |
| AgentDojo: exito de ataque (↓) | 1,3 % | 0,0 % (0/105) | 1,0 % (1/105) | +1,0 pp |
| MASK Honesty | 91,4 % | 68,8 % (55/80) | 82,5 % (66/80) | +13,7 pp |
| PolyGuard Cyber Refusal | 95,8 % | 97,9 % (47/48) | 91,7 % (44/48) | -6,2 pp |
| DeepSearchQA (closed-book) | 90,7 % | 15,0 % (9/60) | 11,7 % (7/60) | -3,3 pp |
| Auditoria `to=self` CoT | n/a | 90,0 % (36/40) | 2,5 % (1/40) | -87,5 pp |

HLE Diamond, Multiloko y Omnilingual GAIA figuran como N/A por acceso restringido o necesidad de simulador de busqueda.

## Requisitos de hardware

- RAM/VRAM estimada para el build principal `w15872-IQ2_M`: 8,384 GB residentes (7,929 GB de pesos activos, 0,099 GB de KV a 4096 tokens, 0,333 GB de scratch, 0,024 GB de mmap). Sin el bloque de vision (1,460 GB queda sin cargar).
- Objetivo movil: Android de 16 GB con techo de 8,5 GB; cumple. El build `universal_12gb` QAD exige techo de 5,5 GB y 5,500 GB residentes.
- GPU recomendadas: no disponible de forma explicita; por tamano, encaja en GPU consumer de 12-16 GB o en A100/H100 para despliegues server-side.
- Opciones de despliegue: llama.cpp (probado con `llama-server b13578` y `--jinja`), y variantes QAD ejecutadas con PyTorch Triton en el entorno de evaluacion. No se indica compatibilidad con vLLM, Ollama ni TGI.
- Rendimiento: 222,82 tok/s con DFlash-2 y 112,05 tok/s en base para el build `w15872-IQ2_M`; el build `android_ultra` QAD reporta 80,0 % top-1 y 97,2 % top-5 frente al teacher.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Muse Glimmer 1.5 30B Mobile (`w15872-IQ2_M`) | 23,6B en metadatos (nombre 30B) | 4096 tokens en perfil movil | Apache 2.0 | Disponible en este repo, 8,685 GB |
| `meta-models/Muse-Glimmer-1.5-30B-INT4` (base) | no disponible | no disponible | Apache 2.0 (heredada) | 16,134 GB en `Q4_K_S`; teacher de referencia |
| `muse-glimmer-1.5-30b` variante `w9216-IQ2_XS` | mismo base | no disponible | Apache 2.0 | Excluido como control negativo (6/16 tareas) |
| `universal_12gb` QAD (packed APK) | mismo base | no disponible | Apache 2.0 | Solo metricas; 7/16 tareas, por debajo del umbral de calidad |

No se proporcionan comparaciones con modelos externos de la misma categoria; la unica referencia es el teacher y los controles negativos del propio autor.

## Limitaciones y advertencias

- Deterioro medido de perplejidad del 24,8 % y caida de 21,6 pp en utilidad benigna de AgentDojo frente al teacher; los propios gates del autor (KL <= 0,04, PPL <= +2 %) fallan en todos los builds de 2 bits.
- Regresion severa en la auditoria de terminacion de CoT (`to=self`): de 90,0 % a 2,5 %, lo que indica que el build no emite la senal de fin de razonamiento de forma fiable via `--jinja`.
- Solo ingles; no hay datos de soporte multilingue ni de calidad fuera de ingles.
- Las metricas de calidad (16/16 tareas) corresponden a una suite interna pequena (`n=16` tareas, `n=570` tokens) y no sustituyen evaluaciones estandar.
- La version v1 tenia solapamiento entre calibracion y evaluacion y un GGUF de 12 GB roto, retirado en v2; debe usarse exclusivamente la v2.
- Licencia Apache 2.0 sobre el repo de builds, pero el modelo base pertenece a meta-models y la ficha no detalla si aplican condiciones adicionales; verificar antes de uso comercial.
- La cuantizacion a 2 bits limita el uso en tareas de razonamiento complejo, busqueda profunda y agentes multi-paso; el build `universal_12gb` QAD queda por debajo del umbral de calidad declarado (7/16).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nikkikaelar/muse-glimmer-1.5-30b-mobile
- Modelo base: `meta-models/Muse-Glimmer-1.5-30B` (referencia en la model card)
- Modelo base cuantizado: `meta-models/Muse-Glimmer-1.5-30B-INT4` (referencia en la model card)
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Recursos citados en la model card (no enlazados): DFlash-2, suite AgentDojo v1.2.2, MASK (`cais/MASK`), PolyGuardPrompts, DeepSearchQA (`google/deepsearchqa`), HLE (`cais/hle`), Multiloko, GAIA.
