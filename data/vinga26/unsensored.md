# Vinga26/UNSENSORED

## Resumen

UNSENSORED es un modelo de generacion de imagenes (text-to-image) publicado por el usuario Vinga26 en Hugging Face, distribuido como un conjunto de pesos cuantizados del transformer de Qwen/Qwen-Image-2.1. Segun la model card, se trata de un adaptador Omni de rango 128 fusionado sobre el modelo base Qwen-Image-2.1 con fuerza LoRA 1.0 y posteriormente cuantizado en multiples formatos (GGUF, FP8, INT8, NVFP4, NF4). El repositorio contiene unicamente los pesos del transformer; el text encoder, el processor y el VAE deben tomarse del repositorio base.

El modelo esta orientado a generacion de imagenes a partir de texto y a edicion de imagenes, y se distribuye con builds optimizados para ComfyUI y Diffusers, ademas de LoRAs Turbo que permiten inferencia en 4 u 8 pasos con CFG 1.0 frente a los 35 pasos con CFG 5.0 del flujo estandar. El dato de parametros reportado en safetensors es de 7.115.124.736 (~7,1 mil millones), coherente con un transformer de difusion de gran tamano.

La relevancia actual del modelo reside en su enfoque de despliegue: ofrece un abanico amplio de cuantizaciones (desde BF16 de 14,23 GB hasta NF4 de 3,67 GB) que permiten ejecutarlo en GPUs de consumo, y publica codigo de evaluacion y un estandar de benchmark abiertos. La licencia es qwen-research (licencia "other"), lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (base Qwen-Image-2.1), adaptador Omni de rango 128 fusionado |
| Parametros totales | 7.115.124.736 (~7,1 mil millones, dato de safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; no aplica ventana de texto) |
| Tipos de cuantizacion | GGUF BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0; FP8 E4M3; INT8 ConvRot; NVFP4; FP8 (torchao); NF4 (bitsandbytes); INT8 (bitsandbytes); BF16 safetensors |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (license: other) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen-Image-2.1, un modelo de difusion para generacion y edicion de imagenes. Sobre esa base se aplica un adaptador Omni de rango 128 (LoRA) que se fusiona con fuerza 1.0 y despues se cuantiza. El repositorio no incluye text encoder, processor ni VAE; estos componentes se heredan del modelo base. El pipeline declarado es text-to-image y la libreria de referencia es diffusers.

La model card menciona un proceso de entrenamiento por pasos (se publican resultados en los pasos 32.000 y 90.000) y la publicacion de LoRAs Turbo para reducir el numero de pasos de inferencia. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Tampoco se especifican innovaciones de atencion o decodificacion mas alla de las LoRAs de destilacion por pasos.

## Capacidades

- Generacion de imagenes a partir de descripciones textuales (text-to-image).
- Edicion de imagenes (image editing), segun los tags y los flujos publicados.
- Inferencia acelerada mediante LoRAs Turbo: 8 pasos con CFG 1.0 (aproximadamente 6-7 veces mas rapido que 35 pasos con CFG 5.0) y variante de 4 pasos con CFG 1.0.
- Compatibilidad con ComfyUI (workflows incluidos para 8 pasos Turbo y 35 pasos) y con Diffusers.
- Multiples formatos de cuantizacion para ajustar calidad y memoria.
- Orientacion "uncensored" declarada por el autor (menor filtrado de contenido).
- No se documentan capacidades de tool calling, agentes, vision de entrada ni audio en la informacion disponible.

## Casos de uso

- Generacion de ilustraciones y concept art: el modelo produce imagenes desde prompts de texto y, con las LoRAs Turbo de 4-8 pasos, permite iterar rapidamente en fases de exploracion creativa.
- Edicion de imagenes en flujo de produccion: la capacidad de image editing permite modificar imagenes existentes, integrándose en pipelines de retoque o variaciones.
- Prototipado en ComfyUI: los workflows incluidos y los builds GGUF de una sola pieza facilitan montar nodos de generacion en entornos de artista sin escribir codigo.
- Despliegue en GPUs de consumo: la cuantizacion NF4 (3,67 GB) o GGUF Q4 (4,20-4,47 GB) permite ejecutar el transformer en tarjetas con poca VRAM, ampliando el acceso.
- Investigacion sobre cuantizacion: el repositorio ofrece el mismo modelo en BF16, FP8, INT8, NVFP4 y NF4, lo que permite estudiar el impacto de cada formato en la calidad de imagen.
- Evaluacion reproducible: el codigo de evaluacion y el estandar de benchmark publicados permiten comparar este modelo con otros de text-to-image y edicion bajo los mismos jueces.
- Generacion de contenido sin filtros para casos de investigacion: la orientacion "uncensored" puede interesar a estudios sobre sesgos y seguridad en modelos generativos, con las cautelas legales correspondientes.

## Benchmarks y rendimiento

La model card menciona resultados de benchmark publicados para los pasos 32.000 y 90.000, una tabla comparativa (LEADERBOARD.md) y un metodo de evaluacion (BENCHMARK_METHOD.md), pero los valores numericos concretos no se incluyen en la informacion proporcionada.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el transformer segun cuantizacion: NF4 ~3,67 GB; GGUF Q4_0 ~4,20 GB; NVFP4 ~4,20 GB; GGUF Q4_K_M ~4,47 GB; GGUF Q5_K_M ~5,21 GB; GGUF Q6_K ~6,00 GB; FP8 / INT8 ~7,12-7,26 GB; GGUF Q8_0 ~7,69 GB; BF16 ~14,23 GB. A esta cifra hay que sumar la memoria del text encoder y del VAE tomados del modelo base.
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano, los builds BF16 encajan en A100/H100 o GPUs de 24 GB o mas; los builds cuantizados de 4-8 GB pueden caber en GPUs de consumo.
- Cabe en GPU de consumo: si, con los builds GGUF Q4/Q5 y NF4, siempre que la VRAM total (incluyendo text encoder y VAE) lo permita.
- Opciones de despliegue: ComfyUI (GGUF, FP8, INT8 ConvRot, NVFP4) y Diffusers (FP8 torchao, NF4 e INT8 bitsandbytes, BF16 safetensors).
- Latencia y throughput: la LoRA Turbo de 8 pasos se declara aproximadamente 6-7 veces mas rapida que 35 pasos con CFG 5.0; no se aportan valores absolutos de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formatos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UNSENSORED (este) | ~7,1 mil millones | no aplica | GGUF, FP8, INT8, NVFP4, NF4, BF16 | qwen-research | Hugging Face |
| Qwen/Qwen-Image-2.1 (base) | no disponible en la informacion | no aplica | no disponible | qwen-research | Hugging Face |
| Otros modelos de text-to-image y edicion | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card indica que existe una leaderboard comparando este modelo de 8 pasos con otros modelos abiertos que hacen text-to-image y edicion, pero los datos de esos competidores no se incluyen en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia qwen-research: restringe el uso comercial; es imprescindible revisar el archivo LICENSE antes de cualquier despliegue productivo.
- El repositorio contiene solo los pesos del transformer; sin el text encoder, processor y VAE del modelo base no es funcional.
- La etiqueta "uncensored" implica menor filtrado de contenido, con riesgo de generar material inapropiado o ilegal; requiere moderacion y responsabilidad legal por parte del usuario.
- Riesgo de alucinacion visual y de artefactos propios de la difusion, especialmente en builds muy cuantizados (NVFP4 senalado por el autor como de menor calidad; INT8 bitsandbytes limitado a edicion de imagen).
- Los builds NVFP4 e INT8 ConvRot solo funcionan en ComfyUI; FP8 torchao, NF4 e INT8 bitsandbytes solo en Diffusers.
- No hay datos publicados sobre sesgos, idiomas soportados ni evaluaciones de seguridad en la informacion disponible.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validacion comunitaria.
- La fecha de creacion (2026-12-07) y la referencia al modelo base Qwen-Image-2.1 deben verificarse contra el repositorio oficial.

## Enlaces

- Hugging Face: https://huggingface.co/Vinga26/UNSENSORED
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Playground: https://thechatr.ai/playground
- Chatr AI: https://thechatr.ai
- Codigo de evaluacion: https://github.com/chatrlabs/omni-eval
- Estandar de benchmark: https://github.com/chatrlabs/omni-eval/blob/main/STANDARD.md
- LoRA Turbo 8 pasos: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/blob/main/chatrlabs-omni-turbo-8step-fp32.safetensors
