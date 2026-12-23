# WindyTranslate/translate-windy-hplt-eo-en

## Resumen

`WindyTranslate/translate-windy-hplt-eo-en` es un modelo de traduccion automatica neuronal bilingue para el par espanol-esperanto a ingles (eo → en), derivado del modelo Marian de HPLT `HPLT/translate-eo-en-v2.0-hplt_opus`. Lo publica WindyTranslate (Windstorm Labs) dentro de su catalogo abierto de modelos, y se distribuye ya convertido al formato CTranslate2 con cuantizacion INT8, listo para inferencia en CPU.

El modelo resuelve una tarea muy concreta: traduccion unidireccional de esperanto a ingles con un artefacto ligero (repositorio de 0,1 GB) y licencia CC-BY-4.0, que permite uso comercial con atribucion. Su relevancia practica radica en que el modelo original de HPLT se publica en formato Marian nativo (`.npz` + `.spm` + `.vocab`) marcado como `inference: false`, y una conversion previa a formato transformers corrompio los pesos; esta version se recupero el 26 de julio de 2026 convirtiendo el `.npz` original con el conversor oficial de Marian.

Sobre esa base se aplico un ajuste fino LoRA minimo ("windy hallmark") fusionado en los pesos, con rango 8, alpha 16, 50 pasos, tasa de aprendizaje 2.5e-06 y 2000 pares de frases de `opus100_eo-en`, que modifica 36 tensores con una delta maxima absoluta de 4.966e-05. El modelo reporta 39,76 spBLEU y 61,23 chrF en FLORES-200 devtest.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder estilo Marian (modelo de traduccion NMT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (artefacto CTranslate2) |
| Idiomas soportados | esperanto (eo) como origen, ingles (en) como destino |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`), derivado de Marian `.npz` |

## Arquitectura y entrenamiento

El modelo es un sistema de traduccion automatica neuronal de arquitectura transformer encoder-decoder en la familia Marian, heredado de `HPLT/translate-eo-en-v2.0-hplt_opus` del proyecto HPLT. El autor no entrena el modelo base: parte de los pesos publicados por HPLT en formato Marian nativo y los convierte con el conversor oficial de Marian a CTranslate2, cuantizando a INT8.

Sobre esos pesos se aplica un ajuste fino LoRA deliberadamente minimo, fusionado en los pesos base: rango 8, alpha 16, tasa de aprendizaje 2.5e-06, 50 pasos, modulos objetivo `q_proj` y `v_proj`, semilla 42 (reproducible) y 2000 pares de frases de `opus100_eo-en`. El ajuste toca 36 tensores con una variacion maxima absoluta de 4.966e-05, por lo que el comportamiento es practicamente el del modelo base. La procedencia se verifica con hashes SHA-256 del `model.bin` base (`d168bac7...e5587f`) y del artefacto publicado (`e13b48ab...c0734`), comprobados sobre el artefacto cuantizado descargable. No se documenta el volumen de tokens de entrenamiento original ni si hubo RLHF o DPO.

## Capacidades

- Traduccion de texto unidireccional de esperanto a ingles.
- Inferencia optimizada para CPU mediante CTranslate2 con cuantizacion INT8.
- Decodificacion con busqueda por haz (beam search); la evaluacion publicada usa beam 4.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es multilingue: un unico par de idiomas (eo → en).
- No incluye modo de razonamiento, vision ni audio.

## Casos de uso

- Traduccion de documentacion y articulos en esperanto a ingles: el modelo convierte prosa enciclopedica y periodistica con calidad medida en FLORES-200 (39,76 spBLEU), adecuado para volcar contenido de wikis, boletines o archivos de la comunidad esperantista.
- Procesamiento por lotes en servidores sin GPU: al ser un artefacto CTranslate2 INT8 de 0,1 GB, se puede ejecutar en CPU para traducir grandes volumenes de texto sin infraestructura acelerada.
- Normalizacion de corpus para investigacion: util para generar traducciones de referencia en ingles a partir de corpus en esperanto antes de entrenar otros modelos o construir conjuntos paralelos.
- Traduccion en el navegador o en el borde: el tamano reducido permite integrarlo en aplicaciones ligeras o servicios web de bajo coste, como el producto Windy Traveler mencionado por el autor.
- Traduccion de correo y comunicaciones de comunidades esperantistas: el modelo maneja texto general, aunque el autor advierte que FLORES-200 no cubre bien el registro conversacional.
- Pipeline de localizacion de contenido editorial: combinado con un corrector o un modelo de lenguaje posterior, sirve como primera pasada de traduccion para revisar por humanos.

## Benchmarks y rendimiento

Evaluacion publicada en FLORES-200 devtest, 200 frases, beam 4, CTranslate2 INT8 en CPU. Metricas: spBLEU con tokenizador `flores200` y chrF con `word_order=0`.

| Modelo | spBLEU | chrF |
|---|---:|---:|
| translate-windy-hplt-eo-en | 39,76 | 61,23 |
| Upstream HPLT (pre-fog) | 39,46 | no disponible |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto esta pensado para ejecucion en CPU con INT8 y el repositorio ocupa 0,1 GB.
- GPU recomendadas: no disponible; no se documenta requisito de GPU.
- Cabe en GPU de consumo: si, por el tamano del artefacto (0,1 GB), aunque el autor no publica requisitos especificos.
- Opciones de despliegue: CTranslate2 (libreria nativa del artefacto); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translate-windy-hplt-eo-en | no disponible | no disponible | 39,76 spBLEU / 61,23 chrF (FLORES-200) | CC-BY-4.0 | Hugging Face, CTranslate2 INT8 |
| HPLT/translate-eo-en-v2.0-hplt_opus | no disponible | no disponible | 39,46 spBLEU (pre-fog) | CC-BY-4.0 | Hugging Face, Marian `.npz` |
| Otros modelos eo → en | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica alternativa documentada en la informacion disponible es el modelo base de HPLT, del que este deriva; no se han encontrado comparativas con otros sistemas de traduccion eo → en.

## Limitaciones y advertencias

- Un unico par de idiomas (eo → en); no traduce en sentido inverso ni a otros idiomas.
- FLORES-200 es prosa periodistica y enciclopedica; el rendimiento en registro conversacional no esta caracterizado.
- No se realizo evaluacion humana.
- Riesgo de alucinacion y sesgos: no documentados por el autor; al ser un modelo NMT de 0,1 GB, la fidelidad depende del dominio.
- Licencia CC-BY-4.0: permite uso comercial y modificacion, pero exige atribucion; la model card incluye el aviso de atribucion a HPLT y a Windstorm Labs.
- El autor no entreno el modelo base; los cambios respecto al original son minimos (delta maxima 4.966e-05), por lo que las limitaciones del modelo HPLT se heredan.
- El modelo original de HPLT se marca como `inference: false` y una conversion previa a transformers corrompio los pesos; conviene usar el artefacto CTranslate2 publicado y verificar los hashes SHA-256.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-eo-en
- Modelo base: https://huggingface.co/HPLT/translate-eo-en-v2.0-hplt_opus
- Ficha y puntuaciones del catalogo: https://windytranslate.com/models/translate-windy-hplt-eo-en
- Aplicacion de traduccion en navegador: https://windytraveler.com
