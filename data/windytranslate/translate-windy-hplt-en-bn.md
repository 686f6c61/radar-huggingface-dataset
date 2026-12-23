# WindyTranslate/translate-windy-hplt-en-bn

## Resumen

`translate-windy-hplt-en-bn` es un modelo de traduccion automatica neuronal bilingue (ingles a bengali) publicado por WindyTranslate (Windstorm Labs) dentro de su catalogo abierto de modelos. Deriva del modelo Marian `HPLT/translate-en-bn-v2.0-hplt_opus` del proyecto HPLT y se distribuye convertido a formato CTranslate2 con cuantizacion INT8, lo que lo hace directamente desplegable en CPU con la libreria CTranslate2.

El modelo no ha sido entrenado desde cero: se trata de una conversion del artefacto original en formato Marian (`.npz` + `.spm` + `.vocab`) seguida de un ajuste fino LoRA deliberadamente minimo (rank 8, alpha 16, 50 pasos, 2000 pares de frases de opus100_bn-en) fusionado en los pesos base. Segun la model card, una conversion previa a formato transformers corrompio los pesos y el modelo fue descartado; se recupero el 2026-07-26 convirtiendo el `.npz` original con el conversor oficial de Marian.

Su relevancia es practica: ofrece un traductor en-bn ligero (repositorio de 0,1 GB) con licencia CC-BY-4.0 que permite uso comercial con atribucion, verificacion de procedencia mediante hashes SHA-256 del artefacto cuantizado y metricas publicadas en FLORES-200 (spBLEU 30,43 y chrF 48,92 con beam 4 en CPU).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq Marian (encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | Ingles (en) y bengali (bn) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`), derivado de Marian `.npz` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder clasico para traduccion automatica neuronal, heredado integramente del modelo base de HPLT. La model card no detalla el numero de capas, dimensiones ocultas ni el volumen de tokens de entrenamiento del modelo original; solo indica que el proyecto HPLT lo publica en formato nativo Marian y que su repo upstream esta marcado como `inference: false`.

Sobre esa base se aplico un ajuste fino LoRA minimo denominado "windy hallmark": rank 8, alpha 16, learning rate 2,5e-06, 50 pasos, modulos objetivo `q_proj` y `v_proj`, semilla 42 (reproducible) y 2000 pares de frases de `opus100_bn-en`. El ajuste modifico 36 tensores con un delta absoluto maximo de peso de 3,865e-05, es decir, un cambio practicamente imperceptible en los pesos. La procedencia se documenta con hashes SHA-256 del `model.bin` base y del modelo publicado, verificados sobre el artefacto cuantizado que se descarga.

## Capacidades

- Traduccion automatica de texto de ingles a bengali (unico par de idiomas soportado).
- Traduccion de frases y parrafos de prosa informativa y enciclopedica (dominio de FLORES-200).
- Inferencia en CPU gracias a la cuantizacion INT8 de CTranslate2.
- Decodificacion con busqueda por haz (beam search); la evaluacion publicada usa beam 4.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento ni etiquetas think.
- No tiene capacidades de vision, audio ni multimodalidad.
- No es un modelo de chat: no se documenta plantilla de conversacion ni soporte multi-turno.

## Casos de uso

- Traduccion de documentacion tecnica al bengali: el modelo puede traducir guias, manuales y fichas de producto en ingles a bengali por lotes en CPU, aprovechando su tamano reducido (0,1 GB) y la cuantizacion INT8 para ejecutarse en servidores sin GPU.
- Localizacion de contenido web y editorial: integrado en un pipeline de preprocesado que segmenta el texto en frases y llama al modelo con beam search, es adecuado para articulos y textos enciclopedicos, el dominio en el que se evaluo (FLORES-200).
- Traduccion de noticias y boletines: su rendimiento medido en FLORES-200 (spBLEU 30,43, chrF 48,92) lo hace util para traducir copy informativo en ingles a bengali antes de una revision humana.
- Servicio de traduccion bajo demanda en aplicaciones moviles o de escritorio: al ser un modelo CTranslate2 INT8 de bajo peso, puede empaquetarse en una aplicacion local sin depender de la nube.
- Procesamiento de corpus para investigacion: util para generar traducciones en-bn a gran escala en estudios de PLN de bajo recursos, con la ventaja de una licencia CC-BY-4.0 que permite redistribucion con atribucion.
- Traduccion de soporte al cliente en texto escrito: puede emplearse para traducir respuestas o consultas en ingles hacia bengali en un flujo asincrono, aunque la model card advierte que FLORES-200 no representa bien el registro conversacional y no hubo evaluacion humana.
- Pre-traduccion en flujos de subtitulado o transcripcion: como primera pasada automatica antes de un traductor humano, reduciendo el esfuerzo de traduccion de material en ingles a bengali.

## Benchmarks y rendimiento

Evaluacion publicada en la model card sobre FLORES-200 devtest, 200 frases, beam 4, CTranslate2 INT8 en CPU. Metricas: spBLEU (tokenizer `flores200`) y chrF (`word_order=0`).

| Modelo | spBLEU | chrF |
|---|---:|---:|
| `translate-windy-hplt-en-bn` (este modelo) | 30,43 | 48,92 |
| Upstream, pre-fog (`HPLT/translate-en-bn-v2.0-hplt_opus`) | 28,59 | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo de traduccion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,1 GB en INT8, por lo que la huella en memoria es muy reducida (del orden de cientos de MB).
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecucion en CPU con CTranslate2.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) con enorme margen, e incluso en hardware sin GPU.
- Opciones de despliegue: CTranslate2 (libreria nativa del modelo); el modelo base puede ejecutarse con Marian, y la conversion a otros runtimes no esta documentada.
- Latencia y throughput estimados: no disponibles; la evaluacion se realizo en CPU con beam 4 sobre 200 frases, sin cifras de velocidad publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en-bn | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `WindyTranslate/translate-windy-hplt-en-bn` | no disponible (repo 0,1 GB INT8) | no disponible | spBLEU 30,43 / chrF 48,92 (FLORES-200) | CC-BY-4.0 | Hugging Face, CTranslate2 INT8 |
| `HPLT/translate-en-bn-v2.0-hplt_opus` (upstream) | no disponible | no disponible | spBLEU 28,59 (pre-fog) | CC-BY-4.0 | Hugging Face, Marian `.npz` (`inference: false`) |
| Otros traductores en-bn de Marian/NLLB | no disponible | no disponible | no disponible | variable | no disponible |

La comparativa se limita al modelo upstream, del que este deriva; no se dispone de datos de otros traductores en-bn en la informacion proporcionada.

## Limitaciones y advertencias

- Un solo par de idiomas: exclusivamente ingles a bengali; no traduce en sentido inverso ni otros idiomas.
- Dominio limitado: la evaluacion se hizo con FLORES-200, prosa periodistica y enciclopedica, que dice poco sobre registro conversacional.
- Sin evaluacion humana: las metricas son automaticas (spBLEU y chrF) y no se realizo valoracion por traductores.
- Riesgo de alucinacion y errores de traduccion: como todo modelo NMT, puede producir traducciones fluidas pero incorrectas en terminos de contenido; se recomienda revision humana en usos sensibles.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible, pero el modelo hereda los del corpus de entrenamiento de HPLT y opus100.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial y modificacion, pero exige atribucion; la model card indica que la propia notice del modelo cumple esa atribucion.
- Caveat de procedencia: el ajuste LoRA aplicado es minimo (delta maximo 3,865e-05), por lo que las mejoras respecto al upstream son marginales; cualquier diferencia sustancial de comportamiento debe verificarse.
- El repo upstream de HPLT esta marcado como `inference: false`, por lo que no es directamente ejecutable sin conversion.
- No se documenta plantilla de chat ni soporte multi-turno; no debe usarse como modelo conversacional.

## Enlaces

- Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-en-bn
- Modelo base: https://huggingface.co/HPLT/translate-en-bn-v2.0-hplt_opus
- Ficha y puntuaciones en el catalogo de Windstorm Labs: https://windytranslate.com/models/translate-windy-hplt-en-bn
- Aplicacion web Windy Traveler: https://windytraveler.com
