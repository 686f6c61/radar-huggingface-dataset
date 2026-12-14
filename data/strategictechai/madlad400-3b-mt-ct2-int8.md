# StrategicTechAI/madlad400-3b-mt-ct2-int8

## Resumen

StrategicTechAI/madlad400-3b-mt-ct2-int8 es una conversion a CTranslate2 con cuantizacion int8 del modelo google/madlad400-3b-mt, un transformer encoder-decoder de tipo T5 desarrollado por Google Research para traduccion automatica multilingue. El modelo original forma parte de la familia MADLAD-400, entrenada sobre un corpus auditado de nivel documento que cubre aproximadamente 400 idiomas, y se publica bajo licencia Apache-2.0. Esta version concreta no modifica los pesos: solo cambia el formato de almacenamiento para reducir el tamano de 11 GB a unos 2,8 GB y permitir inferencia sin PyTorch, tanto en CPU como en GPU NVIDIA.

La relevancia practica de esta ficha radica en el empaquetado: CTranslate2 ofrece un motor de inferencia optimizado que, segun el autor, alcanza unas 6,5 frases por segundo en texto periodistico con lotes de 8 sobre una RTX 3500 Ada (12 GB) usando int8_float16, frente a 2,4 frases por segundo del modelo original en bfloat16 con Transformers. El consumo de memoria se situa en torno a 4 GB en CPU o GPU.

El modelo traduce a unos 400 idiomas y no requiere declarar el idioma de origen: basta con anteponer una etiqueta de destino como `<2de>` o `<2ja>` al texto y cerrar la secuencia con `</s>`. Esta version esta pensada como motor "MADLAD-400 3B Lite" dentro del Universal Translator de StrategicTech.AI, pero los pesos y la licencia son de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo T5 (MADLAD-400) |
| Parametros totales | 3B (aproximadamente, segun el modelo base google/madlad400-3b-mt) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el autor recomienda entradas de menos de unas 500 piezas y dividir textos largos por frases) |
| Tipos de cuantizacion | int8 (pesos); en ejecucion admite int8 y int8_float16 |
| Idiomas soportados | unos 400 idiomas en el modelo base; la model card declara en, ja, pt, es, fr, de, zh, ko y multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | CTranslate2 (directorio con modelo convertido); incluye spiece.model, tokenizer.json, tokenizer_config.json, special_tokens_map.json, added_tokens.json y generation_config.json |

## Arquitectura y entrenamiento

El modelo base es un transformer encoder-decoder con arquitectura T5, entrenado por Google Research sobre el corpus MADLAD-400, un dataset multilingue auditado de nivel documento que cubre aproximadamente 400 idiomas y que se describe en el paper arXiv:2309.04662. La model card de esta conversion no detalla el numero exacto de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; esa informacion corresponde al modelo original de Google y no se reproduce aqui.

La innovacion de esta publicacion es exclusivamente de despliegue: la conversion a CTranslate2 con cuantizacion int8 reduce el peso en disco de unos 11 GB a unos 2,8 GB y elimina la dependencia de PyTorch en inferencia. El autor indica que la decodificacion voraz (`beam_size=1`) coincide con el comportamiento por defecto del modelo original. No se documentan tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Traduccion automatica multilingue hacia aproximadamente 400 idiomas, con el idioma de destino indicado mediante una etiqueta `<2xx>` (codigo ISO 639-1) antepuesta al texto.
- Deteccion implicita del idioma de origen: no es necesario declararlo en la entrada.
- Traduccion entre pares de idiomas no ingleses (por ejemplo, es a de o en a ja), segun la cobertura del modelo base.
- Procesamiento por frases y parrafos cortos; el autor recomienda entradas de menos de unas 500 piezas y dividir textos largos.
- Decodificacion configurable: voraz (`beam_size=1`) o con haz (`beam_size` mayor), y longitud maxima de decodificacion ajustable (por defecto en el ejemplo, 512).
- Ejecucion en CPU o GPU NVIDIA sin PyTorch, mediante CTranslate2.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito; es un modelo exclusivamente de traduccion.

## Casos de uso

- Traduccion de documentacion tecnica: el modelo puede traducir parrafos y secciones de manuales a decenas de idiomas partiendo el texto por frases, lo que encaja con su recomendacion de entradas cortas y su licencia Apache-2.0 para uso comercial.
- Localizacion de interfaces y cadenas de producto: al aceptar etiquetas de destino por segmento, se puede procesar un lote de cadenas cortas en una sola pasada con `translate_batch`, reduciendo coste frente a llamadas individuales.
- Atencion al cliente multilingue: integrado en un backend de traduccion, permite responder en el idioma del usuario traduciendo mensajes de entrada y salida, con un consumo de unos 4 GB de memoria que cabe en servidores modestos.
- Traduccion en entornos sin GPU: la version int8 funciona en CPU, lo que la hace adecuada para despliegues en contenedores ligeros o en el borde de la red donde no hay acelerador disponible.
- Procesamiento por lotes de corpus: para traducir grandes volumenes de texto (por ejemplo, resenas o articulos) en pipelines offline, el rendimiento medido de unas 6,5 frases por segundo en una GPU de 12 GB permite estimar el throughput y planificar la capacidad.
- Traduccion de contenido editorial y noticias: el ejemplo de la model card usa texto periodistico, y el modelo base esta entrenado con datos web de nivel documento, lo que lo hace apropiado para articulos y parrafos completos.
- Traduccion multilingue en herramientas internas: al cubrir unos 400 idiomas con una sola etiqueta de destino, simplifica la logica de enrutamiento en aplicaciones que antes requeririan varios modelos por par de idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la calidad se midio con el Translation Scorecard (COMET-22, chrF++, spBLEU) sobre NTREX-128, FLORES+ devtest y FLEURS en 14 direcciones entre ingles y japones, portugues, espanol, frances, aleman, chino y coreano, pero los resultados "se anadiran aqui" y no se incluyen.

Los unicos datos de rendimiento disponibles son de velocidad y memoria, medidos por el autor en una RTX 3500 Ada (12 GB) con int8_float16:

| Metrica | Esta version (CTranslate2 int8) | Modelo original (Transformers bfloat16) |
|---|---|---|
| Frases por segundo (texto periodistico, lotes de 8) | 6,5 | 2,4 |
| Memoria necesaria | unos 4 GB (CPU o GPU) | no disponible |
| Tamano en disco | unos 2,8 GB | unos 11 GB |

## Requisitos de hardware

- VRAM estimada: unos 4 GB de memoria en GPU (int8_float16) segun el autor; en CPU, un consumo similar de RAM.
- GPU recomendadas: cualquier GPU NVIDIA compatible con CTranslate2; el autor midio sobre una RTX 3500 Ada de 12 GB. No se especifican requisitos para A100 o H100.
- Cabe en GPU de consumo: si, con 4 GB de memoria es viable en tarjetas de gama media con al menos esa VRAM; la model card no enumera modelos concretos.
- Opciones de despliegue: CTranslate2 (libreria Python `ctranslate2`), con `device="auto"` y `compute_type` ajustable (`int8` en CPU, `int8_float16` en GPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: aproximadamente 6,5 frases por segundo en lotes de 8 sobre RTX 3500 Ada con int8_float16; no se publican latencias por frase ni datos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| StrategicTechAI/madlad400-3b-mt-ct2-int8 | 3B | no disponible | unos 400 | Apache-2.0 | CTranslate2 int8 |
| google/madlad400-3b-mt | 3B | no disponible | unos 400 | Apache-2.0 | Transformers (safetensors) |
| Alternativas de traduccion de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos concretos es frente al modelo base original: misma arquitectura y pesos, pero esta version ocupa unos 2,8 GB frente a 11 GB y ejecuta 6,5 frente a 2,4 frases por segundo en la configuracion medida. No se dispone de informacion sobre otros modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- El modelo base se entreno con datos web; la propia model card remite a la ficha de google/madlad400-3b-mt para revisar sesgos y usos previstos antes de utilizarlo.
- Riesgo de alucinacion y de traducciones incorrectas en idiomas con pocos recursos o en dominios especializados; no se han publicado metricas de calidad que permitan acotarlo.
- Limitacion de longitud: el autor recomienda entradas de menos de unas 500 piezas y dividir textos largos por frases, lo que puede degradar la coherencia en documentos largos.
- La model card declara solo ocho idiomas en el campo `language` (en, ja, pt, es, fr, de, zh, ko) aunque el modelo base cubre unos 400; la cobertura real fuera de esos idiomas no esta verificada en esta publicacion.
- Requiere anteponer la etiqueta de destino `<2xx>` y cerrar la entrada con `</s>`; un uso incorrecto del formato produce salidas erroneas.
- Licencia Apache-2.0, que permite uso comercial, pero los pesos son de Google y cualquier obligacion de atribucion debe respetarse segun la licencia original.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo dia: no hay evidencia de uso en produccion ni validacion independiente de la conversion.
- No se publican resultados de calidad (COMET, chrF++, spBLEU) pese a que la model card anuncia su publicacion futura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StrategicTechAI/madlad400-3b-mt-ct2-int8
- Modelo base: https://huggingface.co/google/madlad400-3b-mt
- Paper MADLAD-400: https://arxiv.org/abs/2309.04662
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- StrategicTech.AI: https://www.strategictech.ai
