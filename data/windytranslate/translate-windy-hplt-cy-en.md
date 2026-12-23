# WindyTranslate/translate-windy-hplt-cy-en

## Resumen

`translate-windy-hplt-cy-en` es un modelo de traducción automática neuronal bilingüe galés-inglés (cy a en) publicado por WindyTranslate (Windstorm Labs) y derivado del modelo Marian `HPLT/translate-cy-en-v2.0-hplt_opus` del proyecto HPLT. Se distribuye en formato CTranslate2 con cuantización INT8, lo que reduce el peso del repositorio a unos 0,1 GB y permite inferencia en CPU con requisitos muy bajos.

El modelo resuelve una tarea acotada: traducción directa de galés a inglés. Su relevancia técnica está en la nota de recuperación de la model card: una conversión previa a formato transformers corrompió los pesos y el modelo se dio por inservible; se recuperó el 26 de julio de 2026 convirtiendo el `.npz` original con el conversor oficial de Marian. Es decir, el fallo estaba en la conversión, no en el modelo base.

Sobre los pesos recuperados se aplicó un ajuste LoRA mínimo (rank 8, alpha 16, 50 pasos, 2000 pares de frases de opus100_cy-en) fusionado en los pesos base, con un delta máximo absoluto de 3,754e-05. El resultado se evaluó en FLORES-200 devtest con spBLEU 48,79 y chrF 68,92.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer seq2seq encoder-decoder), convertido a CTranslate2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (artefacto CTranslate2) |
| Idiomas soportados | galés (cy) como origen, inglés (en) como destino |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`), derivado de Marian `.npz` + `.spm` + `.vocab` |

## Arquitectura y entrenamiento

El modelo base es un Marian de traducción neuronal, arquitectura transformer encoder-decoder con tokenizador SentencePiece (`.spm`) y vocabulario propio (`.vocab`), publicado por el proyecto HPLT en formato nativo `.npz`. WindyTranslate lo convirtió con el conversor oficial de Marian a CTranslate2 y lo cuantizó a INT8. La model card indica que el repositorio upstream está marcado como `inference: false`, por lo que la conversión es un paso necesario para poder ejecutarlo.

El ajuste adicional es un LoRA deliberadamente mínimo: rank 8, alpha 16, learning rate 2,5e-06, 50 pasos, módulos objetivo `q_proj` y `v_proj`, semilla 42, entrenado con 2000 pares de frases de `opus100_cy-en`. Se modificaron 36 tensores con un delta máximo absoluto de 3,754e-05, es decir, un cambio de pesos prácticamente despreciable frente al modelo base. La model card incluye hashes SHA-256 del `model.bin` base y del artefacto final, verificados sobre el fichero cuantizado que se descarga.

## Capacidades

- Traducción automática bilingüe de galés a inglés, un único par de idiomas.
- Inferencia en CPU mediante CTranslate2 con cuantización INT8.
- Decodificación con beam search (la evaluación usa beam 4).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües más allá del par cy-en.
- No dispone de modo de razonamiento, visión ni audio.

## Casos de uso

- Traducción de contenido galés a inglés en sitios web y documentación: el modelo procesa texto plano en lotes con CTranslate2 y consume muy poca memoria, por lo que puede ejecutarse en el mismo servidor que sirve la web sin GPU.
- Normalización de corpus gallegos para investigación: traducción por lotes de artículos o textos administrativos a inglés para su análisis con herramientas que solo funcionan en inglés, aprovechando el bajo coste de inferencia en CPU.
- Traducción de subtítulos y transcripciones: al ser un modelo pequeño (0,1 GB en INT8), se puede integrar en un pipeline de post-procesado que traduzca segmentos cortos con baja latencia en CPU.
- Servicio de traducción bajo demanda en aplicaciones de viaje o turismo: la model card menciona Windy Traveler como interfaz sin código, y el modelo puede alimentar una API ligera de traducción cy-en con requisitos de hardware mínimos.
- Traducción de documentación técnica y páginas de ayuda: el modelo está evaluado en prosa periodística y enciclopédica (FLORES-200), registro cercano al de documentación formal.
- Evaluación comparativa de pipelines de conversión Marian a CTranslate2: el repositorio documenta hashes y deltas de pesos, lo que lo convierte en un caso reproducible para validar conversores y cuantización INT8.

## Benchmarks y rendimiento

Evaluación en FLORES-200 devtest, 200 frases, beam 4, CTranslate2 INT8 en CPU. Métricas: spBLEU con tokenizador `flores200` y chrF con `word_order=0`.

| Modelo | spBLEU | chrF |
|---|---:|---:|
| translate-windy-hplt-cy-en | 48,79 | 68,92 |
| upstream HPLT, pre-fog | 47,53 | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en la práctica; el artefacto INT8 ocupa unos 0,1 GB y está pensado para CPU.
- GPU recomendadas: no disponible; el modelo se evaluó en CPU con CTranslate2.
- Cabe en cualquier GPU consumer, y también en CPU sin GPU dedicada.
- Opciones de despliegue: CTranslate2 (librería nativa), con bindings de Python; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; la evaluación se hizo con beam 4 en CPU pero sin cifras de latencia publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translate-windy-hplt-cy-en | no disponible | no disponible | spBLEU 48,79 / chrF 68,92 en FLORES-200 | CC-BY-4.0 | Hugging Face, CTranslate2 INT8 |
| HPLT/translate-cy-en-v2.0-hplt_opus | no disponible | no disponible | spBLEU 47,53 en FLORES-200 | CC-BY-4.0 | Hugging Face, Marian `.npz` (`inference: false`) |
| Otros modelos cy-en | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparativa con datos es frente a su propio modelo base, donde el ajuste LoRA mejora el spBLEU en 1,26 puntos (47,53 a 48,79). No se dispone de datos de otros sistemas de traducción cy-en en la información proporcionada.

## Limitaciones y advertencias

- Un solo par de idiomas: galés a inglés. No traduce en sentido inverso ni a otros idiomas.
- FLORES-200 es prosa periodística y enciclopédica; la model card advierte que dice poco sobre registro conversacional.
- No se realizó evaluación humana; las métricas son automáticas (spBLEU y chrF).
- Riesgo de alucinación y errores de traducción no cuantificado en la información disponible.
- La licencia CC-BY-4.0 permite uso comercial y modificación, pero exige atribución; la model card incluye el aviso de atribución a HPLT y a Windstorm Labs.
- Windstorm Labs no entrenó el modelo base; solo realizó la conversión, cuantización y el ajuste LoRA.
- El repositorio upstream está marcado como `inference: false`, por lo que no se puede usar directamente sin conversión.
- El ajuste LoRA es mínimo (delta máximo 3,754e-05); las mejoras sobre el base son pequeñas y deben interpretarse con cautela.
- No hay datos publicados de sesgos, latencia, throughput ni comportamiento fuera del dominio de FLORES-200.

## Enlaces

- Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-cy-en
- Modelo base: https://huggingface.co/HPLT/translate-cy-en-v2.0-hplt_opus
- Catálogo y ficha del autor: https://windytranslate.com/models/translate-windy-hplt-cy-en
- Interfaz sin código: https://windytraveler.com
