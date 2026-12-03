# thedhruvsoni/Qwen-Image-2.1-Uncensored-Omni-Quantized

## Resumen

Qwen-Image-2.1-Uncensored-Omni-Quantized es una compilacion de pesos cuantizados del modelo de difusion Qwen-Image-2.1 de Alibaba Qwen, publicada por el usuario thedhruvsoni (con credito a ChatR Labs) bajo el identificador thedhruvsoni/Qwen-Image-2.1-Uncensored-Omni-Quantized. Se trata de un adaptador LoRA de rango 128 (denominado Omni) fusionado en el modelo base a fuerza 1.0 y posteriormente cuantizado en multiples formatos. El resultado es un modelo de generacion texto-a-imagen y edicion de imagen con el filtrado de contenido relajado (uncensored), distribuido en variantes GGUF, FP8, INT8, NVFP4, NF4 y BF16.

El repositorio incluye unicamente los pesos del transformer cuantizados; el codificador de texto, el procesador y el VAE deben tomarse del repositorio base Qwen/Qwen-Image-2.1. El modelo cuenta con 7.115.124.736 parametros en el transformer y un tamano total de repositorio de 93,2 GB, lo que refleja la multiplicidad de formatos empaquetados. Esta pensado principalmente para ComfyUI y Diffusers, e incluye LoRAs Turbo de 8 y 4 pasos que reducen drasticamente el coste de inferencia.

Su relevancia actual radica en que ofrece un pipeline de difusion de gran tamano en formatos que caben en GPUs de consumo (desde 3,67 GB en NF4 hasta 14,23 GB en BF16), con soporte nativo para operadores de cuantizacion en ComfyUI y compatibilidad con bitsandbytes y torchao en Diffusers. La licencia qwen-research impone restricciones de uso que conviene revisar antes de cualquier despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (text-to-image / image-editing) basado en transformer; adaptador LoRA rango 128 fusionado en Qwen-Image-2.1 |
| Parametros totales | 7.115.124.736 (transformer) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0), FP8 E4M3, INT8 ConvRot, NVFP4, FP8 (torchao), NF4 (bitsandbytes), INT8 (bitsandbytes) |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (license: other) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo es un pipeline de difusion para generacion y edicion de imagenes construido sobre Qwen-Image-2.1. La contribucion del autor es un adaptador LoRA de rango 128 (Omni) entrenado y fusionado en el transformer base a fuerza 1.0, tras lo cual se aplica cuantizacion post-entrenamiento en distintos formatos. El repositorio no contiene el codificador de texto, el procesador ni el VAE, que deben cargarse desde Qwen/Qwen-Image-2.1. Los pesos publicados corresponden al paso de entrenamiento 90.000 (step90000) en todas las variantes.

No se detalla en la informacion disponible la composicion del dataset de entrenamiento del adaptador, el numero de tokens ni si hubo etapas de RLHF o DPO (en un modelo de difusion estos conceptos no aplican del mismo modo). La innovacion tecnica destacable es la bateria de cuantizaciones: GGUF para ComfyUI y Diffusers via from_single_file, FP8 E4M3 e INT8 ConvRot con operadores nativos de ComfyUI, NVFP4 como opcion de menor tamano, y FP8 (torchao), NF4 e INT8 (bitsandbytes) para Diffusers. Ademas se publican LoRAs Turbo de 8 pasos (CFG 1.0, aproximadamente 6-7 veces mas rapido que 35 pasos con CFG 5.0) y de 4 pasos (CFG 1.0), que permiten reducir el numero de pasos de muestreo de 35 a 8 o 4.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con el pipeline Qwen-Image-2.1.
- Edicion de imagenes (image-editing) segun la model card.
- Modo sin filtrado de contenido (uncensored) gracias al adaptador Omni fusionado.
- Inferencia acelerada mediante LoRAs Turbo de 8 pasos y 4 pasos con CFG 1.0.
- Compatibilidad con ComfyUI (GGUF, FP8, INT8 ConvRot, NVFP4) y con Diffusers (GGUF, FP8 torchao, NF4, INT8 bitsandbytes, BF16).
- Carga en Diffusers mediante from_single_file para los GGUF y from_pretrained para la carpeta BF16.
- Capacidades multilingues: no disponible.
- Tool calling, agentes, vision o audio: no disponible (no es un modelo de lenguaje).

## Casos de uso

- Generacion de imagenes en ComfyUI con una sola GPU de consumo: usando el GGUF Q4_K_M (4,47 GB) o Q4_0 (4,20 GB) junto con el VAE y el codificador de texto del modelo base, se puede generar en tarjetas de 8-12 GB de VRAM.
- Prototipado rapido con LoRA Turbo de 4 pasos: para iterar sobre prompts y composiciones en tiempo casi real, aplicando el LoRA de 4 pasos (671 MB) sobre cualquier build y reduciendo el muestreo a 4 pasos con CFG 1.0.
- Edicion de imagenes en produccion: el pipeline soporta image-editing; combinado con el build INT8 (bitsandbytes) en Diffusers, permite integrar edicion en un servicio Python sin salir del ecosistema Diffusers.
- Despliegue en servidores con poca VRAM: el build NF4 (3,67 GB) es el de menor huella y permite servir generacion de imagenes en GPUs modestas usando bitsandbytes.
- Flujos de trabajo artisticos sin restricciones de contenido: el caracter uncensored del adaptador lo hace adecuado para ilustracion, concept art y experimentacion creativa donde los filtros del modelo base resultan limitantes.
- Investigacion sobre cuantizacion de modelos de difusion: el repositorio ofrece el mismo checkpoint en BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0, FP8, INT8, NVFP4 y NF4, lo que permite comparar fidelidad y rendimiento entre formatos con un mismo modelo.
- Integracion en pipelines de generacion por lotes: con el BF16 safetensors (14,23 GB) o Q8_0 (7,69 GB) en Diffusers se puede montar un servicio de generacion por lotes con maxima fidelidad.

## Benchmarks y rendimiento

La model card menciona la publicacion de resultados de benchmark para los pasos de entrenamiento 32.000 y 90.000 (actualizacion del 2026-11-13), pero los valores numericos no estan incluidos en la informacion proporcionada. La unica cifra de rendimiento disponible es la aceleracion del LoRA Turbo de 8 pasos: aproximadamente 6-7 veces mas rapido que 35 pasos con CFG 5.0.

No se han publicado resultados de benchmarks numericos (FID, CLIP score, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el transformer cuantizado ocupa entre 3,67 GB (NF4) y 14,23 GB (BF16); a esto hay que sumar el codificador de texto y el VAE del modelo base, por lo que la VRAM total necesaria es superior a la del solo transformer.
- GPU recomendadas: H100 o A100 para BF16 y cargas de alta concurrencia; RTX 4090 (24 GB) para BF16 o FP8; RTX 3090/4080 para Q8_0 o FP8; GPUs de 8-12 GB para Q4_K_M, Q4_0 o NF4.
- Cabe en GPU de consumo: si, desde builds de 4,20 GB (Q4_0, NVFP4) o 3,67 GB (NF4) en adelante.
- Opciones de despliegue: ComfyUI (GGUF, FP8 E4M3, INT8 ConvRot, NVFP4), Diffusers (GGUF via from_single_file, FP8 torchao, NF4/INT8 bitsandbytes, BF16), llama.cpp no aplica (es un modelo de difusion, no de lenguaje).
- Latencia y throughput: no disponibles de forma absoluta; el LoRA Turbo de 8 pasos ofrece aproximadamente 6-7 veces menos pasos que la configuracion estandar de 35 pasos con CFG 5.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formatos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Uncensored-Omni-Quantized | 7,1 B (transformer) | no disponible | GGUF, FP8, INT8, NVFP4, NF4, BF16 | qwen-research | Hugging Face, 437 descargas |
| Qwen/Qwen-Image-2.1 (base) | no disponible | no disponible | safetensors | qwen-research | Hugging Face |
| Otros modelos de difusion de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible solo permite comparar con el modelo base Qwen/Qwen-Image-2.1, del que este repositorio es una cuantizacion con adaptador fusionado. No se dispone de datos de benchmarks ni de especificaciones de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio contiene solo los pesos del transformer cuantizados; sin el codificador de texto, el procesador y el VAE del modelo base Qwen/Qwen-Image-2.1 el modelo no es funcional.
- La licencia qwen-research (license: other) impone restricciones; es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial.
- El caracter uncensored implica ausencia o relajacion de filtros de contenido, con el riesgo asociado de generar material inapropiado; no es apto para entornos sin moderacion.
- NVFP4 presenta una calidad claramente inferior al resto de builds segun la propia model card.
- El build INT8 (bitsandbytes) esta limitado a edicion de imagenes segun la nota de calidad de la model card.
- Los builds FP8 E4M3, INT8 ConvRot y NVFP4 son exclusivos de ComfyUI; los builds FP8 (torchao), NF4 e INT8 (bitsandbytes) son exclusivos de Diffusers.
- Riesgo de alucinacion visual y artefactos propios de los modelos de difusion; no se dispone de datos de sesgos.
- Idiomas soportados: no disponible; el comportamiento multilingue de los prompts depende del codificador de texto del modelo base.
- No se dispone de informacion sobre el dataset de entrenamiento del adaptador, lo que limita la evaluacion de sesgos y de calidad en dominios concretos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/thedhruvsoni/Qwen-Image-2.1-Uncensored-Omni-Quantized
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Playground de ChatR Labs: https://thechatr.ai/playground
- ChatR AI: https://thechatr.ai
- LoRA Turbo de 8 pasos: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/blob/main/chatrlabs-omni-turbo-8step-fp32.safetensors
- LoRA Turbo de 4 pasos: https://huggingface.co/thedhruvsoni/Qwen-Image-2.1-Uncensored-Omni-Quantized/blob/main/chatrlabs-omni-turbo-4step-fp32.safetensors
- Workflows de ComfyUI: https://huggingface.co/thedhruvsoni/Qwen-Image-2.1-Uncensored-Omni-Quantized/tree/main/ComfyUI_workflows
- Sumas de verificacion SHA256: https://huggingface.co/thedhruvsoni/Qwen-Image-2.1-Uncensored-Omni-Quantized/blob/main/SHA256SUMS
