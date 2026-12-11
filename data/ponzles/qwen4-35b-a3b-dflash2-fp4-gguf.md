# ponzles/Qwen4-35B-A3B-DFlash2-FP4-GGUF

## Resumen

Qwen4-35B-A3B-DFlash2-FP4-GGUF es una cuantizacion en formato GGUF del modelo RadixArk/Qwen4-35B-A3B-Dflash2, publicada por el usuario ponzles. Se trata de un modelo borrador (draft model) disenado especificamente para decodificacion especulativa, es decir, para acelerar la generacion de un modelo objetivo de mayor tamano prediciendo varios tokens por paso que luego se verifican en paralelo. El prefijo "Qwen4-35B-A3B" sugiere una base de la familia Qwen4 con arquitectura de mezcla de expertos (MoE) de 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token, aunque el dato real de parametros del repositorio (395.158.784) corresponde al modelo borrador cuantizado, no al modelo objetivo.

La relevancia de esta publicacion radica en su enfoque practico: ofrece pesos en FP4 listos para llama.cpp y LM Studio, lo que permite desplegar un borrador de decodificacion especulativa en hardware de consumo. La licencia Apache 2.0 facilita su integracion en productos comerciales. El modelo esta etiquetado para generacion de texto y conversacion, y su proposito principal es servir como acelerador de inferencia junto a un modelo verificador compatible.

No se dispone de informacion sobre los idiomas soportados ni de detalles sobre el dataset de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la denominacion A3B; no confirmado en la informacion disponible |
| Parametros totales | 395.158.784 (dato real de safetensors del repositorio cuantizado); el modelo base se denomina 35B-A3B |
| Parametros activos | Aproximadamente 3B segun la nomenclatura A3B; no confirmado en la informacion disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP4 (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base es RadixArk/Qwen4-35B-A3B-Dflash2, del que esta publicacion es una cuantizacion. La nomenclatura "A3B" es habitual en modelos MoE para indicar parametros activos por token, y "DFlash2" apunta a una variante optimizada para decodificacion especulativa (draft model). El repositorio cuantizado contiene 395.158.784 parametros en formato FP4 GGUF, un tamano coherente con un modelo borrador compacto y no con el modelo objetivo de 35B.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas adicionales mas alla de su funcion como borrador de decodificacion especulativa. La etiqueta "endpoints_compatible" sugiere compatibilidad con endpoints de inferencia estandar, pero no se detalla en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion, segun el pipeline declarado (text-generation, conversational).
- Decodificacion especulativa: actua como draft model para proponer tokens que un modelo verificador valida, acelerando la inferencia.
- Compatibilidad con llama.cpp y LM Studio, lo que facilita su uso en entornos locales.
- Integracion en flujos con endpoints compatibles (etiqueta endpoints_compatible).
- No se ha confirmado soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Aceleracion de inferencia local: emparejar este borrador FP4 con el modelo objetivo Qwen4-35B-A3B para reducir la latencia de generacion mediante decodificacion especulativa en llama.cpp.
- Despliegue en estaciones de trabajo con GPU de consumo: al ocupar aproximadamente 1,7 GB en FP4, el borrador deja espacio en VRAM para el modelo verificador cuantizado, permitiendo decodificacion especulativa en equipos de gama alta para consumidor.
- Prototipado rapido en LM Studio: cargar el GGUF directamente para experimentar con decodificacion especulativa sin infraestructura dedicada.
- Evaluacion de pipelines de decodificacion especulativa: usar el modelo como banco de pruebas para medir la tasa de aceptacion de tokens y el speedup frente a generacion autoregresiva estandar.
- Integracion en servicios de generacion de texto con endpoints compatibles: desplegar el borrador junto al verificador en un servidor compatible con la API de endpoints para reducir coste por token generado.
- Investigacion sobre cuantizacion FP4: analizar el impacto de la cuantizacion a 4 bits en la calidad de las propuestas del borrador y en la tasa de aceptacion del verificador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7 GB para los pesos en FP4, mas overhead de contexto y de la biblioteca de inferencia.
- GPU recomendadas: no especificadas en la informacion disponible; al ser un borrador compacto, cabe en GPUs de consumo, aunque el modelo verificador asociado condiciona los requisitos totales.
- Cabe en GPU de consumo: si, dado el tamano reducido del borrador en FP4; la viabilidad conjunta depende del modelo verificador.
- Opciones de despliegue: llama.cpp y LM Studio (segun las etiquetas), y endpoints compatibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (borradores de decodificacion especulativa para Qwen4) con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- El modelo es un borrador de decodificacion especulativa, no un modelo autonomo de proposito general; su utilidad depende de emparejarlo con el verificador correcto.
- La cuantizacion FP4 puede degradar la calidad de las propuestas y reducir la tasa de aceptacion del verificador, lo que afectaria al speedup esperado.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de idioma del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base RadixArk/Qwen4-35B-A3B-Dflash2 y de la familia Qwen4 subyacente.
- El repositorio tiene muy pocas interacciones (1 like) y no se han publicado evaluaciones independientes; la fiabilidad en produccion no esta validada.
- No se detalla la longitud de contexto soportada, lo que impide garantizar su comportamiento en conversaciones largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ponzles/Qwen4-35B-A3B-DFlash2-FP4-GGUF
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
