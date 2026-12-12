# Noginowa/merge-experiment

## Resumen

Noginowa/merge-experiment es un repositorio experimental de modelos de difusion texto-a-imagen creado por el usuario Noginowa. No se trata de un unico modelo, sino de una coleccion de merges (fusiones de pesos) construidos a partir de dos familias de modelos base: la serie Anima, desarrollada por CircleStone Labs, y la serie Illustrious, basada en la arquitectura Stable Diffusion XL. El repositorio agrupa dieciseis variantes con nombres como noginowa-alpha-mix-anima-01 o noginowa-alpha-mix-ill-09, cada una con su propia version y estado de publicacion.

El proposito del repositorio es servir como banco de pruebas publico para merges experimentales orientados a la generacion de ilustracion. Algunas variantes han dado lugar a modelos publicados de forma oficial e independiente, como PrismPalette ANIMA v1, derivado de la version alpha-mix-anima-01. El repositorio tiene un tamano de 187,5 GB, lo que refleja la acumulacion de multiples checkpoints en formato safetensors.

La relevancia actual del proyecto es limitada y muy especifica: interesa a quienes trabajan con pipelines de difusion para ilustracion y quieren evaluar combinaciones de pesos de las familias Anima e Illustrious. No es un modelo de lenguaje ni un sistema multimodal de proposito general; es un conjunto de checkpoints de difusion con licencias no comerciales o con condiciones, y con documentacion mayoritariamente en japones e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos de difusion texto-a-imagen (UNet + text encoder + VAE); familia Anima y familia Illustrious (base SDXL) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a modelos de difusion) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en safetensors (fp16/bf16 presumiblemente, no confirmado) |
| Idiomas soportados | en (prompts en ingles) |
| Licencia | other (CircleStone Labs Non-Commercial License v1.2 para Anima; Fair AI Public License 1.0-SD para Illustrious) |
| Formato de pesos | safetensors (UNet/diffusion_models), text encoder y VAE en safetensors separados |

## Arquitectura y entrenamiento

Cada variante es un merge de pesos, es decir, una combinacion aritmetica o ponderada de los tensores de varios checkpoints base, no un modelo entrenado desde cero. Las variantes Anima parten de la familia Anima de CircleStone Labs, cuyo text encoder es qwen_3_06b_base (un Qwen de aproximadamente 0,6 mil millones de parametros) y cuyo VAE es qwen_image_vae, segun los ficheros indicados en la model card para su uso en ComfyUI. Las variantes Illustrious parten de la familia Illustrious, construida sobre la arquitectura SDXL.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre procesos de RLHF o DPO, ya que al tratarse de merges no hay un entrenamiento propio documentado. La innovacion tecnica, en su caso, reside en la seleccion de coeficientes de fusion y en la combinacion de componentes (UNet, text encoder, VAE) procedentes de distintos repositorios, lo que exige colocar cada fichero en el directorio correcto del pipeline (diffusion_models, text_encoders y vae en ComfyUI).

## Capacidades

- Generacion de imagenes a partir de prompts de texto en ingles (pipeline text-to-image).
- Ilustracion y estilizacion, orientadas al dominio de la ilustracion por la composicion de las familias Anima e Illustrious.
- Compatibilidad con el ecosistema diffusers y con ComfyUI mediante la carga separada de UNet, text encoder y VAE.
- Variantes especializadas: la serie alpha-mix-anima (seis versiones) y la serie alpha-mix-ill (nueve versiones), ademas de kirakira-mix-ill-01.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- No dispone de modo thinking, vision de entrada ni audio.
- Capacidad multilingue limitada al ingles en los prompts, segun el campo language de la model card.

## Casos de uso

- Prototipado de estilos de ilustracion: un estudio puede cargar varias variantes alpha-mix y comparar resultados sobre el mismo conjunto de prompts para elegir la que mejor encaje con su direccion artistica.
- Generacion de bocetos conceptuales: usar las variantes Anima con el text encoder qwen_3_06b_base para producir imagenes de referencia rapidas antes de un encargo de ilustracion.
- Evaluacion de merges en investigacion: servir de base para estudiar como afectan distintos coeficientes de fusion a la fidelidad del prompt y a la coherencia visual.
- Integracion en ComfyUI para flujos de trabajo por nodos: colocar el UNet en diffusion_models, el text encoder en text_encoders y el VAE en vae permite encadenar el modelo con upscalers, ControlNet u otros nodos.
- Migracion a modelos publicados: quien necesite una version estable puede pasar de las variantes experimentales a PrismPalette ANIMA v1, derivada de alpha-mix-anima-01.
- Experimentacion con la familia Illustrious: las variantes alpha-mix-ill permiten probar combinaciones sobre la base SDXL en pipelines diffusers ya existentes.
- Docencia y demostraciones: el repositorio ilustra de forma practica que es un merge de pesos y como se compone un pipeline de difusion a partir de componentes separados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de checkpoints de difusion de gran tamano (el repositorio completo ocupa 187,5 GB), se requiere una GPU con memoria suficiente para cargar el UNet, el text encoder y el VAE simultaneamente. No se confirma el tamano exacto de cada checkpoint.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; depende del tamano de cada variante y de la precision de los pesos, dato no publicado.
- Opciones de despliegue: diffusers (libreria declarada) y ComfyUI, con la estructura de directorios indicada en la model card (diffusion_models, text_encoders, vae). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Noginowa/merge-experiment | Merge de difusion texto-a-imagen | Anima e Illustrious (SDXL) | no aplica | other (no comercial / FAIPL 1.0-SD) | Hugging Face, 1623 descargas |
| PrismPalette ANIMA v1 | Modelo de difusion publicado | Derivado de alpha-mix-anima-01 | no aplica | no disponible | Hugging Face (Noginowa/PrismPalette-ANIMA) |
| Familia Anima (circlestone-labs/Anima) | Modelo base de difusion | Propietaria de CircleStone Labs | no aplica | CircleStone Labs Non-Commercial License v1.2 | Hugging Face |
| Familia Illustrious | Modelo base de difusion | SDXL | no aplica | Fair AI Public License 1.0-SD | Hugging Face |

No se dispone de datos de rendimiento comparativo (metricas FID, CLIP score u otras) en la informacion proporcionada.

## Limitaciones y advertencias

- Es un repositorio experimental: la model card lo describe como banco de pruebas, con variantes marcadas como deprecated o discontinued (alpha-mix-ill-01, alpha-mix-ill-03 y kirakira-mix-ill-01).
- Licencia restrictiva: las variantes Anima quedan bajo la CircleStone Labs Non-Commercial License v1.2, lo que impide el uso comercial; las variantes Illustrious se rigen por la Fair AI Public License 1.0-SD, con sus propias condiciones. Verificar cada variante antes de cualquier uso en produccion.
- Idiomas: solo se declara ingles para los prompts, lo que limita su uso directo en castellano sin traduccion previa.
- Riesgo de sesgos y alucinacion visual: no documentado en la informacion disponible; como todo modelo de difusion, puede generar contenido inexacto o estereotipado segun el prompt.
- Dependencia de componentes externos: requiere descargar el text encoder y el VAE desde el repositorio circlestone-labs/Anima, lo que anade pasos de configuracion y posibles incompatibilidades de version.
- Tamano del repositorio elevado (187,5 GB), lo que complica el almacenamiento y la descarga completa.
- Ausencia de benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.
- No apto para tareas de lenguaje, razonamiento, codigo ni agentes; su uso esta acotado a la generacion de imagenes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Noginowa/merge-experiment
- Modelo publicado derivado: https://huggingface.co/Noginowa/PrismPalette-ANIMA
- Repositorio base Anima: https://huggingface.co/circlestone-labs/Anima
- Licencia CircleStone Labs Non-Commercial License v1.2: https://huggingface.co/circlestone-labs/Anima/blob/main/LICENSE.md
- Licencia Fair AI Public License 1.0-SD: https://freedevproject.org/faipl-1.0-sd/
- Text encoder qwen_3_06b_base: https://huggingface.co/circlestone-labs/Anima/blob/main/split_files/text_encoders/qwen_3_06b_base.safetensors
- VAE qwen_image_vae: https://huggingface.co/circlestone-labs/Anima/blob/main/split_files/vae/qwen_image_vae.safetensors
