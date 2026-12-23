# WindyTranslate/translate-windy-hplt-en-ml

## Resumen

`translate-windy-hplt-en-ml` es un modelo de traduccion automatica neuronal para un unico par de idiomas: ingles (en) a malayalam (ml). Lo publica WindyTranslate (Windstorm Labs) como parte de su catalogo abierto, y deriva del modelo `HPLT/translate-en-ml-v2.0-hplt_opus` del proyecto HPLT, entrenado originalmente con la arquitectura Marian y distribuido en formato nativo `.npz`.

El modelo se distribuye convertido a CTranslate2 y cuantizado a INT8, lo que reduce el peso del repositorio a unos 0,1 GB y permite inferencia eficiente en CPU. Sobre los pesos base se aplico un ajuste fino LoRA deliberadamente minimo (rango 8, alpha 16, 50 pasos, 2000 pares de frases de opus100) fusionado en los pesos, que modifica 36 tensores con una delta maxima absoluta de 3,974e-05.

Es relevante por su caracter practico: ofrece un artefacto listo para desplegar (CTranslate2 INT8) de un par de idiomas de bajos recursos como el malayalam, con licencia CC-BY-4.0 que permite uso comercial con atribucion, y documenta un caso de recuperacion de una conversion defectuosa a formato transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer seq2seq de traduccion, segun el modelo base HPLT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | Ingles (en) y malayalam (ml), direccion en a ml |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`), derivado de Marian `.npz` + `.spm` + `.vocab` |

## Arquitectura y entrenamiento

El modelo base es un sistema de traduccion neuronal Marian del proyecto HPLT, publicado originalmente en formato nativo Marian (`.npz`, `.spm`, `.vocab`) con la marca `inference: false`. WindyTranslate lo convirtio al formato CTranslate2 con el conversor oficial de Marian y lo cuantizo a INT8. Segun la model card, una conversion previa a formato transformers corrompio los pesos y produjo salidas intraducibles; el modelo se recupero el 26 de julio de 2026 reconvirtiendo el `.npz` original.

Sobre los pesos base se aplico un ajuste fino LoRA minimo ("windy hallmark") fusionado en los pesos: rango 8, alpha 16, learning rate 2.5e-06, 50 pasos, modulos objetivo `q_proj` y `v_proj`, semilla 42 (reproducible), con 2000 pares de frases de `opus100_en-ml`. El resultado modifica 36 tensores con una delta maxima absoluta de 3,974e-05. La model card incluye hashes sha256 del `model.bin` base y del artefacto final, verificados sobre el artefacto cuantizado descargable.

## Capacidades

- Traduccion automatica de un unico par de idiomas: ingles a malayalam.
- Inferencia eficiente en CPU gracias a la cuantizacion INT8 en CTranslate2.
- Decodificacion por haz (beam search); la evaluacion se realizo con beam 4.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- No se documenta soporte multimodal (vision, audio).
- Capacidad multilingue limitada estrictamente al par en-ml.

## Casos de uso

- Traduccion de documentacion tecnica al malayalam: el modelo puede traducir guias y manuales en ingles a malayalam en pipelines por lotes usando CTranslate2 en CPU, con un coste de infraestructura bajo gracias a su tamano de 0,1 GB.
- Localizacion de contenido web y editorial: integrable en un flujo de traduccion de articulos y noticias (el dominio de FLORES-200, sobre el que se evalua, es prensa y prosa enciclopedica) hacia malayalam.
- Servicio de traduccion en navegador o aplicaciones ligeras: su licencia CC-BY-4.0 y su reducido tamano permiten incrustarlo en servicios de traduccion orientados al usuario final, como el producto Windy Traveler citado en la model card.
- Traduccion de soporte y atencion al cliente en texto escrito: para mensajes de soporte en ingles que deban entregarse en malayalam, aunque la model card advierte que el registro conversacional no esta evaluado.
- Subtitulado y transcripcion traducida: traduccion de transcripciones en ingles a malayalam como paso posterior a un sistema ASR, en modo por lotes.
- Investigacion en traduccion de bajos recursos: como linea base reproducible (semilla 42, datos y hiperparametros documentados) para experimentos con el par en-ml.

## Benchmarks y rendimiento

Evaluacion en FLORES-200 devtest, 200 frases, beam 4, CTranslate2 INT8 en CPU. Metricas: spBLEU (tokenizador `flores200`) y chrF (`word_order=0`).

| Modelo | spBLEU | chrF |
|---|---:|---:|
| `translate-windy-hplt-en-ml` (este modelo) | 32,87 | 52,09 |
| Upstream HPLT, pre-fog | 29,43 | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible el numero de parametros; el repositorio ocupa 0,1 GB en INT8, por lo que el modelo cabe holgadamente en memoria de cualquier equipo.
- GPU recomendadas: no disponible; el modelo esta pensado para CPU con CTranslate2 INT8.
- Cabe en GPU consumer: si, en cualquier GPU consumer, dado el tamano del artefacto (0,1 GB), aunque no se documentan requisitos especificos.
- Opciones de despliegue: CTranslate2 (libreria declarada), con bindings de Python; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la evaluacion se hizo en CPU con beam 4 sin reportar tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (FLORES-200 en-ml) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `translate-windy-hplt-en-ml` | no disponible | no disponible | spBLEU 32,87 / chrF 52,09 | CC-BY-4.0 | Hugging Face, CTranslate2 INT8 |
| `HPLT/translate-en-ml-v2.0-hplt_opus` (base) | no disponible | no disponible | spBLEU 29,43 (pre-fog) | CC-BY-4.0 | Hugging Face, Marian `.npz` |
| Otras alternativas en-ml | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Un solo par de idiomas: ingles a malayalam; no traduce en sentido inverso ni otros pares.
- La evaluacion con FLORES-200 cubre prensa y prosa enciclopedica; no dice nada sobre registro conversacional.
- No se realizo evaluacion humana.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Licencia CC-BY-4.0: permite uso comercial y modificacion, pero exige atribucion; la model card indica que Windstorm Labs no entreno el modelo base y que la propia card sirve como aviso de atribucion.
- La model card advierte de que una conversion previa a formato transformers corrompio los pesos; debe usarse el artefacto CTranslate2 publicado y verificar los hashes sha256 indicados.
- El ajuste fino LoRA es minimo (delta maxima 3,974e-05), por lo que las diferencias respecto al base son pequenas y deben validarse en el dominio de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-en-ml
- Modelo base: https://huggingface.co/HPLT/translate-en-ml-v2.0-hplt_opus
- Catalogo y puntuaciones: https://windytranslate.com/models/translate-windy-hplt-en-ml
- Producto de traduccion en navegador: https://windytraveler.com
