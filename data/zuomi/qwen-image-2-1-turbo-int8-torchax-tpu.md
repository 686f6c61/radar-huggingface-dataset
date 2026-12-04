# zuomi/Qwen-Image-2.1-Turbo-int8-torchax-TPU

## Resumen

Qwen-Image-2.1-Turbo-int8-torchax-TPU es una conversión comunitaria del modelo de generación de imágenes Qwen-Image-2.1-Turbo, publicada por el usuario zuomi, orientada a ejecutar el pipeline de diffusers sobre aceleradores TPU de Google mediante torchax (PyTorch sobre JAX/XLA). El problema que resuelve es concreto: los cuantizados GGUF Q8_0 no son cargables directamente en XLA porque empaquetan cada bloque de 32 pesos como una escala float16 más 32 valores int8 en 34 bytes, un tipo que XLA no reconoce. Esta conversión separa cada matriz en dos arrays ordinarios, valores int8 y escalas en bfloat16, manteniendo los valores int8 originales del GGUF.

El repositorio contiene únicamente los pesos del transformer (7,1 GiB) y del codificador de texto (9,1 GiB), más un manifiesto `int8_linears.json` y un cargador `tpu_weights.py`; el VAE, tokenizer, scheduler y configuraciones se toman del repositorio original. Está pensado para caber en una TPU de 16 GB como la v5e-1 de Colab, intercambiando codificador y transformer en memoria porque no caben simultáneamente.

Es relevante para investigadores que quieran evaluar generación de imágenes en TPU sin acceso a GPU, y como referencia técnica de cómo adaptar cuantizados GGUF a XLA. La licencia del transformer y de la torre de visión es Qwen Research, de uso exclusivamente no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusión text-to-image (transformer + codificador de texto Qwen3-VL-8B + VAE); no se detalla la topología interna del transformer |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 con escalas bfloat16 (derivado de GGUF Q8_0); torre de visión en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (transformer y torre de visión, solo uso no comercial); Apache 2.0 para el modelo de lenguaje del codificador de texto |
| Formato de pesos | safetensors (`transformer.safetensors`, `encoder.safetensors`) + `int8_linears.json` + cargador `tpu_weights.py` |

## Arquitectura y entrenamiento

El modelo original es un pipeline de difusión para generación y edición de imágenes. Esta conversión no reentrena nada: toma el transformer de Qwen/Qwen-Image-2.1-Turbo en formato Q8_0 de unsloth y el codificador de texto de Qwen/Qwen3-VL-8B-Instruct-GGUF (también Q8_0), y los reempaqueta para XLA. La innovación técnica es el layout: en lugar del bloque de 34 bytes de GGUF, cada matriz se representa como dos arrays, uno int8 con los valores originales y otro bfloat16 con las escalas redondeadas. Los ficheros se mapean en memoria en lugar de convertirse en la VM, evitando una segunda copia en memoria del host.

El cargador devuelve módulos en CPU; el traslado al chip con `.to("jax")` lo hace torchax. El autor advierte que el cargador no incluye lo necesario para que el pipeline rinda bien bajo torchax: compilación por bloque del transformer y por tesela del VAE, además de varios parches. Codificador y transformer se intercambian porque no caben juntos en 16 GB. No se aportan datos sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO); esa información no está disponible en la documentación proporcionada.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) mediante el pipeline de diffusers.
- Edición de imágenes con una y dos entradas, según las pruebas del autor.
- Codificación de prompts con un codificador de texto basado en Qwen3-VL-8B, que aporta comprensión multimodal del prompt.
- Ejecución en TPU de Google (probado en Colab v5e-1) bajo torchax y JAX/XLA.
- Carga con mapeo de ficheros sin copia adicional en memoria del host.
- No se documentan capacidades de tool calling, agentes, audio ni modo de razonamiento explícito para este artefacto.

## Casos de uso

- Evaluación de generación de imágenes en TPU sin GPU: cargar el pipeline en una v5e-1 de Colab y generar imágenes de prueba para comparar calidad y latencia frente a la ejecución en GPU con GGUF.
- Edición de imágenes con una entrada: el autor reporta 33,6 dB PSNR frente al pipeline Q8 GGUF en RTX 3090, lo que permite validar la fidelidad de la conversión en flujos de retoque.
- Edición con dos entradas: con 26,0 dB PSNR medidos, sirve para prototipar composición de dos imágenes en entornos TPU.
- Investigación sobre cuantización para XLA: el par de arrays int8/bfloat16 y el manifiesto `int8_linears.json` son una base para estudiar cómo portar otros GGUF a aceleradores TPU.
- Docencia y experimentación en Colab: el pipeline cabe en una TPU de 16 GB con intercambio de módulos, lo que facilita prácticas sin hardware dedicado.
- Validación de fidelidad de pesos: el autor verifica que los tensores cargados igualan a los originales convertidos en CPU con torch 2.14.1, diffusers 0.44.0.dev0 y transformers 5.22.1, útil como test de regresión en pipelines de conversión.

## Benchmarks y rendimiento

| Metrica | Resultado | Referencia |
|---|---|---|
| PSNR edición 1 entrada | 33,6 dB | Pipeline Q8 GGUF en RTX 3090 |
| PSNR edición 2 entradas | 26,0 dB | Pipeline Q8 GGUF en RTX 3090 |
| Text-to-image | No comparable | Ruido inicial distinto |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni métricas de latencia o throughput.

## Requisitos de hardware

- VRAM/espacio en chip: pensado para una TPU de 16 GB (Colab v5e-1); transformer de 7,1 GiB y codificador de 9,1 GiB, que no caben simultáneamente y se intercambian.
- Repositorio completo: 17,4 GB.
- GPU: no es el objetivo de esta conversión; el autor recomienda usar los cuantizados GGUF en GPU.
- Despliegue: torchax 0.0.14.dev20261128 y JAX 0.11.2 según las pruebas; pipeline de diffusers 0.44.0.dev0 con torch 2.14.1 y transformers 5.22.1.
- En Colab conviene usar una caché bajo `/dev/shm` porque el disco de la VM es lento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|
| zuomi/Qwen-Image-2.1-Turbo-int8-torchax-TPU | safetensors int8 + cargador Python | TPU 16 GB (torchax/JAX) | qwen-research (no comercial) | Hugging Face, 0 descargas |
| unsloth/Qwen-Image-2.1-Turbo-GGUF | GGUF Q8_0 | GPU (llama.cpp/diffusers) | qwen-research | Hugging Face |
| Qwen/Qwen-Image-2.1-Turbo | safetensors originales | GPU | qwen-research | Hugging Face |

No se dispone de datos de parámetros, contexto ni benchmarks comparativos entre estas variantes más allá de los PSNR citados.

## Limitaciones y advertencias

- Licencia Qwen Research: uso exclusivamente no comercial para el transformer y la torre de visión; el modelo de lenguaje del codificador es Apache 2.0.
- El cargador no incluye la compilación por bloque ni por tesela del VAE ni los parches necesarios para un rendimiento adecuado bajo torchax.
- Codificador y transformer no caben juntos en 16 GB; el intercambio añade complejidad y coste de memoria.
- Solo se probó la generación text-to-image en un formato de fichero anterior; la comparación de PSNR corresponde a edición, no a text-to-image.
- Repositorio sin descargas ni likes: no hay validación independiente de la comunidad.
- `tpu_weights.py` fue escrito por un modelo de IA y el autor no reclama derechos de autor sobre él.
- No hay información sobre sesgos, riesgo de alucinación visual, idiomas soportados ni límites de resolución.
- Depende de versiones concretas y recientes (torchax dev, JAX 0.11.2, diffusers dev), lo que puede romper la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/zuomi/Qwen-Image-2.1-Turbo-int8-torchax-TPU
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen-Image-2.1-Turbo-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Codificador de texto: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct-GGUF
- Licencia: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo/blob/main/LICENSE
