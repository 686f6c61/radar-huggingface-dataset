# QuantFunc/Minimax-H3-Quantfunc-4bit

## Resumen

MiniMax-H3-Quantfunc-4bit es una cuantizacion del modelo de generacion de video MiniMax-H3 de MiniMaxAI, publicada por QuantFunc. El modelo original es un modelo de difusion para generacion de video a partir de texto (text-to-video), de imagen a video (image-to-video) y con generacion nativa de audio sincronizado (audio-video-generation), con un total de 33.000 millones de parametros.

El problema que resuelve esta version es el coste de memoria y de ancho de banda: la cuantizacion reduce aproximadamente cuatro veces el peso respecto a 16 bits y en torno a dos veces respecto a la version INT8 ConvRot del propio autor, manteniendo las capacidades de audio y video sincronizados del modelo base. La distribucion incluye variantes INT4 v3 para GPU NVIDIA Turing, Ampere y Ada (SM75, SM86 y SM89), NVFP4 para Blackwell (SM120), INT8 ConvRot y un VAE de video de 4 bits.

Es relevante porque pone un modelo de 33.000 millones de parametros al alcance de GPU de consumo y de estacion de trabajo con memoria limitada, con integracion directa en ComfyUI mediante el nodo ComfyUI-QuantFunc y un SDK de Python propio. No se dispone de datos de arquitectura interna, longitud de contexto ni composicion del dataset en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (pipeline text-to-video de diffusers, clase MiniMaxH3Pipeline); arquitectura interna no disponible |
| Parametros totales | 33.000 millones (segun la model card) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 v3, NVFP4 (Blackwell), INT8 ConvRot y VAE de video de 4 bits |
| Idiomas soportados | No disponible |
| Licencia | minimax-h3-community-license (etiquetada como "other") |
| Formato de pesos | Pesos de diffusers con sufijos `_int4`, `_nvfp4` e INT8 ConvRot; tamano de repositorio 195,4 GB |

## Arquitectura y entrenamiento

El modelo base MiniMax-H3 es un modelo de difusion con bloques DiT (Diffusion Transformer) capaz de generar video y audio sincronizados de forma nativa, y admite las variantes FL2VA y Ref2VA segun la model card. Esta ficha corresponde a una cuantizacion, no a un reentrenamiento: el contenido de los pesos derivados se obtiene comprimiendo los pesos del modelo original a formatos de 4 bits y 8 bits, con una variante especifica NVFP4 para GPU Blackwell (SM120).

La informacion disponible no detalla datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) del modelo base. La innovacion tecnica documentada por el autor es la cuantizacion INT4 v3, que reduce el tamano de los pesos de 19,53 GiB a 10,57 GiB (-45,9 %) en Turing, Ampere y Ada, y a 11,67 GiB (-40,2 %) en Blackwell con NVFP4, con aceleraciones de bloque DiT de entre 1,41x y 2,12x frente a INT8 ConvRot. Las mediciones se declararon sobre hardware real (T4, A10G, L40S y RTX PRO 6000 Blackwell) con QuantFunc PC Engine 0.0.28 o superior.

## Capacidades

- Generacion de video a partir de texto (text-to-video).
- Generacion de video a partir de imagen (image-to-video).
- Generacion nativa de audio sincronizado con el video, preservada tras la cuantizacion.
- Variantes de flujo FL2VA y Ref2VA documentadas por el autor.
- Salida de ejemplo en el showcase: 768 x 1344, 124 fotogramas, 24 FPS, unos 5,2 segundos con audio sincronizado.
- Integracion con ComfyUI mediante el nodo ComfyUI-QuantFunc y con Python mediante Quantfunc-Python-SDK.
- Compatibilidad con la libreria diffusers (pipeline MiniMaxH3Pipeline).

## Casos de uso

- Generacion de clips publicitarios para redes sociales: prompts de texto a clips verticales de 5 segundos a 768 x 1344 con audio incorporado, sin dos etapas separadas de video y sonido.
- Prototipado de storyboards animados: convertir fotogramas clave en video con la modalidad image-to-video y evaluar planos con sonido sincronizado antes de pasar a produccion.
- Creacion de contenido para videojuegos y simulaciones: generacion de clips de ambientacion y audio asociado para trailers, menus y material de promocion.
- Produccion audiovisual en local con GPU de consumo: la reduccion de 19,53 GiB a 10,57 GiB permite trabajar en tarjetas de 16 GB o de estacion de trabajo, algo inviable con los pesos de 16 bits.
- Automatizacion en ComfyUI: encadenar el modelo en grafos de nodos para la generacion por lotes de clips con audio como parte de un flujo de publicacion.
- Evaluacion de modelos de video en investigacion: disponer de una version cuantizada de 4 bits del mismo modelo base, con lineas base INT8 ConvRot incluidas, para medir perdida de calidad y velocidad por hardware.
- Generacion de maquetas musicales o de doblaje: aprovechar la generacion de audio sincronizado del modelo para pruebas de concepto de videos con banda sonora.

## Benchmarks y rendimiento

Los unicos datos publicados son mediciones de velocidad de bloque DiT y tamano de pesos frente a la version INT8 ConvRot del propio autor. No hay resultados de benchmarks de calidad visual o de audio (por ejemplo, FVD, VBench o metricas de audio) en la informacion disponible.

| Arquitectura GPU (silicio de referencia) | Formato 4 bits | Aceleracion de bloque DiT frente a INT8 ConvRot | Tamano de pesos (INT8 ConvRot a 4 bits) |
|---|---|---:|---:|
| Turing (SM75, RTX 20 / T4) | INT4 v3 (`_int4`) | 1,53x - 2,12x | 19,53 GiB a 10,57 GiB (-45,9 %) |
| Ampere (SM86, RTX 30 / A10) | INT4 v3 (`_int4`) | 1,41x - 1,93x | 19,53 GiB a 10,57 GiB (-45,9 %) |
| Ada (SM89, RTX 40 / L4 / L40S) | INT4 v3 (`_int4`) | 1,47x - 1,80x | 19,53 GiB a 10,57 GiB (-45,9 %) |
| Blackwell (SM120, RTX 50 / PRO 6000) | NVFP4 (`_nvfp4`) | 1,49x - 1,84x | 19,53 GiB a 11,67 GiB (-40,2 %) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma completa. Los pesos DiT en 4 bits ocupan 10,57 GiB (INT4 v3) u 11,67 GiB (NVFP4), a los que hay que sumar el VAE de 4 bits y las activaciones, no cuantificadas en la informacion proporcionada.
- GPU compatibles segun el autor: NVIDIA SM75 (RTX 20 y T4), SM86 (RTX 30 y A10), SM89 (RTX 40, L4 y L40S) y SM120 (RTX 50 y PRO 6000 Blackwell).
- GPU de consumo: la compresion a 10,57 GiB apunta a GPU de 16 GB como minimo, pero no se publica un requisito oficial de VRAM.
- Opciones de despliegue: diffusers (MiniMaxH3Pipeline), ComfyUI con ComfyUI-QuantFunc y Quantfunc-Python-SDK. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publica tiempo por clip ni throughput de inferencia completa; solo aceleraciones relativas de bloque DiT (1,41x a 2,12x frente a INT8 ConvRot).
- Tamano en disco: repositorio de 195,4 GB, lo que implica que incluye varias variantes de cuantizacion a la vez.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuantFunc/Minimax-H3-Quantfunc-4bit | 33.000 millones (modelo base) | No disponible | 1,41x - 2,12x en bloque DiT frente a INT8 ConvRot (dato del autor) | minimax-h3-community-license | Hugging Face, ComfyUI, SDK Python |
| MiniMaxAI/MiniMax-H3 | 33.000 millones | No disponible | Linea base en 16 bits; no disponible | No disponible | Hugging Face (modelo base referenciado) |
| Variante INT8 ConvRot de QuantFunc para MiniMax-H3 | 33.000 millones | No disponible | Linea base de la comparativa: pesos de 19,53 GiB | no disponible | Distribuida por el mismo autor |
| Otros modelos de video con audio sincronizado | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de calidad frente a los pesos de 16 bits; el autor la describe como cercana a la de INT8 ConvRot, pero no publica metricas objetivas de fidelidad visual o de audio.
- La licencia minimax-h3-community-license es una licencia comunitaria propia, no licencia abierta estandar: hay que revisar sus condiciones antes de cualquier uso comercial.
- El repositorio ocupa 195,4 GB por incluir varias variantes; conviene descargar solo los archivos del formato adecuado a la GPU disponible.
- La variante NVFP4 solo es aplicable a Blackwell (SM120); en tarjetas anteriores debe usarse INT4 v3.
- No hay informacion sobre sesgos, idiomas soportados, limites de duracion de clip ni restricciones de contenido del modelo base.
- No se documentan requisitos oficiales de VRAM ni tiempos de generacion, por lo que el dimensionamiento debe hacerse por prueba empirica.
- Riesgo de alucinacion y de artefactos visuales o de desincronizacion de audio inherente a los modelos generativos de video; no hay datos que lo cuantifiquen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/QuantFunc/Minimax-H3-Quantfunc-4bit
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Perfil del autor en Hugging Face: https://huggingface.co/QuantFunc
- Web oficial: https://www.quantfunc.com/
- Extension de ComfyUI: https://github.com/QuantFunc/ComfyUI-QuantFunc
- SDK de Python: https://github.com/QuantFunc/Quantfunc-Python-SDK
- Perfil en ModelScope: https://www.modelscope.cn/profile/QuantFunc
- Perfil en Civitai: https://civitai.com/user/quantfunc
- Comunidad en Discord: https://discord.gg/jCp9TpFWcn
