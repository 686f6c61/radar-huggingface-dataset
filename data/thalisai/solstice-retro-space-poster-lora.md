# ThalisAI/solstice-retro-space-poster-lora

## Resumen
Solstice Retro Space Poster LoRA es un adaptador de estilo de bajo rango (rank 4) desarrollado por ThalisAI (thalismind) para el modelo de generacion de imagenes Solstice 62M en su version pixel-art de 32x32 píxeles. Su funcion es transformar cualquier sprite generado por el modelo base en una escena de cartel retro de ciencia ficcion de los anos 50: cohetes cromados, planetas con anillos, ciudades con cupula y platillos volantes en paleta plana de verde azulado, naranja y crema que ocupa toda la ficha de 32x32.

El adaptador se activa anteponiendo el disparador `retro space poster` al caption, sin modificar el resto del prompt. Se publico la version d62-1224 el 27 de diciembre de 2026, con pesos de 0,63 millones de parametros (rank 4) y licencia Apache 2.0, lo que permite uso comercial sin restricciones. Es relevante porque demuestra que un LoRA de menos de un millon de parametros puede reestilizar de forma consistente un modelo de difusion extremadamente pequeno (62M de parametros), util para generacion de assets a baja resolucion en entornos con poca VRAM (1,0 a 1,4 GB con el codificador de texto Prism 60M).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base Solstice 62M pixel-art (text-to-image) |
| Parametros totales | 0,63 millones (rank 4) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica / no disponible |
| Tipos de cuantizacion | No disponible; se distribuyen pesos fp32 y una variante bf16 |
| Idiomas soportados | No disponibles (el prompt se redacta en ingles segun los ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`retro-space-poster.safetensors` en fp32 y `retro-space-poster.bf16.safetensors`) |

## Arquitectura y entrenamiento
El adaptador es un LoRA de rango 4 acoplado al modelo base ThalisAI/solstice-62m-pixel-art, modelo de generacion texto-a-imagen de 62 millones de parametros que produce sprites de 32x32 píxeles. La version d62-1224 (1.0) es compatible con los pesos d62-1224 del modelo base Regular y funciona tambien sobre los modelos Turbo, donde el efecto puede intensificarse y conviene reducir la fuerza del LoRA. Existe una version beta previa, d62-1211, en la carpeta `d62-1211/`, incompatible con los pesos 1.0.

Los datos de entrenamiento son los propios sprites del modelo base, redibujados por un modelo de imagen: para la version 1.0 se parte de todos los sprites del conjunto prior publico de d62-1224 (ThalisAI/solstice-prior-d62-1224-dataset) y se descartan a ojo las redibujaciones que pierden o alteran el sujeto. Cada sprite se amplia y se redibuja con Krea 2 usando el LoRA de pixel-art del mismo autor, en image-to-image con fuerza 0,9, con prompts que describen el caption sobre un cartel retro space-age de los anos 50. El archivo publicado corresponde al guardado del paso 3.000 sobre el conjunto previo, evaluado con hojas de semilla fija en fuerzas 0,5, 0,75 y 1,0.

## Capacidades
- Generacion de sprites de 32x32 píxeles con estilo de cartel retro de ciencia ficcion mediante el disparador `retro space poster`.
- Mantiene el sujeto centrado con su forma y colores originales, anadiendo un fondo tematico variable (cielos estrellados verde azulado, platillos volantes, cohetes, planetas con anillos, horizontes de desierto naranja).
- A partir de fuerza 0,75 la ficha es completamente opaca y la escena llena el tile, con un borde de cartel en color crema; deja de ser un sprite con fondo transparente.
- A fuerza 0,5 la mayoria de las fichas ya llenan con una escena mas clara; a 0,75 y 1,0 el resultado es muy similar, con mas planetas y platillos a 1,0.
- Los prompts sin el disparador quedan cerca del modelo base (sprites transparentes), aunque algunos sujetos pueden recibir un fondo de papel o marco.
- Compatible con ComfyUI mediante el nodo LoRA de Pixel Art Nodes (repositorio `thalismind/comfyui-pixel-art-nodes`).
- No dispone de tool calling, razonamiento multi-paso, vision ni capacidades conversacionales por tratarse de un adaptador de estilo de imagen.

## Casos de uso
- Generacion de assets para videojuegos retro: crear iconos o cartas de escena de 32x32 con ambientacion espacial para juegos de ciencia ficcion, aplicando el LoRA sobre captions ya existentes del modelo base.
- Creacion de fondos tematicos para avatares e iconos: a fuerza 0,75 o superior el tile es opaco y funciona como tarjeta de escena o icono con fondo completo.
- Prototipado rapido de arte conceptual en resolucion minima: generar variantes de carteles espaciales en segundos en GPU de consumo con solo 1,0 a 1,4 GB de VRAM usando el codificador Prism 60M.
- Integracion en pipelines de generacion por lotes en ComfyUI: cargar el LoRA en el nodo de Pixel Art Nodes y producir series de sprites retro a partir de captions masivos.
- Experimentacion didactica sobre LoRA: con 0,63M de parametros y rank 4, sirve como ejemplo reproducible de como un adaptador diminuto modifica el estilo de un modelo de 62M.
- Aplicaciones de diseno de tarjetas y packaging a baja resolucion: el borde de cartel crema y la paleta plana teal/naranja/crema permiten generar micro-ilustraciones con estetica de cartel de los anos 50.
- Investigacion sobre reestilizado de datasets sinteticos: el procedimiento de redibujado con image-to-image a fuerza 0,9 documentado en la model card puede replicarse para nuevas tematicas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks cuantitativos en la informacion disponible. La model card describe el comportamiento cualitativo observado en hojas de semilla fija (42 y 43) a fuerzas 0,5, 0,75 y 1,0: a 0,5 la mayoria de tiles ya llenan, a 0,75 llenan todos los sujetos, y 0,75 y 1,0 son visualmente muy parecidos.

## Requisitos de hardware
- VRAM: entre 1,0 y 1,4 GB de memoria de GPU con el codificador de texto `prism-60m` (Solstice Prism 60M), segun la model card.
- El codificador de texto por defecto esta gated y no se detalla su huella de memoria.
- Los pesos del LoRA son de 0,63M de parametros en fp32 (version bf16 con la mitad de tamano), por lo que el adaptador en si es despreciable frente al modelo base.
- Cabe con holgura en cualquier GPU de consumo; no se especifican modelos concretos (RTX 4090, A100, etc.) porque el requisito de VRAM es inferior a 2 GB.
- Opciones de despliegue: script `generate.py` del modelo base (argumentos `--lora` y `--lora-strength`, `--text-encoder prism-60m`) y nodo LoRA en ComfyUI (Pixel Art Nodes). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a diffusion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ThalisAI/solstice-retro-space-poster-lora (este) | LoRA de estilo sobre Solstice 62M | 0,63M (rank 4) | No aplica | Sin benchmarks; efecto cualitativo documentado | Apache 2.0 | Hugging Face |
| ThalisAI/solstice-62m-pixel-art (base) | Text-to-image 32x32 | 62M | No aplica | Sin benchmarks | No disponible en la informacion | Hugging Face |
| ThalisAI/Krea-2-Pixel-Art-LoRAs | LoRA de pixel-art para Krea 2 | No disponible | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| Version beta d62-1211 del mismo LoRA | LoRA de estilo | No disponible | No aplica | Version previa, incompatible con pesos 1.0 | Apache 2.0 | Carpeta `d62-1211/` del repo |

## Limitaciones y advertencias
- Solo funciona con los pesos d62-1224 (1.0) del modelo base; los archivos de `d62-1211/` corresponden a la beta y no son intercambiables.
- A partir de fuerza 0,75 el tile es completamente opaco: no produce sprites con fondo transparente, por lo que no sirve como recorte aislado.
- En los modelos Turbo el efecto puede ser mas fuerte de lo esperado; se recomienda bajar la fuerza.
- Los prompts sin el disparador pueden sufrir efectos colaterales menores (fondos o marcos en algunos sujetos como espada, calavera, rana o silla).
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion en la documentacion disponible; al tratarse de un LoRA de estilo de imagen, el riesgo es de composicion erronea de escenas, no de texto.
- El codificador de texto por defecto del modelo base esta gated; para evitar la descarga restringida hay que usar `--text-encoder prism-60m`.
- Los datos de entrenamiento se filtraron a ojo (descarte manual de redibujados que perdian el sujeto), por lo que puede haber sesgos de seleccion en la estetica resultante.
- Licencia Apache 2.0: sin restricciones de uso comercial conocidas, pero conviene revisar los terminos del modelo base y del dataset prior asociados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-retro-space-poster-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Dataset prior d62-1224: https://huggingface.co/datasets/ThalisAI/solstice-prior-d62-1224-dataset
- LoRA de pixel-art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Repositorio del autor: https://github.com/thalismind
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=retro-space-poster
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Listado de todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
