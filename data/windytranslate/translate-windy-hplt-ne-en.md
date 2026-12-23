# WindyTranslate/translate-windy-hplt-ne-en

## Resumen

translate-windy-hplt-ne-en es un modelo de traduccion automatica neuronal bilingue para el par neerlandes-ingles (ne a en), distribuido en formato CTranslate2 con cuantizacion INT8. Lo publica WindyTranslate (Windstorm Labs) como derivado del modelo HPLT/translate-ne-en-v2.0-hplt_opus, desarrollado originalmente por el proyecto HPLT con arquitectura Marian y licencia CC-BY-4.0.

El modelo resuelve la traduccion unidireccional de neerlandes a ingles en entornos donde se prioriza un despliegue ligero: el repositorio ocupa 0,1 GB y el artefacto INT8 esta pensado para inferencia en CPU. Su relevancia practica radica en que recupera un modelo que habia quedado descartado por una conversion defectuosa a formato transformers; la recuperacion se hizo convirtiendo el fichero `.npz` original con el conversor oficial de Marian.

Sobre el modelo base se aplico un ajuste fino LoRA minimo (rango 8, alpha 16, 50 pasos, 2000 pares de frases de opus-100) fusionado en los pesos, con un delta maximo absoluto de 3,614e-05 y 36 tensores modificados. El resultado reporta 28,45 spBLEU y 54,31 chrF en FLORES-200 devtest.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq Marian (HPLT v2.0) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | neerlandes (ne) y ingles (en), direccion ne a en |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`), derivado de Marian `.npz` + `.spm` + `.vocab` |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Marian, un transformer encoder-decoder para traduccion automatica neuronal, publicado por el proyecto HPLT como `translate-ne-en-v2.0-hplt_opus` en formato nativo Marian (`.npz`, vocabulario SentencePiece `.spm` y `.vocab`). El repositorio original marcaba `inference: false`, por lo que la distribucion practica se hace mediante CTranslate2.

El ajuste fino posterior es deliberadamente minimo: LoRA con rango 8 y alpha 16 sobre los modulos `q_proj` y `v_proj`, tasa de aprendizaje 2,5e-06, 50 pasos, semilla 42 y 2000 pares de frases del dataset Helsinki-NLP/opus-100 en-ne. Los pesos LoRA se fusionaron en el modelo base, modificando 36 tensores con un delta maximo absoluto de 3,614e-05. La model card documenta los hashes SHA-256 del `model.bin` base y del resultante, verificados sobre el artefacto cuantizado descargable. No se documenta el volumen de tokens de entrenamiento del modelo original ni el uso de RLHF o DPO.

## Capacidades

- Traduccion automatica de texto de neerlandes a ingles, unica direccion soportada.
- Inferencia en CPU gracias a la cuantizacion INT8 de CTranslate2.
- Decodificacion por haz (beam search); la evaluacion publicada usa beam 4.
- Integracion mediante la libreria CTranslate2 (API de Python y binarios).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- No dispone de modo de razonamiento ni etiquetas think.
- Capacidad multilingue limitada al par ne-en; no se declaran otros idiomas.

## Casos de uso

- Traduccion de documentos neerlandeses a ingles en pipelines por lotes: el modelo procesa texto plano con CTranslate2 en CPU, lo que permite integrarlo en procesos ETL sin GPU y con un footprint de 0,1 GB.
- Localizacion de contenido editorial y noticias: el dominio de FLORES-200 (prosa periodistica y enciclopedica) coincide con el tipo de texto donde el modelo esta evaluado, con 28,45 spBLEU.
- Traduccion de fichas de producto y catalogos desde neerlandes: el modelo es adecuado para volumen alto y coste bajo, con revision humana posterior por la ausencia de evaluacion humana.
- Servicio de traduccion bajo demanda en aplicaciones web: al ejecutarse en CPU con INT8, puede desplegarse en contenedores pequenos junto a un servidor HTTP sin necesidad de GPU.
- Normalizacion de corpus para entrenamiento: traduccion de texto neerlandes a ingles para construir datasets paralelos o aumentar datos en ingles antes de entrenar otros modelos.
- Traduccion de consultas y formularios de soporte: util como primer paso en sistemas de atencion al cliente que normalizan entradas en neerlandes a ingles antes de pasarlas a un LLM o a un motor de busqueda.
- Traduccion de documentacion tecnica interna: el modelo permite convertir manuales y notas en neerlandes a ingles de forma reproducible, dado que la model card documenta semilla y hashes del proceso.

## Benchmarks y rendimiento

Evaluacion en FLORES-200 devtest, 200 frases, beam 4, CTranslate2 INT8 en CPU. Metricas: spBLEU con tokenizador `flores200` y chrF con `word_order=0`.

| Modelo | spBLEU | chrF |
|---|---:|---:|
| translate-windy-hplt-ne-en | 28,45 | 54,31 |
| Upstream HPLT (pre-fog) | 26,57 | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo es exclusivamente de traduccion.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en CPU; en GPU, el artefacto INT8 de 0,1 GB ocupa menos de 1 GB de memoria, aunque no se publican cifras exactas.
- GPU recomendadas: no se especifican; el modelo esta pensado para CPU con CTranslate2 INT8.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) y tambien en equipos sin GPU.
- Opciones de despliegue: CTranslate2 (libreria nativa), con soporte de Python y binarios; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translate-windy-hplt-ne-en | no disponible | no disponible | 28,45 spBLEU / 54,31 chrF (FLORES-200 devtest) | CC-BY-4.0 | Hugging Face, CTranslate2 INT8 |
| HPLT/translate-ne-en-v2.0-hplt_opus | no disponible | no disponible | 26,57 spBLEU (pre-fog) | CC-BY-4.0 | Hugging Face, Marian nativo |
| Otros modelos ne-en de Marian u OPUS | no disponible | no disponible | no disponible | variable | Hugging Face |

La comparativa detallada con alternativas de la misma categoria no esta disponible en la informacion proporcionada; el unico punto de referencia documentado es el modelo base HPLT, sobre el que este modelo reporta una mejora de 1,88 puntos de spBLEU.

## Limitaciones y advertencias

- Un solo par de idiomas y una sola direccion (ne a en); no traduce de ingles a neerlandes.
- La evaluacion se limita a FLORES-200 devtest (200 frases de prosa periodistica y enciclopedica), por lo que el rendimiento en registro conversacional o dominios especializados es desconocido.
- No se realizo evaluacion humana; las metricas son automaticas (spBLEU y chrF).
- Riesgo de alucinacion y de traducciones inexactas en textos fuera de dominio, propio de modelos NMT pequenos.
- La licencia CC-BY-4.0 permite uso comercial y modificacion, pero exige atribucion al proyecto HPLT y a Windstorm Labs; la model card incluye el aviso de atribucion.
- El ajuste fino LoRA es minimo (delta maximo 3,614e-05), por lo que las mejoras respecto al base son marginales y deben validarse en el dominio de uso.
- El modelo no fue entrenado por Windstorm Labs; cualquier problema de calidad del modelo base persiste.
- No se documentan sesgos especificos ni cobertura de variantes dialectales del neerlandes.

## Enlaces

- Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-ne-en
- Modelo base: https://huggingface.co/HPLT/translate-ne-en-v2.0-hplt_opus
- Catalogo de modelos de Windstorm Labs: https://windytranslate.com/models/translate-windy-hplt-ne-en
- Aplicacion web Windy Traveler: https://windytraveler.com
- Dataset de ajuste: Helsinki-NLP/opus-100 (https://huggingface.co/datasets/Helsinki-NLP/opus-100)
- Benchmark FLORES-200: no se proporciona enlace en la informacion disponible.
