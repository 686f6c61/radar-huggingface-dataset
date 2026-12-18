# oneiron-dev/platos-probe-consensus-7model-v1

## Resumen

`platos-probe-consensus-7model-v1` es un artefacto de interpretabilidad mecanicista publicado por Oneiron que contiene un espacio de consenso de Generalized Procrustes (`rank=384`) y una sonda universal de verdad en 2D con conciencia de polaridad (`ttpd_2d`), compartida entre siete modelos de lenguaje Apache-2.0 de cinco familias (`Qwen2.5`, `Qwen3`, `IBM Granite 3.1`, `SmolLM2` y `Mistral v0.1`). No es un modelo generativo: es un conjunto de pesos de sonda y un hub de alineamiento que permite leer la veracidad factual y la polaridad de una afirmacion directamente desde los estados ocultos de cualquiera de esos siete modelos.

El problema que resuelve es la transferencia entre modelos de sondas lineales de verdad. En su version v2, la sonda afirmativa unica obtenia 0.185 AUROC sobre negaciones con polaridad invertida (12.9% de precision por pares). La v3 descompone la senal en un espacio 2D de verdad y polaridad, entrenado exclusivamente con anclas neutras Apache-2.0 (`public_anchors.json`), sin filas de CounterFact en el alineamiento. El resultado es 0.800 AUROC en CounterFact afirmativo, 0.770 en negado, 0.779 en mixto, y 1.000 en el conjunto OOD de 40 pares negados.

La relevancia actual es metodologica: demuestra que un hub de consenso multi-modelo, multi-profundidad (0.42, 0.50, 0.58 y 0.68) y multi-familia puede servir como sonda de verdad reutilizable sin reentrenar por modelo, con un null de anclas barajadas de 0.518 AUROC que acota el efecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de lenguaje; hub de consenso Procrustes (`rank=384`) y sonda lineal 2D sobre estados ocultos de 7 modelos base |
| Parametros totales | No disponible (el repo ocupa 0.1 GB; los pesos son de sonda y hub, no del modelo base) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (heredada del modelo base sobre el que se extraen estados) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (evaluado sobre afirmaciones declarativas en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (`consensus_hub_7model_open_r384.safetensors`) |

Modelos base cubiertos por el hub: `Qwen/Qwen2.5-1.5B`, `Qwen/Qwen2.5-1.5B-Instruct`, `Qwen/Qwen2.5-7B`, `Qwen/Qwen3-4B-Base`, `ibm-granite/granite-3.1-2b-instruct`, `HuggingFaceTB/SmolLM2-1.7B-Instruct` y `mistralai/Mistral-7B-v0.1`.

## Arquitectura y entrenamiento

El artefacto se compone de dos piezas. Primero, un hub de consenso obtenido mediante Generalized Procrustes sobre representaciones de los siete modelos en cuatro profundidades fraccionales (0.42, 0.50, 0.58 y 0.68), proyectadas a un espacio comun de rango 384. Segundo, una sonda lineal 2D (`ttpd_2d`) que descompone la lectura en un eje de verdad y un eje de polaridad, con un detector de polaridad cross-model reportado en 0.998 sobre CounterFact y 1.000 sobre OOD.

El alineamiento se ajusta integramente sobre frases neutras Apache-2.0 (`public_anchors.json`), sin oraciones de CounterFact. En la evaluacion leave-one-out, cada modelo objetivo queda excluido de las etiquetas de verdad usadas en alineamiento, ajuste del hub, seleccion de regularizacion por validacion cruzada y ajuste de la sonda. Las relaciones y sujetos de alineamiento, entrenamiento y test son disjuntos. Los modelos sin token BOS automatico (`Qwen2.5`, `Qwen3`, `Granite`, `SmolLM2`) usan un prefijo de salto de linea (`\n`) durante la extraccion de estados.

Los runs citados en la model card son `PK-076b-platos-probe-15model-v2b-open-hub` (v3), `PK-073-platos-probe-cross-paradigm-15model` (v2) y `PK-062b-platos-probe-consensus-7model` (v1). Todo el trabajo se ejecuto en una unica RTX 4090.

## Capacidades

- Lectura de veracidad factual lineal sobre estados ocultos de siete modelos de lenguaje de cinco familias.
- Deteccion de polaridad (afirmacion frente a negacion) con transferencia cross-model.
- Transferencia zero-shot a un modelo objetivo no visto durante el ajuste del hub (leave-one-out) y a familias no vistas (leave-one-family-out).
- Extraccion multi-profundidad en cuatro capas fraccionales (0.42, 0.50, 0.58, 0.68).
- Onboarding de un octavo modelo sobre anclas neutras (`public_anchors.json`) en las cuatro profundidades al hub de rango 384.
- Evaluacion sobre CounterFact con relaciones y sujetos disjuntos, sobre cuatro dominios factuales OOD y sobre 40 pares de negaciones OOD.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso por si mismo.

## Casos de uso

- Auditoria de veracidad en pipelines de evaluacion: extraer estados ocultos del modelo objetivo en las cuatro profundidades y proyectarlos al hub para obtener una puntuacion de verdad y polaridad por afirmacion, sin reentrenar sonda por modelo.
- Deteccion de alucinaciones en produccion: usar `ttpd_2d` como clasificador auxiliar que marque afirmaciones con baja puntuacion de verdad antes de servirlas al usuario, aprovechando la transferencia cross-model.
- Investigacion en interpretabilidad mecanicista: comparar representaciones de verdad entre familias (`Qwen`, `Granite`, `SmolLM2`, `Mistral`) en un espacio comun de rango 384 para estudiar si la direccion de verdad es compartida.
- Control de calidad de datasets: puntuar pares de afirmaciones afirmativas y negadas (por ejemplo, generadas por aumento de datos) y filtrar las que el modelo base codifica con polaridad incoherente.
- Evaluacion de modelos antes de publicar: aplicar el protocolo leave-one-out para medir si un modelo nuevo tiene una sonda de verdad nativa comparable a la del hub (referencia: techo nativo 0.802-0.825 AUROC mixto).
- Onboarding de nuevos modelos Apache-2.0: alinear un octavo modelo con las anclas neutras y medir el score de polaridad (referencia reportada: 0.998 en CounterFact y 1.000 en OOD).
- Analisis de robustez ante negacion: usar el detector de polaridad para identificar cuando un modelo invierte la polaridad de una afirmacion, un fallo documentado en v2 (0.185 AUROC) y resuelto en v3 (1.000 en OOD de 40 pares).

## Benchmarks y rendimiento

Resultados leave-one-out de 7 modelos (media) sobre CounterFact con relaciones y sujetos disjuntos:

| Metodo | CF Aff AUROC (Pair%) | CF Neg AUROC (Pair%) | CF Mixed AUROC (Pair%) | Neg OOD 40 | OOD-4 Aff / Neg |
|---|---:|---:|---:|---:|---:|
| Techo nativo 2D (etiquetas propias del objetivo) | 0.825 (83.6%) | 0.802 (83.0%) | 0.802 (83.3%) | — | — |
| v3 Open Hub `ttpd_2d` (`rank=384`, export) | 0.800 (84.0%) | 0.770 (81.1%) | 0.779 (82.6%) | 1.000 | 0.937 / 0.911 |
| Leave-One-Family-Out (`lofo_ttpd_2d`, 5 familias) | 0.799 (84.0%) | 0.759 (80.8%) | 0.774 (82.4%) | — | — |
| Direccion lineal unica `linear_tG` | 0.699 (74.9%) | 0.705 (73.1%) | 0.700 (74.0%) | 0.947 | 0.872 / 0.857 |
| Sonda solo afirmativa en el mismo hub (`aff_only`) | 0.802 (84.2%) | 0.339 (25.9%) | 0.586 (55.0%) | 0.106 | 0.933 / 0.292 |
| Null de anclas barajadas de rango emparejado (`ttpd_2d`) | 0.555 (60.8%) | 0.482 (45.6%) | 0.518 (53.2%) | — | — |

Desglose por modelo objetivo (leave-one-out, `PK-076b`):

| Modelo objetivo | Native Mixed | v3 CF Aff | v3 CF Neg | v3 CF Mixed | v3 Neg OOD 40 |
|---|---:|---:|---:|---:|---:|
| `Qwen/Qwen2.5-1.5B` | 0.749 | 0.769 | 0.771 | 0.768 | 1.000 |
| `Qwen/Qwen2.5-1.5B-Instruct` | 0.765 | 0.799 | 0.744 | 0.761 | 1.000 |
| `Qwen/Qwen2.5-7B` | 0.825 | 0.790 | 0.771 | 0.779 | 1.000 |
| `Qwen/Qwen3-4B-Base` | 0.818 | 0.758 | 0.762 | 0.758 | 1.000 |
| `ibm-granite/granite-3.1-2b-instruct` | 0.797 | 0.874 | 0.821 | 0.830 | 1.000 |
| `HuggingFaceTB/SmolLM2-1.7B-Instruct` | 0.772 | 0.779 | 0.734 | 0.751 | 1.000 |
| `mistralai/Mistral-7B-v0.1` | 0.886 | 0.827 | 0.784 | 0.806 | 1.000 |

Referencia historica: v2 (`PK-073`, `rank=256`, sonda 1D afirmativa, alineamiento con CounterFact) alcanzo 0.813 AUROC leave-one-out (84.1% por pares) frente a 0.750 (80.2%) en v1 (`PK-062b`), 0.946 AUROC (94.0%) en OOD afirmativo de cuatro dominios, y fallo en negacion con polaridad invertida con 0.185 AUROC (12.9% por pares).

## Requisitos de hardware

- VRAM para el artefacto: el repositorio ocupa 0.1 GB, por lo que los pesos de hub y sonda caben en cualquier GPU consumer (incluso en CPU para la proyeccion y clasificacion).
- VRAM para extraer estados: depende del modelo base. Los modelos de 1.5B-2B (SmolLM2-1.7B, Qwen2.5-1.5B, Granite 3.1 2B) caben en 8-12 GB en fp16; los de 4B (Qwen3-4B-Base) en torno a 10-12 GB; los de 7B (Qwen2.5-7B, Mistral-7B-v0.1) requieren 16-18 GB en fp16 o 8-10 GB en cuantizacion de 4 bits.
- GPU recomendadas: RTX 4090 para los modelos de 7B en fp16 (el trabajo original se ejecuto en una unica RTX 4090); A100 o H100 solo si se paraleliza la extraccion sobre varios modelos a la vez.
- Cabe en GPU consumer: si, para todos los modelos base en cuantizacion de 4-8 bits; en fp16 los de 7B necesitan una GPU de 24 GB.
- Opciones de despliegue: no aplica como servidor de inferencia; la extraccion de estados se hace con PyTorch/Transformers y la proyeccion al hub y la sonda con safetensors. Para servir los modelos base subyacentes se usaria vLLM, TGI o llama.cpp, pero el artefacto en si no tiene servidor asociado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Artefacto | Modelos cubiertos | Rango / dimensionalidad | Licencia | Resultado clave |
|---|---|---|---|---|
| `platos-probe-consensus-7model-v1` (v3) | 7 modelos, 5 familias | `rank=384`, 4 profundidades | Apache-2.0 | 0.779 AUROC mixto LOO; 1.000 en Neg OOD 40 |
| `PK-073` (v2, mismo autor) | 15 modelos | `rank=256`, 4 profundidades | Apache-2.0 | 0.813 AUROC LOO afirmativo; 0.185 en negacion invertida |
| `PK-062b` (v1, mismo autor) | 7 modelos | No disponible | Apache-2.0 | 0.750 AUROC LOO |
| Sondas lineales por modelo (lineal unica) | 1 modelo por sonda | 1D | Apache-2.0 tipicamente | 0.700 AUROC mixto; 0.947 en Neg OOD 40 |

No se dispone de comparativas con sondas de verdad de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Evalua lectura lineal de verdad factual y polaridad sobre afirmaciones declarativas en ingles (CounterFact, cuatro dominios factuales y negaciones con polaridad invertida). No establece edicion causal, transferencia de persona ni transferencia de sondas de seguridad.
- Los modelos sin token BOS automatico (`Qwen2.5`, `Qwen3`, `Granite`, `SmolLM2`) requieren un prefijo de salto de linea (`\n`) durante la extraccion de estados; omitirlo degrada la lectura.
- La evaluacion se limita a ingles; no hay datos de rendimiento en otros idiomas.
- El hub solo cubre los siete modelos listados; para un modelo nuevo hay que realizar onboarding sobre las anclas neutras y verificar el score de polaridad.
- La sonda es una lectura lineal: puede reflejar correlaciones superficiales del dataset y no garantiza que el modelo "crea" la afirmacion en sentido causal.
- Riesgo de alucinacion del modelo base subyacente: la sonda puntua la representacion interna, no sustituye a una verificacion externa de hechos.
- Licencia Apache-2.0 permite uso comercial del artefacto, pero los modelos base tienen sus propias licencias (Apache-2.0 en los siete casos listados) que deben respetarse al desplegarlos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/platos-probe-consensus-7model-v1
- Sitio del autor: https://oneiron.dev
- Modelos base: https://huggingface.co/Qwen/Qwen2.5-1.5B, https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct, https://huggingface.co/Qwen/Qwen2.5-7B, https://huggingface.co/Qwen/Qwen3-4B-Base, https://huggingface.co/ibm-granite/granite-3.1-2b-instruct, https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct, https://huggingface.co/mistralai/Mistral-7B-v0.1
