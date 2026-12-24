# WqYuu/Qwen3.5-9B-Chemistry-Merged

## Resumen

Qwen3.5-9B-Chemistry-Merged es un modelo de generacion de texto de unos 9.000 millones de parametros especializado en quimica, publicado por el usuario WqYuu en Hugging Face. Se construye mediante una fusion (merge) de pesos de dos modelos: el base Qwen/Qwen3.5-9B y el modelo de dominio neo-saket/vidya-9b, con el objetivo de adaptar el backbone Qwen3.5 a preguntas y respuestas y conversacion de tematica quimica sin reentrenar desde cero.

El modelo se distribuye en BF16 con safetensors (17,9 GB en el repositorio) bajo licencia Apache 2.0 y usa la arquitectura `Qwen3_5ForCausalLM` a traves de la libreria transformers. La model card indica que emplea un metodo de fusion propio del autor y que el template conversacional permite desactivar el modo thinking mediante `enable_thinking=False`.

Su relevancia es limitada pero concreta: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no aporta evaluaciones publicadas ni detalles del metodo de merge, por lo que debe tratarse como un experimento comunitario de dominio en lugar de un modelo validado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (transformer causal, familia Qwen3.5) |
| Parametros totales | 8.953.803.264 (aprox. 8,95 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos publicados en BF16; no se listan cuantizaciones GGUF o int8/int4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (sujeta ademas a los terminos de los modelos upstream) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de la familia Qwen3.5 en configuracion de texto puro (`qwen3_5_text`), con 8,95 mil millones de parametros en BF16. No es un modelo MoE ni un hibrido SSM: los metadatos del Hub y la model card describen unicamente la clase `Qwen3_5ForCausalLM` y no mencionan parametros activos ni modulos de atencion lineal.

No se ha publicado informacion sobre datos de entrenamiento: ni numero de tokens, ni composicion del dataset de quimica, ni si hubo ajuste por RLHF o DPO. La unica informacion disponible sobre el proceso es que el modelo resulta de una fusion de pesos entre Qwen/Qwen3.5-9B y neo-saket/vidya-9b mediante un metodo propio del autor, sin detallar la tecnica de merge, las capas fusionadas ni los coeficientes empleados. La model card indica que el template de chat soporta etiquetas think y que estas pueden desactivarse con `enable_thinking=False`.

## Capacidades

- Generacion de texto y respuesta conversacional en el dominio declarado de quimica, segun la finalidad indicada en la model card.
- Modo thinking controlable: el template conversacional permite activar o desactivar las etiquetas think con el parametro `enable_thinking=False`.
- Conversacion multiturno: el pipeline declarado es `text-generation` y los tags incluyen `conversational`.
- Soporte multilingue: no disponible; no se declaran idiomas, aunque la model card esta mayoritariamente en chino.
- Tool calling, function calling y uso en agentes: no disponible (no se documenta en la informacion proporcionada).
- Vision, audio u otras modalidades: no disponible; el modelo es exclusivamente de texto.

## Casos de uso

- Preguntas y respuestas de quimica general: el modelo esta orientado explicitamente al dominio quimico y puede responder consultas teoricas (estequiometria, termodinamica, equilibrios) en formato conversacional, aprovechando la herencia de un modelo de dominio como vidya-9b.
- Asistente de estudio para estudiantes preuniversitarios: conversaciones multiturno sobre formulacion, nomenclatura y problemas de calculo de concentraciones, con el modo thinking activable cuando se requiere un razonamiento paso a paso.
- Prototipado de chatbots de laboratorio: base para un asistente interno que resuelva dudas sobre reactivos, precauciones y protocolos basicos, siempre con revision humana dado que no hay benchmarks publicados.
- Generacion de resumenes de articulos o notas de laboratorio: procesamiento de texto cientifico en castellano o ingles para extraer informacion quimica relevante, sujeto a verificacion por la ausencia de evaluaciones.
- Clasificacion y extraccion de entidades quimicas en texto: uso como componente en pipelines de procesamiento de publicaciones, extrayendo compuestos, reacciones y condiciones mediante prompting estructurado.
- Base para fine-tuning adicional en subdominios: al ser un modelo fusionado con licencia Apache 2.0 y pesos safetensors compatibles con transformers, sirve como punto de partida para LoRA o SFT en quimica organica, inorganica o analitica.
- Experimentacion metodologica con fusion de modelos: util para investigadores que comparan tecnicas de merge entre un modelo generalista de 9B y un modelo de dominio, al estar ambos padres documentados y enlazados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K, evaluaciones de quimica (como GPQA o SciBench) ni comparaciones con los modelos parentales.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 18 GB solo para pesos (8,95 mil millones de parametros a 2 bytes), mas KV cache y activaciones; en la practica, unos 20-24 GB para contexto moderado.
- VRAM en cuantizacion: no se publican versiones GGUF ni int4/int8; si se generan localmente con llama.cpp o similar, 4 bits requeririan alrededor de 5-6 GB y 8 bits alrededor de 9-10 GB, pero son cifras estimadas no verificadas.
- GPU recomendadas: una A100 40 GB, H100 o L40S por holgura; en consumer, una RTX 4090 de 24 GB permite BF16 con contexto limitado, y una RTX 3090 de 24 GB es equivalente.
- GPU consumer mas pequenas: una RTX 4080 o 4070 Ti Super de 16 GB no caben en BF16 y requeririan cuantizacion.
- Despliegue: transformers con `device_map="auto"` (metodo indicado por el autor, con PyTorch 2.12.0 y Transformers 5.20.2); no se confirma soporte para vLLM, TGI, Ollama o llama.cpp en la documentacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| Qwen3.5-9B-Chemistry-Merged | 8,95 B | no disponible | Quimica | Apache 2.0 | no disponible |
| Qwen/Qwen3.5-9B (modelo padre) | 9 B (aprox.) | no disponible | Generalista | Apache 2.0 | no disponible |
| neo-saket/vidya-9b (modelo padre) | 9 B (aprox.) | no disponible | Dominio no especificado | no disponible | no disponible |

Los otros dos elementos de la tabla son los modelos parentales del merge; no se dispone de datos de benchmarks ni de configuracion (contexto, context extension) de ninguno de los tres en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay ninguna evaluacion de calidad quimica, general o de seguridad del modelo fusionado.
- Metodo de merge no documentado: no se especifican capas, pesos de interpolacion ni validacion, por lo que el efecto real de la fusión sobre el comportamiento es desconocido.
- Riesgo de alucinacion: al no haber evaluacion de dominio, cabe esperar que el modelo genere compuestos, condiciones de reaccion o datos fisicoquimicos plausibles pero incorrectos; en quimica ese error puede derivar en riesgos de seguridad.
- Idiomas no declarados: no se garantiza calidad en castellano; la model card esta en chino y el modelo base suele estar orientado a ingles y chino.
- Longitud de contexto desconocida: se hereda del modelo base, pero no se documenta, por lo que no se debe asumir ventanas largas en produccion.
- Adopcion practica minima: 0 descargas y 0 likes en el Hub, sin usuarios que hayan reportado condiciones de uso ni incidencias.
- Restricciones de licencia: aunque la licencia declarada es Apache 2.0, la model card remite a los terminos de los modelos upstream y a los ficheros LICENSE y NOTICE del repositorio, que conviene revisar antes de un uso comercial.
- Modelo experimental: conviene tratarlo como artefacto de investigacion y no como base para un sistema en produccion sin validacion propia.

## Enlaces

- Repositorio del modelo: https://huggingface.co/WqYuu/Qwen3.5-9B-Chemistry-Merged
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo de dominio: https://huggingface.co/neo-saket/vidya-9b
