# SZLHOLDINGS/WILLAY-estate-sft-v1

## Resumen

WILLAY-estate-sft-v1 es un adaptador LoRA (PEFT) publicado por SZLHOLDINGS sobre un modelo base de la familia WILLAY. Se trata de un artefacto de ajuste fino supervisado (SFT) orientado a generacion de texto, distribuido en formato de adaptador y no como modelo completo. El repositorio ocupa 0,0 GB y el modelo base figura como SZLHOLDINGS/WILLAY, aunque la model card lo marca internamente como "UNKNOWN".

La relevancia tecnica de esta publicacion es limitada. La propia model card no realiza ninguna afirmacion de calidad y remite a un recibo de entrenamiento (`model_receipt.json`) con metricas muy modestas: 200 pasos, una perdida inicial de 13,69 y una perdida final de 13,03, lo que supone una reduccion de apenas el 5 % durante el ajuste. El tiempo de ejecucion registrado fue de 113,9 segundos en una unica GPU.

Se publica bajo licencia Apache 2.0 y declara unicamente el idioma ingles. No se proporcionan datos sobre arquitectura, numero de parametros, longitud de contexto ni cuantizaciones disponibles, por lo que debe tratarse como un experimento de entrenamiento mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre modelo base SZLHOLDINGS/WILLAY; arquitectura del base no especificada) |
| Parametros totales | no disponible (el recuento de parametros del Hub no esta verificado y no debe inferirse) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA con rango 16 ("r16 resume") generado en la "w33 wave" de un volumen de entrenamiento interno denominado "estate training volume harvest". El modelo base es SZLHOLDINGS/WILLAY, pero la model card indica que la ruta de origen del base era una ruta local del volumen de entrenamiento y no un identificador de Hugging Face, lo que impide verificar la arquitectura subyacente (transformer, MoE u otra).

El recibo de entrenamiento registra 200 pasos con una perdida que pasa de 13,6896 a 13,0339 (minimo de 12,9502), es decir, una variacion del 5 % aproximadamente. Un valor de perdida en torno a 13 es coherente con un modelo que practicamente no ha aprendido la distribucion objetivo, y la propia tarjeta senala que "la perdida apenas se movio durante la ejecucion". No se documenta composicion del dataset, numero de tokens, uso de RLHF/DPO ni innovaciones tecnicas.

## Capacidades

- Generacion de texto: el pipeline declarado es `text-generation`, aunque no hay evaluacion que respalde calidad alguna.
- Ajuste especifico de dominio: el nombre "estate-sft-v1" sugiere un SFT orientado a un dominio concreto (posiblemente inmobiliario o patrimonial), sin documentacion que lo confirme.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo se declara ingles; no hay evidencia de soporte de otros idiomas, incluido el quechua que aparece en el nombre de marca.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Experimentacion con adaptadores LoRA: el caso mas realista es servir como ejemplo reproducible de un flujo PEFT sobre un modelo base propietario, cargando el adaptador con `peft` y el base correspondiente.
- Investigacion de trazabilidad de entrenamiento: el repositorio incluye un recibo con hashes y metricas, util como plantilla de auditoria de experimentos.
- Pruebas de infraestructura de inferencia: al ser un adaptador pequeno, puede usarse para validar pipelines de carga de adaptadores en vLLM o TGI antes de pasar a modelos mayores.
- Evaluacion comparativa de tecnicas de SFT: como linea base negativa (perdida casi estancada) para contrastar con ajustes mejor documentados.
- Docencia sobre PEFT: ilustra el formato de publicacion de un adaptador y los campos que una model card deberia rellenar.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion, agentes autonomos ni ninguna tarea donde se espere calidad de salida, dado que no existe evidencia de rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es la curva de perdida del recibo de entrenamiento:

| Metrica | Valor |
|---|---|
| Pasos | 200 |
| Perdida inicial | 13,6896 |
| Perdida minima | 12,9502 |
| Perdida final | 13,0339 |
| Ratio final/inicial | 0,95 |
| Tiempo de ejecucion | 113,9 s |
| GPUs | 1 |

## Requisitos de hardware

- VRAM para inferencia: no disponible; depende del modelo base, cuyos parametros no estan especificados.
- GPU recomendadas: no disponible. El entrenamiento se realizo en una unica GPU, sin especificar modelo.
- Compatibilidad con GPU de consumo: no se puede determinar sin conocer el modelo base.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base y aplicar el adaptador mediante la libreria `peft`. No se documenta soporte en llama.cpp, Ollama ni GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables de la misma familia o categoria con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Evidencia de aprendizaje muy debil: la perdida solo baja un 5 % en 200 pasos, lo que sugiere un ajuste insuficiente o mal configurado.
- Modelo base no verificable: la ruta de origen es local y la tarjeta lo marca como "UNKNOWN"; sin el base no se puede reproducir la inferencia.
- Ausencia total de evaluaciones: no hay benchmarks, pruebas cualitativas ni afirmaciones de calidad.
- Idioma: solo se declara ingles; el nombre "Willay" es de origen quechua pero no hay soporte multilingue documentado.
- Riesgo de alucinacion: no cuantificado, pero alto por falta de ajuste efectivo.
- Licencia: Apache 2.0 permite uso comercial del adaptador, pero las condiciones del modelo base podrian imponer restricciones adicionales no documentadas.
- Metadatos de gobernanza: etiquetas como `szl-audit:2026-12-21` y el aviso de "provenance-governed" no equivalen a validacion tecnica.
- No apto para produccion sin una evaluacion independiente y sin acceso al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/WILLAY-estate-sft-v1
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/WILLAY-estate-sft-v1/blob/1ea23512669e77e40008c7d2f7e6bb421055d193/model_receipt.json
- Modelo base declarado: https://huggingface.co/SZLHOLDINGS/WILLAY
