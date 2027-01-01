# ThalisAI/solstice-aayla-secura-lora

## Resumen

Solstice Aayla Secura LoRA es un adaptador LoRA de bajo rango para el modelo de generacion de imagen a texto Solstice 62M Pixel Art, desarrollado por ThalisAI. Su proposito es incorporar al modelo base la capacidad de generar sprites pixel-art del personaje Aayla Secura (piel azul, dos head-tails largos y cinta marron en la cabeza) en un formato de 32x32 pixeles, tanto en cuerpo completo como en bustos y retratos.

El adaptador se entrena sobre el modelo base Solstice 62M Pixel Art (un difusor ligero de 62 millones de parametros) y funciona con los modos Regular y Turbo del modelo base, asi como con los codificadores de texto Prism 60M, Prism 140M y T5Gemma 2B. El LoRA final ocupa rango 4 y alpha 4 tras un proceso de reduccion desde rango 16, y se distribuye en formato safetensors (fp32 y bf16).

Su relevancia radica en que demuestra un flujo de personalizacion de personajes con control de deriva (drift) medido: el adaptador mantiene la fidelidad al personaje sin degradar la generacion de prompts no relacionados, con un incremento de perdida del +4.9% en sprites held-out sin nombre, por debajo del umbral del 5% que el autor considera aceptable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre modelo de difusion Solstice 62M Pixel Art |
| Parametros totales | no disponible (rango 4, alpha 4 tras reduccion desde rango 16, alpha 16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image; depende del codificador de texto) |
| Tipos de cuantizacion | fp32 y bf16 (dos ficheros safetensors) |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32 y bf16) |
| Modelo base | ThalisAI/solstice-62m-pixel-art |
| Pipeline | text-to-image |
| Tamano del repositorio | 0.0 GB (segun Hugging Face) |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado a las capas de atencion y MLP (bloques `all`) del modelo base Solstice 62M Pixel Art. Se entreno originalmente con rango 16 y alpha 16, y posteriormente se redujo a rango 4 y alpha 4 mediante el comando `reduce` del trainer de publicacion. El entrenamiento empleo captions sinteticos generados con Krea 2 (sprites de cuerpo completo, waist-up, busto y retrato), reservando aproximadamente una de cada diez imagenes para validacion.

La configuracion de entrenamiento incluyo preservacion previa del 50% (imagenes generadas por el propio modelo base a partir de los captions de entrenamiento sin el nombre del personaje), AdamW con tasa de aprendizaje 2e-4 (100 pasos de warmup y luego constante), batch 16 y mirroring activado. Cada caption de entrenamiento se codifico con uno de tres codificadores de texto elegidos al azar: T5Gemma 2B para la mitad de las filas, Prism 60M para una cuarta parte y Prism 140M para la otra cuarta parte. Se publico el checkpoint del paso 3.000 de una ejecucion de 5.000 pasos, seleccionado visualmente sobre hojas de semilla fija. La perdida de validacion paso de 0.1704 a 0.1050 (minimo de 0.1027 en el paso 4.750).

## Capacidades

- Generacion text-to-image de sprites pixel-art de Aayla Secura en formato 32x32.
- Control de proporciones mediante palabras clave: `game proportions` (cabeza mas grande y cuerpo mas corto) y `film proportions` (figura mas alta).
- Control de encuadre: `portrait`, `bust`, `waist-up` y `full body`.
- Generacion de multiples vistas: front, rear y bust, con semillas fijas reproducibles.
- Soporte de varios atuendos mediante prompt: brown outfit, brown tunic and trousers, blue bodysuit, cream robe, tan coat, light blue bodysuit, y generalizacion a atuendos no vistos como un impermeable amarillo.
- Compatibilidad con los modos Regular y Turbo del modelo base, y con los codificadores de texto Prism 60M, Prism 140M y T5Gemma 2B.
- Funciona con fuerza 1.0 y la palabra `Aayla` al inicio del prompt.
- No dispone de tool calling, capacidades de agente, vision de entrada ni modo de razonamiento (es un adaptador de generacion de imagen).

## Casos de uso

- Generacion de sprites para videojuegos retro: el adaptador produce sprites 32x32 coherentes del personaje en vistas front y rear, listos para integrarse en hojas de sprites de proyectos indie con estetica pixel-art.
- Creacion de retratos y bustos para dialogos: con `portrait` o `bust` y proporciones de juego o de pelicula, se generan avatares para cuadros de dialogo o fichas de personaje.
- Variantes de vestuario por coleccion: cambiando las palabras del prompt (brown outfit, cream robe, tan coat, etc.) se obtiene el mismo personaje en distintos atuendos sin reentrenar, util para uniformes o skins de temporada.
- Prototipado rapido de personajes en pipelines de preproduccion: al ejecutarse sobre el modelo base de 62M con el codificador Prism 60M, permite iterar localmente en una GPU de consumo para explorar disenos antes de encargar arte final.
- Pruebas de automatizacion en CI de assets: el script `generate.py` con semilla fija permite regenerar imagenes reproducibles en pipelines automatizados para validar cambios en prompts o pesos.
- Investigacion sobre preservacion previa y control de deriva: el adaptador documenta metricas de drift (+4.9% en sprites sin nombre) y sirve como caso de estudio reproducible para tecnicas de personalizacion de personajes con LoRA.
- Comparacion de codificadores de texto: al ser compatible con Prism 60M, Prism 140M y T5Gemma 2B, permite evaluar el impacto del codificador en la fidelidad del color de piel y del vestuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor proporciona metricas de entrenamiento y de deriva:

| Metrica | Valor |
|---|---|
| Checkpoint publicado | Paso 3.000 de una ejecucion de 5.000 pasos |
| Perdida de validacion | 0.1704 → 0.1050 (minimo 0.1027 en el paso 4.750) |
| Cambio de perdida en sprites held-out sin nombre (modelo base 1.0) | +4.9% (umbral aceptable: <5%) |
| Tamano del LoRA | rango 4, alpha 4 (entrenado a rango 16, alpha 16) |
| Tasa de aprendizaje y batch | 2e-4, batch 16 |
| Imagenes previas | 0.5 de cada batch |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Al tratarse de un LoRA de rango 4 sobre un modelo base de 62M de parametros, los requisitos vienen dominados por el modelo base y el codificador de texto, no por el adaptador.
- GPU recomendadas: no disponible. La model card no especifica GPU de referencia; el set de imagenes de ejemplo se genero con Turbo 20-step y el codificador Prism 60M.
- Compatibilidad con GPU de consumo: el modelo base de 62M parametros es de tamano reducido, pero la model card no da cifras de VRAM ni confirma ejecucion en GPU concretas (RTX 4090, etc.).
- Opciones de despliegue: nodo LoRA de Pixel Art Nodes para ComfyUI; script `generate.py` del checkout del modelo base; safetensors como formato de pesos.
- Latencia y throughput: no disponibles. La model card indica que el modo Regular con T5Gemma 2B es mas lento que el modo Turbo con Prism 60M, sin dar cifras.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. La comparativa se limita a las variantes del propio ecosistema Solstice:

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Solstice Aayla Secura LoRA (este) | LoRA sobre Solstice 62M | rango 4, alpha 4 | no aplica | fidelidad de personaje; drift +4.9% en prompts sin nombre | Apache 2.0 | Hugging Face |
| Solstice 62M Pixel Art (base) | Difusion text-to-image | 62M | no aplica | sin personaje Aayla; referencia de drift | Apache 2.0 | Hugging Face (enlazado) |
| Solstice Prism 60M (codificador) | Codificador de texto | 60M | no disponible | usado en el 25% de las filas de entrenamiento | no disponible | Hugging Face (enlazado) |
| Solstice Prism 140M (codificador) | Codificador de texto | 140M | no disponible | usado en el 25% de las filas de entrenamiento | no disponible | no disponible |
| T5Gemma 2B (codificador) | Codificador de texto | 2B | no disponible | usado en el 50% de las filas de entrenamiento; descarga gated | no disponible | no disponible |

## Limitaciones y advertencias

- Deriva del modelo base: el adaptador anade un +4.9% de perdida en sprites held-out sin nombre; en prompts no relacionados, el caballero de ejemplo pierde la pluma roja y la tela roja.
- Color de piel inconsistente: con el modelo Regular y el codificador Prism 60M, la piel de la protagonista a veces se vuelve gris o marron, sobre todo con la túnica crema. Turbo con Prism 60M y Regular con T5Gemma 2B mantuvieron la piel azul en las pruebas del autor.
- Fidelidad de personaje: el adaptador se entrena con aproximadamente 3.000 pasos seleccionados visualmente; no hay benchmark cuantitativo de similitud facial ni de exactitud de personaje.
- Proporciones de juego y pelicula: el autor indica que se parecen mucho entre si, por lo que el control fino de proporciones es limitado.
- Idioma: los prompts de ejemplo estan en ingles y no se declaran idiomas soportados; el rendimiento con prompts en castellano no esta documentado.
- Licencia: Apache 2.0 permitiria uso comercial, pero el uso de la imagen de un personaje con derechos de terceros (Aayla Secura, franquicia Star Wars) puede estar sujeto a restricciones adicionales ajenas a la licencia del modelo.
- Descarga gated del codificador T5Gemma 2B: el modo de maxima calidad requiere una descarga con control de acceso, lo que complica la reproducibilidad automatizada.
- Repositorio de 0.0 GB segun Hugging Face: el peso real del fichero safetensors no se refleja en la metadatos del repositorio, por lo que conviene verificar el tamano del fichero antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-aayla-secura-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=aayla-secura
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Fichero de prompts de la showcase: prompts.txt (referenciado en la model card)
- Fichero de configuracion de entrenamiento: train-config.json (referenciado en la model card)
