# ruwwww/diffusion_loras

## Resumen

`ruwwww/diffusion_loras` es una coleccion curada de LoRAs (Low-Rank Adaptations) de personaje y concepto entrenadas para el modelo de difusion **Anima Cosmos 2 DiT**. El autor, `ruwwww`, publica exclusivamente las epocas consideradas "sweet spot" (previas al sobreajuste), seleccionadas por mantener flexibilidad estilistica y retencion anatomica. El repositorio no contiene un modelo base completo, sino un conjunto de adaptadores de bajo rango organizados por personaje en subdirectorios bajo `anima/`.

El interes practico esta en que se trata de un catalogo de 28 LoRAs de personajes de videojuegos, comics y animacion (Camille Ferros, Psykos de One-Punch Man, Supergirl, personajes de Mobile Legends: Bang Bang, DC, Marvel Rivals, entre otros), cada uno con un trigger word propio y etiquetas desacopladas para piezas de vestuario y atributos. Esto permite componer prompts de forma modular: el trigger del personaje controla la identidad y las etiquetas desacopladas controlan el atuendo.

El entrenamiento emplea una receta que el autor denomina "golden fastpath": retropropagacion directa en FP8 con Triton, checkpointing selectivo de gradientes y arquitecturas de etiquetas desacopladas. El repositorio ocupa 4,4 GB y esta pensado para usarse junto al modelo base Anima Cosmos 2 DiT con el text encoder Qwen3-0.6B y el VAE de Qwen Image.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre un Diffusion Transformer (DiT); modelo base Anima Cosmos 2 DiT |
| Parametros totales | no disponible (adaptadores de bajo rango; el tamano depende del rango y modulos entrenados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image); el text encoder Qwen3-0.6B define la ventana de prompt |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los prompts se procesan via Qwen3-0.6B) |
| Licencia | other |
| Formato de pesos | no disponible (el repositorio usa safetensors para el modelo base y el text encoder; no se especifica el formato exacto de los LoRA) |

## Arquitectura y entrenamiento

Cada LoRA se entrena sobre Anima Cosmos 2 DiT, un transformer de difusion (DiT) que actua como modelo base de generacion text-to-image. El pipeline recomendado por el autor combina el base `anima-base-v1.0.safetensors`, el text encoder `qwen_3_06b_base.safetensors` (Qwen3-0.6B) y el VAE `qwen_image_vae.safetensors`. La receta de entrenamiento descrita incluye retropropagacion directa en FP8 mediante kernels de Triton, checkpointing selectivo de gradientes para reducir el coste de memoria y una arquitectura de etiquetas desacopladas que separa la identidad del personaje de sus elementos de vestuario.

El autor publica unicamente epocas concretas por personaje, con recuentos de pasos que van desde 1.000 pasos (Inque, epoca 5) hasta 12.000 pasos (Camille Ferros clasica, epoca 20), pasando por 3.000 pasos en la mayoria de los casos. No se especifican el numero de imagenes de entrenamiento por personaje (salvo el caso de Camille Ferros v4, con 21 imagenes), la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO, algo que no aplica de forma habitual en difusion. Tampoco se detalla la innovacion de decodificacion especulativa ni attention linear.

## Capacidades

- Generacion de imagenes text-to-image de personajes concretos mediante un trigger word especifico por LoRA (por ejemplo, `camille`, `psykos`, `kalea`, `malfoid`, `tyrahnee`).
- Control modular de vestuario y atributos mediante etiquetas desacopladas (`classicarmor`, `miabodysuit`, `divinerobe`, `surgingwave`, `schooluniform`, `mechasuit`, `marsdress`, `gogo_hero`, `gogo_casual`, entre otras).
- Estilizacion consistente de personajes de franquicias de videojuegos, comics y animacion (Mobile Legends: Bang Bang, One-Punch Man, DC, Marvel Rivals, Yu-Gi-Oh!, One Piece, Shin Megami Tensei, AFK Journey, Dexter's Laboratory, Buzz Lightyear, entre otras).
- Composicion de multiples LoRAs en un mismo prompt, siempre que el modelo base lo permita y los triggers no entren en conflicto.
- Soporte de variantes por version del mismo personaje (por ejemplo, `psykos` y `psykos_v2`, `camille` y `camille_v4`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-step, vision, audio ni modo thinking; es un modelo exclusivamente de generacion de imagen.

## Casos de uso

- Ilustracion de personajes para fan art y proyectos creativos: el trigger word del LoRA fija la identidad del personaje y las etiquetas desacopladas permiten cambiar el atuendo sin perder el parecido, lo que agiliza iteraciones de concepto.
- Generacion de assets para videojuegos o prototipos: con 30 pasos, sampler `er_sde`, scheduler `simple` y CFG 4.0, se pueden producir variaciones de un personaje concreto para bocetos de UI, retratos o fichas de personaje.
- Creacion de contenido para comunidades de franquicias: al cubrir personajes de MLBB, DC, Marvel Rivals y One-Punch Man, el catalogo sirve para generar material promocional o ilustraciones para foros y redes.
- Pruebas de pipelines de difusion: el conjunto permite evaluar el comportamiento de Anima Cosmos 2 DiT con adaptadores de bajo rango y comparar epocas curadas frente a modelos sobreajustados.
- Composicion modular de vestuario: las etiquetas desacopladas (`classicarmor`, `mechasuit`, `schooluniform`, `marsdress`) permiten experimentar con combinaciones de ropa y accesorios sobre una identidad fija.
- Investigacion sobre entrenamiento de LoRAs: la receta descrita (FP8 directo con Triton, checkpointing selectivo, etiquetas desacopladas) y los recuentos de pasos publicados sirven como referencia para reproducir o comparar estrategias de entrenamiento.
- Generacion de variantes de personaje con distintos grados de fidelidad: la convivencia de versiones (`psykos` frente a `psykos_v2`, `camille` frente a `camille_v4`) permite comparar el efecto de distintas epocas y datasets sobre el resultado final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; depende del modelo base Anima Cosmos 2 DiT, del text encoder Qwen3-0.6B y del VAE de Qwen Image, no solo del LoRA.
- GPU recomendadas: no especificadas por el autor. Por el tamano del base y del text encoder, se requiere una GPU con memoria suficiente para el pipeline completo; no se confirma que quepa en GPUs de consumo.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: no se documentan; el autor solo indica el modelo base, el text encoder, el VAE y los parametros de muestreo (`er_sde`, `simple`, 30 pasos, CFG 4.0).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ruwwww/diffusion_loras` | Coleccion de LoRAs para Anima Cosmos 2 DiT | no disponible (adaptadores) | no aplica | other | Hugging Face |
| LoRAs de personaje para SDXL / Flux | Adaptadores de bajo rango para difusion | no disponible | no aplica | variable segun autor | Hugging Face, Civitai |
| Modelos base text-to-image (SDXL, Flux, Qwen-Image) | Difusion completa | no disponible en esta ficha | no aplica | variable | Hugging Face |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada; la comparativa se limita a categoria, licencia y disponibilidad.

## Limitaciones y advertencias

- La licencia es `other`: no se especifican los terminos exactos, por lo que el uso comercial requiere revisar la licencia del modelo base Anima Cosmos 2 DiT y la del propio repositorio antes de desplegar.
- Los LoRAs dependen de un modelo base concreto (`anima-base-v1.0.safetensors`); no son portables a otras arquitecturas de difusion sin reentrenamiento.
- El autor publica solo epocas "sweet spot"; aun asi, existe riesgo de sobreajuste en personajes con pocos pasos o pocas imagenes (por ejemplo, Camille Ferros v4 con 21 imagenes).
- Algunos personajes comparten trigger word (`camille` en la version clasica y en v4, `psykos` en v1 y v2), lo que puede provocar conflictos si se cargan simultaneamente.
- Riesgo de alucinacion visual y de deriva anatomica en prompts complejos o con muchas etiquetas desacopladas combinadas.
- No hay informacion sobre sesgos, cobertura idiomatica ni calidad en idiomas distintos del ingles; el text encoder Qwen3-0.6B determina el soporte linguistico real.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar un despliegue en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ruwwww/diffusion_loras
- Modelo base Anima Cosmos 2 DiT (`anima-base-v1.0.safetensors`): no se proporciona enlace directo en la informacion disponible.
- Text encoder Qwen3-0.6B (`qwen_3_06b_base.safetensors`): no se proporciona enlace directo en la informacion disponible.
- VAE Qwen Image (`qwen_image_vae.safetensors`): no se proporciona enlace directo en la informacion disponible.
- Paper, blog o demo del autor: no disponibles en la informacion proporcionada.
