# Xylolabs/Qwen4-35B-A3B-EXL3-3.0bpw

## Resumen

Xylolabs/Qwen4-35B-A3B-EXL3-3.0bpw es una cuantizacion en formato EXL3 (3.0 bits por peso) del modelo Qwen/Qwen4-35B-A3B, publicada por Xylolabs para su uso con TabbyAPI y la libreria exllamav3. Se trata de la variante mas pequena de las tres que ofrece el autor y esta pensada para tarjetas graficas de 24 GB, manteniendo el tower de vision y la cabeza MTP (Multi-Token Prediction) del modelo original.

El modelo base es un MoE de la familia Qwen4, una arquitectura que combina atencion lineal y atencion dispersa para reducir el coste de la cache en secuencias largas. Segun la model card del autor, esta cuantizacion ocupa 15,3 GiB de memoria GPU con 4.096 tokens de contexto y 37,14 GB en disco, y alcanza 160 tokens por segundo en una NVIDIA H200 con 32.768 tokens de contexto, frente a los 20 tokens por segundo de una variante equivalente de 3,25 bpw de otro autor.

Es relevante para quien quiera desplegar un modelo multimodal MoE de gran contexto en hardware de consumo o semiprofesional (24 GB de VRAM), aceptando una perdida de calidad medible (KL medio de 0,0842 frente a BF16 y Top-1 del 88,83% en texto retenido) a cambio de velocidad y huella reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE Qwen4 (hibrido de atencion lineal y atencion dispersa) con n-gram embeddings |
| Parametros totales | 35B (denominacion del modelo; recuento de parametros sin verificar) |
| Parametros activos | 3B (segun la denominacion "A3B"; sin verificar) |
| Longitud de contexto | 1.000.000 tokens nativos en el modelo base; 32.768 tokens en la configuracion de ejemplo de TabbyAPI |
| Tipos de cuantizacion | EXL3 a 3,0 bpw (3 bits por peso) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato EXL3 para exllamav3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida de atencion lineal y atencion dispersa, disenada para reducir el tamano de la cache KV y acelerar la inferencia en secuencias largas, lo que permite una ventana nativa de 1.000.000 de tokens. Ademas incorpora n-gram embeddings, una tabla de 20,8 GB en esta cuantizacion que se lee desde disco y no consume memoria GPU. El modelo incluye una cabeza MTP (Multi-Token Prediction) actualizada el 7 de diciembre de 2026 para mejorar la velocidad de generacion, y un tower de vision que lo habilita para tareas image-text-to-text.

Esta publicacion es exclusivamente una cuantizacion: no se ha reentrenado el modelo. Xylolabs aplica cuantizacion EXL3 a 3,0 bits por peso sobre los pesos BF16 del modelo base (revision `c93e56b8`), conservando el tower de vision y la cabeza MTP. La model card no detalla datos de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO) del modelo original; esa informacion no esta disponible en la documentacion proporcionada mas alla de la referencia generica a las tecnicas de entrenamiento de la serie Qwen4.

## Capacidades

- Generacion de texto conversacional en formato chat.
- Razonamiento multi-paso con modo de pensamiento activable o desactivable mediante `chat_template_kwargs.enable_thinking`.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text) gracias al tower de vision incluido.
- Contexto largo: hasta 1.000.000 de tokens en el modelo base, con cache reducida por la atencion hibrida.
- Prediccion multi-token (MTP) para acelerar la decodificacion.
- Aplicaciones agenticas de largo horizonte, segun la documentacion del modelo base.
- Integracion con TabbyAPI y ecosistema exllamav3.
- Capacidades de codigo, matematicas y tool calling: no detalladas en la informacion disponible para esta cuantizacion.

## Casos de uso

- Despliegue local en GPU de 24 GB: la cuantizacion ocupa 15,3 GiB a 4.096 tokens de contexto, por lo que cabe en tarjetas como RTX 3090 o RTX 4090 (24 GB) usando TabbyAPI con `--max-seq-len 32768`.
- Servicio de chat multimodal de bajo coste: el tower de vision incluido permite describir imagenes y mantener conversaciones sobre ellas sin salir del ecosistema EXL3.
- Procesamiento de documentos largos: con 32.768 tokens de contexto configurados en el ejemplo y hasta 1.000.000 nativos en el modelo base, es adecuado para resumir o consultar contratos, informes tecnicos o expedientes extensos.
- Generacion rapida en produccion semiprofesional: 160 tokens por segundo en una H200 con 32.768 tokens de contexto lo hacen viable para atender varias sesiones concurrentes en servidores con GPU de gama alta.
- Razonamiento con modo pensar desactivable: para tareas de clasificacion o extraccion de informacion se puede apagar el modo thinking y reducir latencia y consumo de tokens.
- Prototipado de agentes locales: la cabeza MTP acelera la generacion y el formato EXL3 es compatible con TabbyAPI, lo que facilita construir asistentes con acceso a herramientas en maquinas individuales.
- Experimentacion academica con cuantizacion extrema: la tabla de accuracy publicada (KL y Top-1 frente a BF16) permite comparar el impacto de 3,0 bpw en tareas de investigacion sobre cuantizacion.

## Benchmarks y rendimiento

Resultados de divergencia frente a BF16 publicados por Xylolabs (KL medio en WikiText-2, chat y texto retenido; menor es mejor; memoria a 4.096 tokens de contexto):

| Cuantizacion | Memoria GPU | Tamano | Mean KL | Top-1 |
|---|---|---|---|---|
| Xylolabs Q8_0 | 35,6 GiB | 60,82 GB | 0,0242 | 94,05% |
| Xylolabs Q6_K | 28,4 GiB | 52,68 GB | 0,0259 | 93,73% |
| Xylolabs Q5_K_M | 25,7 GiB | 42,96 GB | 0,0302 | 93,39% |
| Xylolabs EXL3 5.0 bpw | 23,2 GiB | 45,55 GB | 0,0247 | 93,93% |
| Xylolabs Q4_K_M | 22,7 GiB | 35,76 GB | 0,0423 | 91,85% |
| ProCreations 4.5bpw | 21,6 GiB | 38,95 GB | 0,0371 | 92,41% |
| Xylolabs IQ4_NL | 20,7 GiB | 33,55 GB | 0,0484 | 91,07% |
| Xylolabs EXL3 4.0 bpw | 19,3 GiB | 41,35 GB | 0,0401 | 92,12% |
| Xylolabs Q3_K_M | 18,8 GiB | 31,44 GB | 0,0605 | 90,22% |
| Xylolabs IQ3_S | 17,7 GiB | 30,36 GB | 0,0711 | 89,48% |
| spiritbuun KFC-3.25bpw | 16,3 GiB | 37,87 GB | 0,0628 | 89,39% |
| Xylolabs EXL3 3.0 bpw | 15,3 GiB | 37,14 GB | 0,0842 | 88,83% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 15,3 GiB con 4.096 tokens de contexto; 16,3 GiB con 32.768 tokens de contexto.
- GPU objetivo: NVIDIA con 24 GB de memoria (la model card la presenta como la variante para tarjetas de 24 GB).
- Cabe en GPU de consumo de 24 GB como RTX 3090 o RTX 4090; no cabe en tarjetas de 16 GB con contexto largo.
- Rendimiento medido: 160 tokens por segundo en una NVIDIA H200 con 32.768 tokens de contexto.
- La tabla n-gram de 20,8 GB se lee desde disco y no ocupa VRAM; se recomienda SSD.
- Opciones de despliegue: TabbyAPI con exllamav3 (documentado en la model card, con `--vision true`); el modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed.
- Latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria GPU (4k) | Mean KL | Licencia |
|---|---|---|---|---|---|
| Xylolabs EXL3 3.0 bpw (esta ficha) | 35B MoE (3B activos, sin verificar) | 32.768 configurado; 1M nativo | 15,3 GiB | 0,0842 | Apache-2.0 |
| Xylolabs EXL3 4.0 bpw | 35B MoE | 32.768 configurado; 1M nativo | 19,3 GiB | 0,0401 | Apache-2.0 |
| ProCreations EXL3 4.5bpw | 35B MoE | no disponible | 21,6 GiB | 0,0371 | Apache-2.0 (heredada del base) |
| spiritbuun EXL3 KFC-3.25bpw | 35B MoE | no disponible | 16,3 GiB | 0,0628 | Apache-2.0 (heredada del base) |

## Limitaciones y advertencias

- La cuantizacion a 3,0 bpw degrada notablemente la calidad: Mean KL de 0,0842 frente a 0,0242 del Q8_0, y Top-1 del 88,83% frente al 94,05%.
- Frente a la variante de spiritbuun de 3,25 bpw, esta tiene peor KL (0,0842 vs 0,0628), aunque ocupa 1 GiB menos y es unas 8 veces mas rapida en generacion.
- La memoria GPU indicada depende de la tabla n-gram en disco; sin SSD el rendimiento puede degradarse.
- Requiere exllamav3 y TabbyAPI en una revision concreta (`263a74089a418e02405573278d215287511dbe5d`); no es directamente portable a otros servidores sin reconvertir.
- El modelo base tiene 1M de contexto nativo, pero la configuracion de ejemplo solo usa 32.768 tokens; no hay datos de calidad o VRAM a contextos mayores.
- No se han publicado resultados de benchmarks de tareas; la evaluacion de calidad se limita a divergencia KL respecto a BF16.
- Idiomas soportados no disponibles; no hay datos sobre sesgos.
- Licencia Apache-2.0, igual que el modelo original; sin restricciones comerciales conocidas, pero consultar el NOTICE del repositorio.
- El recuento de parametros (35B totales, 3B activos) no esta verificado y no debe usarse para inferir el tamano de pesos ni la VRAM.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion muy reciente (28-29 de diciembre de 2026) sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-EXL3-3.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud: https://www.qwencloud.com
- Overview de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Cuantizacion ProCreations 4.5bpw: https://modelscope.cn/models/ProCreations/Qwen4-35B-A3B-EXL3-4.5bpw
- Cuantizacion spiritbuun KFC-3.25bpw: https://modelscope.cn/models/hf/spiritbuun-Qwen4-35B-A3B-EXL3-KFC-3.25bpw
- Logotipos Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
