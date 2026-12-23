# WindyTranslate/translate-windy-hplt-en-gu

## Resumen

translate-windy-hplt-en-gu es un modelo de traduccion automatica neuronal bilingue para el par ingles-gujarati (en a gu), publicado por WindyTranslate dentro de su catalogo Windstorm Labs. Deriva del modelo HPLT/translate-en-gu-v2.0-hplt_opus, desarrollado por el proyecto HPLT, y se distribuye en formato CTranslate2 cuantizado a INT8, lo que reduce el peso del repositorio a unos 0,1 GB y permite inferencia en CPU.

El modelo resuelve la traduccion de texto de ingles a gujarati en escenarios de produccion con requisitos de despliegue ligeros. Su relevancia reciente radica en una nota de recuperacion: una conversion previa a formato transformers corrompio los pesos y el modelo se dio por descartado, pero se recupero el 26 de julio de 2026 convirtiendo el archivo .npz original con el conversor oficial de Marian. Sobre esa base se aplico un ajuste fino LoRA minimo ("windy hallmark") fusionado en los pesos.

La arquitectura subyacente es Marian, un transformer encoder-decoder clasico de traduccion. No se dispone de datos sobre numero de parametros ni longitud de contexto en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | ingles (en) y gujarati (gu) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (model.bin); el modelo base original se publica en formato Marian nativo: .npz, .spm y .vocab |

## Arquitectura y entrenamiento

El modelo es un Marian de traduccion bilingue, una arquitectura transformer encoder-decoder orientada a traduccion automatica neuronal. El modelo base, HPLT/translate-en-gu-v2.0-hplt_opus, fue entrenado por el proyecto HPLT y se publica en formato Marian nativo (.npz, .spm, .vocab) con la marca `inference: false` en su repositorio. WindyTranslate convirtio ese .npz con el conversor oficial de Marian y lo exporto a CTranslate2 en INT8.

Sobre los pesos base se aplico un ajuste fino LoRA deliberadamente minimo, fusionado despues en los pesos: rank 8, alpha 16, learning rate 2.5e-06, 50 pasos, modulos objetivo `q_proj` y `v_proj`, semilla 42 (reproducible) y 2000 pares de frases del conjunto Helsinki-NLP/opus-100 en-gu. El ajuste modifico 36 tensores con una delta maxima absoluta de peso de 4.441e-05. El autor proporciona hashes SHA-256 del model.bin base y del resultante, verificados sobre el artefacto cuantizado descargable. No se informa del numero de tokens de entrenamiento del modelo base ni de si hubo RLHF o DPO.

## Capacidades

- Traduccion automatica de texto de ingles a gujarati, unico par de idiomas soportado.
- Inferencia en CPU gracias a la cuantizacion INT8 en CTranslate2.
- Decodificacion por haz (beam search); la evaluacion publicada usa beam 4.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue mas alla del par en-gu.
- No se documentan capacidades de vision, audio ni modo de razonamiento.

## Casos de uso

- Traduccion de documentacion tecnica de ingles a gujarati: el modelo puede traducir manuales y guias en lotes mediante CTranslate2, con un peso de 0,1 GB que facilita el despliegue en servidores sin GPU.
- Localizacion de interfaces y cadenas de producto: al ser un modelo bilingue especializado y ligero, encaja en pipelines de localizacion que procesan cadenas cortas de forma masiva en CPU.
- Traduccion de contenidos web en tiempo real: la cuantizacion INT8 y el formato CTranslate2 permiten servir peticiones con baja huella de memoria en entornos contenedorizados.
- Procesamiento de noticias y textos enciclopedicos: el modelo se evaluo en FLORES-200, un corpus de noticias y prosa enciclopedica, por lo que es adecuado para ese registro.
- Traduccion en entornos con recursos limitados: al caber en CPU y ocupar 0,1 GB, puede ejecutarse en dispositivos edge o en servidores compartidos sin GPU.
- Generacion de subtitulos o transcripciones traducidas: puede integrarse en un pipeline que reciba texto en ingles y produzca gujarati para publicacion posterior.

## Benchmarks y rendimiento

Evaluacion publicada por el autor en FLORES-200 devtest, 200 frases, beam 4, CTranslate2 INT8 en CPU. Metricas: spBLEU con tokenizador `flores200` y chrF con `word_order=0`.

| Modelo | spBLEU | chrF |
|---|---:|---:|
| translate-windy-hplt-en-gu | 29.41 | 50.23 |
| upstream HPLT (pre-fog) | 28.08 | no disponible |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,1 GB en INT8 y la inferencia publicada se ejecuto en CPU.
- GPU recomendadas: no disponible; el modelo esta pensado para ejecucion en CPU con CTranslate2.
- Cabe en GPU de consumo: si, dado el tamano del artefacto (0,1 GB), aunque no se documentan pruebas en GPU concretas.
- Opciones de despliegue: CTranslate2 (libreria nativa del modelo); el modelo base HPLT se distribuye en formato Marian nativo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translate-windy-hplt-en-gu | no disponible | no disponible | spBLEU 29.41, chrF 50.23 en FLORES-200 devtest | CC-BY-4.0 | Hugging Face, formato CTranslate2 INT8 |
| HPLT/translate-en-gu-v2.0-hplt_opus | no disponible | no disponible | spBLEU 28.08 (pre-fog) | CC-BY-4.0 | Hugging Face, formato Marian nativo |
| Otros modelos en-gu | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Un solo par de idiomas: ingles a gujarati; no soporta traduccion inversa ni otros idiomas.
- La evaluacion se realizo sobre FLORES-200, corpus de noticias y prosa enciclopedica, por lo que el rendimiento en registro conversacional es incierto.
- No se realizo evaluacion humana.
- Riesgo de alucinacion y errores de traduccion en dominios no cubiertos por los datos de entrenamiento; no se documentan sesgos concretos.
- La licencia CC-BY-4.0 permite uso comercial y modificacion, pero exige atribucion; la model card incluye el aviso de atribucion correspondiente.
- El autor no entreno el modelo base; cualquier garantia sobre la calidad del modelo base recae en el proyecto HPLT.
- La nota de recuperacion advierte de que una conversion previa a transformers corrompio los pesos; conviene verificar los hashes SHA-256 publicados del model.bin antes de usar el artefacto en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-en-gu
- Modelo base: https://huggingface.co/HPLT/translate-en-gu-v2.0-hplt_opus
- Catalogo de modelos de Windstorm Labs: https://windytranslate.com/models/translate-windy-hplt-en-gu
- Aplicacion web Windy Traveler: https://windytraveler.com
- Dataset de entrenamiento del ajuste LoRA: https://huggingface.co/datasets/Helsinki-NLP/opus-100
