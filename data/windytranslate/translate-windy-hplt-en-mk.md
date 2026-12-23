# WindyTranslate/translate-windy-hplt-en-mk

## Resumen

`translate-windy-hplt-en-mk` es un modelo de traduccion automatica neuronal bilingue para el par ingles-macedonio (en a mk), publicado por WindyTranslate (Windstorm Labs) y derivado del modelo `HPLT/translate-en-mk-v2.0-hplt_opus` del proyecto HPLT. Se distribuye en formato CTranslate2 con cuantizacion INT8, lo que reduce el peso del repositorio a unos 0,1 GB y permite inferencia en CPU.

El modelo parte de una arquitectura Marian (seq2seq transformer encoder-decoder) entrenada originalmente por HPLT y publicada en formato nativo `.npz`. WindyTranslate la convirtio al formato CTranslate2 mediante el conversor oficial de Marian y aplico un ajuste fino LoRA minimo (rango 8, alpha 16, 50 pasos, 2000 pares de frases de opus100) fusionado en los pesos base. La model card documenta un incidente previo de conversion corrupta a formato transformers, recuperada el 26 de julio de 2026.

Su relevancia es acotada: es un modelo especializado de traduccion en un unico par de idiomas, con licencia CC-BY-4.0 que permite uso comercial con atribucion, y con evaluacion publicada en FLORES-200 devtest (spBLEU 40,77 y chrF 61,93). Resulta util como componente ligero de traduccion en pipelines donde no se requiere un LLM generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer seq2seq encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | ingles (en) y macedonio (mk), direccion en a mk |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`), derivado de `.npz` de Marian |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Marian, un transformer encoder-decoder orientado a traduccion automatica neuronal. El modelo base `HPLT/translate-en-mk-v2.0-hplt_opus` fue entrenado por el proyecto HPLT y publicado en formato nativo Marian (`.npz`, `.spm` y `.vocab`), marcado como `inference: false` en su repositorio original.

Sobre ese base, WindyTranslate aplico un ajuste fino LoRA deliberadamente minimo denominado "windy hallmark": rango 8, alpha 16, tasa de aprendizaje 2,5e-06, 50 pasos, modulos objetivo `q_proj` y `v_proj`, semilla 42 (reproducible) y 2000 pares de frases de `opus100_en-mk`. El ajuste modifico 36 tensores con un delta absoluto maximo de peso de 4,155e-05, es decir, un cambio practicamente imperceptible en los pesos. La model card incluye hashes SHA-256 del `model.bin` base y del resultante para trazabilidad de procedencia.

No se documenta en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion completa del dataset ni si hubo tecnicas de RLHF o DPO.

## Capacidades

- Traduccion automatica de ingles a macedonio, unico par y direccion soportados.
- Inferencia en CPU gracias a la cuantizacion INT8 de CTranslate2.
- Decodificacion con busqueda por haz (beam search); la evaluacion publicada usa beam 4.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo de pensamiento ("thinking mode") ni de etiquetas think.
- No soporta vision, audio ni otras modalidades.
- Capacidad multilingue limitada a los dos idiomas del par.

## Casos de uso

- Traduccion de documentacion tecnica de ingles a macedonio: el modelo puede integrarse en un pipeline de preprocesado que traduzca guias y manuales antes de publicarlos, aprovechando su bajo consumo de recursos y su despliegue en CPU.
- Localizacion de contenido web estatico: para sitios con volumen moderado de texto en ingles, el modelo permite generar versiones en macedonio en lotes mediante CTranslate2 sin necesidad de GPU.
- Traduccion por lotes en entornos sin GPU: al ejecutarse en CPU con INT8 y ocupar unos 0,1 GB, es adecuado para servidores modestos o contenedores ligeros que procesen articulos, noticias o fichas de producto.
- Preprocesado de corpus para investigacion: util para generar traducciones preliminares de conjuntos de datos en ingles hacia macedonio antes de un filtrado o revision humana.
- Traduccion de subtitulos o transcripciones: para contenido en ingles que requiera una version en macedonio con latencia baja en CPU, aunque la calidad en registro conversacional no esta evaluada.
- Componente de traduccion en aplicaciones de mensajeria o soporte: puede incrustarse como microservicio de traduccion en a mk dentro de una arquitectura mayor, siempre que se acepte la ausencia de evaluacion humana y de contexto conversacional verificado.

## Benchmarks y rendimiento

Evaluacion publicada en la model card sobre FLORES-200 devtest (200 frases, beam 4, CTranslate2 INT8 en CPU), con tokenizer `flores200` para spBLEU y chrF con `word_order=0`:

| Modelo | spBLEU | chrF |
|---|---:|---:|
| translate-windy-hplt-en-mk | 40,77 | 61,93 |
| Upstream (pre-fog) | 39,58 | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que se trata de un modelo de traduccion y no de un LLM generalista.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,1 GB en INT8, por lo que el modelo cabe holgadamente en memoria de cualquier GPU consumer.
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecucion en CPU con CTranslate2.
- Cabe en GPU consumer: si, en cualquier GPU consumer actual (por ejemplo, RTX 3060, RTX 4090), aunque no es su escenario principal.
- Opciones de despliegue: CTranslate2 (libreria nativa del modelo), con soporte de inferencia en CPU y GPU; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la evaluacion se realizo en CPU con beam 4 sobre 200 frases, sin cifras de latencia publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translate-windy-hplt-en-mk | no disponible | no disponible | spBLEU 40,77 / chrF 61,93 en FLORES-200 devtest | CC-BY-4.0 | Hugging Face, CTranslate2 INT8 |
| HPLT/translate-en-mk-v2.0-hplt_opus | no disponible | no disponible | spBLEU 39,58 (pre-fog) | CC-BY-4.0 | Hugging Face, formato Marian `.npz` |
| Otros modelos en-mk | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica alternativa documentada en la informacion disponible es el modelo base de HPLT, del que este deriva. No se dispone de datos de otros sistemas de traduccion en-mk para comparar.

## Limitaciones y advertencias

- Un solo par de idiomas (en a mk) y una sola direccion; no traduce de macedonio a ingles.
- La evaluacion se limita a FLORES-200, que contiene prosa periodistica y enciclopedica; no dice nada sobre registro conversacional.
- No se realizo evaluacion humana, por lo que la calidad percibida en produccion no esta verificada.
- Riesgo de alucinacion o traduccion defectuosa en dominios especializados (terminologia tecnica, legal o medica) no evaluados.
- La licencia CC-BY-4.0 permite uso comercial y modificacion, pero exige atribucion; la model card indica que la propia noticia de atribucion debe conservarse.
- El ajuste LoRA aplicado es minimo (delta maximo de peso 4,155e-05), por lo que las diferencias de calidad frente al modelo base son marginales.
- Existe un antecedente documentado de conversion corrupta a formato transformers que producia salida no traducible; debe utilizarse el artefacto CTranslate2 publicado y verificar los hashes SHA-256 indicados.
- No se documentan sesgos conocidos del modelo en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-en-mk
- Modelo base: https://huggingface.co/HPLT/translate-en-mk-v2.0-hplt_opus
- Catalogo de modelos de Windstorm Labs: https://windytranslate.com/models/translate-windy-hplt-en-mk
- Aplicacion web Windy Traveler: https://windytraveler.com
