# Xylolabs/medgemma-2-E4B-it-NVFP4

## Resumen

`Xylolabs/medgemma-2-E4B-it-NVFP4` es una version cuantizada a NVFP4 del modelo multimodal `google/medgemma-2-E4B-it`, un modelo de Gemma 4 orientado a aplicaciones medicas que procesa imagen y texto. Lo publica Xylolabs Inc. como proyecto comunitario independiente y su aportacion concreta es una cuantizacion de precision muy reducida (FP4 E2M1 con grupos de 16) aplicada solo al decodificador de texto, manteniendo el resto de componentes en BF16.

El objetivo de la cuantizacion es reducir el peso de 15,99 GB (BF16) a 10,20 GB (NVFP4), un 36 % menos, con una degradacion de calidad medida frente al modelo original: divergencia KL media de 0,11188 y acuerdo top-1 del 87,46 % en las ventanas de evaluacion, y una perplejidad de 1,220 frente a 1,172 del BF16 en respuestas de chat (un 4,1 % por encima). Se ha cuantizado con OBS/GPTQ sobre las 42 capas del decodificador de texto y la `per_layer_model_projection`.

Es relevante ahora porque permite ejecutar un modelo medico multimodal de la familia Gemma 4 en hardware con memoria limitada, con un camino de despliegue listo para usar en vLLM mediante `--quantization modelopt_fp4`, y porque la autora publica junto al modelo otros formatos (GGUF, MLX en 8/6/4/3 bits y una variante para Tenstorrent-Tensix), lo que facilita probar el mismo modelo base en distintas plataformas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4), decodificador de texto de 42 capas; cuantizacion NVFP4 group-16 FP4 E2M1 en decodificador y `per_layer_model_projection`, resto en BF16 |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado y no se debe inferir el tamano) |
| Parametros activos | no disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | 32768 tokens (valor empleado en el ejemplo de lanzamiento en vLLM) |
| Tipos de cuantizacion | NVFP4 (W4A16, group-16 FP4 E2M1, via ModelOpt); el autor tambien ofrece GGUF, MLX en 8, 6, 4 y 3 bits y Tenstorrent-Tensix |
| Idiomas soportados | no disponible |
| Licencia | Health AI Developer Foundations Terms of Use (`health-ai-developer-foundations`, licencia "other") |
| Formato de pesos | safetensors (formato NVFP4/ModelOpt); GGUF y MLX disponibles en repos separados |

## Arquitectura y entrenamiento

El modelo parte de `google/medgemma-2-E4B-it` (revision upstream `394ee9f0`) y es un modelo `image-text-to-text`: recibe imagenes y texto y genera texto en formato conversacional. Xylolabs no reentrena el modelo; aplica cuantizacion post-entrenamiento NVFP4 con OBS/GPTQ sobre las 42 capas del decodificador de texto y sobre la proyeccion por capa (`per_layer_model_projection`), dejando el resto de tensores en BF16. En la actualizacion del 23 de diciembre de 2026 las capas que vLLM fusiona comparten una unica escala y los ficheros no incluyen escalas de activacion, de modo que el repositorio corresponde a una cuantizacion de pesos (W4A16).

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni etapas de RLHF/DPO, ya que la ficha remite a la model card del modelo original. Tampoco se documentan innovaciones de inferencia especificas (decodificacion especulativa, atencion lineal u otras) mas alla del soporte de `modelopt_fp4` en vLLM.

## Capacidades

- Generacion de texto conversacional multirronda, en el formato de chat del modelo base (etiqueta `it`).
- Procesamiento de imagen y texto (`image-text-to-text`), en el perfil de aplicacion medica de MedGemma.
- Cuantizacion de bajo rango compatible con vLLM mediante el backend `modelopt_fp4`.
- Uso como servidor compatible con OpenAI mediante `vllm serve`, con contextos de hasta 32768 tokens.
- Compatible con `transformers` (campo `library_name: transformers`).
- Capacidades concretas de tool calling, agentes o razonamiento en varios pasos: no disponibles en la informacion proporcionada.
- Idiomas concretos soportados: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue de triaje clinico asistido sobre imagenes: el modelo acepta imagen y texto, por lo que puede recibir una radiografia o una fotografia clinica junto a la pregunta del profesional y devolver un borrador de observacion. La cuantizacion NVFP4 permite servirlo en GPUs con menos memoria que el BF16 (10,20 GB frente a 15,99 GB).
- Servidor de chat medico en vLLM: con `vllm serve --quantization modelopt_fp4 --max-model-len 32768` se expone un endpoint compatible con la API de OpenAI para integrarlo en aplicaciones existentes; la ventana de 32768 tokens permite incluir historiales largos y varios estudios previos.
- Ejecucion en estaciones de trabajo pequenas: la variante NVFP4 y las variantes MLX/GGUF del mismo autor permiten desarrollo local en portatiles con GPU limitada o equipos Apple, útil para prototipado antes de pasar a produccion.
- Procesamiento por lotes de informes y transcripciones: el modelo puede resumir y estructurar texto largo en un contexto de 32K tokens, con un coste de memoria menor que el modelo original gracias al decodificador en 4 bits.
- Evaluacion comparativa de cuantizaciones: los datos publicados (KL, acuerdo top-1 y perplejidad frente a BF16) facilitan la decision entre NVFP4, GGUF y MLX en funcion de la precision tolerada en cada aplicacion.
- Integracion en pipelines de investigacion de IA medica: al estar bajo los terminos de Health AI Developer Foundations y disponible en `safetensors`, encaja en flujos de evaluacion con `transformers` para estudios reproducibles con revision upstream fijada (`394ee9f0`).

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente al modelo BF16, no resultados en benchmarks de tareas como MMLU o HumanEval.

Divergencia KL y acuerdo top-1 frente a BF16 sobre 80 ventanas de WikiText-2, 39 de chat y 40 ventanas reservadas de 512 tokens, aplicando las escalas que usa vLLM:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Reservado KL | KL medio | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 10,20 GB | 0,13856 | 0,07071 | 0,12638 | 0,11188 | 87,46 % | 6/7 (BF16 7/7) |

Perplejidad sobre las respuestas del propio BF16 a 24 preguntas de chat (4233 tokens), con vLLM 0.35.0rc1.dev1031 en un NVIDIA DGX Spark:

| Pesos | Tamano | Perplejidad | Incremento respecto a BF16 |
|---|---:|---:|---:|
| Xylolabs NVFP4 | 10,20 GB | 1,220 | +4,1 % |
| BF16 | 15,99 GB | 1,172 | - |

Con activaciones tambien en 4 bits, la perplejidad sube a 1,298.

## Requisitos de hardware

- Peso total del repositorio cuantizado: 10,20 GB en NVFP4 (16 pesos por grupo de 16), frente a 15,99 GB en BF16. El repo completo ocupa 10,2 GB en disco.
- Inferencia en vLLM con `--quantization modelopt_fp4`: validado por el autor en un NVIDIA DGX Spark; el comando de ejemplo usa `--gpu-memory-utilization 0.8` para reservar memoria a la CPU, opcion que el autor indica que puede omitirse en una GPU con memoria propia.
- No se proporcionan cifras de VRAM pico, throughput ni latencia, por lo que no estan disponibles.
- GPUs concretas recomendadas (A100, H100, RTX 4090 y similares): no disponibles en la informacion proporcionada. Por tamano de pesos (10,20 GB) las opciones de menor memoria deberian considerarse, pero el autor no publica pruebas en GPU de consumo.
- Opciones de despliegue documentadas: vLLM 0.35.0rc1.dev1031 con `modelopt_fp4`, `transformers` y, en repos separados del mismo autor, GGUF y MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/medgemma-2-E4B-it-NVFP4 | no disponible | 32768 | NVFP4 W4A16 (ModelOpt) | safetensors | Health AI Developer Foundations | HF, 299 descargas, 0 likes |
| google/medgemma-2-E4B-it (BF16, referencia) | no disponible | no disponible | BF16 | safetensors | Health AI Developer Foundations | HF (revision 394ee9f0) |
| Xylolabs/medgemma-2-E4B-it-GGUF | no disponible | no disponible | GGUF | GGUF | Health AI Developer Foundations | HF |
| Xylolabs/medgemma-2-E4B-it-MLX (8/6/4/3 bits) | no disponible | no disponible | MLX 8/6/4/3 bits | MLX | Health AI Developer Foundations | HF |
| Xylolabs/medgemma-2-E4B-it-Tenstorrent-Tensix | no disponible | no disponible | no disponible | Tenstorrent-Tensix | Health AI Developer Foundations | HF |

Rendimiento comparado: frente a BF16, el NVFP4 presenta KL medio de 0,11188, acuerdo top-1 del 87,46 % y perplejidad 1,220 frente a 1,172. Otros modelos de la misma categoria (Gemma 4 multimodal no cuantizado) no tienen datos en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de precision medible: acuerdo top-1 del 87,46 % y un 4,1 % de aumento de perplejidad en chat frente a BF16; en una tarea de 7 preguntas obtiene 6/7 frente a 7/7 del BF16. Con activaciones en 4 bits la perplejidad sube a 1,298, peor que el perfil W4A16.
- Las metricas publicadas son de fidelidad frente a BF16 y no de calidad clinica: no hay evidencia en la informacion disponible de rendimiento en benchmarks medicos.
- Al ser un modelo de dominio medico, existe riesgo de alucinacion y de respuestas clinicas incorrectas; debe tratarse como asistencia, no como sustituto de juicio profesional.
- Sesgos conocidos e idiomas soportados: no disponibles en la informacion proporcionada (los tags indican idiomas no disponibles).
- Restricciones de licencia: los pesos estan sujetos a los Health AI Developer Foundations Terms of Use, incluida la seccion 3.2 y la Prohibited Use Policy; todo uso o redistribucion debe cumplir dichos terminos. La cuantizacion no relaja las condiciones del modelo original.
- La version del 23 de diciembre de 2026 sustituyo los pesos (capas fusionadas por vLLM con una sola escala y sin escalas de activacion); resultados de versiones anteriores no son directamente comparables.
- El despliegue documentado depende de una version concreta de desarrollo de vLLM (0.35.0rc1.dev1031); el soporte `modelopt_fp4` puede variar entre versiones.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Google ni por Tenstorrent.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-NVFP4
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Revision upstream fijada: https://huggingface.co/google/medgemma-2-E4B-it/tree/394ee9f08c07a240872abc64a7b63e0bb8cbc13b
- Terminos de licencia (Health AI Developer Foundations): https://developers.google.com/health-ai-developer-foundations/terms
- Variante GGUF: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-GGUF
- Variantes MLX: https://huggingface.co/models?search=Xylolabs/medgemma-2-E4B-it-MLX
- Variante Tenstorrent-Tensix: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-Tenstorrent-Tensix
- Repositorio de codigo del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
