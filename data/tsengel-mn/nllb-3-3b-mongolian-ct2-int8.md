# Tsengel-mn/nllb-3.3b-mongolian-ct2-int8

## Resumen

NLLB-3.3B Mongolian v3.0 es un modelo de traduccion automatica neuronal especializado en el par de idiomas ingles-mongol, derivado del modelo multilingue facebook/nllb-200-3.3B de Meta. El autor, Tsengel-mn, ha realizado un ajuste fino (finetune) sobre el modelo base y ha publicado los pesos convertidos al formato CTranslate2 con cuantizacion INT8, lo que reduce el peso del repositorio a 6,7 GB y permite inferencia en CPU con una latencia declarada de aproximadamente 549 ms.

El modelo aborda un problema concreto: la calidad de traduccion del mongol en los modelos NLLB genericos es inferior a la de otros idiomas mejor representados en los datos de entrenamiento. El autor reporta una mejora de +3,77 puntos de ChrF2++ en la direccion EN -> MN y de +3,08 en MN -> EN sobre un conjunto de evaluacion fijo de 66 pares, alcanzando un promedio de 46,17.

La relevancia actual del modelo reside en su formato de despliegue: al estar en CTranslate2 INT8, puede ejecutarse en servidores sin GPU y en entornos con recursos limitados, lo que facilita su integracion en pipelines de traduccion de produccion para contenido en mongol. La licencia GPL-3.0 condiciona, no obstante, su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder denso (NLLB, derivado de facebook/nllb-200-3.3B) |
| Parametros totales | 3,3 mil millones (modelo base); pesos publicados en INT8 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | en, mn (ingles y mongol) |
| Licencia | GPL-3.0 |
| Formato de pesos | CTranslate2 (INT8); tamano del repo 6,7 GB |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura NLLB-200 (No Language Left Behind) de Meta, un transformer encoder-decoder denso de 3,3 mil millones de parametros disenado originalmente para traduccion entre 200 idiomas. Sobre esta base, el autor ha aplicado un ajuste fino orientado al par ingles-mongol y ha convertido los pesos resultantes al formato CTranslate2 con cuantizacion INT8 para optimizar la inferencia en CPU.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset de ajuste fino ni si se emplearon tecnicas de RLHF o DPO. El autor menciona haber corregido 1966 casos de ortografia heredada (legacy spelling) que quedan a cero en la version v3.0, lo que sugiere un trabajo de normalizacion ortografica del mongol en los datos de entrenamiento. No se documentan innovaciones arquitectonicas adicionales mas alla de la conversion a CTranslate2.

## Capacidades

- Traduccion automatica bidireccional entre ingles y mongol (EN -> MN y MN -> EN).
- Normalizacion ortografica del mongol, con eliminacion de variantes de ortografia heredada segun el autor.
- Inferencia optimizada en CPU gracias a la cuantizacion INT8 de CTranslate2.
- Integracion con la libreria CTranslate2 y con servidores de traduccion compatibles (por ejemplo, argos-translate o servidores propios basados en CTranslate2).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.
- No se documentan capacidades multilingues mas alla del par en-mn.

## Casos de uso

- Traduccion de documentacion tecnica del ingles al mongol: el modelo traduce articulos y manuales con un ChrF2++ reportado de 49,69 en EN -> MN, adecuado para contenido informativo donde se tolera revision humana posterior.
- Localizacion de interfaces y cadenas de aplicaciones: al ejecutarse en CPU con ~549 ms por peticion, puede desplegarse en servidores modestos para traducir textos cortos de UI en lotes.
- Traduccion de noticias y contenido web: el ajuste sobre ortografia mongola reduce la necesidad de postprocesado ortografico, lo que simplifica pipelines de publicacion automatizada.
- Subtitulado y transcripcion traducida: la inferencia en CPU permite procesar lotes de segmentos cortos sin GPU dedicada, integrable en flujos de postproduccion.
- Atencion al cliente en mongol: traduccion de mensajes de soporte EN <-> MN en sistemas de ticketing, con la salvedad de que la licencia GPL-3.0 condiciona el uso comercial.
- Investigacion en traduccion de bajos recursos: sirve como linea base ajustada para experimentos sobre el par en-mn y para comparar con el NLLB-200 original.
- Procesamiento por lotes en entornos sin GPU: al estar en CTranslate2 INT8, encaja en servidores de CPU o contenedores ligeros para traduccion masiva nocturna.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre un conjunto fijo de 66 pares (hold-out):

| Metrica | v1 | v3.0 | Delta |
|---|---|---|---|
| EN -> MN ChrF2++ | 45,92 | 49,69 | +3,77 |
| MN -> EN ChrF2++ | 39,58 | 42,66 | +3,08 |
| Promedio ChrF2++ | 42,75 | 46,17 | +3,42 |
| Casos de ortografia heredada | no disponible | 0 (de 1966) | -1966 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de proposito general en la informacion disponible, ya que el modelo es exclusivamente de traduccion. Tampoco se aportan comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada: no aplica para el formato publicado; los pesos INT8 de CTranslate2 estan pensados para CPU. El repositorio ocupa 6,7 GB.
- GPU recomendadas: no se especifican; el modelo puede ejecutarse en CPU. Para aceleracion opcional, CTranslate2 soporta GPU CUDA, pero no se documentan requisitos concretos.
- GPU de consumo: al ser un modelo de 3,3B en INT8, cabria en GPUs con 8 GB o mas de VRAM si se usa el backend GPU de CTranslate2, aunque no se confirma en la model card.
- Opciones de despliegue: CTranslate2 (formato nativo), servidores compatibles con CTranslate2 (por ejemplo, argos-translate o un servidor propio). No se publican pesos GGUF, safetensors ni versiones para llama.cpp, Ollama, vLLM o TGI.
- Latencia: aproximadamente 549 ms por peticion en CPU segun el autor. No se documenta throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Tsengel-mn/nllb-3.3b-mongolian-ct2-int8 | 3,3B (INT8) | no disponible | en, mn | GPL-3.0 | CTranslate2 INT8 |
| facebook/nllb-200-3.3B | 3,3B | no disponible | 200 idiomas | CC-BY-NC-4.0 | safetensors |
| facebook/nllb-200-distilled-600M | 600M | no disponible | 200 idiomas | CC-BY-NC-4.0 | safetensors |
| Helsinki-NLP/opus-mt-en-mn | no disponible | no disponible | en, mn | no disponible | safetensors |

El modelo de Tsengel-mn se diferencia del NLLB-200 original por su especializacion en el par en-mn y por el formato CTranslate2 INT8 para CPU. Frente a la version destilada de 600M, ofrece mayor capacidad a costa de mas recursos. Frente a opus-mt-en-mn, no se dispone de datos comparativos de calidad en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia GPL-3.0: impone obligaciones de copyleft que pueden condicionar el uso comercial y la distribucion en productos propietarios; conviene revisar con asesoria legal antes de integrarlo en produccion.
- El modelo solo cubre el par en-mn; no se documentan otros idiomas ni traduccion entre el mongol y terceras lenguas.
- Los benchmarks reportados provienen del propio autor y se basan en un conjunto de 66 pares, un tamano reducido que limita la significancia estadistica de las mejoras.
- Riesgo de alucinacion y de traducciones inexactas en dominios especializados (legal, medico, tecnico) no representados en los datos de ajuste.
- No se documentan sesgos conocidos, pero al derivar de NLLB-200 puede heredar sesgos del corpus original de Meta.
- No se especifica la longitud de contexto soportada, lo que dificulta planificar el procesamiento de documentos largos.
- El formato CTranslate2 limita la portabilidad frente a pesos safetensors o GGUF; no hay versiones para vLLM, Ollama o llama.cpp.
- El repositorio tiene 36 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Tsengel-mn/nllb-3.3b-mongolian-ct2-int8
- Modelo base: https://huggingface.co/facebook/nllb-200-3.3B
- Paper NLLB-200 (No Language Left Behind): https://arxiv.org/abs/2207.04672
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- Documentacion de CTranslate2: https://opennmt.net/CTranslate2/
