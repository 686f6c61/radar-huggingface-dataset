# ThalisAI/solstice-minthara-lora

## Resumen

Solstice Minthara LoRA es un adaptador LoRA para generacion de pixel art de 32×32 pixeles que reproduce a Minthara, personaje de *Baldur's Gate 3*, sobre el modelo base ThalisAI/solstice-62m-pixel-art (62 millones de parametros). Lo publica ThalisAI el 20 de diciembre de 2026 con licencia Apache 2.0 y formato safetensors, en variantes fp32 y bf16.

El adaptador esta entrenado para generar sprites y retratos coherentes del personaje con seis conjuntos de ropa distintos (armadura morada, tunica de campamento, armadura plateada con capa azul, abrigo de montar verde, vestido ciruela y corsé negro) y funciona tanto en el modo Regular como en el modo Turbo del modelo base. Se activa escribiendo `Minthara` al inicio del prompt y una fuerza recomendada de 0.75.

Es relevante porque demuestra un flujo completo de personalizacion de personajes sobre un modelo de difusion pequeno (62M) orientado a pixel art: el adaptador ocupa un unico archivo safetensors, se integra mediante un nodo de LoRA en ComfyUI o por linea de comandos con `generate.py`, y esta entrenado sobre datos sinteticos generados con Krea 2, sin imagenes del juego original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion text-to-image de 62M; el adaptador cubre capas de atencion y MLP, incluidos los dos bloques de pixeles de 32×32 (`all+pix`) |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 62M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de generacion de imagen, no de texto) |
| Tipos de cuantizacion | No disponible; se publican pesos fp32 (`minthara.safetensors`) y bf16 (`minthara.bf16.safetensors`) |
| Idiomas soportados | No disponible (las instrucciones se dan en ingles) |
| Licencia | Apache 2.0 para los pesos del adaptador |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Es un LoRA de rango 16 y alpha 16 que se acopla a las capas de atencion y MLP del modelo base Solstice 62M, incluyendo los dos bloques de pixeles de 32×32 (`all+pix`). El entrenamiento utiliza sprites sinteticos de Krea 2, incluyendo el LoRA de pixel art y adaptadores comunitarios de personajes para Krea 2, con un conjunto de validacion reservado y un 50% de prior preservation para reducir el olvido de las capacidades generales del modelo base.

El checkpoint publicado corresponde al paso 5.000 de 10.000. A fuerza 0.75, la perdida sobre 256 sprites ordinarios sin el nombre del personaje aumento un +5.03% respecto al modelo base, una medida de deriva que, segun el autor, no cuantifica el parecido con el personaje. No se han publicado datos sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de pixel art a 32×32 pixeles con coherencia de personaje bajo el nombre `Minthara`.
- Generacion de sprites de cuerpo completo y de retratos (bustos), con vistas frontal, de perfil y en poses como saludar.
- Control de proporciones mediante instrucciones como `game proportions` (cabeza mayor y cuerpo mas corto) y `film proportions` (figura mas alta).
- Seis conjuntos de ropa con prompts especificos, tanto para cuerpo completo como para retrato.
- Funciona con los modos Regular y Turbo del modelo base, a partir de fuerza 0.75.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni vision/audio: es un adaptador puramente generativo de imagen.
- Capacidades multilingues: no disponibles; los prompts de la model card estan en ingles.

## Casos de uso

- Proyectos de videojuego independiente en 2D: generar sprites y retratos de Minthara con distintos atuendos para integrarlos en fichas de personaje o prototipos jugables, aprovechando la coherencia de color (pelo blanco, armadura morada) entre semillas.
- Creacion de mods y contenido derivado para RPG con estetica retro: los sprites de 32×32 encajan en sistemas de tiles de resolucion nativa y no requieren reescalado.
- Generacion de avatares y retratos para foros, perfiles o packaging de contenido de rol: el modo retrato produce bustos con vistas frontales y de perfil.
- Prototipado rapido de lineas de merchandising o arte promocional de baja resolucion: la salida de 32×32 sirve como base para posteriores ampliaciones con pixel-art upscalers o para impresion en tela.
- Demostraciones y pruebas de integracion de LoRA en pipelines de ComfyUI: el nodo de LoRA de Pixel Art Nodes permite evaluar el flujo de adaptadores sobre modelos pequenos sin salir de la interfaz.
- Investigacion sobre entrenamiento de LoRA con datos sinteticos y prior preservation: el repositorio publica `train-config.json` y un conjunto de validacion reservado, lo que permite replicar o comparar el efecto de la deriva medida (+5.03% de perdida).
- Generacion de hojas de personaje con varias expresiones y poses para guiones de comic o storyboards en pixel art: la misma semilla con prompts de vista y pose distintos produce variaciones controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la deriva de perdida del +5.03% sobre 256 sprites ordinarios sin el nombre del personaje a fuerza 0.75, respecto al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; al tratarse de un adaptador sobre un modelo base de 62M, el requisito viene determinado por el modelo base. El adaptador se publica en fp32 (peso completo) y bf16 (la mitad).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: si, segun el perfil de memoria del modelo base de 62M, aunque no se detallan cifras concretas.
- Opciones de despliegue: `generate.py` del checkout del modelo base, y el nodo de LoRA de Pixel Art Nodes en ComfyUI (repositorio github.com/thalismind/comfyui-pixel-art-nodes).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables dentro de la misma categoria (LoRA de personaje sobre modelos de pixel art de 62M).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; la model card menciona que un prompt de armadura sin nombre puede heredar el tono de piel de Minthara.
- Riesgo de alucinacion: propio de modelos de difusion; la card advierte de que un perfil puede girarse hacia el espectador y de que pedir un saludo puede hacer que se levanten los dos brazos.
- La variabilidad entre semillas es mayor en los detalles de la cara: el pelo blanco y la armadura morada se mantienen estables, pero la semejanza facial completa no esta garantizada.
- Limitaciones de contexto o idioma: los prompts deben escribirse en ingles y el adaptador esta triggerizado con el nombre `Minthara`.
- Restricciones de licencia: la Apache 2.0 cubre solo los pesos del adaptador y no otorga derechos sobre el personaje, el nombre ni el parecido de Minthara, propiedad de Larian Studios y Wizards of the Coast. El repositorio no esta afiliado ni avalado por ellos.
- Uso comercial: requiere revisar las normas aplicables al personaje; ademas, las licencias de Krea 2 y del LoRA de pixel art se aplican por separado a esas herramientas.
- Entrenamiento parcial: el checkpoint publicado es el paso 5.000 de 10.000, con deriva medida del +5.03% sobre sprites ordinarios.
- No contiene imagenes del juego original; todas las imagenes de entrenamiento fueron sinteticas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-minthara-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas de Solstice: https://thalismind.github.io/solstice-lora-atlas/#lora=minthara
- Embedding Atlas de Solstice: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de pixel art para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRAs de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
