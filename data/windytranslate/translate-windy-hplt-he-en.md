# WindyTranslate/translate-windy-hplt-he-en

## Resumen

`translate-windy-hplt-he-en` es un modelo de traduccion automatica neuronal bilingue hebreo-ingles publicado por WindyTranslate (Windstorm Labs) dentro de su catalogo abierto de modelos. Se deriva del modelo `HPLT/translate-he-en-v2.0-hplt_opus` del proyecto HPLT, entrenado con la arquitectura Marian (transformer encoder-decoder) y distribuido en formato CTranslate2 cuantizado a INT8, lo que reduce el peso del repositorio a unos 0,1 GB y permite inferencia en CPU con baja latencia.

El modelo no ha sido entrenado desde cero por el autor: es un fine-tune LoRA deliberadamente minimo (rango 8, alpha 16, 50 pasos, 2000 pares de frases de opus100_he-en) fusionado sobre los pesos base, con un delta maximo absoluto de 4,675e-05 y solo 36 tensores modificados. Su interes practico reside en que recupera un modelo que habia sido descartado tras una conversion defectuosa a formato transformers, documentando la procedencia mediante hashes SHA-256 y ofreciendo una alternativa ligera y verificable para traduccion hebreo-ingles en entornos sin GPU.

La relevancia actual es limitada pero concreta: cubre un par de idiomas poco atendido (hebreo a ingles) con licencia CC-BY-4.0 que permite uso comercial con atribucion, y con una evaluacion reproducible en FLORES-200 (spBLEU 40,15 y chrF 63,79) que permite comparar frente al modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | hebreo (he) a ingles (en), unico par |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`) |

## Arquitectura y entrenamiento

El modelo base `HPLT/translate-he-en-v2.0-hplt_opus` emplea la arquitectura Marian, un transformer encoder-decoder disenado especificamente para traduccion automatica neuronal, con vocabulario SentencePiece (`.spm`) y ficheros `.vocab` y `.npz` nativos. HPLT distribuye el modelo en formato Marian y marca sus repositorios con `inference: false`, por lo que la conversion a otros formatos debe hacerse con el conversor oficial de Marian.

Sobre esos pesos, WindyTranslate aplico un fine-tune LoRA minimo denominado "windy hallmark": rango 8, alpha 16, tasa de aprendizaje 2.5e-06, 50 pasos, modulos objetivo `q_proj` y `v_proj`, semilla 42 para reproducibilidad, y 2000 pares de frases del corpus opus100_he-en. El resultado modifica 36 tensores con un delta maximo absoluto de 4,675e-05, es decir, un ajuste muy conservador que apenas altera el comportamiento del modelo base. La model card documenta los hashes SHA-256 del `model.bin` base y del resultante, verificados sobre el artefacto cuantizado que se descarga.

## Capacidades

- Traduccion automatica bilingue de hebreo a ingles, unico par soportado.
- Inferencia en CPU gracias a la cuantizacion INT8 con CTranslate2, sin necesidad de GPU.
- Decodificacion con busqueda por haz (beam search); la evaluacion publicada usa beam 4.
- Ejecucion reproducible: semilla 42 y hashes de procedencia verificables.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No dispone de capacidades multimodales (vision, audio) ni de generacion de codigo.
- No es un modelo conversacional: no esta disenado para chat multi-turno ni instrucciones generales.

## Casos de uso

- Traduccion por lotes de documentos hebreos a ingles en servidores sin GPU: el modelo INT8 de 0,1 GB se ejecuta con CTranslate2 en CPU y procesa corpus completos con un consumo de memoria minimo, adecuado para pipelines nocturnos de traduccion de articulos, informes o expedientes.
- Traduccion en tiempo real de contenido web hebreo: integrado en un backend que reciba texto de un CMS o foro, el modelo traduce titulos y parrafos con beam 4 y latencia baja en CPU, suficiente para renderizar paginas en ingles bajo demanda.
- Normalizacion de datos de entrenamiento: convertir corpus hebreos (noticias, enciclopedias, documentacion) a ingles para alimentar modelos mayores o sistemas de recuperacion de informacion, aprovechando que el modelo esta afinado sobre datos tipo opus100.
- Traduccion de subtitulos y transcripciones: al operar en CPU y con pesos pequenos, puede desplegarse en un contenedor ligero que traduzca segmentos cortos de video o audio transcrito en hebreo antes de publicarlos en ingles.
- Servicio de traduccion con atribucion obligatoria: al ser CC-BY-4.0, encaja en productos comerciales que puedan incluir la nota de atribucion a HPLT y Windstorm Labs, por ejemplo una API interna de traduccion para una organizacion con contenido en hebreo.
- Evaluacion comparativa de motores de traduccion: su tamano reducido y su evaluacion publicada en FLORES-200 lo convierten en una linea base rapida para comparar frente a modelos Marian mas grandes o sistemas NMT comerciales en tareas hebreo-ingles.
- Traduccion offline en dispositivos con recursos limitados: el artefacto de 0,1 GB puede empaquetarse en aplicaciones de escritorio o edge que necesiten traducir hebreo a ingles sin conexion a internet.

## Benchmarks y rendimiento

Evaluacion publicada en la model card sobre FLORES-200 devtest (200 frases, beam 4, CTranslate2 INT8 en CPU), con spBLEU usando el tokenizador `flores200` y chrF con `word_order=0`:

| Modelo | spBLEU | chrF |
|---|---:|---:|
| this model (translate-windy-hplt-he-en) | 40,15 | 63,79 |
| upstream, pre-fog (HPLT/translate-he-en-v2.0-hplt_opus) | 39,71 | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que se trata de un modelo de traduccion y no de un modelo de proposito general.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en GPU; el modelo corre en CPU con CTranslate2 INT8 y un repositorio de 0,1 GB, por lo que el consumo de RAM es del orden de cientos de MB.
- GPU recomendadas: no requiere GPU; puede ejecutarse en cualquier CPU moderna. Si se desea acelerar, CTranslate2 admite CUDA, pero no hay datos de rendimiento en GPU publicados.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) y tambien en equipos sin GPU dedicada.
- Opciones de despliegue: CTranslate2 (libreria nativa), con bindings para Python; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje generativo en formato GGUF/safetensors.
- Latencia y throughput estimados: no disponibles; la model card solo indica que la evaluacion se ejecuto en CPU con INT8 y beam 4, sin cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translate-windy-hplt-he-en | no disponible | no disponible | spBLEU 40,15 / chrF 63,79 en FLORES-200 | CC-BY-4.0 | Hugging Face, CTranslate2 INT8 |
| HPLT/translate-he-en-v2.0-hplt_opus (upstream) | no disponible | no disponible | spBLEU 39,71 en FLORES-200 | CC-BY-4.0 | Hugging Face, formato Marian nativo |
| Otros modelos Marian he-en | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable directo con datos publicados es el modelo upstream del que deriva, con una diferencia de +0,44 puntos de spBLEU a favor de la version de WindyTranslate. No se dispone de informacion sobre otros modelos comparables de traduccion hebreo-ingles en la busqueda realizada.

## Limitaciones y advertencias

- Un solo par de idiomas (hebreo a ingles); no traduce en sentido inverso ni a otros idiomas.
- La evaluacion se limita a FLORES-200, que es prosa periodistica y enciclopedica; el comportamiento en registro conversacional, coloquial o tecnico no esta medido.
- No se realizo evaluacion humana, por lo que la calidad percibida en produccion puede diferir de las metricas automaticas.
- Riesgo de alucinacion y de traducciones inexactas en textos ambiguos, nombres propios o terminologia especializada, comun en modelos NMT pequenos.
- La licencia CC-BY-4.0 permite uso comercial y modificacion, pero exige atribucion tanto a HPLT como a Windstorm Labs; omitirla incumple la licencia.
- El modelo base fue marcado con `inference: false` por HPLT, y una conversion previa a transformers corrompio los pesos; cualquier reversion a otros formatos debe hacerse con el conversor oficial de Marian y verificarse contra los hashes publicados.
- El ajuste LoRA es minimo (delta maximo 4,675e-05), por lo que las mejoras frente al upstream son marginales y no deben sobrestimarse.
- No es un modelo de chat ni sigue instrucciones; no debe usarse para tareas de razonamiento, generacion de codigo o agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-he-en
- Modelo base: https://huggingface.co/HPLT/translate-he-en-v2.0-hplt_opus
- Catalogo y puntuaciones del autor: https://windytranslate.com/models/translate-windy-hplt-he-en
- Aplicacion web del autor (Windy Traveler): https://windytraveler.com
- Resultados de busqueda web sin relacion con el modelo (Linguee, ejemplos de traduccion ingles-frances): https://www.linguee.com/english-french/translation/draft+in+english.html y https://www.linguee.com/english-french/translation/a+draft.html
