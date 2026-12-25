# WaveCut/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_XXS-NInfer-all

## Resumen

Muse Glimmer 1.5 30B GSQ-RCO IQ3_XXS para NInfer-all es una conversión al formato propietario NInfer v4 de una cuantización mixta IQ3_XXS del modelo multimodal Muse Glimmer 1.5 30B, desarrollado por Meta y distribuido originalmente por ISTA-DASLab en GGUF. El modelo base es un transformer denso de 30.000 millones de parámetros capaz de procesar texto, imágenes y vídeo, y esta variante lo empaqueta en un único fichero de 15,13 GiB que incluye los pesos de texto cuantizados a 3,00 bits por peso de media, la torre de visión original de Meta y un drafter DFlash2 para decodificación especulativa.

La relevancia inmediata de este artefacto es de índole práctica: reduce el requisito de memoria para pesos a 12,4 GiB (más 2,5 GiB de memoria de host para la tabla de tokens), lo que permite ejecutar el modelo completo con imágenes y un contexto de hasta 131.072 tokens en una GPU de 16 GB. Según los datos del autor, en una RTX 4090 con un prompt de 4.096 tokens alcanza 91,2 tok/s en decodificación y 193,1 tok/s usando borradores especulativos, cifras superiores a las de la variante NVFP4 del mismo modelo en ese hardware concreto (68,1 y 173,4 tok/s respectivamente).

El artefacto está orientado exclusivamente a NInfer-all (versión 2026-12-22.1 o posterior), por lo que no es directamente cargable en otros runtimes como llama.cpp, vLLM u Ollama. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto, imagen y video); torre de vision separada; drafter DFlash2 para decodificacion especulativa |
| Parametros totales | 30.000 millones (modelo base Muse Glimmer 1.5 30B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 131.072 tokens (con imagenes, segun el autor) |
| Tipos de cuantizacion | IQ3_XXS GSQ-RCO: 13 formatos ggml elegidos matriz por matriz, 3,00 bits por peso de media |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NInfer v4 (.ninfer, un unico fichero de 15,13 GiB); el GGUF IQ3_XXS original esta en ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF |

Otras especificaciones relevantes: tamano del repositorio 16,2 GB; pipeline image-text-to-text; libreria ninfer; GPU minima recomendada por el autor: 16 GB para contexto de 131.072 tokens con imagenes; memoria de texto 12,4 GiB integrando torre y drafter, mas 2,5 GiB en host para la tabla de tokens.

## Arquitectura y entrenamiento

El modelo subyacente, Muse Glimmer 1.5 30B de Meta, es un transformer denso de 30.000 millones de parametros entrenado para entrada conjunta de texto, imagen y video. La informacion disponible no detalla la composicion del dataset, el numero de tokens de entrenamiento ni si se aplicaron etapas de RLHF o DPO en el modelo base; tampoco se especifican detalles de la torre de vision mas alla de que procede de la publicacion NVFP4 de Meta.

El artefacto de WaveCut no reentrena el modelo, sino que lo convierte y empaqueta. La cuantizacion GSQ-RCO IQ3_XXS se tomo del build de ISTA-DASLab, que aplica 13 formatos ggml seleccionados matriz por matriz con un promedio de 3,00 bits por peso (frente a los 4 bits uniformes de NVFP4). Sobre esa base, NInfer v4 integra en un solo fichero el GGUF cuantizado, la torre de vision de Meta procedente de su release NVFP4 y el drafter DFlash2 de su assistant. La decodificacion especulativa con el drafter DFlash2 es una de las innovaciones funcionales relevantes: activada por defecto para una sola peticion, mejora el throughput de decodificacion tras prompts largos en varias GPUs segun los datos del autor. El paquete tambien esta preparado para cargar el adaptador LoRA OpenUncensored (GGUF de 7,79 MB) y conmutarlo por peticion con `--lora`.

## Capacidades

- Generacion de texto, razonamiento y procesamiento conjunto de texto e imagen (pipeline image-text-to-text).
- Entrada de video segun la model card del modelo base.
- Contexto muy largo: hasta 131.072 tokens incluyendo imagenes, lo que habilita tareas sobre documentos extensos o secuencias de video.
- Decodificacion especulativa mediante el drafter DFlash2 incluido en el fichero de pesos (activada por defecto para una peticion).
- Soporte de adaptadores LoRA conmutables por peticion (ejemplo citado: OpenUncensored).
- Ejecucion en CUDA con builds para Linux y Windows, ademas de imagenes Docker con CUDA 13.4 (y 12.9 para Pascal y Volta).
- Compatibilidad con GPUs antiguas: el autor indica que esta variante es adecuada para Tesla V100.
- No se dispone de informacion sobre tool calling, soporte de agentes, capacidades multilingues especificas ni modo de razonamiento explicito en la informacion consultada.

## Casos de uso

- Atencion al cliente multimodal con memoria extendida: el modelo permite mantener conversaciones de multiples turnos con historial de hasta 131.072 tokens, incluyendo capturas de pantalla o fotos de producto enviadas por el usuario. Cabe en una GPU de 16 GB, lo que reduce el coste de despliegue frente a variantes de 4 bits uniformes.
- Analisis de documentos extensos con imagenes intercaladas: informes con graficos, facturas y tablas escaneadas dentro de un contexto largo; la ventana de 131.072 tokens evita trocear el documento y perder referencias cruzadas.
- Generacion en tiempo real sobre GPUs de consumo: con 193,1 tok/s en RTX 4090 (prompt de 4.096 tokens con borradores), es adecuado para interfaces conversacionales interactivas y asistentes locales con imagen.
- Analisis de video en local: la capacidad de entrada de video combinada con 131.072 tokens permite resumir o consultar clips largos sin servicios en la nube, sobre tarjetas de 16 GB o superiores.
- Prototipado e investigacion multimodal en hardware limitado: un unico fichero .ninfer con texto, torre de vision y drafter simplifica el despliegue en laboratorios con RTX 4090, RTX 3090 o Tesla V100, donde el autor reporta mejoras de velocidad de prompt del 34-37 % frente a NVFP4.
- Evaluacion comparativa de cuantizaciones: el par de artefactos IQ3_XXS y NVFP4 del mismo modelo, con cifras publicadas de NLL en WikiText (1,9545 frente a 1,7407), permite contrastar el compromiso entre calidad y memoria en un mismo runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos numericos publicados por el autor son de rendimiento de inferencia y perplejidad, comparando este artefacto con la variante NVFP4 del mismo modelo:

| Metrica | Este artefacto (IQ3_XXS) | NVFP4 |
|---|---|---|
| Memoria de pesos con torre y drafter | 12,4 GiB (+2,5 GiB de host) | 17,8 GiB |
| Tarjeta minima con 131.072 tokens e imagenes | 16 GB | 24 GB |
| RTX 4090, prompt de 4.096 tokens: primer token, decodificacion, con borradores | 1,3 s, 91,2 tok/s, 193,1 tok/s | 1,7 s, 68,1 tok/s, 173,4 tok/s |
| RTX 4090, prompt de 64.000 tokens | 20,8 s, 85,7 tok/s, 172,3 tok/s | 28,6 s, 64,9 tok/s, 185,3 tok/s |
| RTX 5090, prompt de 4.096 tokens | 0,95 s, 134,3 tok/s, 273,6 tok/s | 0,42 s, 117,2 tok/s, 280,7 tok/s |
| RTX 5090, prompt de 64.000 tokens | 16,0 s, 123,2 tok/s, 241,9 tok/s | 8,1 s, 108,8 tok/s, 265,7 tok/s |
| NLL medio en 2.309 tokens de WikiText (menor es mejor) | 1,9545 | 1,7407 |
| RTX 3090, prompt de 4.096 tokens, con borradores | 127,5 tok/s | 112,1 tok/s |

Segun el autor, con borradores (configuracion por defecto para una peticion) esta variante decodifica entre un 8 % y un 25 % mas rapido tras 64.000 tokens en RTX PRO 6000, 5090, 4090, 3090 y A100.

## Requisitos de hardware

- VRAM estimada para inferencia: 12,4 GiB para pesos (texto, torre de vision y drafter) mas 2,5 GiB de memoria de host para la tabla de tokens; el autor indica que funciona en una tarjeta de 16 GB en Linux con contexto de 131.072 tokens e imagenes.
- GPU recomendadas: RTX 4090 (datos de throughput publicados), RTX 5090, RTX 3090, Tesla V100, A100 y RTX PRO 6000 aparecen en las comparaciones del autor; la tarjeta minima citada es de 16 GB.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y RTX 5090 segun los datos disponibles; para una tarjeta de 12 GB el autor remite a la variante IQ2_S.
- Opciones de despliegue: exclusivamente NInfer-all 2026-12-22.1 o posterior (binarios para Linux y Windows, o imagen Docker ghcr.io/iamwavecut/ninfer-all:cuda13.4, con cuda12.9 para Pascal y Volta). No es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: en RTX 4090 con prompt de 4.096 tokens, 1,3 s hasta el primer token y 91,2 tok/s en decodificacion (193,1 tok/s con borradores); con prompt de 64.000 tokens, 20,8 s hasta el primer token y 85,7 tok/s (172,3 tok/s con borradores). En RTX 5090, 0,95 s y 134,3 tok/s en el caso corto (273,6 tok/s con borradores).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B GSQ-RCO IQ3_XXS (este artefacto, NInfer-all) | 30B densos | Hasta 131.072 tokens | 193,1 tok/s en RTX 4090 (4.096 tokens, con borradores); NLL WikiText 1,9545 | Apache 2.0 | Solo NInfer-all |
| Muse Glimmer 1.5 30B NVFP4 (WaveCut, NInfer-all) | 30B densos | No disponible en la informacion | 173,4 tok/s en RTX 4090 (4.096 tokens, con borradores); NLL WikiText 1,7407 | Apache 2.0 | Solo NInfer-all |
| Muse Glimmer 1.5 30B GSQ-RCO GGUF original (ISTA-DASLab) | 30B densos | No disponible en la informacion | No disponible | Apache 2.0 | GGUF estandar |
| Muse Glimmer 1.5 30B IQ2_S (NInfer-all) | 30B densos | No disponible en la informacion | No disponible | Apache 2.0 | Solo NInfer-all; orientado a tarjetas de 12 GB |

Frente a la variante NVFP4 del mismo modelo, este artefacto sacrifica calidad de prediccion de texto (NLL 1,9545 frente a 1,7407) a cambio de menor huella de memoria (12,4 frente a 17,8 GiB), menor tarjeta minima (16 frente a 24 GB) y prompts mas rapidos en RTX 3090, 4090 y Tesla V100 (34-37 % mas rapidos segun el autor). Frente a la variante NVFP4 en Blackwell (RTX 5090), esta es mas lenta en procesamiento de prompt (16,0 s frente a 8,1 s con 64.000 tokens). No se dispone de datos de benchmarks de tareas frente a modelos de otros fabricantes.

## Limitaciones y advertencias

- Dependencia total del runtime: el fichero .ninfer solo funciona con NInfer-all 2026-12-22.1 o posterior; no hay soporte para llama.cpp, vLLM, Ollama ni otros motores habituales, lo que condiciona cualquier integracion en produccion.
- Calidad de texto inferior al modelo en 4 bits uniformes: el NLL en WikiText es un 12 % peor que NVFP4 (1,9545 frente a 1,7407); en tareas sensibles a precision conviene validar el impacto.
- Riesgo de alucinacion: la informacion proporcionada no incluye evaluaciones de fidelidad; como cualquier modelo generativo de 30B, cabe esperar alucinaciones, especialmente con contextos muy largos.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento en castellano ni en otros idiomas distintos del ingles.
- Sesgos conocidos: no hay informacion en la model card sobre sesgos. La existencia de un adaptador LoRA OpenUncensored, conmutable por peticion, implica que el paquete puede desactivar mecanismos de rechazo si se activa; debe evitarse su uso en produccion si se requiere moderacion.
- Contexto de 131.072 tokens solo verificado por el autor con imagenes y en Linux sobre 16 GB; el comportamiento en otras configuraciones no esta detallado.
- Licencia Apache 2.0 en el artefacto de conversion; el autor no detalla terminos adicionales del runtime NInfer-all, que conviene revisar antes de un despliegue comercial.
- Proyecto mantenido por un unico autor que solicita patrocinio para costear las GPU de desarrollo; existe riesgo de continuidad en el mantenimiento del runtime y de los artefactos.
- La informacion disponible no cubre tool calling ni comportamiento en agentes; no debe asumirse soporte.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_XXS-NInfer-all
- Modelo base (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF original (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Release NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Assistant NVFP4 de Meta (drafter): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Variante NVFP4 de WaveCut para NInfer-all: https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-NVFP4-NInfer-all
- Adaptador LoRA OpenUncensored: https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-OpenUncensored-LoRA-NInfer-all
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all (2026-12-22.1): https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-22.1
- Guia de Muse Glimmer en NInfer-all: https://iamwavecut.github.io/ninfer-all/docs/muse-glimmer.html#gsq-rco-iq3_xxs
- Articulos referenciados en las etiquetas: arXiv:2604.18556 y arXiv:2605.00649 (contenido no disponible en la informacion proporcionada)
