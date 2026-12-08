# shiliuZ/Qwen-Image-2.1-Uncensored-Omni-Quantized

## Resumen

Qwen-Image-2.1-Uncensored-Omni-Quantized es una compilacion de pesos cuantizados del modelo de difusion Qwen-Image-2.1 de Alibaba Qwen, publicada por el usuario shiliuZ bajo la marca ChatR Labs. Sobre el modelo base se ha fusionado un adaptador LoRA de rango 128 ("Omni adapter") a fuerza 1.0 y posteriormente se ha cuantizado el transformador resultante. El repositorio contiene unicamente los pesos del transformador; el text encoder, el procesador y el VAE deben tomarse del repositorio base Qwen/Qwen-Image-2.1.

El modelo resuelve dos tareas dentro del mismo pipeline: generacion texto-a-imagen y edicion de imagen (image editing). Su relevancia radica en que ofrece multiples formatos de cuantizacion (GGUF de BF16 a Q4_0, FP8, INT8 ConvRot, NVFP4, NF4 e INT8 de bitsandbytes) que reducen el peso del transformador desde 14,23 GB en BF16 hasta 3,67 GB en NF4, lo que permite ejecutarlo en GPUs de consumo con ComfyUI o Diffusers. Ademas incorpora LoRAs Turbo de 8 y 4 pasos con CFG 1.0 que aceleran la generacion entre 6 y 7 veces frente a los 35 pasos con CFG 5.0.

El modelo base Qwen-Image-2.1 es un transformer de difusion con aproximadamente 7.115 millones de parametros (dato real de los safetensors), y esta version mantiene ese mismo numero de parametros tras la fusion del adaptador. La licencia es qwen-research, lo que restringe el uso comercial. La model card no proporciona informacion sobre idiomas soportados ni sobre la composicion del dataset de entrenamiento del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (text-to-image / image editing), adaptador LoRA rango 128 fusionado sobre Qwen-Image-2.1 |
| Parametros totales | 7.115.124.736 (aprox. 7,12 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0; FP8 E4M3 (ComfyUI y torchao); INT8 ConvRot (ComfyUI); NVFP4; NF4 (bitsandbytes); INT8 (bitsandbytes); BF16 safetensors |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (license: other) |
| Formato de pesos | safetensors (BF16, FP8, INT8, NVFP4, NF4) y GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer de difusion para generacion y edicion de imagenes, derivado de Qwen-Image-2.1. La modificacion principal consiste en un adaptador LoRA de rango 128 ("Omni adapter") fusionado en los pesos del transformador base a fuerza 1.0 y posteriormente cuantizado. El repositorio solo incluye los pesos del transformador cuantizado; el text encoder, el procesador y el VAE no estan incluidos y deben descargarse del repositorio Qwen/Qwen-Image-2.1.

La model card menciona resultados de benchmarks para los pasos de entrenamiento 32.000 y 90.000, y los archivos publicados corresponden al checkpoint step90000. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Como innovacion practica, se publican LoRAs Turbo de 8 pasos y 4 pasos con CFG 1.0 (archivos chatrlabs-omni-turbo-8step-fp32.safetensors y chatrlabs-omni-turbo-4step-fp32.safetensors) que reducen el numero de pasos de muestreo de 35 a 8 o 4, con una aceleracion declarada de aproximadamente 6 a 7 veces. Tambien se incluyen flujos de trabajo para ComfyUI (8 pasos Turbo, 35 pasos texto-a-imagen y edicion de imagen) y un workflow BF16.

## Capacidades

- Generacion texto-a-imagen con el checkpoint step90000 en todos los formatos cuantizados publicados.
- Edicion de imagen (image editing) dentro del mismo pipeline, con flujos de trabajo especificos para ComfyUI.
- Generacion acelerada mediante LoRA Turbo de 8 pasos (CFG 1.0) y de 4 pasos (CFG 1.0, sin CFG).
- Variante "uncensored": el adaptador elimina filtros de contenido del modelo base, segun la denominacion del autor.
- Compatibilidad con ComfyUI y Diffusers segun el formato: los GGUF funcionan en ambos; FP8 E4M3, INT8 ConvRot y NVFP4 son solo para ComfyUI; FP8 torchao, NF4 e INT8 de bitsandbytes son solo para Diffusers.
- Soporte de cuantizacion en multiples precisiones para ajustar calidad y consumo de VRAM.
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo thinking, ya que es un modelo de difusion de imagenes.

## Casos de uso

- Prototipado rapido en GPU de consumo: usar el GGUF Q4_K_M (4,47 GB) o Q4_0 (4,20 GB) en ComfyUI para generar imagenes en tarjetas con 8 GB de VRAM o menos, aprovechando la cuantizacion para reducir el peso del transformador.
- Edicion de imagenes en produccion creativa: emplear el flujo de edicion de imagen con el checkpoint FP8 o INT8 ConvRot para retocar o transformar imagenes existentes manteniendo un coste de VRAM moderado (7,12-7,26 GB).
- Generacion de alta fidelidad con BF16: usar los safetensors BF16 (14,23 GB) en Diffusers o ComfyUI cuando la calidad sea prioritaria y se disponga de una GPU con 24 GB o mas de VRAM.
- Iteracion rapida con LoRA Turbo de 8 pasos: integrar chatrlabs-omni-turbo-8step-fp32.safetensors para reducir el muestreo a 8 pasos con CFG 1.0 y obtener una aceleracion de 6-7 veces, adecuado para entornos de prueba y generacion por lotes.
- Generacion en 4 pasos para demos interactivas: usar el LoRA Turbo de 4 pasos (671 MB) en aplicaciones donde la latencia importa mas que la calidad maxima, como playgrounds o herramientas de brainstorming visual.
- Despliegue en pipelines Diffusers con cuantizacion bitsandbytes: usar NF4 (3,67 GB) o FP8 torchao (7,12 GB) para integrar el modelo en servicios Python existentes que ya emplean bitsandbytes o torchao, sin necesidad de ComfyUI.
- Investigacion sobre cuantizacion de modelos de difusion: comparar la calidad entre GGUF Q4_0, Q5_K_M, Q6_K, Q8_0, FP8, INT8 y NVFP4 usando los mismos prompts y el codigo de evaluacion publicado en github.com/chatrlabs/omni-eval.

## Benchmarks y rendimiento

La model card referencia resultados de benchmarks para los pasos de entrenamiento 32.000 y 90.000, una tabla comparativa (LEADERBOARD.md) frente a otros modelos abiertos que hacen texto-a-imagen y edicion, y una descripcion del metodo (BENCHMARK_METHOD.md). Sin embargo, en la informacion proporcionada no se incluyen los valores numericos concretos de MMLU, HumanEval, GSM8K ni de las metricas de imagen (General SFW, GEdit-Bench, identity scores). Por tanto:

No se han publicado resultados de benchmarks numericos en la informacion disponible; consultese LEADERBOARD.md y BENCHMARK_METHOD.md en el repositorio para los valores concretos.

## Requisitos de hardware

- VRAM estimada para inferencia (solo transformador; hay que sumar text encoder y VAE del modelo base):
  - NF4 (bitsandbytes): 3,67 GB.
  - GGUF Q4_0: 4,20 GB; Q4_K_M: 4,47 GB; NVFP4: 4,20 GB.
  - GGUF Q5_K_M: 5,21 GB; Q6_K: 6,00 GB.
  - GGUF Q8_0: 7,69 GB; FP8 E4M3: 7,12 GB; INT8 ConvRot: 7,26 GB; FP8 torchao: 7,12 GB; INT8 bitsandbytes: 7,12 GB.
  - BF16 safetensors: 14,23 GB; GGUF BF16: 14,23 GB.
- GPU recomendadas: para BF16, GPUs con 24 GB o mas (RTX 4090, A100, H100). Para FP8/INT8 (7,1-7,7 GB), GPUs de 12-16 GB como RTX 4070 Ti o superiores. Para Q4/Q5 (4,2-5,2 GB), GPUs de 8 GB como RTX 3060 Ti, RTX 4060 o superiores.
- Cabe en GPU de consumo: si, en todos los formatos cuantizados; el BF16 requiere 24 GB o mas.
- Opciones de despliegue: ComfyUI (GGUF, FP8 E4M3, INT8 ConvRot, NVFP4 y BF16), Diffusers (GGUF, FP8 torchao, NF4 e INT8 de bitsandbytes, BF16). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion de este tipo.
- Latencia y throughput: la model card declara que el LoRA Turbo de 8 pasos es aproximadamente 6-7 veces mas rapido que 35 pasos con CFG 5.0; no se proporcionan valores absolutos de latencia ni de imagenes por segundo.

## Comparativa con modelos similares

La model card indica que existe una tabla comparativa (LEADERBOARD.md) con otros modelos abiertos que realizan texto-a-imagen y edicion de imagen, pero no se incluyen en la informacion proporcionada los nombres ni los datos de esos modelos. Se puede comparar con su modelo base:

| Modelo | Parametros | Contexto | Formatos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Uncensored-Omni-Quantized | 7,12 mil millones | no disponible | GGUF, safetensors (FP8, INT8, NVFP4, NF4, BF16) | qwen-research | Hugging Face (shiliuZ) |
| Qwen/Qwen-Image-2.1 (base) | 7,12 mil millones (mismo transformador) | no disponible | safetensors BF16 | qwen-research | Hugging Face (Qwen) |

No se dispone de datos de benchmarks ni de especificaciones de otros modelos comparables en la informacion proporcionada para ampliar la tabla.

## Limitaciones y advertencias

- Licencia qwen-research: restringe el uso comercial; es necesario revisar el archivo LICENSE del repositorio antes de cualquier despliegue en produccion.
- El repositorio solo contiene los pesos del transformador; sin el text encoder, procesador y VAE del modelo base Qwen/Qwen-Image-2.1 el modelo no es funcional.
- La variante "uncensored" elimina filtros de contenido del modelo base, lo que puede generar material inapropiado y traslada al usuario la responsabilidad legal y etica del uso.
- La cuantizacion NVFP4 presenta menor calidad segun la nota del autor; el INT8 de bitsandbytes solo es valido para edicion de imagen, no para texto-a-imagen.
- Riesgo de alucinacion visual y de artefactos propios de modelos de difusion, especialmente en cuantizaciones agresivas (Q4_0, Q4_K_M, NVFP4).
- No se documentan sesgos conocidos, idiomas soportados ni limitaciones de contexto; esta informacion no esta disponible.
- El checkpoint publicado corresponde al paso 90.000; los resultados de benchmarks para el paso 32.000 pueden diferir.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- El autor depende de infraestructura de terceros (Chatr AI) para el entrenamiento; no se detalla el proceso de entrenamiento ni la composicion del dataset.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shiliuZ/Qwen-Image-2.1-Uncensored-Omni-Quantized
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Playground: https://thechatr.ai/playground
- Chatr AI: https://thechatr.ai
- Codigo de evaluacion: https://github.com/chatrlabs/omni-eval
- Estandar de benchmark: https://github.com/chatrlabs/omni-eval/blob/main/STANDARD.md
- LoRA Turbo de 8 pasos: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/blob/main/chatrlabs-omni-turbo-8step-fp32.safetensors
- LoRA Turbo de 4 pasos: ./chatrlabs-omni-turbo-4step-fp32.safetensors (dentro del repositorio)
- Leaderboard: LEADERBOARD.md (dentro del repositorio)
- Metodo de benchmark: BENCHMARK_METHOD.md (dentro del repositorio)
- Flujos de trabajo ComfyUI: ./ComfyUI_workflows (dentro del repositorio)
