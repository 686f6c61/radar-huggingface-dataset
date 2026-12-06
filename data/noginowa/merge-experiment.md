# Noginowa/merge-experiment

## Resumen

Noginowa/merge-experiment es un repositorio experimental de modelos de difusion texto-a-imagen creados mediante la fusion (merge) de pesos de otras familias de modelos. Lo publica el usuario Noginowa en Hugging Face y no se trata de un modelo unico, sino de una coleccion de variantes organizadas en dos linajes: la serie Anima (construida sobre el modelo base Anima de CircleStone Labs) y la serie Illustrious (basada en la familia Illustrious). El repositorio actua como banco de pruebas y catalogo de versiones, con estados que van desde "oficial publicado" hasta "experimental", "descontinuado" o "obsoleto".

El problema que aborda es el ajuste fino del estilo visual y la composicion mediante mezcla de pesos, una practica habitual en la comunidad de Stable Diffusion para combinar las fortalezas de varios modelos sin reentrenar. Cada variante (por ejemplo noginowa-alpha-mix-anima-05 o noginowa-alpha-mix-ill-09) se distribuye como un UNet en formato safetensors que debe combinarse con un text encoder y un VAE externos para funcionar en ComfyUI.

Es relevante ahora porque el repositorio se actualiza con frecuencia (ultima actualizacion en diciembre de 2026) y porque una de sus variantes, noginowa-alpha-mix-anima-01, dio lugar al modelo publicado de forma independiente PrismPalette ANIMA v1. El tamano del repositorio, 187,5 GB, refleja la acumulacion de multiples checkpoints. La informacion disponible no detalla la arquitectura interna de cada UNet ni el numero de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion texto-a-imagen (UNet, familia Stable Diffusion); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors; cuantizaciones de la comunidad no documentadas) |
| Idiomas soportados | en (prompts en ingles) |
| Licencia | other (CircleStone Labs Non-Commercial License v1.2 para la serie Anima; Fair AI Public License 1.0-SD para la serie Illustrious) |
| Formato de pesos | safetensors (UNet); requiere text encoder qwen_3_06b_base.safetensors y VAE qwen_image_vae.safetensors externos |

## Arquitectura y entrenamiento

Cada variante es el resultado de una fusion de pesos entre modelos de la misma familia. La serie Anima parte del modelo Anima de CircleStone Labs y emplea el text encoder Qwen 3 0.6B junto con el VAE de Qwen Image, segun las instrucciones de colocacion de ficheros de la model card. La serie Illustrious parte de la familia Illustrious y se distribuye bajo la Fair AI Public License 1.0-SD. No se especifica en la informacion disponible el metodo exacto de merge (por ejemplo, weighted sum, block merge o similares), ni los datos de entrenamiento, ni si hubo etapas de ajuste adicionales.

La model card no documenta numero de tokens de entrenamiento, composicion del dataset ni procesos de RLHF o DPO, dado que no se trata de un modelo de lenguaje. La innovacion principal es la propia practica de mezcla iterativa: el autor publica versiones sucesivas (v0.1, v0.2, v0.4, v0.6) y marca su estado, lo que permite rastrear la evolucion del estilo. Algunas variantes se refinan y se publican como modelos independientes, como ocurre con PrismPalette ANIMA v1 a partir de noginowa-alpha-mix-anima-01.

## Capacidades

- Generacion de imagenes a partir de descripciones textuales en ingles (pipeline text-to-image).
- Mezcla de estilos visuales heredados de los modelos base Anima e Illustrious.
- Compatibilidad con el ecosistema diffusers y con ComfyUI mediante la carga separada de UNet, text encoder y VAE.
- Control del resultado mediante prompts y, presumiblemente, parametros de muestreo estandar, aunque la model card solo muestra el inicio de la seccion de ajustes recomendados.
- No soporta tool calling ni function calling: no es un modelo de lenguaje.
- No dispone de modo de razonamiento, vision de entrada ni audio.
- Capacidad multilingue limitada: la model card declara unicamente ingles.

## Casos de uso

- Generacion de ilustracion de estilo anime: la serie Anima esta orientada a este tipo de estetica, y el modelo se usaria en ComfyUI cargando el UNet junto al text encoder Qwen 3 0.6B y el VAE de Qwen Image para producir imagenes a partir de prompts descriptivos.
- Exploracion de estilos mediante mezcla de pesos: investigadores y artistas tecnicos pueden comparar las distintas versiones (alpha-mix-anima-01 a 06) para estudiar como la fusion de checkpoints altera el estilo y la composicion.
- Prototipado rapido de conceptos visuales: al ser un modelo de difusion ligero en su componente UNet, permite iterar prompts y semillas para generar bocetos de personajes o escenarios antes de un render final.
- Creacion de assets para proyectos personales: dado el caracter no comercial de la licencia de la serie Anima, encaja en proyectos de aficionado, fan art o maquetas internas.
- Benchmarking de tecnicas de merge: el repositorio sirve como caso de estudio para evaluar metodologias de fusion de modelos de difusion, comparando versiones con estados documentados.
- Base para ajuste fino posterior: una variante concreta puede servir como punto de partida para un LoRA o un ajuste adicional orientado a un estilo propio, siempre respetando la licencia del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un UNet de la familia Stable Diffusion, el consumo dependera de la resolucion y del modelo base concreto, pero no se documenta en la model card.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la informacion proporcionada; depende del modelo base Anima o Illustrious subyacente.
- Opciones de despliegue: ComfyUI (con rutas indicadas para diffusion_models, text_encoders y vae) y libreria diffusers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Noginowa/merge-experiment | Merge de difusion (Anima / Illustrious) | no disponible | no aplica | other (no comercial en Anima; FAI PL 1.0-SD en Illustrious) | Hugging Face |
| PrismPalette ANIMA v1 | Difusion (Anima refinado) | no disponible | no aplica | no disponible | Hugging Face (Noginowa/PrismPalette-ANIMA) |
| circlestone-labs/Anima | Difusion base | no disponible | no aplica | CircleStone Labs Non-Commercial License v1.2 | Hugging Face |

La comparacion con otras familias de difusion (por ejemplo, modelos base de Stable Diffusion o Illustrious sin fusionar) no puede completarse con datos verificables a partir de la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental y de prueba: varias variantes estan marcadas como experimentales, descontinuadas u obsoletas, por lo que no son adecuadas para produccion sin validacion previa.
- Licencia restrictiva: la serie Anima se rige por la CircleStone Labs Non-Commercial License v1.2, que limita el uso comercial; la serie Illustrious usa la Fair AI Public License 1.0-SD, cuyos terminos deben revisarse antes de cualquier despliegue.
- Idiomas: solo se declara soporte de ingles en los prompts.
- Dependencia de componentes externos: requiere descargar text encoder y VAE de repositorios de terceros, lo que anade complejidad y posibles incompatibilidades de version.
- Riesgo de sesgos y alucinacion visual: no documentado en la model card; como todo modelo de difusion, puede generar contenido estereotipado o inexacto respecto al prompt.
- Sin garantias de rendimiento: no se publican benchmarks ni metricas de calidad objetivas.
- Tamano del repositorio elevado (187,5 GB), lo que implica costes de almacenamiento y descarga considerables.

## Enlaces

- Repositorio principal: https://huggingface.co/Noginowa/merge-experiment
- Modelo derivado PrismPalette ANIMA v1: https://huggingface.co/Noginowa/PrismPalette-ANIMA
- Modelo base Anima: https://huggingface.co/circlestone-labs/Anima
- Licencia CircleStone Labs Non-Commercial License v1.2: https://huggingface.co/circlestone-labs/Anima/blob/main/LICENSE.md
- Licencia Fair AI Public License 1.0-SD: https://freedevproject.org/faipl-1.0-sd/
- Text encoder qwen_3_06b_base.safetensors: https://huggingface.co/circlestone-labs/Anima/blob/main/split_files/text_encoders/qwen_3_06b_base.safetensors
- VAE qwen_image_vae.safetensors: https://huggingface.co/circlestone-labs/Anima/blob/main/split_files/vae/qwen_image_vae.safetensors
