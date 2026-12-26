# Xylolabs/clef-2-NVFP4

## Resumen

clef-2-NVFP4 es una version cuantizada en NVFP4 (formato de 4 bits de NVIDIA con escala de bloque) de clef-2, el modelo de decision de Cloudflare construido sobre una arquitectura qwen4_moe y orientado a tareas image-text-to-text. Xylolabs publica estos pesos como caso de uso de su pipeline de cuantizacion basado en NVIDIA ModelOpt en esquema W4A16 (pesos de 4 bits, activaciones de 16 bits) y los empaqueta para el codigo Python `ClefModel` de Cloudflare.

El modelo original es un modelo de decision: no solo genera texto, sino que emite decisiones estructuradas sobre entradas de texto e imagen (la model card reporta 114 decisiones de texto y 5 de imagen). La version NVFP4 reduce el tamano del repositorio a 47,092 GB frente a los 67,578 GB de otra cuantizacion NVFP4 publicada por terceros, manteniendo coincidencia del 100 % con BF16 en todas las decisiones evaluadas y una divergencia KL media por token de 0,0820.

Su relevancia ahora es doble: por un lado permite ejecutar un modelo MoE multimodal de gran tamano en hardware con mucha menos memoria; por otro, la propia model card advierte de que este repositorio no arranca todavia en vLLM 0.35.0rc1 porque algunas capas guardan escalas separadas que vLLM fusiona, y recomienda usar el modelo original o los ficheros GGUF de Xylolabs hasta que haya una build corregida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (MoE transformer, pipeline image-text-to-text) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16, ModelOpt); existen tambien builds GGUF y otra build NVFP4 con compressed-tensors |
| Idiomas soportados | no disponible (la evaluacion incluye chat multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

clef-2-NVFP4 hereda la arquitectura del modelo base de Cloudflare, etiquetada como qwen4_moe, es decir, un transformer de mezcla de expertos con capacidad multimodal de entrada imagen y texto y salida de texto. Al tratarse de un modelo de decision, la salida se organiza en decisiones discretas evaluables (114 de texto y 5 de imagen segun la model card del cuantizador) ademas de la generacion token a token.

El repositorio no documenta el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si documenta es el proceso de cuantizacion: pesos en NVFP4 con activaciones en 16 bits generados con NVIDIA ModelOpt, comparados contra BF16 en WikiText-2, chat multilingue, prosa y codigo reservados, y decisiones de texto. Las metricas publicadas son divergencia KL media por token de 0,0820, acuerdo Top-1 medio por token del 90,1 %, KL en decisiones de texto de 0,0008 y brecha media de probabilidad de 0,00313. La build alternativa de rariruluis con compressed-tensors obtiene 0,0876 de KL media, 89,7 % de Top-1, 0,0004 de KL en decisiones y 0,00213 de brecha de probabilidad, lo que indica que ambas builds son muy cercanas al modelo original aunque con diferencias de calibracion medibles.

## Capacidades

- Generacion de texto condicionada por texto e imagen (pipeline image-text-to-text).
- Emision de decisiones estructuradas de texto e imagen, con 114 decisiones de texto y 5 de imagen evaluadas.
- Razonamiento multimodal de entrada: la imagen se aporta como contexto y el modelo produce texto o decisiones.
- Compatibilidad con `ClefModel`, el codigo Python de Cloudflare para ejecutar clef-2.
- Cuantizacion W4A16 con escalas de bloque NVFP4, pensada para reducir el peso del modelo un 30 % aproximadamente frente a la build de 67,578 GB.
- No se documenta en la informacion disponible soporte de tool calling, modo de razonamiento extendido, audio ni agentes multi-paso.

## Casos de uso

- Moderacion y clasificacion de contenido multimodal en produccion: el modelo puede emitir decisiones discretas sobre imagenes y textos combinados; al estar calibrado para conservar el 100 % de acuerdo Top-1 con BF16 en las decisiones de evaluacion, es adecuado para clasificadores donde la etiqueta importa mas que el texto libre.
- Enrutamiento de peticiones en una plataforma de inferencia: usar clef-2 cruise de filtro previo que decide que muestra necesita un modelo mayor o vision especializada, aprovechando el formato comprimido para desplegar mas instancias por nodo.
- Verificacion automatica de contenidos en pipelines de publicacion: comprobar si una imagen acompanada de un texto cumple las politicas mediante las decisiones de imagen y texto del modelo.
- Investigacion sobre cuantizacion y destilacion de modelos MoE: el repositorio sirve como referencia de cuantizacion NVFP4 con ModelOpt y aporta metricas comparativas frente a compressed-tensors y BF16.
- Evaluacion de robustez multimodal en entornos de laboratorio: la model card incluye graficas de divergencia KL por tamano de fichero, utiles para reproducir analisis de impacto de la precision en las decisiones.
- Ejecucion en entornos con memoria limitada: con 47,1 GB de pesos, es viable en nodos con GPUs de 48-80 GB, mientras que la build cuantizada de terceros exige mas capacidad.
- No es adecuado como generador conversacional de proposito general sin documentacion adicional sobre idiomas, contexto o soporte de herramientas.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a la comparacion de cuantizaciones contra BF16 en el modelo base:

| Build W4A16 | Tamano (GB) | KL media por token | Top-1 medio por token | KL en decisiones de texto | Top-1 en decisiones de texto | Brecha media de probabilidad | Top-1 en decisiones de imagen |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (ModelOpt) | 47,092 | 0,0820 | 90,1 % | 0,0008 | 100,0 % | 0,00313 | 100,0 % |
| rariruluis NVFP4 (compressed-tensors) | 67,578 | 0,0876 | 89,7 % | 0,0004 | 100,0 % | 0,00213 | 100,0 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- Tamano del repositorio: 47,1 GB en safetensors NVFP4, lo que fija el minimo de memoria de pesos en inferencia.
- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano de pesos, no cabe en GPUs de consumo de 24 GB (RTX 4090) ni de 32 GB, y requiere GPUs de 48 GB o superiores.
- GPU recomendadas: no hay lista oficial en la documentacion; por capacidad de memoria se situa en la clase H100 80 GB, H200, A100 80 GB o GPUs profesionales con 48 GB o mas.
- Cabe en GPU de consumo: no.
- Opciones de despliegue: segun la model card, el modelo esta pensado para el codigo Python `ClefModel` de Cloudflare; no arranca en vLLM 0.35.0rc1. Se recomienda el modelo original Cloudflare/clef-2 o los ficheros GGUF de Xylolabs (compatibles con llama.cpp/Ollama) mientras no exista una build corregida de vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Tamano (GB) | KL media por token | Top-1 decisiones de texto | Licencia |
|---|---|---:|---:|---:|---|
| Xylolabs/clef-2-NVFP4 | NVFP4, ModelOpt | 47,092 | 0,0820 | 100,0 % | Apache 2.0 |
| rariruluis/clef-2-NVFP4 | NVFP4, compressed-tensors | 67,578 | 0,0876 | 100,0 % | no disponible en la informacion |
| Cloudflare/clef-2 | BF16 original | no disponible (modulo origen) | referencia | 100,0 % por definicion | Apache 2.0 |
| Xylolabs/clef-2-GGUF | GGUF | no disponible | no disponible | no disponible | Apache 2.0 |

Comparativa con modelos de otra familia o tamano: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Incompatibilidad con vLLM 0.35.0rc1: el repositorio no arranca en esa version; algunas capas se guardaron con escalas separadas que vLLM fusiona y existen capas que vLLM no reconoce. Hay que usar `ClefModel` de Cloudflare, el modelo original o la build GGUF.
- La cuantizacion W4A16 introduce divergencia frente a BF16: KL media de 0,0820 por token y 9,9 % de tokens con Top-1 distinto, aunque las decisiones discretas mantienen el 100 % de coincidencia.
- La brecha media de probabilidad en decisiones de texto es de 0,00313: las etiquetas coinciden pero las probabilidades no son identicas, algo relevante si se usan umbrales calibrados.
- Idiomas soportados no documentados: solo se indica que las metricas de calibracion incluyen chat multilingue, sin detalle de cobertura.
- Longitud de contexto y parametros (totales y activos) no disponibles en la informacion: no es posible dimensionar peticiones largas ni estimar coste por token con datos oficiales.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento extendido.
- Licencia Apache 2.0 del cuantizador; la licencia y condiciones del modelo base deben verificarse en Cloudflare/clef-2.
- Al ser un modelo de decision, las salidas deben validarse frente a los esquemas esperados en produccion antes de automatizar acciones.

## Enlaces

- https://huggingface.co/Xylolabs/clef-2-NVFP4
- https://huggingface.co/Cloudflare/clef-2
- https://huggingface.co/Xylolabs/clef-2-GGUF
- https://huggingface.co/rariruluis/clef-2-NVFP4
- https://github.com/XylolabsInc/tensix-bfp-gptq
- https://huggingface.co/Xylolabs/clef-2-NVFP4/blob/main/BENCHMARKS.md
- https://huggingface.co/Xylolabs/clef-2-NVFP4/blob/main/LICENSE
