# WindyTranslate/translate-windy-hplt-kn-en

## Resumen

`translate-windy-hplt-kn-en` es un modelo de traducción automática neuronal bidireccional en un solo sentido (canarés a inglés, `kn` → `en`) publicado por WindyTranslate dentro de su catálogo abierto. Se distribuye en formato CTranslate2 cuantizado a INT8, derivado del modelo base `HPLT/translate-kn-en-v2.0-hplt_opus` del proyecto HPLT, que sigue una arquitectura Marian transformer encoder-decoder. El repositorio ocupa aproximadamente 0,1 GB, lo que lo hace adecuado para despliegue en CPU con requisitos de memoria muy reducidos.

El modelo incorpora un ajuste fino LoRA deliberadamente mínimo ("windy hallmark") fusionado sobre los pesos base: rango 8, alpha 16, 50 pasos, tasa de aprendizaje 2,5e-06, módulos objetivo `q_proj` y `v_proj`, semilla 42, entrenado con 2000 pares de frases del corpus `Helsinki-NLP/opus-100` en-kn. Solo se modificaron 36 tensores, con una delta máxima absoluta de pesos de 3,856e-05, por lo que el comportamiento es prácticamente idéntico al del modelo upstream.

Su relevancia radica en dos aspectos: por un lado, recupera un modelo que había sido descartado tras una conversión defectuosa a formato transformers (los pesos originales en `.npz` estaban intactos y se reconvirtieron con el conversor oficial de Marian el 26 de julio de 2026); por otro, ofrece una alternativa ligera y de licencia permisiva (CC-BY-4.0) para traducción canarés-inglés en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian transformer encoder-decoder (seq2seq) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | canarés (kn) como origen, inglés (en) como destino |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`), derivado de Marian `.npz` + `.spm` + `.vocab` |
| Tamano del repositorio | 0,1 GB |
| Libreria | ctranslate2 |
| Pipeline | translation |
| Modelo base | HPLT/translate-kn-en-v2.0-hplt_opus |

## Arquitectura y entrenamiento

El modelo es un transformer seq2seq de tipo Marian, la arquitectura estándar de los modelos de traducción de Helsinki-NLP y del proyecto HPLT. El entrenamiento original lo realizó el proyecto HPLT sobre datos OPUS (el sufijo `hplt_opus` del identificador base indica la procedencia del corpus). No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición detallada del dataset original.

Sobre los pesos base se aplicó un ajuste fino LoRA mínimo con los siguientes hiperparámetros: rango 8, alpha 16, tasa de aprendizaje 2,5e-06, 50 pasos, módulos objetivo `q_proj` y `v_proj`, semilla 42 y 2000 pares de frases del corpus `Helsinki-NLP/opus-100` en-kn. El ajuste modificó 36 tensores con una delta máxima absoluta de 3,856e-05, lo que confirma que el efecto sobre el modelo base es marginal. El artefacto final se convirtió a CTranslate2 y se cuantizó a INT8. La model card incluye hashes SHA-256 del `model.bin` base y del artefacto publicado, verificados sobre el archivo cuantizado descargable.

## Capacidades

- Traducción automática de canarés a inglés en un único sentido (`kn` → `en`).
- Generación de texto traducido con decodificación por haz (beam search); la evaluación publicada usa beam 4.
- Inferencia en CPU gracias a la cuantización INT8 de CTranslate2.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües más allá del par canarés-inglés.
- No dispone de modo de razonamiento, visión ni audio.

## Casos de uso

- Traducción de contenido web o documental del canarés al inglés en pipelines por lotes: el modelo puede procesar grandes volúmenes de texto en CPU con CTranslate2, lo que reduce costes frente a soluciones basadas en GPU.
- Localización de documentación técnica o administrativa: al ser un modelo seq2seq ligero (0,1 GB), se integra fácilmente en servicios de traducción bajo demanda para contenidos en canarés.
- Procesamiento de corpus de investigación: útil para investigadores que necesitan traducir conjuntos de datos en canarés a inglés sin depender de APIs externas, con la ventaja de la licencia CC-BY-4.0 que permite uso comercial y modificación.
- Traducción en entornos con recursos limitados: su tamaño reducido y la inferencia INT8 en CPU lo hacen adecuado para dispositivos edge o servidores sin GPU.
- Preprocesamiento para búsqueda y recuperación de información: traducir consultas o documentos en canarés a inglés antes de indexarlos en sistemas de búsqueda que operan principalmente en inglés.
- Evaluación comparativa de sistemas de traducción: como modelo de referencia ligero para medir mejoras de otros sistemas en el par canarés-inglés usando FLORES-200 como conjunto de evaluación.

## Benchmarks y rendimiento

Evaluación publicada en FLORES-200 devtest (200 frases, beam 4, CTranslate2 INT8 en CPU), con métricas spBLEU (tokenizador `flores200`) y chrF (`word_order=0`):

| Modelo | spBLEU | chrF |
|---|---:|---:|
| translate-windy-hplt-kn-en | 30,42 | 55,95 |
| Upstream (pre-fog) | 29,94 | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que se trata de un modelo especializado en traducción.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,1 GB en INT8, por lo que el uso de memoria es inferior a 1 GB.
- GPU recomendadas: no se especifican; el modelo está diseñado para inferencia en CPU con CTranslate2.
- Cabe en cualquier GPU consumer, aunque no es necesario su uso.
- Opciones de despliegue: CTranslate2 (librería nativa del modelo), con soporte de inferencia en CPU y GPU; también puede integrarse en servidores de traducción compatibles con CTranslate2.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translate-windy-hplt-kn-en | no disponible | no disponible | spBLEU 30,42 / chrF 55,95 (FLORES-200) | CC-BY-4.0 | Hugging Face (CTranslate2 INT8) |
| HPLT/translate-kn-en-v2.0-hplt_opus | no disponible | no disponible | spBLEU 29,94 (FLORES-200) | CC-BY-4.0 | Hugging Face (Marian `.npz`) |
| Otros modelos Marian kn-en | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva, ya que no se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Un solo par de idiomas: canarés a inglés (`kn` → `en`), sin soporte para el sentido inverso ni para otros idiomas.
- La evaluación en FLORES-200 se basa en prosa periodística y enciclopédica, por lo que dice poco sobre registros conversacionales o coloquiales.
- No se realizó evaluación humana.
- Riesgo de alucinación inherente a los modelos de traducción neuronal, especialmente en textos fuera de dominio.
- La licencia CC-BY-4.0 permite uso comercial y modificación, pero exige atribución; la model card incluye el aviso de atribución correspondiente.
- El ajuste LoRA aplicado es mínimo (delta máxima de pesos de 3,856e-05), por lo que las mejoras respecto al modelo base son marginales.
- La model card advierte de que una conversión anterior a formato transformers corrompió los pesos; si se intenta usar el modelo fuera de CTranslate2, debe verificarse la integridad de la conversión.

## Enlaces

- Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-kn-en
- Modelo base: https://huggingface.co/HPLT/translate-kn-en-v2.0-hplt_opus
- Catálogo de modelos de Windstorm Labs: https://windytranslate.com/models/translate-windy-hplt-kn-en
- Aplicación web Windy Traveler: https://windytraveler.com
- Corpus de entrenamiento del ajuste: Helsinki-NLP/opus-100 (Hugging Face)
