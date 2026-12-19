# ThalisAI/solstice-gwen-stacy-lora

## Resumen

Solstice Gwen Stacy LoRA es un adaptador de bajo rango (LoRA) para generacion de imagenes text-to-image, desarrollado por ThalisAI sobre el modelo base Solstice 62M Pixel Art. Su proposito es especializar el modelo base en la generacion de sprites y retratos en pixel art de la personaje Gwen Stacy, con proporciones de videojuego o de pelicula segun se indique en el prompt. El adaptador se distribuye en formato safetensors y funciona tanto con el sampler Regular como con Turbo del modelo base.

El modelo resuelve un problema acotado: conseguir consistencia visual de un personaje concreto (atuendos, vistas, poses y retratos) dentro de un modelo de pixel art de 62 millones de parametros. Al ser un LoRA de rango y alpha 16 aplicado sobre capas de atencion y MLP, el coste de almacenamiento e inferencia adicional es minimo respecto al modelo base. Es relevante para desarrolladores que construyen pipelines de generacion de assets 2D para videojuegos o prototipado rapido, ya que permite invocar un personaje consistente con un simple prefijo en el prompt.

La ficha se basa exclusivamente en la informacion publicada en la model card y en los metadatos de Hugging Face; los datos no disponibles se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base Solstice 62M Pixel Art; rango y alpha 16, aplicado a capas de atencion y MLP |
| Parametros totales | No disponible (el adaptador se aplica sobre un modelo base de 62M de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se ofrecen pesos en fp32 y bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (solo sobre los pesos del adaptador) |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado a las capas de atencion y MLP del modelo base Solstice 62M Pixel Art. El entrenamiento se realizo sobre sprites sinteticos generados con Krea 2, incluyendo cuerpos completos y retratos, con un conjunto de validacion reservado (held-out). Se aplico un 50% de preservacion previa (prior preservation) para reducir el olvido de las capacidades del modelo base.

El checkpoint publicado corresponde al paso 500 de 2000. La perdida de validacion evoluciono de 0.1770 a 0.1240. Sobre 256 sprites ordinarios sin el nombre del personaje, la perdida cambio un +2.31% respecto al modelo base; la propia model card aclara que esta metrica mide deriva (drift) y no parecido (likeness). No se especifican otros detalles de entrenamiento como tasa de aprendizaje, optimizador o numero de imagenes del dataset.

## Capacidades

- Generacion de imagenes text-to-image en pixel art centradas en el personaje Gwen Stacy.
- Generacion de sprites de cuerpo completo y retratos de cabeza y hombros.
- Control de proporciones mediante palabras clave: `game proportions` (cabeza mas grande y cuerpo mas corto), `film proportions` (figura mas alta) o ninguna para retratos.
- Control de vistas y poses: vista frontal, vista lateral izquierda, vista de tres cuartos, de pie, cuerpo completo.
- Seis atuendos predefinidos descritos en la model card mediante cadenas de prompt especificas (traje de arana blanco y negro, cardigan naranja, blazer azul marino, chaqueta negra, chaqueta punk rosa, mono turquesa).
- Compatibilidad con los samplers Regular (normal) y Turbo del modelo base.
- Funciona con fuerza (strength) de LoRA de 1.0 como valor de partida.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni vision multimodal.

## Casos de uso

- Generacion de sprites de personaje para videojuegos 2D: el LoRA permite producir sprites de cuerpo completo en pixel art de Gwen Stacy con proporciones de juego (`game proportions`), adecuados para prototipado de personajes o assets de estilo retro.
- Creacion de retratos para dialogos o fichas de personaje: usando prompts sin proporciones y con `head-and-shoulders portrait`, se obtienen retratos consistentes en vistas de tres cuartos o frontales.
- Variacion de atuendos sobre una misma semilla: la model card propone cambiar de atuendo manteniendo la semilla (por ejemplo, pasar del traje de arana al cardigan naranja) para explorar variantes de vestuario de un mismo personaje.
- Prototipado rapido de assets para game jams: al ser un modelo de 62M de parametros, la inferencia es ligera y permite iterar rapidamente sobre prompts y semillas para explorar poses y vistas.
- Generacion de hojas de personaje (character sheets): combinando prompts de distintas vistas (frontal, lateral, tres cuartos) y atuendos se pueden construir hojas de referencia para artistas o pipelines de animacion.
- Integracion en ComfyUI: el LoRA se puede cargar mediante el nodo LoRA de Pixel Art Nodes dentro de un flujo de ComfyUI para generacion por lotes de sprites.
- Generacion por linea de comandos: usando `generate.py` del modelo base con el parametro `--lora`, se puede automatizar la generacion de imagenes en scripts o pipelines de CI para assets de prueba.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de validacion del entrenamiento (0.1770 a 0.1240) y el cambio de perdida del +2.31% sobre 256 sprites sin el nombre del personaje, que la model card describe como medida de deriva y no de parecido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo base de 62M de parametros, los requisitos son los del modelo base, que no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible (depende del modelo base Solstice 62M, cuyos requisitos no se especifican).
- Opciones de despliegue: nodo LoRA de Pixel Art Nodes para ComfyUI, o el script `generate.py` del modelo base con el parametro `--lora`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (LoRA de personaje sobre pixel art) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- El checkpoint publicado corresponde al paso 500 de 2000, por lo que es un adaptador parcialmente entrenado.
- La model card advierte de artefactos conocidos: las lineas de tela de arana pueden enredarse en el borde del encuadre y algunas vistas traseras aparecen giradas lateralmente.
- La metrica de deriva (+2.31% de cambio de perdida) mide deriva y no parecido; no garantiza fidelidad al personaje.
- Gwen Stacy es un personaje de Marvel: el repositorio no esta afiliado ni respaldado por Marvel, y la licencia Apache 2.0 sobre los pesos del adaptador no concede derechos sobre el personaje, el nombre ni la imagen subyacente.
- Las normas aplicables al uso comercial deben verificarse, especialmente por los derechos del personaje; las licencias de Krea 2 y del LoRA de pixel art aplican por separado a esas herramientas.
- El repositorio no incluye fotogramas de juegos, stills de peliculas ni otras imagenes fuente; todo el entrenamiento uso sprites sinteticos generados con Krea 2.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o de idioma, ni sobre el comportamiento del adaptador en prompts fuera del personaje (la model card incluye comparativas de control sin el nombre, pero no cuantifica el impacto).

## Enlaces

- Repositorio Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-gwen-stacy-lora
- Modelo base Solstice 62M Pixel Art: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=gwen-stacy
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes (ComfyUI): https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
