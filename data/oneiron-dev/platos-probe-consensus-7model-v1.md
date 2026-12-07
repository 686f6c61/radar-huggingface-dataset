# oneiron-dev/platos-probe-consensus-7model-v1

## Resumen

Plato's Probe es un artefacto de interpretabilidad mecanicista publicado por Oneiron (oneiron-dev) que consiste en un espacio de consenso de Procrustes generalizado (`rank=192`) y una sonda lineal universal de veracidad factual compartida entre siete modelos de lenguaje de cinco familias distintas (Qwen2.5, Qwen3, IBM Granite 3.1, SmolLM2 y Mistral v0.1). No es un modelo generativo: es un hub de representaciones que permite proyectar estados ocultos del residual stream de cualquiera de esos modelos a un espacio comun de 192 dimensiones usando solo texto de alineamiento no etiquetado, con un unico mapa `O(N)` por modelo en lugar de `O(N^2)` mapas por pares.

El repositorio se etiqueta con el modelo base SmolLM2-1.7B-Instruct, pero la model card declara siete modelos base Apache-2.0: Qwen2.5-1.5B, Qwen2.5-1.5B-Instruct, Qwen2.5-7B, Qwen3-4B-Base, Granite-3.1-2b-instruct, SmolLM2-1.7B-Instruct y Mistral-7B-v0.1. El objetivo es doble: transferir una sonda de veracidad entrenada en un modelo a otro sin etiquetar el modelo destino, y evaluar empiricamente si el Procrustes generalizado supera a un hub de ancla unica, a un ensamblado de puntuaciones y a un null de anclas barajadas.

Es relevante para investigadores en interpretabilidad porque ofrece una alternativa `O(N)` a los metodos `O(N^2)` de transferencia entre modelos, con resultados held-out sobre CounterFact y una validacion zero-shot fuera de distribucion sobre cuatro dominios factuales. El artefacto se construyo en una sola RTX 4090 (run `PK-062b-platos-probe-consensus-7model`) y el repo ocupa 0.0 GB segun Hugging Face, lo que sugiere que los pesos publicados son ligeros (mapas de proyeccion y sonda, no pesos completos de los LLM).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hub de consenso de Procrustes generalizado (GPA) sobre estados ocultos del residual stream; sonda lineal de veracidad |
| Parametros totales | no disponible (artefacto de interpretabilidad, no un LLM) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo base usado para extraer estados) |
| Tipos de cuantizacion | no disponible (el artefacto se publica en safetensors) |
| Idiomas soportados | no disponible (los datos de evaluacion son declaraciones en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`consensus_hub_rank192.safetensors`), mas `public_anchors.json` |
| Rango del espacio de consenso | 192 |
| Modelos base (7) | Qwen2.5-1.5B, Qwen2.5-1.5B-Instruct, Qwen2.5-7B, Qwen3-4B-Base, Granite-3.1-2b-instruct, SmolLM2-1.7B-Instruct, Mistral-7B-v0.1 |
| Familias cubiertas | Qwen2.5, Qwen3, IBM Granite 3.1, SmolLM2, Mistral v0.1 |
| Capa de extraccion | ~68% de profundidad del residual stream (p. ej. capa 22 en Mistral-7B) |
| Prefijo de attention sink | `\n` en modelos sin BOS automatico (Qwen2.5, Qwen3, Granite, SmolLM2) |
| Anchors publicos | 240 frases neutrales en ingles (`public_anchors.json`) |
| Tamano del repo | 0.0 GB |

## Arquitectura y entrenamiento

El artefacto implementa un Procrustes generalizado (GPA) que alinea los estados ocultos del residual stream de cada modelo en un espacio comun de rango 192. Para cada modelo se aprende un unico mapa lineal `O(N)` a partir de texto de alineamiento no etiquetado, evitando el coste cuadratico de los mapas por pares. Sobre ese espacio compartido se entrena una sonda lineal de veracidad factual (truth probe) que se transfiere a cualquier modelo destino sin usar sus etiquetas de verdad. La extraccion de estados se hace en la capa correspondiente al ~68% de profundidad del modelo, con un prefijo de attention sink (`\n`) en los modelos que no emiten token BOS automatico.

El protocolo de evaluacion es estricto: en cada pliegue leave-one-out se excluyen las etiquetas de verdad del modelo destino de todo el ajuste de alineamiento y de la sonda; las relaciones de alineamiento, las relaciones de entrenamiento de la sonda y las relaciones de test held-out son disjuntas (cero solapamiento de sujeto o relacion). Se compara el hub de consenso contra un hub de ancla unica (media sobre las seis anclas posibles y mejor ancla oraculo), un ensamblado de puntuaciones (`O(N^2)` mapas), un pool de donantes en el espacio destino (`O(N^2)`), un donante unico tipico y mejor donante oraculo, y un null de anclas barajadas con derangement estricto de las filas de alineamiento. Ademas se evalua la transferencia zero-shot del hub entrenado en CounterFact a 160 pares verdadero/falso emparejados en capitales, elementos quimicos, aritmetica y fisica, sin ejemplos OOD de entrenamiento.

## Capacidades

- Proyeccion de estados ocultos de siete LLM a un espacio de consenso comun de 192 dimensiones con un mapa `O(N)` por modelo.
- Transferencia de una sonda lineal de veracidad factual a un modelo destino sin etiquetar ese modelo.
- Puntuacion de veracidad (`truth_logits`) sobre estados proyectados.
- Onboarding de un octavo modelo usando sus 240 estados ocultos sobre `public_anchors.json` sin tocar las filas selladas de CounterFact.
- Evaluacion comparativa frente a baselines: hub de ancla unica, ensamblado de puntuaciones, pool de donantes y null de anclas barajadas.
- Transferencia zero-shot fuera de distribucion a dominios factuales no vistos (capitales, elementos quimicos, aritmetica, fisica).
- Analisis leave-one-family-out para medir el efecto de eliminar donantes de la misma familia.
- No soporta generacion de texto, tool calling, agentes ni vision: es un artefacto de analisis, no un modelo generativo.

## Casos de uso

- Auditoria de veracidad en produccion: dado un LLM de una de las cinco familias soportadas, extraer estados ocultos en la capa ~68% y puntuar la veracidad de declaraciones factuales con la sonda del hub, sin necesidad de etiquetar el modelo objetivo.
- Investigacion en interpretabilidad comparada: proyectar estados de varios modelos al mismo espacio de 192 dimensiones para comparar direcciones de representacion de verdad entre familias sin entrenar mapas por pares.
- Onboarding de nuevos modelos en un pipeline de probing: usar `onboard_new_model` con 240 estados sobre `public_anchors.json` para incorporar un octavo modelo Apache-2.0 al hub sin reetiquetar CounterFact.
- Deteccion de alucinaciones en asistentes: aplicar la sonda transferida a respuestas declarativas en ingles y usar el AUROC held-out (~0.75 en media leave-one-out) como senal auxiliar de filtrado.
- Evaluacion de robustez entre familias: ejecutar el protocolo leave-one-family-out para medir cuanto depende la transferencia de donantes de la misma familia (AUROC 0.722 frente a 0.750 del hub completo).
- Reproduccion de experimentos: replicar el run `PK-062b-platos-probe-consensus-7model` en una unica RTX 4090 y comparar contra los baselines publicados (ancla unica, ensamblado, null barajado).
- Validacion zero-shot en dominios nuevos: usar el hub entrenado en CounterFact para puntuar pares verdadero/falso en capitales, elementos quimicos, aritmetica y fisica (0.898 AUROC, 92.9% de precision emparejada) como test de generalizacion antes de desplegar la sonda.

## Benchmarks y rendimiento

Resultados held-out sobre CounterFact con relaciones y sujetos disjuntos, `rank=192`, media leave-one-out de 7 modelos:

| Metodo | AUROC held-out | Precision emparejada | Notas |
|---|---:|---:|---|
| Techo nativo (etiquetas propias del destino) | 0.789 | 82.2% | Cota superior same-model |
| Hub de consenso (GPA, mapas `O(N)`) | 0.750 | 80.2% | Supera al donante tipico en 7/7 y a la media de ancla unica en 6/7 |
| Hub leave-one-family-out | 0.722 | 79.4% | Elimina todos los donantes de la misma familia |
| Media de hub de ancla unica (`O(N)`) | 0.744 | 80.7% | Promedio sobre las 6 anclas posibles |
| Mejor ancla unica (oraculo) | 0.764 | 82.9% | Seleccion oracula del ancla |
| Ensamblado de puntuaciones | 0.756 | 81.8% | Mapas `O(N^2)`, promedia 6 sondas transferidas |
| Pool de donantes en espacio destino | 0.702 | 77.7% | Mapas por pares `O(N^2)` |
| Donante unico tipico (media) | 0.677 | 75.2% | Transferencia Procrustes por pares |
| Mejor donante unico (oraculo) | 0.716 | 77.9% | Seleccion oracula por destino |
| Null de anclas barajadas (rango emparejado) | 0.535 | 57.1% | Derangement estricto de filas de alineamiento |

Desglose leave-one-out por modelo destino (`rank=192`):

| Modelo destino | Nativo | Hub consenso (Pair%) | LOFO | Media ancla unica | Ensamblado | Null barajado |
|---|---:|---:|---:|---:|---:|---:|
| Qwen2.5-1.5B | 0.752 | 0.708 (78.3%) | 0.689 | 0.707 | 0.753 | 0.526 |
| Qwen2.5-1.5B-Instruct | 0.772 | 0.718 (73.7%) | 0.680 | 0.723 | 0.755 | 0.617 |
| Qwen2.5-7B | 0.837 | 0.801 (86.3%) | 0.724 | 0.783 | 0.806 | 0.526 |
| Qwen3-4B-Base | 0.799 | 0.770 (83.3%) | 0.708 | 0.756 | 0.713 | 0.532 |
| granite-3.1-2b-instruct | 0.837 | 0.851 (85.0%) | 0.851 | 0.849 | 0.850 | 0.431 |
| SmolLM2-1.7B-Instruct | 0.694 | 0.672 (73.3%) | 0.672 | 0.671 | 0.709 | 0.536 |
| Mistral-7B-v0.1 | 0.836 | 0.732 (81.3%) | 0.732 | 0.717 | 0.704 | 0.576 |

Transferencia zero-shot fuera de distribucion del hub entrenado en CounterFact a 160 pares verdadero/falso emparejados en capitales, elementos quimicos, aritmetica y fisica, sin ejemplos OOD de entrenamiento: 0.898 AUROC y 92.9% de precision emparejada.

## Requisitos de hardware

- El artefacto se construyo en una unica RTX 4090 (run `PK-062b-platos-probe-consensus-7model`).
- El repo ocupa 0.0 GB en Hugging Face: el hub de consenso y la sonda son ligeros, por lo que la VRAM necesaria para cargar el artefacto es minima (muy por debajo de 1 GB en la practica).
- El coste real de VRAM depende del modelo base del que se extraen los estados ocultos: Mistral-7B-v0.1 y Qwen2.5-7B requieren ~14-16 GB en fp16 (caben en una RTX 4090 de 24 GB); Qwen3-4B-Base y Granite-3.1-2b-instruct caben en GPUs consumer de 8-12 GB; Qwen2.5-1.5B y SmolLM2-1.7B-Instruct caben en GPUs de 4-6 GB.
- GPUs recomendadas: RTX 4090 para reproducir el pipeline completo con los siete modelos; A100 o H100 para extraer estados de los modelos de 7B en lote con mayor throughput.
- Despliegue: no aplica servidor de inferencia tipo vLLM, llama.cpp, Ollama o TGI porque el artefacto no es un modelo generativo. El uso previsto es via el modulo Python `platos_probe_load` (`load_hub`, `project_model_states`, `score_hub_states`, `onboard_new_model`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

El artefacto no es comparable con LLM generativos, sino con metodos de transferencia de sondas entre modelos. La comparativa relevante es frente a los baselines internos del propio paper:

| Metodo | Coste de mapas | AUROC held-out | Precision emparejada | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Hub de consenso (GPA) | `O(N)` | 0.750 | 80.2% | apache-2.0 | Publico en HF |
| Hub de ancla unica (media) | `O(N)` | 0.744 | 80.7% | apache-2.0 | Baseline interno |
| Ensamblado de puntuaciones | `O(N^2)` | 0.756 | 81.8% | apache-2.0 | Baseline interno |
| Pool de donantes en destino | `O(N^2)` | 0.702 | 77.7% | apache-2.0 | Baseline interno |
| Donante unico tipico | `O(N^2)` | 0.677 | 75.2% | apache-2.0 | Baseline interno |
| Null de anclas barajadas | `O(N)` | 0.535 | 57.1% | apache-2.0 | Baseline interno |

No se han identificado en la informacion disponible otros artefactos publicos de consenso Procrustes multi-modelo con sonda de veracidad transferible que sirvan como alternativa externa comparable.

## Limitaciones y advertencias

- Mide solo la lectura lineal de veracidad factual sobre declaraciones declarativas en ingles (CounterFact y cuatro dominios factuales); no demuestra intervencion causal, transferencia de persona ni generalizacion de sondas de seguridad.
- Los modelos instruct pequenos (1.5B-2B) tienen techos nativos de veracidad mas bajos que los modelos base de 7B, lo que acota cualquier sonda transferida (p. ej. SmolLM2-1.7B-Instruct nativo 0.694 frente a Qwen2.5-7B nativo 0.837).
- Los modelos sin token BOS automatico (Qwen2.5, Qwen3, Granite, SmolLM2) requieren un prefijo de attention sink (`\n`) al extraer estados ocultos; obviarlo degrada la calidad de la proyeccion.
- La calidad de alineamiento de un nuevo modelo depende de acertar con la capa de extraccion al ~68% de profundidad del residual stream.
- El hub completo (0.750 AUROC) queda por debajo del techo nativo (0.789) y del mejor ancla oraculo (0.764): la transferencia no sustituye a etiquetar el modelo destino cuando se busca maxima precision.
- El rendimiento cae al eliminar donantes de la misma familia (LOFO 0.722 frente a 0.750), lo que indica dependencia parcial de la diversidad de familias.
- El null de anclas barajadas alcanza 0.535 AUROC, por encima del azar (0.5), lo que debe tenerse en cuenta al interpretar diferencias pequenas entre metodos.
- Uso comercial permitido por la licencia apache-2.0, pero el artefacto hereda las limitaciones de los modelos base de los que se extraen los estados; verificar las licencias de cada modelo base antes de desplegar en produccion.
- El repo no incluye pipeline declarado en Hugging Face ni idiomas soportados declarados; la evaluacion publicada es en ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oneiron-dev/platos-probe-consensus-7model-v1
- Oneiron (sitio del autor): https://oneiron.dev
- Modelo base Qwen2.5-1.5B: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo base Qwen2.5-7B: https://huggingface.co/Qwen/Qwen2.5-7B
- Modelo base Qwen3-4B-Base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Modelo base Granite 3.1 2B Instruct: https://huggingface.co/ibm-granite/granite-3.1-2b-instruct
- Modelo base SmolLM2-1.7B-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Modelo base Mistral-7B-v0.1: https://huggingface.co/mistralai/Mistral-7B-v0.1
- Paper, blog, repositorio de codigo y demos: no disponibles en la informacion proporcionada.
