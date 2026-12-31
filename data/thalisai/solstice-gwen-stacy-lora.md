# ThalisAI/solstice-gwen-stacy-lora

## Resumen

Solstice Gwen Stacy LoRA es un adaptador de bajo rango (LoRA) para generacion de imagenes de pixel art que introduce al personaje Gwen Stacy en el modelo base ThalisAI/solstice-62m-pixel-art. Lo desarrolla ThalisAI y se publica bajo licencia Apache 2.0. El adaptador permite generar sprites y retratos de 32x32 pixeles del personaje con varias vestimentas y vistas (frontal, trasera, de juego, de pelicula y retrato).

El problema que resuelve es la personalizacion de un modelo de difusion pequeno (62 millones de parametros) para un personaje concreto sin necesidad de reentrenar el modelo completo: el LoRA pesa aproximadamente 0,1 GB y se aplica en inferencia sobre el modelo base. Es relevante porque demuestra que es viable especializar modelos de generacion de imagen de escala reducida con adaptadores ligeros que funcionan tanto con el modelo Regular (normal) como con la variante Turbo, y con distintos codificadores de texto (Prism 60M, Prism 140M y T5Gemma 2B).

La arquitectura subyacente es la del modelo base Solstice 62M, un modelo de difusion para pixel art; el adaptador se entrena sobre las capas de atencion y MLP a rango y alpha 16. La longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion Solstice 62M (text-to-image, pixel art) |
| Parametros totales | no disponible (peso del adaptador ~0,1 GB; modelo base 62M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 y bf16 (ficheros gwen-stacy.safetensors y gwen-stacy.bf16.safetensors) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango y alpha 16 aplicado sobre las capas de atencion y MLP del modelo base Solstice 62M. Se entrena con preservacion previa del 50% (sprites ordinarios generados por el modelo base 1.0 sin el nombre del personaje), optimizador AdamW con tasa de aprendizaje 2e-4 (100 pasos de calentamiento y luego constante), batch de 16 y aumento de datos por espejo horizontal. Se publica con el rango completo entrenado.

Los datos de entrenamiento son sprites sinteticos de Krea 2, de cuerpo completo y retratos, con aproximadamente una septima parte reservada para validacion. Cada pie de foto de entrenamiento se codifico con uno de tres codificadores de texto elegidos al azar: T5Gemma 2B para la mitad de las filas, Prism 60M para una cuarta parte y Prism 140M para la otra cuarta parte. El adaptador funciona con las variantes Regular y Turbo del modelo base y con los codificadores Prism 60M, Prism 140M y T5Gemma 2B.

## Capacidades

- Generacion de imagenes text-to-image de pixel art a 32x32 pixeles: sprites de cuerpo completo y retratos.
- Personalizacion de personaje con seis vestimentas distintas (traje de arana, cardigan naranja, blazer azul marino, chaqueta negra, chaqueta punk rosa y mono turquesa).
- Multiples vistas: frontal y trasera de juego, frontal y trasera de pelicula, y retrato en tres cuartos.
- Control de proporciones mediante prompts: `game proportions` (cabeza mas grande y cuerpo mas corto), `film proportions` (figura mas alta) o ninguna para retratos.
- Compatibilidad con el modelo base Regular y Turbo (20 pasos) y con tres codificadores de texto.
- Soporte de intensidad de LoRA (recomendado empezar en 1.0) y de semillas para reproducibilidad.
- No se dispone de informacion sobre tool calling, agentes, capacidades multilingues o modos de razonamiento, por lo que no se pueden confirmar.

## Casos de uso

- Generacion de sprites para videojuegos indie: el adaptador produce sprites de 32x32 de cuerpo completo en vistas frontal y trasera, listos para integrar en un atlas de sprites de un juego 2D.
- Creacion de retratos de personaje para interfaces y dialogos: genera retratos en tres cuartos de Gwen Stacy con control de vestimenta para menus o pantallas de conversacion.
- Prototipado rapido de diseno de personajes: permite explorar seis vestimentas diferentes con la misma semilla y comparar resultados sin reentrenar el modelo base.
- Produccion de assets retro para proyectos de pixel art: al ser modelos ligeros (62M de parametros y adaptador de 0,1 GB), se puede ejecutar en hardware modesto para generar lotes de sprites.
- Demostracion de personalizacion con LoRA en entornos educativos o de investigacion: sirve como ejemplo reproducible de entrenamiento de adaptadores con preservacion previa y codificadores de texto mixtos.
- Generacion de variantes de vestuario para merchandising o fan art: los prompts listados permiten cambiar la ropa manteniendo la identidad del personaje y las proporciones seleccionadas.
- Integracion en flujos de ComfyUI: mediante el nodo LoRA de Pixel Art Nodes se puede encadenar la generacion con otros nodos del pipeline de imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al tratarse de un modelo base de 62M de parametros mas un adaptador de ~0,1 GB, la huella es reducida y deberia caber en GPU de consumo, aunque no se aportan cifras concretas.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: es probable por el tamano del modelo (62M) y del adaptador, pero no se especifican modelos concretos.
- Opciones de despliegue: script `generate.py` del modelo base, nodo LoRA de Pixel Art Nodes para ComfyUI; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion).
- Latencia y throughput: no disponible; la model card indica que la variante Regular con T5Gemma 2B es mas lenta y que Turbo usa 20 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| Solstice Gwen Stacy LoRA (este) | adaptador sobre base 62M | pixel art 32x32 | apache-2.0 | Hugging Face |
| Solstice 62M pixel art (base) | 62M | pixel art 32x32 | no disponible en la informacion | Hugging Face |
| Solstice Prism 60M (codificador de texto) | 60M | no disponible | no disponible | Hugging Face |
| Solstice Prism 140M (codificador de texto) | 140M | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La model card advierte de que algunas vistas frontales dibujan una barra oscura sobre los ojos que parece gafas.
- La linea de telarana de la vista de balanceo se sale por el borde superior del encuadre.
- En prompts no relacionados con el personaje, el adaptador altera resultados: el traje de arana sin el nombre pasa de una figura oscura alada a un traje con capucha vacio sin cara; un caballero cambia el escudo por una espada levantada y una manzana pierde los destellos.
- El adaptador esta entrenado para un personaje concreto y proporciones de pixel art; no se garantiza su comportamiento fuera de ese dominio.
- No se especifican sesgos conocidos ni riesgo de alucinacion en la informacion disponible.
- La licencia es Apache 2.0, lo que permite uso comercial, pero el modelo base y el codificador T5Gemma 2B pueden tener condiciones propias (la model card indica que T5Gemma 2B es una descarga con acceso restringido).
- No hay datos sobre idiomas soportados ni sobre contexto, por lo que no se puede confirmar el comportamiento multilingue.
- El numero de descargas es 0 y el modelo es reciente (creado el 19 de diciembre de 2026), por lo que no hay validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-gwen-stacy-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=gwen-stacy
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes (ComfyUI): https://github.com/thalismind/comfyui-pixel-art-nodes
