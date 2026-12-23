# WindyTranslate/translate-windy-hplt-ta-en

## Resumen

`translate-windy-hplt-ta-en` es un modelo de traduccion automatica neuronal para el par tamil-ingles (ta a en), derivado de `HPLT/translate-ta-en-v2.0-hplt_opus` del proyecto HPLT y redistribuido por WindyTranslate (Windstorm Labs) en formato CTranslate2 cuantizado a INT8. La arquitectura base es Marian NMT, un transformer encoder-decoder entrenado especificamente para traduccion, no un modelo generativo de proposito general. El repositorio ocupa 0,1 GB, lo que refleja su naturaleza compacta y su orientacion a inferencia en CPU.

Su relevancia practica reside en dos aspectos: por un lado, ofrece una via de despliegue ligera (CTranslate2 INT8, sin GPU) para un par de idiomas de bajos recursos como el tamil; por otro, documenta un caso de recuperacion tecnica interesante, ya que una conversion previa a formato transformers corrompio los pesos y el modelo se dio por inservible hasta que se reconvirtio desde los ficheros `.npz` originales de Marian. Sobre esa base se aplico un ajuste fino LoRA minimo (rango 8, 50 pasos, 2.000 pares de frases de opus100) fusionado en los pesos.

El modelo reporta 27,74 spBLEU y 52,91 chrF en FLORES-200 devtest (200 frases, beam 4, INT8 en CPU), frente a 26,71 spBLEU del upstream previo. La licencia CC-BY-4.0 permite uso comercial con atribucion obligatoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian NMT (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | Tamil (ta) a ingles (en), unico par |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`); base original en Marian `.npz` + `.spm` + `.vocab` |

## Arquitectura y entrenamiento

El modelo parte de `HPLT/translate-ta-en-v2.0-hplt_opus`, un sistema de traduccion neuronal Marian entrenado por el proyecto HPLT sobre datos de OPUS. Marian es una arquitectura transformer encoder-decoder disenada exclusivamente para traduccion, con vocabulario compartido tipo SentencePiece (`.spm`) y ficheros de vocabulario propios. El repositorio original se publica en formato nativo Marian y marcado como `inference: false`, por lo que requiere conversion para su uso en frameworks estandar.

Sobre la base se aplico un ajuste fino LoRA deliberadamente minimo, denominado "windy hallmark": rango 8, alpha 16, tasa de aprendizaje 2,5e-06, 50 pasos, modulos objetivo `q_proj` y `v_proj`, semilla 42 (reproducible) y 2.000 pares de frases de opus100_ta-en. Solo se modificaron 36 tensores, con un delta maximo absoluto de peso de 2,822e-05, es decir, un cambio practicamente imperceptible en los pesos. La verificacion de procedencia se realizo sobre el artefacto cuantizado descargable, con hashes SHA-256 distintos para el `model.bin` base y el derivado.

## Capacidades

- Traduccion de texto tamil a ingles, unico par de idiomas soportado.
- Inferencia en CPU mediante CTranslate2 con cuantizacion INT8, sin necesidad de GPU.
- Modelo de traduccion puro: no genera texto libre, no razona ni responde instrucciones.
- Sin soporte de tool calling, function calling ni agentes.
- Sin capacidades multimodales (vision, audio) ni modo de razonamiento.
- Sin capacidades multilingues mas alla del par ta-en.

## Casos de uso

- Traduccion de contenidos editoriales y noticias del tamil al ingles: el modelo esta evaluado en FLORES-200, un corpus de prosa periodistica y enciclopedica, por lo que es adecuado para articulos, notas de prensa y documentacion.
- Procesamiento por lotes en servidores sin GPU: al ser un modelo INT8 de 0,1 GB con CTranslate2, puede ejecutarse en CPU para traducir grandes volumenes de texto con coste de infraestructura minimo.
- Traduccion de documentacion tecnica y guias de usuario: util para organizaciones que publican material en tamil y necesitan version en ingles de forma automatizada.
- Normalizacion de datos para pipelines de NLP: traduccion de corpus tamil a ingles como paso previo a analisis de sentimiento, clasificacion o indexacion de busqueda.
- Subtitulado y localizacion de contenido: traduccion de guiones y transcripciones en tamil para su posterior revision humana en ingles.
- Integracion en aplicaciones web de traduccion: el modelo puede servirse detras de una API y combinarse con un frontend como Windy Traveler, orientado a traduccion en navegador.

## Benchmarks y rendimiento

Evaluacion en FLORES-200 devtest, 200 frases, beam 4, CTranslate2 INT8 en CPU. Metricas: spBLEU (tokenizador `flores200`) y chrF (`word_order=0`).

| Modelo | spBLEU | chrF |
|---|---:|---:|
| translate-windy-hplt-ta-en | 27,74 | 52,91 |
| Upstream (pre-fog) | 26,71 | no disponible |

No se han publicado resultados adicionales de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta pensado para inferencia en CPU con CTranslate2 INT8.
- Tamano en disco: aproximadamente 0,1 GB para el repositorio completo.
- GPU recomendadas: no disponibles ni necesarias; puede ejecutarse en CPU. Cualquier GPU consumer (por ejemplo RTX 4090) aceleraria la inferencia si se usa el backend CUDA de CTranslate2, pero no hay datos de rendimiento publicados.
- Cabe en cualquier equipo consumer, incluidos portatiles sin GPU dedicada.
- Opciones de despliegue: CTranslate2 (libreria nativa del modelo), con bindings en Python y servidor de inferencia propio de CTranslate2. No se distribuye en GGUF ni en formato transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translate-windy-hplt-ta-en | no disponible | no disponible | spBLEU 27,74 / chrF 52,91 (FLORES-200) | CC-BY-4.0 | Hugging Face, CTranslate2 INT8 |
| HPLT/translate-ta-en-v2.0-hplt_opus | no disponible | no disponible | spBLEU 26,71 (FLORES-200) | CC-BY-4.0 | Hugging Face, Marian nativo |
| Otros modelos ta-en (NLLB, IndicTrans2) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al upstream y a la referencia generica a otros sistemas ta-en, ya que no se dispone de datos de benchmarks de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Un unico par de idiomas: solo traduce de tamil a ingles; no soporta la direccion inversa ni otros idiomas.
- La evaluacion se basa en FLORES-200, prosa periodistica y enciclopedica, que dice poco sobre registros conversacionales o coloquiales.
- No se realizo evaluacion humana; las metricas son automaticas (spBLEU, chrF).
- Riesgo de alucinacion y errores de traduccion en dominios alejados del entrenamiento (terminologia tecnica especializada, jerga, textos legales).
- La licencia CC-BY-4.0 permite uso comercial y modificacion, pero exige atribucion; la model card incluye el aviso de atribucion a HPLT y a Windstorm Labs.
- El ajuste fino LoRA aplicado es minimo (delta maximo de peso 2,822e-05), por lo que las mejoras sobre el upstream son marginales.
- El modelo original de HPLT se publica con `inference: false` en formato nativo Marian; cualquier uso requiere conversion previa, y conversiones incorrectas pueden corromper los pesos, como ocurrio en el caso documentado.
- No hay datos sobre sesgos linguisticos o culturales especificos del par ta-en en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-ta-en
- Modelo base: https://huggingface.co/HPLT/translate-ta-en-v2.0-hplt_opus
- Catalogo de modelos de Windstorm Labs: https://windytranslate.com/models/translate-windy-hplt-ta-en
- Aplicacion web Windy Traveler: https://windytraveler.com
