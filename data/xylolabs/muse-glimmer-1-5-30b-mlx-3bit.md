# Xylolabs/Muse-Glimmer-1.5-30B-MLX-3bit

## Resumen

Muse-Glimmer-1.5-30B-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo multimodal Muse-Glimmer-1.5-30B, publicado por Xylolabs y orientado a inferencia local en Apple Silicon. El modelo base, desarrollado por Meta Superintelligence Labs (publicado en diciembre de 2026), es un transformer causal denso de ~29,6B parametros con un encoder de percepcion ViT-G/14 de ~1,8B parametros, disenado para flujos agenticos, generacion de codigo y despliegue local eficiente.

La cuantizacion reduce el peso de los pesos a 3 bits con group size 64 y escalas BF16, dejando los 809 pesos del encoder de vision, adaptador y proyeccion en BF16. El checkpoint resultante ocupa 16,1 GB en el repositorio, lo que permite ejecutarlo en equipos Apple Silicon con 24 GB o mas de memoria unificada. Su relevancia actual radica en que ofrece capacidades multimodales (texto, imagen y video de entrada) y una ventana de contexto de mas de 1M de tokens en un formato consumible por hardware de consumo.

El modelo soporta etiquetas think para razonamiento y esta pensado para tareas de codigo, uso de herramientas y razonamiento multi-paso, con una licencia Apache-2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con encoder de percepcion (ViT-G/14) |
| Parametros totales | ~29,6B (incluye encoder de vision de ~1,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | 3 bits (MLX, group size 64, escalas BF16); encoder de vision, adaptador y proyeccion en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors), 16,1 GB en el repositorio |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso con 52 capas, dimension oculta de 6656, atencion con patron repetido [Local, Local, Local, Global], ventana deslizante de 2048 tokens, atencion con compuerta (gated attention) y GQA con 32 cabezas de query y 2 de key/value (ratio 16:1), dimension de cabeza 128. La FFN es SwiGLU con dimension intermedia de 19.968. El codificado posicional es RoPE con theta = 500.000, aplicado solo en las capas locales. El vocabulario es de 202.048 tokens (200.000 BPE + 2.048 especiales) y admite hasta 4.096 tokens visuales por imagen.

El encoder de percepcion es un ViT-G/14 de ~1,8B parametros, 50 capas, ancho 1536 y patch de 14, referenciado en el paper arXiv:2504.13181. El entrenamiento combina contenido multimodal de datos publicos, datos de terceros e informacion de productos y servicios de Meta, curado por proveedores externos y personal de Meta. El corte de conocimiento es el 28 de febrero de 2026. Entre las innovaciones destacadas estan la destilacion consciente de cuantizacion y la decodificacion especulativa para acelerar la inferencia local, asi como un entrenamiento extendido en contexto para soportar mas de 1M de tokens.

La cuantizacion de Xylolabs aplica 3 bits a los pesos del language model con group size 64 y escalas BF16, manteniendo intactos los 809 pesos del encoder de vision, adaptador y proyeccion en BF16. Segun la model card, esta variante se situa por debajo de 4,5 bits por peso (bpw) y esta pensada para entornos con memoria limitada.

## Capacidades

- Generacion de texto, razonamiento y codigo, con enfasis en tareas agenticas y multi-paso.
- Entrada multimodal: texto, imagen y video; salida exclusivamente de texto.
- Uso de herramientas y function calling, con secuencias de llamadas mas concisas segun la model card.
- Razonamiento con etiquetas think para trazas de pensamiento mas eficientes.
- Manejo de contexto largo de mas de 1M de tokens, reforzado con entrenamiento en contexto extendido.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Decodificacion especulativa para acelerar la inferencia en hardware compatible.

## Casos de uso

- Asistente de codigo en local para Apple Silicon: el modelo puede generar y revisar codigo en un portatil con 24 GB de memoria unificada gracias a la cuantizacion de 3 bits y al soporte de mlx-vlm, sin depender de la nube.
- Agentes de automatizacion multi-paso: su ventana de 1M+ tokens y el soporte de tool calling permiten mantener el estado de tareas largas, como refactorizaciones o investigaciones, en una sola sesion.
- Analisis de imagenes y video en local: el encoder ViT-G/14 con hasta 4.096 tokens visuales por imagen permite describir, resumir o extraer informacion de capturas, diagramas o fotogramas sin enviar datos a terceros.
- Atencion al cliente con contexto largo: la ventana de 1M+ tokens permite conservar historiales extensos de conversacion y documentacion de producto en el mismo prompt.
- Generacion asistida de documentacion tecnica a partir de imagenes de arquitectura o diagramas: el modelo combina entrada visual y generacion de texto para producir explicaciones estructuradas.
- Prototipado de pipelines de vision-lenguaje en investigacion: al ser un checkpoint MLX ligero y con licencia Apache-2.0, es adecuado para experimentar en equipos de desarrollo sin GPU dedicada.
- Razonamiento con trazas controladas: las etiquetas think permiten obtener razonamiento intermedio en tareas de matematicas o logica, con trazas mas cortas que en la version 1.0.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente al modelo BF16, medidas en NVIDIA GB10 sobre WikiText-2, chat y texto reservado (chunks de 512 tokens):

| Build | Pesos (GB) | KL media | Top-1 medio | Check de 7 prompts | Notas |
|---|---:|---:|---:|---:|---|
| Xylolabs MLX 3-bit | 16,033 | 0,124522 | 87,11% | 7/7 | este repositorio; por debajo de 4,5 bpw |
| Xylolabs MLX 4-bit | 19,514 | 0,036091 | 93,13% | 7/7 | |
| Xylolabs MLX 6-bit | 26,478 | 0,004168 | 97,79% | 7/7 | |
| Xylolabs MLX 8-bit | 33,441 | 0,001223 | 98,26% | 7/7 | |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 16,1 GB en pesos; la model card recomienda Apple Silicon con 24 GB o mas de memoria unificada.
- GPU recomendadas: Apple Silicon (M-series) con 24 GB+ de memoria unificada. La medicion de precision se realizo en NVIDIA GB10, pero el formato MLX esta orientado a Apple Silicon.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de 24 GB o mas; no esta pensado para GPU NVIDIA de consumo en este formato.
- Opciones de despliegue: mlx-vlm y mlx-lm (`python -m mlx_vlm.generate --model Xylolabs/Muse-Glimmer-1.5-30B-MLX-3bit --prompt "..."`). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La model card menciona decodificacion especulativa y destilacion consciente de cuantizacion para acelerar la inferencia local, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MLX-3bit (este) | ~29,6B | 1M+ | 3 bits MLX (16,0 GB) | Apache-2.0 | Hugging Face, mlx-vlm |
| Muse-Glimmer-1.5-30B-MLX-4bit | ~29,6B | 1M+ | 4 bits MLX (19,5 GB) | Apache-2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-MLX-6bit | ~29,6B | 1M+ | 6 bits MLX (26,5 GB) | Apache-2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-MLX-8bit | ~29,6B | 1M+ | 8 bits MLX (33,4 GB) | Apache-2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B (BF16) | ~29,6B | 1M+ | BF16 | Apache-2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base publicadas por Xylolabs y al checkpoint original. No se dispone de datos de modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 3 bits introduce una perdida de fidelidad notable frente a BF16: KL media de 0,1245 y top-1 del 87,11%, frente a 0,0012 y 98,26% en 8 bits. Para tareas sensibles a la precision conviene usar 4, 6 u 8 bits.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se han publicado evaluaciones especificas de factualidad en la informacion disponible.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento multilingue adecuado sin evaluacion previa.
- La licencia Apache-2.0 permite uso comercial, pero existen documentos adicionales USAGE_POLICY.md y LICENSE en el repositorio que deben revisarse antes de produccion.
- El formato MLX limita el despliegue a Apple Silicon; no hay soporte documentado para motores de inferencia en GPU NVIDIA (vLLM, TGI) en esta variante.
- La model card advierte de que el soporte nativo de Muse Glimmer 1.5 en motores upstream aun no esta disponible y remite a una guia temporal de inicio.
- El checkpoint tiene muy pocas descargas (282) y 1 like, por lo que la validacion comunitaria es escasa.
- El corte de conocimiento es el 28 de febrero de 2026; el modelo no conoce eventos posteriores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-3bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Variante 4-bit: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-8bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/muse-glimmer-1.5-30b-mlx-3bit/
- Repositorio mlx-vlm de Neywa-Labs: https://github.com/Neywa-Labs/mlx-vlm
- Paper del encoder de percepcion: https://arxiv.org/abs/2504.13181
- Paper adicional citado en los tags: https://arxiv.org/abs/2609.19969
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
