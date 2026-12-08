# Tsengel-mn/nllb-600m-mongolian-ct2-int8

## Resumen

El modelo `Tsengel-mn/nllb-600m-mongolian-ct2-int8` es una version afinada y optimizada del modelo de traduccion automatica `facebook/nllb-200-distilled-600M` de Meta, especializada en el par de idiomas ingles-mongol (en-mn y mn-en). Lo desarrolla el usuario Tsengel-mn y se distribuye como un artefacto listo para inferencia en CPU o dispositivos de borde, convertido al formato CTranslate2 con cuantizacion INT8, lo que reduce el peso a unos 619 MB y permite latencias de aproximadamente 125 ms por traduccion en CPU. Se publica bajo licencia GPL-3.0.

El modelo parte de la arquitectura transformer encoder-decoder del NLLB-200 destilado de 600 millones de parametros y ha sido afinado sobre lo que el autor denomina "Sovereign Data Pack v3", un corpus unificado con ortografia mongola normalizada a la norma de 2018 y sin filtraciones hacia el conjunto de evaluacion. La relevancia actual reside en que ofrece traduccion ingles-mongol de calidad razonable en hardware modesto, un nicho con pocos recursos publicos y donde los modelos multilingues grandes suelen ser costosos de desplegar.

La ficha se basa exclusivamente en la informacion de la model card y los metadatos de Hugging Face; los datos no disponibles se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (NLLB-200 destilado), convertido a CTranslate2 |
| Parametros totales | 600 millones (modelo base NLLB-200-distilled-600M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2); pesos del repo ~1.3 GB, artefacto reportado de 619 MB |
| Idiomas soportados | ingles (en), mongol (mn) |
| Licencia | GPL-3.0 |
| Formato de pesos | CTranslate2 (INT8); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer encoder-decoder de NLLB-200 en su variante destilada de 600M parametros, disenada originalmente por Meta para traduccion multilingue. Sobre esa base, el autor ha realizado un ajuste fino supervisado para el par ingles-mongol y ha convertido el resultado a CTranslate2 con cuantizacion INT8, orientado a inferencia en CPU y dispositivos de borde. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset, salvo que se uso un "Sovereign Data Pack v3" con ortografia mongola normalizada a la norma de 2018 y sin filtraciones hacia el conjunto de evaluacion.

La innovacion tecnica destacable es la propia conversion a CTranslate2 INT8, que reduce el tamano a unos 619 MB y permite latencias de aproximadamente 125 ms en CPU, ademas de la normalizacion ortografica del corpus de entrenamiento, que el autor reporta con cero aciertos de ortografia heredada de 1966 en el conjunto de evaluacion. No se mencionan tecnicas como RLHF, DPO o decodificacion especulativa.

## Capacidades

- Traduccion automatica bidireccional ingles-mongol (en-mn y mn-en).
- Optimizacion para inferencia en CPU y dispositivos de borde gracias a CTranslate2 INT8.
- Normalizacion ortografica del mongol conforme a la norma de 2018.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.
- Capacidades multilingues limitadas a los dos idiomas declarados (en, mn).

## Casos de uso

- Traduccion de documentacion tecnica en ingles a mongol: el modelo puede procesar parrafos y articulos completos en CPU, lo que permite integrarlo en pipelines de localizacion sin GPU.
- Atencion al cliente en mongol: se puede desplegar como servicio de traduccion en tiempo real entre agentes que escriben en ingles y clientes que escriben en mongol, con latencias de ~125 ms por segmento en CPU.
- Traduccion de contenido web y redes sociales: util para plataformas que necesitan versiones en mongol de contenido generado en ingles, con un coste de infraestructura bajo.
- Subtitulado y transcripcion: combinado con un sistema de reconocimiento de voz, puede traducir transcripciones en ingles a mongol para subtitulos, dado su bajo requisito de hardware.
- Investigacion linguistica y preservacion del mongol: permite generar corpus paralelos y estudiar la normalizacion ortografica de 2018 frente a la de 1966.
- Despliegue en entornos sin GPU: adecuado para servidores modestos, Raspberry Pi o portatiles, donde un modelo multilingue grande no cabria.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los del conjunto de evaluacion fijo de 66 pares del autor:

| Metrica | Resultado |
|---|---|
| EN -> MN ChrF2++ | 48,29 (+1,61 respecto a v2.5) |
| MN -> EN ChrF2++ | 44,39 |
| ChrF2++ medio | 46,34 |
| Aciertos de ortografia heredada de 1966 | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BLEU en WMT, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en modo CPU; el artefacto INT8 ocupa unos 619 MB, por lo que en GPU cabria en cualquier tarjeta con al menos ~1 GB de memoria libre.
- GPU recomendadas: cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100) puede ejecutarlo, aunque el modelo esta optimizado para CPU y no se reportan ventajas de GPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual.
- Opciones de despliegue: CTranslate2 (formato nativo del artefacto), con posibilidad de servir mediante servidores compatibles con CTranslate2; no se distribuyen pesos GGUF para llama.cpp ni Ollama.
- Latencia y throughput estimados: ~125 ms por traduccion en CPU segun el autor; no se reporta throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Tsengel-mn/nllb-600m-mongolian-ct2-int8 | 600 M | no disponible | en, mn | GPL-3.0 | CTranslate2 INT8 |
| facebook/nllb-200-distilled-600M | 600 M | no disponible | 200 idiomas | CC-BY-NC-4.0 | safetensors |
| facebook/nllb-200-distilled-1.3B | 1,3 B | no disponible | 200 idiomas | CC-BY-NC-4.0 | safetensors |

El modelo afinado ofrece mejor calidad especifica en ingles-mongol (ChrF2++ medio 46,34 segun el autor) que el modelo base multilingue, a cambio de perder cobertura de idiomas y de una licencia GPL-3.0 mas restrictiva para uso comercial que la CC-BY-NC del original. No se dispone de datos de otros modelos especializados en mongol para una comparacion directa.

## Limitaciones y advertencias

- Solo cubre el par ingles-mongol; no traduce a otros idiomas.
- La licencia GPL-3.0 impone obligaciones de copyleft que pueden ser incompatibles con productos comerciales cerrados.
- No se documentan sesgos conocidos, pero al derivar de NLLB-200 puede heredar sesgos del corpus original.
- Riesgo de alucinacion y de traducciones incorrectas en dominios especializados (medico, legal, tecnico) no representados en el corpus de entrenamiento.
- El conjunto de evaluacion es pequeno (66 pares) y definido por el propio autor, por lo que las metricas deben interpretarse con cautela.
- No se especifica la longitud de contexto soportada, lo que limita la planificacion de documentos largos.
- El artefacto esta en formato CTranslate2 INT8; no hay pesos en safetensors ni GGUF, lo que restringe las herramientas de despliegue disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tsengel-mn/nllb-600m-mongolian-ct2-int8
- Modelo base: https://huggingface.co/facebook/nllb-200-distilled-600M
- CTranslate2: https://github.com/OpenNMT/CTranslate2
