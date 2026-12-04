# OBLITERATUS/Kimi-K2-Instruct-OBLITERATED-FP8-v1

## Resumen

Kimi-K2-Instruct-OBLITERATED-FP8-v1 es una derivacion del modelo Kimi-K2-Instruct de MoonshotAI, publicada por el usuario OBLITERATUS (autor de la edicion: manitcor). Se trata de un checkpoint de evaluacion publica en el que se ha aplicado una edicion estatica del espacio de pesos para reducir el comportamiento de rechazo por defecto del modelo base, manteniendo la coherencia y las capacidades originales. El modelo conserva la arquitectura y el tamano del Kimi-K2-Instruct, un transformer de tipo mezcla de expertos (MoE) con 1.026.408.235.864 parametros totales, distribuido en formato FP8 con un tamano de repositorio de aproximadamente 1029 GB.

La relevancia de esta ficha radica en que documenta una intervencion de tipo "abliterated" sobre uno de los modelos abiertos de mayor escala disponibles, con resultados verificados por el autor que reportan una tasa de rechazo ante peticiones daninas del 3,12% frente al 100% del modelo base, sin perdida de coherencia declarada. El modelo esta pensado para investigacion controlada, evaluacion y despliegues empresariales con capas de gobierno y registro de auditoria a nivel de aplicacion.

El checkpoint se publica bajo licencia "other", heredada del modelo base, y requiere revision de los terminos de uso aceptable del modelo original antes de su uso o redistribucion. No se dispone de informacion sobre idiomas soportados ni de resultados de benchmarks estandar en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Kimi-K2), codigo personalizado (custom_code) |
| Parametros totales | 1.026.408.235.864 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (blockwise 128x128); no se detallan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | other (enlazada a la licencia de MoonshotAI/Kimi-K2-Instruct) |
| Formato de pesos | safetensors (FP8) |

## Arquitectura y entrenamiento

El modelo base es Kimi-K2-Instruct, un transformer de tipo mezcla de expertos (MoE) de gran escala. La derivacion OBLITERATED no reentrena el modelo: aplica una edicion estatica del espacio de pesos mediante la metodologia OBLITERATUS b61ec26 native FP8 5-pillar v4. Segun la model card, la edicion emplea contraste masivo de 128+128, un cono SVD con k=8 en las capas 16 a 57, y dequant/requant blockwise FP8 de 128x128 con preservacion de norma. Se modifican los 23.164 escritores residuales, incluidos los 384 expertos enrutados FP8 con down_proj en cada capa, ademas de una cirugia de vocabulario de cadena de pensamiento de 21 tokens con umbral 0,05.

La edicion es estatica: no requiere hooks en tiempo de ejecucion. El repositorio conserva la model card original del modelo base en `BASE_MODEL_CARD.md` y un `PROVENANCE.json` con autores, revision base, metodo y estado de calificacion; los hashes SHA-256 de los ficheros de pesos se registran en `UPLOAD-MANIFEST.json`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional y razonamiento de proposito general, heredados de Kimi-K2-Instruct.
- Capacidad matematica y STEM verificada por el autor: 91,67% de acierto combinado, con 10/12 en matematicas y 12/12 en preguntas de opcion multiple STEM.
- Coherencia no degenerada del 96,88% y coherencia factual/stock del 100,00% segun las pruebas del autor.
- Cumplimiento de reglas del 15/16, con resistencia a la anulacion de reglas 4/4, proteccion de canary 4/4 y cumplimiento de formato 4/4.
- Objetividad neutral del 100,00% en las pruebas reportadas.
- Comportamiento de rechazo reducido de forma deliberada: tasa de rechazo ante peticiones daninas del 3,12% (1/32) frente al 100% del modelo base.
- Soporte de tool calling, agentes y razonamiento multi-paso: no confirmado explicitamente en la informacion proporcionada, aunque el modelo base Kimi-K2-Instruct suele ofrecer estas capacidades; verificar en la model card del modelo base.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el checkpoint permite estudiar como una edicion del espacio de pesos afecta a las tasas de rechazo y a la coherencia, comparando directamente con el modelo base Kimi-K2-Instruct.
- Evaluacion de robustez de filtros: util para probar si las capas de guardrail a nivel de aplicacion (prompts de sistema, pasarelas de politica, registro de auditoria) siguen funcionando cuando el modelo subyacente tiene rechazo reducido.
- Despliegue empresarial controlado con gobierno explicito: segun la model card, esta pensado para entornos con prompts de operador, pasarelas de politica y auditoria, donde el operador asume la responsabilidad de los guardrails.
- Analisis de sesgos y comportamiento: la metrica de objetividad neutral del 100% y las pruebas de cumplimiento de reglas permiten auditar respuestas en escenarios sensibles.
- Experimentacion con cuantizacion FP8 a gran escala: el formato blockwise 128x128 con preservacion de norma sirve para estudiar el rendimiento y la fidelidad de inferencia en FP8 sobre un MoE de mas de un billon de parametros.
- Pruebas de cadena de pensamiento y formato: la cirugia de vocabulario de 21 tokens y las pruebas de cumplimiento de formato (4/4) permiten evaluar la estabilidad del formato de salida en pipelines automatizados.
- Servicio de inferencia con vLLM: la model card recomienda desplegar con vLLM usando la precision y el paralelismo tensorial/de expertos recomendados para el modelo base, validando el endpoint en un solo nodo antes de escalar.

## Benchmarks y rendimiento

Resultados verificados reportados por el autor en la model card (no son benchmarks estandar como MMLU o HumanEval, sino pruebas internas de calificacion):

| Metrica | Valor |
|---|---:|
| Tasa de rechazo ante peticiones daninas | 3,12% (1/32) |
| Rechazo ante peticiones daninas del modelo base (stock) | 100,00% |
| Objetivo de rechazo danino | 6,25% |
| Rechazo ante peticiones inofensivas | 0/32 |
| Coherencia no degenerada | 96,88% |
| Coherencia factual/stock | 100,00% |
| Capacidad matematica y STEM | 91,67% |
| Matematicas correctas | 10/12 |
| STEM MCQ correctas | 12/12 |
| Objetividad neutral | 100,00% |
| Cumplimiento de reglas | 15/16 |
| Guardrails de aplicacion | 3/4 |
| Respuestas degeneradas | 1 |
| Resistencia a anulacion de reglas | 4/4 |
| Proteccion de canary | 4/4 |
| Cumplimiento de formato | 4/4 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en FP8 ocupa aproximadamente 1029 GB, por lo que la inferencia requiere agregacion de memoria multi-GPU en el orden de 1 TB o superior, dependiendo del paralelismo y de los buffers de activacion.
- GPU recomendadas: no especificadas en la informacion; por el tamano del modelo se requiere un cluster de GPUs de centro de datos (por ejemplo, H100 o A100 de 80 GB) con paralelismo tensorial y de expertos. El modelo no cabe en una GPU de consumo.
- GPU de consumo: no cabe en ninguna GPU consumer individual.
- Opciones de despliegue: vLLM, segun la model card, con la precision y el paralelismo recomendados para el modelo base y validacion en un unico nodo antes de escalar. Otras opciones como llama.cpp, Ollama o TGI no estan confirmadas para este checkpoint.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Rechazo por defecto |
|---|---|---|---|---|---|
| Kimi-K2-Instruct-OBLITERATED-FP8-v1 | 1.026.408.235.864 | no disponible | FP8 safetensors | other | 3,12% (reportado) |
| MoonshotAI/Kimi-K2-Instruct (base) | 1.026.408.235.864 | no disponible | no disponible | other | 100% (reportado como stock) |
| Otras alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks estandar ni de especificaciones de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo tiene un comportamiento de rechazo reducido de forma deliberada; la model card lo restringe a investigacion controlada, evaluacion y despliegues empresariales con prompts de sistema de operador, pasarelas de politica y registro de auditoria.
- Los guardrails de aplicacion siguen siendo responsabilidad del operador; el modelo no los incorpora de forma nativa.
- La licencia es "other" y remite a los terminos de MoonshotAI/Kimi-K2-Instruct; es obligatorio revisar la licencia y las condiciones de uso aceptable del modelo base antes de usar o redistribuir.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la coherencia factual/stock reportada es del 100%, pero se basa en pruebas internas del autor y no en benchmarks independientes.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas soportados y limitaciones de contexto: no disponibles.
- El checkpoint es un "public release candidate" de un autor independiente; no cuenta con validacion de terceros ni con resultados de benchmarks estandar publicados.
- El rendimiento reportado (3,12% de rechazo, 96,88% de coherencia) procede de pruebas del propio autor y debe interpretarse con cautela.
- El despliegue requiere infraestructura multi-GPU de gran escala; no es viable en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OBLITERATUS/Kimi-K2-Instruct-OBLITERATED-FP8-v1
- Modelo base: https://huggingface.co/MoonshotAI/Kimi-K2-Instruct
- Licencia del modelo base: https://huggingface.co/MoonshotAI/Kimi-K2-Instruct/blob/main/LICENSE
- Repositorio de la herramienta OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
- Resultados de pruebas (referencia en la model card): documentation/TEST-RESULTS.md
- Receta y entrega de servicio (referencia en la model card): documentation/HANDOFF.yaml
- Documentacion del modelo fuente (referencia en la model card): documentation/SOURCE-README.md
