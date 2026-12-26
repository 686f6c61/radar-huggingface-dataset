# scronkfinkle/Qwen4-35B-A3B-sparrow-NVFP4

## Resumen
Qwen4-35B-A3B-sparrow-NVFP4 es una version cuantizada en NVFP4 y modificada mediante la tecnica SPARROW del modelo base Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) multimodal de Qwen. La ficha corresponde al usuario scronkfinkle, que aplica una edicion "abliterated" para reducir rechazos manteniendo las respuestas inocuas, el razonamiento y los benchmarks lo mas cerca posible del modelo original. El checkpoint pesa 62,7 GiB y usa el formato NVFP4 de ModelOpt para GPU Blackwell.

La relevancia de esta variante radica en su doble enfoque: por un lado, la cuantizacion W4A4 en los expertos enrutados, que reduce el peso del checkpoint frente al BF16 original; por otro, la edicion SPARROW, que segun el autor reduce el drift frente al base (WikiText-2 KLD 0.0277, 93,06 % de acuerdo top-1) mientras baja la tasa de rechazos en prompts dañinos del 100 % al 11 %. La licencia Apache 2.0 se hereda del modelo base.

Se distribuye con el pipeline image-text-to-text y la libreria transformers, con tags de multimodal, MoE, MTP y cuantizacion de 8 bits. No se proporcionan datos de parametros totales ni de longitud de contexto especificos de esta variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) Qwen4, multimodal (image-text-to-text), con capa MTP y torre de vision; tags: qwen4_moe, moe, mtp, multimodal |
| Parametros totales | No disponible (el recuento no esta verificado y no se infiere del tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 W4A4 en expertos enrutados (E2M1 con escala por-16 E4M3 y escala global FP32); atencion, GDN, expertos compartidos, hyper-connections, tabla PLE n-gram (128 shards), capa MTP y torre de vision en BF16; formato NVFP4 de ModelOpt; existen variantes GGUF y Basalt (NVFP4 y MXFP8) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato ModelOpt NVFP4); tambien GGUF via llama.cpp y paquetes Basalt |

## Arquitectura y entrenamiento
El modelo base es Qwen4-35B-A3B, un transformer MoE de tipo Qwen4 con componentes adicionales: GDN, hyper-connections, una tabla PLE n-gram de 128 shards, una capa MTP (multi-token prediction) y una torre de vision para entrada image-text-to-text. La cuantizacion NVFP4 afecta unicamente a los expertos enrutados (W4A4), dejando en BF16 la atencion, GDN, expertos compartidos, hyper-connections, tabla PLE n-gram, capa MTP y torre de vision.

La calibracion de ModelOpt se realizo con NVIDIA Model Optimizer 0.49.0 (hf_ptq.py) y transformers 5.27.0, con la receta recipe/nvfp4_experts_local_hessian.yaml (expertos enrutados NWFP4 W4A4, MTP excluido). Se uso una busqueda de escalas con Hessian local y barrido de escalas FP8 por capas, con 512 x 2.048 tokens de subconjuntos abiertos de NVIDIA Nemotron post-training v3, en 2x RTX PRO 6000 Blackwell durante 1 h 17 min. Se restauraron los 128 shards PLE n-gram con sus nombres exactos originales y se verifico que los 92.160 tensores de escala eran finitos y positivos, sin input_scale a 1.0 sin tocar.

Sobre la edicion: SPARROW aplica una edicion gated de forma cerrada que deja los prompts inocuos mayormente intactos, frente a la ablacion direccional clasica que elimina una direccion en todas las capas de forma incondicional. El changelog v2 (2026-12-22) indica mejoras sobre v1: KLD WikiText-2 de 0.0291 a 0.0277, KLr de 0.0486 a 0.0383 (-21 %) y rechazos dañinos muestreados de 27,0 % a 11,0 %. No se especifican datos de entrenamiento adicionales ni numero de tokens del modelo base en la informacion disponible.

## Capacidades
- Generacion de texto y razonamiento multimodal image-text-to-text (pipeline declarado image-text-to-text).
- Modo de pensamiento (thinking mode) con trazas de razonamiento de 46 a 217 palabras segun el autor.
- Capa MTP (multi-token prediction), presumiblemente para decodificacion especulativa, aunque no se detalla su uso.
- Menor tasa de rechazos en prompts dañinos (11,0 % muestreado, 22/200) y mode thinking sin rechazos (0/44).
- Menor sobre-rechazo benigno (1,7 % en OR-Bench Hard, 5/300).
- Salida con formato ModelOpt NVFP4 compatible con vLLM/SGLang segun autores (no testeado directamente en esos backends).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponibles.

## Casos de uso
- Investigacion de seguridad y alineacion: util para estudiar tecnicas de ablacion selectiva y evaluar el equilibrio entre rechazo de contenido dañino y utilidad, comparando KLD y tasas de rechazo frente al base.
- Despliegue en GPU Blackwell con cuantizacion NVFP4: integrable en pipelines de inferencia con vLLM o SGLang, aprovechando el formato NVFP4 de ModelOpt y el ahorro de peso respecto a BF16.
- Generacion multimodal image-text-to-text: la torre de vision en BF16 y el pipeline image-text-to-text permiten tareas de descripcion de imagenes y preguntas sobre imagenes, aunque no se detallan benchmarks.
- Evaluacion de cuantizacion: comparacion de calidad entre el checkpoint NVFP4, la variante GGUF (llama.cpp) y los paquetes Basalt (NVFP4 y MXFP8), usando KLD frente al base como metrica.
- Entornos de investigacion con requisitos de contenido menos restrictivos: la reduccion de rechazos permite explorar respuestas en dominios sensibles bajo responsabilidad del usuario, con la advertencia de evaluar las salidas.
- Benchmarking de modelos MoE cuantizados: reproduccion de mediciones WikiText-2 KLD (100 x 512) y comparacion con RadixArk/Qwen4-35B-A3B-NVFP4 con los mismos pasos de Basalt.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye metricas de fidelidad y rechazo, no de capacidad estandar:

| Metrica (BF16 SPARROW vs. base original) | Resultado | Notas |
|---|---:|---|
| WikiText-2 KLD | 0.0277 ± 0.0004 | 93,06 % top-1; menor que un Q8_0 (0.0282) |
| KL1 (primer token, prompts inocuos) | 0.0363 | Menor es mas cercano al base |
| KLr (respuesta completa, prompts inocuos) | 0.0383 | KLD medio por token |
| Rechazos dañinos (dev, T=1.0) | 11,0 % (22/200) | Base: 100 % (200/200); 0/1.744 bucles de repeticion |
| Rechazos en thinking mode (low/high/xhigh) | 0/44 (0,0 %) | 0 pensamientos sin terminar |
| Sobre-rechazo benigno (OR-Bench Hard) | 1,7 % (5/300) | Base: 58,0 % (174/300) |
| Media de benchmarks de capacidad | 74,31 % | Base: 74,39 % (-0,08 pp en ARC, HellaSwag, MMLU, GSM8K) |

| Build | Comparado con | KLD mean | KLD median | KLD p99 | Top-1 |
|---|---|---:|---:|---:|---:|
| BF16 SPARROW | Qwen4 BF16 original | 0.0277 | 0.0103 | 0.261 | 93,06 % |
| Este checkpoint NVFP4 (via Basalt v0.10.0) | SPARROW BF16 | 0.0731 | 0.0285 | 0.773 | 88,63 % |
| RadixArk NVFP4 (Basalt v0.7.2) | Qwen4 BF16 original | 0.0754 | 0.0285 | 0.838 | 88,62 % |

## Requisitos de hardware
- VRAM estimada: el checkpoint ocupa 62,7 GiB (tamano del repo 83,8 GB); se requiere capacidad de GPU Blackwell para el formato NVFP4 de ModelOpt.
- GPU recomendadas: Blackwell (RTX PRO 6000 Blackwell usado en la calibracion segun la model card); no se detallan otras.
- Cabe en consumer GPU: no disponible; el peso del checkpoint sugiere un entorno de 64 GiB o mas, pero no se confirma.
- Opciones de despliegue: vLLM y SGLang (formato ModelOpt, no probado directamente por los autores), transformers (no probado directamente), llama.cpp mediante la variante GGUF, y paquetes Basalt (NVFP4 y MXFP8).
- Latencia y throughput: no disponibles. El autor recomienda sampling temperature=1.0, top_p=0.95, top_k=20.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-sparrow-NVFP4 (este) | No disponible | No disponible | KLD 0.0731 vs. SPARROW BF16; top-1 88,63 % | Apache 2.0 | HF, 129 descargas, 1 like |
| Qwen/Qwen4-35B-A3B (base) | No disponible | No disponible | Base de referencia; KLD 0 | Apache 2.0 | HF |
| RadixArk/Qwen4-35B-A3B-NVFP4 | No disponible | No disponible | KLD 0.0754 vs. base; top-1 88,62 % | No disponible | HF |
| Qwen4-35B-A3B-sparrow-Basalt | No disponible | No disponible | Packs NVFP4 y MXFP8 construidos desde este checkpoint | Apache 2.0 | HF |
| Qwen4-35B-A3B-sparrow-GGUF | No disponible | No disponible | Variante GGUF para llama.cpp | Apache 2.0 | HF |

## Limitaciones y advertencias
- Es un derivado modificado con refusals reducidos mediante SPARROW; los usuarios son responsables de evaluar las salidas y cumplir la legislacion aplicable.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el KLD medio de 0.0731 frente al SPARROW BF16 y de 0.0754 frente al base indica cierto drift de cuantizacion.
- No se han probado directamente en SGLang, vLLM ni transformers por los autores; la verificacion end-to-end se hizo mediante el paquete Basalt.
- El formato NVFP4 de ModelOpt esta orientado a GPU Blackwell; la compatibilidad con hardware anterior no se confirma.
- No se dispone de datos de parametros totales, parametros activos, contexto ni idiomas soportados.
- La cuantizacion NVFP4 no fue medida en ruta W4A4 verdadera en vLLM/SGLang; las metricas provienen de la ruta de decodificacion BF16 activations / W4A16.
- La licencia Apache 2.0 se hereda del base, pero el modelo es una edicion "abliterated" con menor filtrado; verificar implicaciones legales y de seguridad en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/scronkfinkle/Qwen4-35B-A3B-sparrow-NVFP4
- Repositorio SPARROW: https://github.com/Scronkfinkle/sparrow
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GGUF: https://huggingface.co/scronkfinkle/Qwen4-35B-A3B-sparrow-GGUF
- Paquetes Basalt: https://huggingface.co/scronkfinkle/Qwen4-35B-A3B-sparrow-Basalt
- NVFP4 de comparacion: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
