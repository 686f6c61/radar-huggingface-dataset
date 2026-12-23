# WindyTranslate/translate-windy-hplt-en-lt

## Resumen

`translate-windy-hplt-en-lt` es un modelo de traduccion automatica neuronal bilingue (ingles a lituano) publicado por WindyTranslate, derivado del modelo del proyecto HPLT `HPLT/translate-en-lt-v2.0-hplt_opus`. Se distribuye en formato CTranslate2 con cuantizacion INT8, lo que reduce el peso del repositorio a unos 0,1 GB y permite inferencia en CPU con baja latencia. La arquitectura subyacente es Marian, un transformer encoder-decoder clasico de traduccion.

El modelo no es un entrenamiento desde cero: sobre los pesos originales de HPLT se aplico un ajuste fino LoRA deliberadamente minimo (rank 8, alpha 16, 50 pasos, 2000 pares de frases de opus100_en-lt) que modifica 36 tensores con una delta maxima absoluta de 6.048e-05. El resultado es practicamente identico al modelo base, pero con una mejora reportada en FLORES-200 de 30,7 a 32,27 spBLEU.

Su relevancia es practica: HPLT publica los modelos en formato Marian nativo (`.npz` + `.spm` + `.vocab`) marcados como `inference: false`, y una conversion previa a formato transformers corrompio los pesos. Este repositorio recupera el modelo convirtiendo el `.npz` original con el conversor oficial de Marian y lo empaqueta en CTranslate2 INT8 listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | Ingles (en) y lituano (lt), direccion en a lt |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`) |

## Arquitectura y entrenamiento

El modelo base es un Marian de traduccion bilingue entrenado por el proyecto HPLT sobre corpus OPUS. Marian emplea un transformer encoder-decoder estandar con atencion completa y tokenizacion SentencePiece; no incorpora mecanismos de atencion lineal ni decodificacion especulativa. El numero de capas, dimensiones y cabezas no se detalla en la informacion disponible.

Sobre ese base se aplico un LoRA minimo denominado "windy hallmark": rank 8, alpha 16, tasa de aprendizaje 2.5e-06, 50 pasos, modulos objetivo `q_proj` y `v_proj`, semilla 42 (reproducible) y 2000 pares de frases de opus100_en-lt. El ajuste modifica 36 tensores con una delta absoluta maxima de 6.048e-05, es decir, un cambio de pesos practicamente imperceptible. No se menciona RLHF, DPO ni datos adicionales de entrenamiento. La innovacion tecnica destacable es de ingenieria de distribucion: recuperar los pesos Marian originales desde `.npz` y exportarlos a CTranslate2 INT8, con hashes SHA-256 verificados sobre el artefacto cuantizado descargable.

## Capacidades

- Traduccion automatica bilingue en un unico par y direccion: ingles a lituano.
- Inferencia en CPU gracias a la cuantizacion INT8 de CTranslate2.
- Decodificacion con busqueda por haz (beam search), con beam 4 en la evaluacion reportada.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues mas alla del par en-lt.
- No dispone de modo de razonamiento, vision ni audio.
- No se documentan etiquetas think ni modos de pensamiento.

## Casos de uso

- Traduccion de documentacion tecnica del ingles al lituano: el modelo traduce prosa tecnica y enciclopedica con calidad medida en FLORES-200 (32,27 spBLEU), adecuada para borradores que luego revisa un traductor humano.
- Localizacion de sitios web y aplicaciones: al ser un modelo de 0,1 GB en INT8, puede desplegarse en contenedores pequenos o en el propio servidor de la aplicacion sin GPU dedicada.
- Traduccion por lotes en pipelines de datos: CTranslate2 ofrece inferencia por lotes eficiente en CPU, lo que permite procesar grandes volumenes de texto en-lt en entornos sin acelerador.
- Traduccion en tiempo real de contenido de noticias o enciclopedias: el dominio de entrenamiento (FLORES-200 es prosa periodistica y enciclopedica) coincide con este uso.
- Servicio de traduccion integrado en herramientas de escritorio o navegador: el tamano reducido permite empaquetar el modelo junto a la aplicacion cliente.
- Traduccion de catalogos y fichas de producto: para textos cortos y factuales el modelo ofrece una alternativa ligera frente a APIs de traduccion externas, con la atribucion CC-BY-4.0 incluida en la distribucion.

## Benchmarks y rendimiento

Evaluacion en FLORES-200 devtest, 200 frases, beam 4, CTranslate2 INT8 sobre CPU. Metricas: spBLEU (tokenizador `flores200`) y chrF (`word_order=0`).

| Modelo | spBLEU | chrF |
|---|---:|---:|
| Este modelo | 32,27 | 56,07 |
| Upstream HPLT (pre-fog) | 30,7 | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo solo realiza traduccion.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta pensado para CPU y el repositorio completo ocupa 0,1 GB en INT8.
- GPU recomendadas: no se especifican; CTranslate2 puede ejecutarse en GPU CUDA, pero no hay datos de rendimiento publicados para este modelo.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU, dado el tamano de 0,1 GB.
- Opciones de despliegue: CTranslate2 (libreria nativa del formato), con bindings de Python; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son compatibles con este formato.
- Latencia y throughput estimados: no disponibles; la evaluacion se realizo en CPU con CTranslate2 INT8, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translate-windy-hplt-en-lt | no disponible | no disponible | 32,27 spBLEU (FLORES-200 en-lt) | CC-BY-4.0 | Hugging Face, CTranslate2 INT8 |
| HPLT/translate-en-lt-v2.0-hplt_opus | no disponible | no disponible | 30,7 spBLEU (FLORES-200 en-lt) | CC-BY-4.0 | Hugging Face, Marian `.npz` (inference: false) |
| Otros modelos en-lt de Marian | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente al propio modelo base de HPLT, sobre el que este repositorio mejora 1,57 puntos de spBLEU en FLORES-200. No hay datos de otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Un solo par de idiomas y una sola direccion: ingles a lituano. No traduce en sentido inverso.
- La evaluacion se limita a FLORES-200, que es prosa periodistica y enciclopedica; el comportamiento en registro conversacional u otros dominios no esta medido.
- No se realizo evaluacion humana.
- Riesgo de alucinacion y errores de traduccion en textos fuera de dominio, como cualquier modelo neuronal de traduccion.
- La licencia CC-BY-4.0 permite uso comercial y modificacion, pero exige atribucion; el aviso de atribucion debe conservarse al redistribuir.
- El modelo base fue entrenado por el proyecto HPLT, no por WindyTranslate; el ajuste LoRA aplicado es minimo y no corrige sesgos del modelo original.
- El modelo se distribuye exclusivamente en CTranslate2, por lo que no es directamente cargable con transformers, vLLM ni llama.cpp.
- No se documentan sesgos especificos del modelo en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-en-lt
- Modelo base: https://huggingface.co/HPLT/translate-en-lt-v2.0-hplt_opus
- Catalogo de modelos de WindyTranslate: https://windytranslate.com/models/translate-windy-hplt-en-lt
- Aplicacion web Windy Traveler: https://windytraveler.com
