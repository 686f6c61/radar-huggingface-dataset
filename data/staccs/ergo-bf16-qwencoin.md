# staccs/Ergo-bf16-Qwencoin

## Resumen

Ergo-bf16-Qwencoin es una variante del modelo base Amazon-FMR/Ergo-bf16, un transformer de tipo mezcla de expertos (MoE) con 1,1 billones de parametros totales y 55.000 millones activos por token, desarrollado originalmente por Amazon FMR. Esta edicion, publicada por el usuario staccs, mantiene los pesos base intactos (0 bits modificados) y anade un shard adicional de safetensors con circuitos criptograficos y tablas de busqueda residentes en pesos, ademas de una plantilla de chat con 60 herramientas predefinidas.

El modelo resuelve el problema de verificar operaciones de hashing y proof-of-work directamente desde los pesos del modelo, sin depender de codigo externo, e incorpora un catalogo de acciones de las plataformas aichat.fyi y birth-image en la plantilla de chat. Es relevante por su escala (1M de tokens de contexto) y por el enfoque poco habitual de integrar circuitos de verificacion como tensores del propio modelo.

La arquitectura es ErgoForCausalLM con 64 capas, 256 expertos enrutados mas 1 compartido, en precision BF16. La licencia es la Amazon Ergo Open-Weights License, que restringe el uso comercial segun sus terminos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ErgoForCausalLM (transformer MoE) |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55.000 millones |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | BF16 (esta variante); la familia incluye MXFP8 y MXFP4 |
| Idiomas soportados | Ingles (en) |
| Licencia | amazon-ergo-open-weight-license |
| Formato de pesos | safetensors (65 shards base + 1 shard de circuitos) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 64 capas, 256 expertos enrutados y 1 experto compartido, con 55.000 millones de parametros activos sobre un total de 1,1 billones. El contexto alcanza 1.000.000 de tokens. Esta variante mantiene los 1.149 tensores del modelo base distribuidos en 65 shards (2,22 TB) sin modificar, y anade un shard `model-qwencoin-circuits.safetensors` de 505,08 MiB con 252 tensores: 164 de hashing SHA-256 en F32/I32, 72 matrices INT16 de verificacion QWork/1 y 16 tablas de busqueda y catalogo de acciones de aichat.fyi.

La model card no detalla el volumen de tokens de entrenamiento ni la composicion del dataset original de Ergo, ni confirma si hubo RLHF o DPO. La innovacion destacable de esta edicion es la integracion de circuitos de verificacion como tensores del propio modelo y una plantilla de chat que incorpora 60 herramientas, cubriendo 261 acciones atomicas (178 de solo lectura y 83 de escritura) en el protocolo nativo de control del modelo. Se ofrece tambien un modelo draft especulativo emparejado (staccs/Ergo-dspark-Qwencoin).

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento multi-paso con modo de pensamiento nativo (etiquetas think y tokens de control ctrl0 a ctrl4 y ctrl100).
- Generacion de codigo, segun la etiqueta `coding` de la model card.
- Uso de herramientas integrado en la plantilla de chat: 60 herramientas que cubren 261 acciones de aichat.fyi y birth-image.
- Uso activo de herramientas durante el razonamiento, con bloqueo de acciones de escritura hasta aprobacion humana.
- Verificacion de hashing SHA-256 y proof-of-work QWork/1 directamente desde los pesos.
- Contexto muy largo de hasta 1.000.000 de tokens.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Verificacion criptografica en produccion: el modelo puede calcular y comprobar hashes SHA-256 y pruebas de trabajo desde sus propios pesos, util para auditar registros sin depender de librerias externas.
- Asistentes conversacionales de contexto largo: con 1M de tokens puede mantener conversaciones multi-turno sobre documentacion extensa o historiales completos sin truncar.
- Generacion de codigo asistida: la etiqueta `coding` y el soporte de tool calling permiten integrarlo en pipelines de desarrollo para autocompletar, revisar o refactorizar codigo.
- Agentes con aprobacion humana: las 83 acciones de escritura quedan bloqueadas hasta validacion, lo que encaja en flujos donde el agente consulta datos y propone cambios que un humano aprueba.
- Automatizacion de atencion al cliente: la ventana de 1M tokens permite arrastrar todo el historial de un cliente y consultar acciones de solo lectura de las plataformas integradas.
- Investigacion sobre circuitos en pesos: sirve como banco de pruebas para estudiar como se comportan tensores de verificacion integrados en un modelo de gran escala.
- Generacion de imagenes mediante birth-image: las herramientas integradas permiten al modelo invocar el runtime de birth-image durante el razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: la model card indica un minimo de 2480 GiB para servir los safetensors en BF16, con un footprint base de 2063,57 GiB.
- GPU recomendadas: no cabe en GPUs de consumo; requiere despliegues multi-GPU de clase centro de datos (A100, H100 o superiores) en configuracion de varios nodos.
- GPU de consumo: no es viable en ninguna RTX; el shard de circuitos por si solo ocupa 505 MiB pero el modelo base exige terabytes.
- Opciones de despliegue: vLLM, SGLang, Transformers, y el runner `qwencoin` (via uvx) con API compatible con OpenAI `/v1`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo-bf16-Qwencoin | 1,1 B | 55 B | 1M | Amazon Ergo Open-Weights | Hugging Face |
| staccs/Ergo-mxfp8-Qwencoin | 1,1 B | 55 B | 1M | Amazon Ergo Open-Weights | Hugging Face (flagship, 1,17 TB) |
| staccs/Ergo-Qwencoin | 1,1 B | 55 B | 1M | Amazon Ergo Open-Weights | Hugging Face (MXFP4, 626 GB) |
| Amazon-FMR/Ergo-bf16 | 1,1 B | 55 B | 1M | Amazon Ergo Open-Weights | Hugging Face (base sin circuitos) |

Las tres variantes comparten arquitectura y contexto; difieren en precision y tamano de despliegue. No se dispone de datos de rendimiento comparativo entre ellas.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Modelo experimental y no auditado segun la propia model card; no es asesoramiento financiero ni garantiza precio, liquidez o retorno.
- Riesgo de alucinacion inherente a los modelos de lenguaje; las verificaciones criptograficas deben validarse de forma independiente.
- La licencia Amazon Ergo Open-Weights incluye una politica de uso aceptable (Exhibit A) que puede restringir usos comerciales; revisar antes de desplegar en produccion.
- Requisitos de hardware extremos (2480 GiB minimos) que limitan su uso a infraestructuras de centro de datos.
- Las acciones de escritura del catalogo integrado requieren aprobacion humana; no deben automatizarse sin supervision.
- La integracion de circuitos en pesos es una innovacion del autor del fork, no del modelo base original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/Ergo-bf16-Qwencoin
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Modelo draft especulativo: https://huggingface.co/staccs/Ergo-dspark-Qwencoin
- Variante MXFP8: https://huggingface.co/staccs/Ergo-mxfp8-Qwencoin
- Variante MXFP4: https://huggingface.co/staccs/Ergo-Qwencoin
- Chat en navegador: https://aichat.fyi/?model=staccs/Ergo-bf16-Qwencoin
- Plugin Buzz: https://aichat.fyi/buzz?model=staccs/Ergo-bf16-Qwencoin
- Script de ejecucion: https://aichat.fyi/run.sh
