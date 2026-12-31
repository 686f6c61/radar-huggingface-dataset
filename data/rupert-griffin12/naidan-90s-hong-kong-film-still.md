# Rupert-Griffin12/Naidan-90s-Hong-Kong-Film-Still

## Resumen

Naidan-90s-Hong-Kong-Film-Still es un LoRA de estilo visual para generacion de imagenes por texto (text-to-image) que reproduce la estetica de las peliculas hongkonesas de los anos 90: luz tungsteno ambar mezclada con fluorescente verdoso, reflejos de neon rojo, grano de 35 mm visible, halacion suave, sombras cian y barras negras de letterbox. Lo publica el usuario Rupert-Griffin12 dentro de la serie de estilos "Naidan" y se distribuye como fichero unico `safetensors` para ComfyUI.

El repositorio incluye dos variantes del mismo estilo adaptadas a checkpoints distintos: una para Krea 2 (234,7 MB) y otra para MOSS Image (148,7 MB). Ambas comparten el disparador de prompt `hkfilm90s` y se aplican con intensidad LoRA 1.0 sobre el modelo base correspondiente. El repo ocupa 0,4 GB en total y se publico el 29 de diciembre de 2026.

Su relevancia es acotada pero clara: es un recurso de nicho para produccion audiovisual y artistica que necesita un look cinematografico concreto sin entrenar un modelo propio, y demuestra el patron habitual de publicacion de LoRA en un solo fichero para flujos de difusion locales. No es un modelo de lenguaje ni un modelo fundacional, sino un adaptador de bajo rango sobre modelos de difusion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelos de difusion text-to-image; dos variantes: Krea 2 y MOSS Image |
| Parametros totales | no disponible (no se declara el rango ni el numero de parametros del adaptador) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de generacion de imagen; no hay contexto textual) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en safetensors (segun los nombres de fichero, en precision bf16 para los checkpoints de prueba) |
| Idiomas soportados | zh, en (idiomas de los prompts y de los rotulos que el estilo puede generar) |
| Licencia | mitnc-1.0 (`license: other`, con fichero LICENSE en el repo) |
| Formato de pesos | safetensors, fichero unico (`diffusion-single-file`) |

Tamanos de fichero por variante:

| Variante | Fichero | Tamano | Disparador |
|---|---|---|---|
| Krea 2 | `hkfilm90s_krea2--v3485561.safetensors` | 234,7 MB | `hkfilm90s` |
| MOSS Image | `hkfilm90s_moss--v3486589.safetensors` | 148,7 MB | `hkfilm90s` |

## Arquitectura y entrenamiento

Tecnicamente se trata de un LoRA, es decir, un adaptador de bajo rango que se inyecta en las capas de atencion y proyeccion de un modelo de difusion base. El repositorio no documenta el rango, los modulos objetivo ni la tasa de aprendizaje empleados, y tampoco indica el numero de imagenes ni el volumen de pasos de entrenamiento. Lo unico verificable es que existen dos adaptadores entrenados de forma independiente para dos checkpoints distintos, lo que implica que los pesos no son intercambiables entre bases.

El entrenamiento parece haberse guiado por una frase descriptiva del efecto visual, que el autor recomienda colocar al final del prompt: "This 1990s Hong Kong film still has amber tungsten light, green fluorescent light, red reflections, visible 35mm grain, soft halation, lifted cyan shadows and black letterbox bars". No consta el uso de RLHF, DPO ni tecnicas de alineacion, algo que no aplica a este tipo de adaptadores. Tampoco se documenta decodificacion especulativa ni innovaciones de atencion; la unica particularidad operativa es el empaquetado en un solo fichero para carga directa en ComfyUI.

## Capacidades

- Generacion de imagenes por texto con estetica de fotograma de pelicula hongkonesa de los anos 90.
- Control de la iluminacion mixta: tungsteno ambar y fluorescente verdoso con sombras levantadas hacia el cian.
- Emulacion de artefactos fotograficos: grano de 35 mm, halacion suave y barras negras de letterbox.
- Escenarios recomendados por el autor: cafeterias nocturnas, pasillos de edificios de viviendas, azoteas, callejones mojados, cabinas telefonicas y minibuses.
- Generacion de rotulos bilingues en la imagen (subtitulos en ingles y chino), con la salvedad de que la linea en ingles sale limpia y la china puede presentar caracteres erroneos.
- Composicion multi-persona mediante instrucciones de numero de personas, etnia, edad concreta (21-24), peinado, ropa, accion y escenario.
- Compatible con el ecosistema ComfyUI y con checkpoints concretos (Krea 2 y MOSS Image).
- No soporta tool calling, function calling, razonamiento multi-paso ni modo "thinking": no es un modelo de lenguaje.
- Capacidad multilingue limitada a los prompts en chino e ingles.

## Casos de uso

- Direccion de arte para cine o series: generar fotogramas de referencia con la paleta de iluminacion y el grano de una pelicula hongkonesa de los 90 antes de rodar, usando `hkfilm90s` como prefijo y la frase de efecto al final del prompt.
- Diseño de portadas y carteles: producir imagenes clave con letterbox y grano de 35 mm para discos, libros o carteles de festival, ajustando la variante segun el checkpoint base disponible.
- Ambientacion de escenarios nocturnos: generar fondos de cafeteria nocturna, azoteas o callejones mojados para storyboards y animaticos con iluminacion coherente en toda la secuencia.
- Creacion de contenido editorial: ilustrar articulos sobre cine hongkones o cultura pop de los 90 con imagenes que imitan el material fotografico de la epoca, evitando material con derechos.
- Prototipado de estilismo y vestuario: probar combinaciones de peinado, ropa y epoca sobre personajes de 21-24 anos antes de una sesion de fotografia real.
- Generacion de material para videojuegos y experiencias interactivas: poblar escenas de un juego o una visual novel ambientada en Hong Kong en los 90 con texturas y composicion consistentes.
- Flujos automaticos en ComfyUI: integrar el LoRA en un grafo de generacion por lotes para producir variaciones de un mismo plano con distintos encuadres y numero de personajes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Para un LoRA de estilo visual no existe un conjunto estandar de metricas comparable a MMLU o HumanEval; el autor solo aporta muestras cualitativas en Civitai y en su portafolio.

Ajustes de ejemplo registrados por el autor:

| Variante | Checkpoint de prueba | LoRA | Pasos | CFG | Sampler / Schedule | Resolucion |
|---|---|---|---|---|---|---|
| Krea 2 | `darkbeast5C_K2T_bf16` | 1,0 | 8 | 1 | Euler / simple | 1536x864 |
| MOSS Image | `pornmasterMoss_mix_v2_bf16` | 1,0 | 35 | 3 | er_sde / simple | no disponible |

## Requisitos de hardware

- VRAM: no disponible de forma especifica. El LoRA pesa 234,7 MB (Krea 2) y 148,7 MB (MOSS Image); la VRAM real depende del checkpoint de difusion base sobre el que se aplique, no del adaptador.
- GPU recomendadas: no disponibles en la informacion proporcionada. Cualquier GPU capaz de ejecutar el checkpoint base en bf16 o en cuantizacion es suficiente para el LoRA, cuyo sobrecoste de memoria es marginal.
- GPU de consumo: no se confirma. Los tamanos de fichero inferiores a 250 MB sugieren que el adaptador no es el cuello de botella, pero no hay datos de ejecucion en RTX 4090, 3090 u otras tarjetas de consumo.
- Despliegue: ComfyUI (soporte explicito en las etiquetas y en la guia del autor). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, herramientas que no aplican a un LoRA de difusion.
- Latencia y throughput: no disponibles. Los pasos de muestreo recomendados varian mucho entre variantes (8 pasos en Krea 2 frente a 35 en MOSS Image), lo que afecta directamente al tiempo por imagen.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del fichero | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naidan-90s-Hong-Kong-Film-Still (Krea 2) | LoRA de estilo | 234,7 MB | 1536x864 en muestras | mitnc-1.0 | Hugging Face + Civitai |
| Naidan-90s-Hong-Kong-Film-Still (MOSS Image) | LoRA de estilo | 148,7 MB | no disponible | mitnc-1.0 | Hugging Face + Civitai |
| Hollywood Technicolor Glamour Three-Strip Color (misma serie Naidan) | LoRA de estilo | no disponible | no disponible | no disponible | Hugging Face |
| Otros LoRA de estetica cinematografica en Civitai | LoRA de estilo | no disponible | no disponible | variable | Civitai |

No se dispone de datos cuantitativos de rendimiento para establecer una comparativa con alternativas de la misma categoria; la unica comparacion posible es de tamano de fichero, licencia y disponibilidad.

## Limitaciones y advertencias

- El texto en rotulos y carteles tiende a salir borroso, segun el propio autor.
- Los subtitulos en chino pueden contener caracteres erroneos; solo la linea en ingles se genera de forma fiable.
- Los pesos no son intercambiables entre checkpoints: la variante Krea 2 solo se ha probado con `darkbeast5C_K2T_bf16` y la de MOSS Image con `pornmasterMoss_mix_v2_bf16`.
- Las muestras publicadas se generaron con semillas y ajustes distintos en cada version, por lo que no constituyen una comparacion controlada.
- Licencia `mitnc-1.0` (declarada como `license: other`): es una licencia personalizada, no una licencia open source estandar. Antes de usar el modelo en produccion comercial hay que revisar el fichero LICENSE del repositorio, que no se ha podido verificar en esta ficha.
- Riesgo de alucinacion visual: el adaptador puede forzar la estetica solicitada sobre escenas que no encajan, y el autor recomienda explicitamente escenarios nocturnos y urbanos.
- El entrenamiento no esta documentado (dataset, numero de imagenes, pasos, rango del LoRA), lo que dificulta evaluar sesgos y cobertura.
- Uso muy limitado: 22 descargas y 1 like en el momento de redactar la ficha, sin validacion independiente de la comunidad.
- Las etiquetas de idioma zh/en describen el soporte de prompts, no una capacidad multilingue amplia del adaptador.
- El nombre de uno de los checkpoints de prueba sugiere contenido para adultos; conviene comprobar el contenido generado y las politicas de la plataforma antes de desplegarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-90s-Hong-Kong-Film-Still
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-90s-Hong-Kong-Film-Still/blob/main/LICENSE
- Descarga Krea 2: https://huggingface.co/Rupert-Griffin12/Naidan-90s-Hong-Kong-Film-Still/resolve/main/hkfilm90s_krea2--v3485561.safetensors
- Descarga MOSS Image: https://huggingface.co/Rupert-Griffin12/Naidan-90s-Hong-Kong-Film-Still/resolve/main/hkfilm90s_moss--v3486589.safetensors
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-90s-Hong-Kong-Film-Still/blob/main/SHA256SUMS.txt
- Vista lado a lado de los dos estilos: https://huggingface.co/Rupert-Griffin12/Naidan-90s-Hong-Kong-Film-Still/resolve/main/preview/01-film.jpg
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Portafolio (serie de estilo): https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/style
- Portafolio (cine y etalonaje): https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/style/style-cinema
- Estadisticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3062312
- Civitai (modelo): https://civitai.com/models/3062312
- Civitai (version Krea 2): https://civitai.com/models/3062312?modelVersionId=3485561
- Civitai (version MOSS Image): https://civitai.com/models/3062312?modelVersionId=3486589
- Obra relacionada de la misma serie: https://huggingface.co/Rupert-Griffin12/Naida
