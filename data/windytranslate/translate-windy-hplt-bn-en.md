# WindyTranslate/translate-windy-hplt-bn-en

## Resumen

`translate-windy-hplt-bn-en` es un modelo de traduccion automatica neuronal bilingue bangla-ingles (bn→en) publicado por WindyTranslate (Windstorm Labs) y derivado del modelo HPLT `HPLT/translate-bn-en-v2.0-hplt_opus`. Se distribuye en formato CTranslate2 con cuantizacion INT8, lo que reduce el peso del repositorio a unos 0,1 GB y permite inferencia en CPU con baja latencia.

El modelo parte de una arquitectura Marian (transformer encoder-decoder) y aplica un ajuste fino LoRA muy conservador sobre los pesos base: rango 8, alpha 16, 50 pasos, tasa de aprendizaje 2,5e-06 y 2000 pares de frases de `opus100_bn-en`. Solo se modifican 36 tensores y la delta maxima absoluta de pesos es de 2,839e-05, por lo que el comportamiento es practicamente identico al del modelo original salvo por mejoras marginales de calidad.

Su relevancia radica en que resuelve un problema practico de distribucion: el modelo original de HPLT se publica en formato Marian nativo (`.npz` + `.spm` + `.vocab`) y con `inference: false`, y una conversion previa a transformers corrompio los pesos. Esta version recupera el modelo convirtiendo el `.npz` original con el conversor oficial de Marian y lo empaqueta en CTranslate2 INT8, listo para produccion. La licencia CC-BY-4.0 permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | bangla (bn) y ingles (en), direccion bn→en |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`) |

## Arquitectura y entrenamiento

El modelo base es `HPLT/translate-bn-en-v2.0-hplt_opus`, un sistema de traduccion neuronal de la familia Marian entrenado por el proyecto HPLT sobre datos de OPUS. La arquitectura es un transformer encoder-decoder clasico orientado a traduccion secuencia a secuencia, con tokenizador SentencePiece (`.spm`) y vocabulario asociado (`.vocab`).

Sobre esos pesos se aplico un ajuste fino LoRA minimo, denominado "windy hallmark" en la model card: rango 8, alpha 16, tasa de aprendizaje 2,5e-06, 50 pasos, modulos objetivo `q_proj` y `v_proj`, semilla 42 (reproducible) y 2000 pares de frases de `opus100_bn-en`. El resultado modifica 36 tensores con una delta maxima absoluta de 2,839e-05, es decir, un cambio deliberadamente minimo respecto al modelo original. No se documenta el numero de tokens de entrenamiento del modelo base ni si hubo etapas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica relevante es de recuperacion y empaquetado: la conversion original a formato transformers corrompio los pesos y produjo salidas intraducibles; el modelo se recupero el 2026-07-26 convirtiendo el `.npz` original con el conversor oficial de Marian. Se publican hashes SHA-256 del `model.bin` base y del artefacto derivado, verificados sobre el artefacto cuantizado que se descarga.

## Capacidades

- Traduccion automatica bilingue de bangla a ingles (bn→en), unica direccion soportada.
- Inferencia optimizada con CTranslate2, con soporte de decodificacion por haz (beam search; la evaluacion usa beam 4).
- Ejecucion en CPU gracias a la cuantizacion INT8, sin necesidad de GPU.
- Tokenizacion SentencePiece integrada en el pipeline de traduccion.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No tiene capacidades de vision, audio ni generacion de texto libre fuera de la tarea de traduccion.
- Capacidad multilingue limitada estrictamente al par bn-en.

## Casos de uso

- Traduccion de noticias y contenido editorial bangla a ingles: el modelo rinde bien en prosa periodistica y enciclopedica, que es el dominio de FLORES-200, y su tamano reducido permite procesar lotes grandes en CPU.
- Localizacion de documentacion tecnica: integrado en un pipeline de preprocesado que detecta texto en bangla y lo traduce a ingles antes de indexarlo o publicarlo, con coste de infraestructura minimo al correr en CPU.
- Moderacion de contenido en plataformas con usuarios bangladesies: traduccion previa de comentarios y mensajes a ingles para alimentar clasificadores entrenados solo en ingles.
- Enriquecimiento de corpus para investigacion: generacion de pares bn-en sinteticos o traduccion de datasets bangla a ingles para tareas posteriores de NLP.
- Atencion al cliente en mercados de habla bangla: traduccion de tickets y conversaciones a ingles para que agentes o sistemas internos los procesen, con latencia baja en CPU.
- Traduccion por lotes en entornos sin GPU: despliegue en servidores modestos o contenedores ligeros (repositorio de 0,1 GB) para procesar volumenes medios de texto sin acelerador.
- Integracion en aplicaciones web de traduccion al vuelo: el formato CTranslate2 y el bajo peso permiten servir el modelo junto a la aplicacion (por ejemplo, en el producto Windy Traveler mencionado en la model card) sin infraestructura dedicada.

## Benchmarks y rendimiento

Evaluacion sobre FLORES-200 devtest, 200 frases, beam 4, CTranslate2 INT8 en CPU. Metricas: spBLEU (tokenizador `flores200`) y chrF (`word_order=0`).

| Modelo | spBLEU | chrF |
|---|---:|---:|
| Este modelo | 32,39 | 57,75 |
| Upstream (pre-fog) | 29,89 | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo solo realiza traduccion.

## Requisitos de hardware

- VRAM estimada: no aplica en el artefacto publicado; el modelo es INT8 y esta pensado para CPU. El repositorio ocupa 0,1 GB, por lo que la memoria necesaria es del orden de cientos de MB.
- GPU recomendadas: no se especifican; cualquier GPU con soporte CUDA puede ejecutar CTranslate2, pero el modelo esta optimizado para CPU.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) e incluso en equipos sin GPU.
- Opciones de despliegue: CTranslate2 (libreria nativa del artefacto), con bindings de Python; no se documenta soporte directo en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; la evaluacion se ejecuto en CPU con beam 4 sobre 200 frases, sin cifras de latencia publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `translate-windy-hplt-bn-en` | no disponible | no disponible | spBLEU 32,39 / chrF 57,75 (FLORES-200 devtest) | CC-BY-4.0 | CTranslate2 INT8, 0,1 GB |
| `HPLT/translate-bn-en-v2.0-hplt_opus` (base) | no disponible | no disponible | spBLEU 29,89 (pre-fog) | CC-BY-4.0 | Marian nativo (.npz + .spm + .vocab), `inference: false` |
| Otros modelos bn-en de OPUS/Marian | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base porque no se dispone de datos de otros sistemas bn-en en la informacion proporcionada.

## Limitaciones y advertencias

- Un solo par de idiomas y una sola direccion (bn→en); no traduce de ingles a bangla.
- FLORES-200 es prosa periodistica y enciclopedica; el rendimiento en registro conversacional o coloquial no esta caracterizado.
- No se realizo evaluacion humana; las metricas son automaticas (spBLEU y chrF).
- Riesgo de alucinacion y errores de traduccion en nombres propios, terminologia especializada y textos fuera de dominio, como en cualquier modelo Marian de este tamano.
- La licencia CC-BY-4.0 permite uso comercial y modificacion, pero exige atribucion; la model card incluye el aviso de atribucion al proyecto HPLT.
- Windstorm Labs no entreno el modelo base; el ajuste LoRA aplicado es minimo (delta maxima de pesos 2,839e-05), por lo que las mejoras respecto al original son marginales.
- El modelo original de HPLT se publica con `inference: false`; esta version es una recuperacion y conversion, no un entrenamiento nuevo.
- No hay datos publicados sobre sesgos, cobertura de dominios ni comportamiento con entradas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-bn-en
- Modelo base: https://huggingface.co/HPLT/translate-bn-en-v2.0-hplt_opus
- Ficha y puntuaciones en Windy Translate: https://windytranslate.com/models/translate-windy-hplt-bn-en
- Aplicacion Windy Traveler: https://windytraveler.com
