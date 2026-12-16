# ThalisAI/solstice-joker-lora

## Resumen

Solstice Joker LoRA es un adaptador LoRA de bajo rango (rank 16) para el modelo de generacion de imagenes Solstice 62M en su variante de pixel art, desarrollado por ThalisAI (thalismind). Su proposito es especializar el modelo base en la generacion de sprites pixel art de 32x32 del personaje The Joker de DC Comics, con su pelo verde, maquillaje facial blanco y traje morado, controlables mediante palabras clave de proporcion (`game proportions` y `film proportions`) y descripciones textuales de vestuario, pose y vista.

El adaptador se entrena sobre 169 sprites sinteticos (194 en total segun la seccion de entrenamiento) generados localmente con Krea 2 Turbo y los LoRA de pixel art del propio autor. Se distribuye en formato safetensors (fp32 y bf16) con licencia Apache 2.0 para los pesos, aunque los derechos del personaje quedan sujetos a la seccion "Sources and rights" de la model card.

Es relevante porque demuestra un flujo de trabajo completo de especializacion de personajes con LoRA sobre un modelo de difusion pequeno (62M parametros), con control fino de proporciones y vestuario mediante prompts estructurados, y con integracion directa en ComfyUI a traves del nodo LoRA de Pixel Art Nodes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image Solstice 62M |
| Parametros totales | No disponible (adaptador rank 16; modelo base 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image, no LLM) |
| Tipos de cuantizacion | fp32 y bf16 (archivos `joker.safetensors` y `joker.bf16.safetensors`) |
| Idiomas soportados | No disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 para los pesos; derechos del personaje sujetos a "Sources and rights" |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 que se acopla exclusivamente a los pesos de la version d62-1211 del modelo base Solstice 62M (variante Regular). Segun la model card, tambien funciona sobre las variantes Turbo, donde el efecto puede ser mas fuerte y conviene reducir la fuerza si se sobrepasa el efecto deseado. El archivo principal `joker.safetensors` esta en fp32, con el mismo formato que los LoRA propios del release, y se ofrece una version bf16 de la mitad de tamano.

El entrenamiento se realizo con 194 sprites RGBA de 32x32 generados localmente con Krea 2 Turbo y los LoRA de pixel art del autor, a partir de prompts que nombran al personaje y describen el vestuario. Cada outfit se dibujo en ocho variantes (la model card se corta en ese punto). Se documentan cuatro conjuntos de vestuario con vocabulario de caption especifico para cuerpo completo y para retrato: traje morado (el signature), camisa de satan morado, abrigo largo y camisa verde con tirantes. La innovacion tecnica destacable es el uso de palabras clave de proporcion (`game proportions` para cabeza grande y cuerpo corto; `film proportions` para figura esbelta y cabeza pequena) que se activan bajo demanda y se mantienen en ambos vestuarios.

## Capacidades

- Generacion text-to-image de sprites pixel art de 32x32 del personaje The Joker.
- Control de proporciones mediante las palabras clave `game proportions` y `film proportions` en sprites de cuerpo completo.
- Control de vestuario mediante vocabulario de caption especifico (cuatro outfits documentados; los outfits no listados tambien funcionan).
- Control de vistas y encuadre: frontal, tres cuartos, lateral y trasera, tanto en cuerpo completo como en retrato de cabeza y hombros.
- La palabra clave `The Joker` activa el personaje; sin ella, el modelo base sigue el vestuario pero no dibuja el personaje.
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Compatibilidad con el modelo base Solstice 62M en versiones Regular y Turbo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues documentadas (es un modelo de difusion, no un LLM).

## Casos de uso

- Generacion de sprites de personaje para videojuegos retro: el LoRA produce sprites de 32x32 con proporciones de juego (`game proportions`) listos para integrar en tilesets o animaciones de un juego 2D, con control de vista frontal, lateral o trasera.
- Creacion de retratos pixel art para fichas de personaje: los retratos de cabeza y hombros llenan el encuadre y se leen con claridad, utiles para avatares, dialogos o pantallas de seleccion.
- Prototipado rapido de variantes de vestuario: el vocabulario de caption permite generar al personaje con traje morado, camisa de satan, abrigo largo o camisa con tirantes sin reentrenar, acelerando la exploracion de disenos.
- Ilustracion de contenido fan o merchandising: al ser un personaje de DC Comics, el LoRA permite generar arte pixel art consistente para proyectos personales o editoriales, siempre que se respeten los derechos del personaje.
- Integracion en pipelines de ComfyUI: el nodo LoRA de Pixel Art Nodes permite encadenar el adaptador con el modelo base y otros nodos de postprocesado dentro de un flujo de trabajo automatizado de generacion de sprites.
- Generacion de conjuntos de datos sinteticos: el propio flujo de entrenamiento del autor (generar sprites con Krea 2 Turbo y un LoRA de pixel art) puede reproducirse para crear datasets de personajes con proporciones y vestuarios controlados.
- Pruebas de investigacion sobre LoRA de bajo rango: al ser un adaptador rank 16 sobre un modelo de 62M, es un caso de estudio compacto para analizar el efecto de la fuerza del LoRA (1.0 recomendado; a media fuerza a veces se pierde el maquillaje blanco) y el drift en prompts no relacionados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye una medida cualitativa de drift: en 256 sprites ordinarios no vistos, el LoRA incrementa la loss del modelo base en un 3.91% sin el nombre del personaje en el prompt.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1.0 y 1.4 GB de memoria GPU si se usa el text encoder `prism-60m` (Solstice Prism 60M) en lugar del text encoder por defecto, que esta gated.
- GPU recomendadas: no disponible; por el rango de VRAM (1.0-1.4 GB) cabe en practicamente cualquier GPU consumer moderna.
- Cabe en GPU consumer: si, con el text encoder `prism-60m`; el requisito exacto con el text encoder gated no esta documentado.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M; ComfyUI mediante el nodo LoRA de Pixel Art Nodes; el modelo base se distribuye en formato PyTorch (`pytorch/d62-1211/teacher.safetensors`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Joker LoRA (este) | LoRA rank 16 sobre base 62M | No aplica (text-to-image) | Drift del 3.91% en 256 sprites no vistos | Apache 2.0 (pesos) | Hugging Face, ComfyUI |
| Solstice 62M base | 62M | No aplica | Modelo base sin especializacion de personaje | No disponible en la informacion | Hugging Face |
| Krea 2 Turbo + Pixel Art LoRAs | No disponible | No aplica | Usado para generar los datos de entrenamiento | No disponible en la informacion | Hugging Face |
| Solstice Prism 60M (text encoder) | 60M | No aplica | Text encoder alternativo al gated | No disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card.
- Riesgo de alucinacion: propio de modelos de difusion; la model card documenta drift en prompts no relacionados (la loss del modelo base sube un 3.91% en 256 sprites no vistos sin el nombre del personaje). En prompts sin `The Joker`, el vestuario descrito sin el nombre puede adquirir pelo verde, y un caballero gana capa roja y ribete dorado.
- Limitaciones de contexto o idioma: los prompts de ejemplo estan en ingles; no se documenta soporte multilingue. El LoRA solo encaja con los pesos d62-1211 del modelo base.
- Restricciones de licencia: los pesos son Apache 2.0, pero el personaje The Joker es propiedad de DC Comics; la model card remite a la seccion "Sources and rights" para los derechos del personaje. El uso comercial del personaje puede estar restringido.
- Caveats para produccion: a fuerza 0.5 a veces se pierde el maquillaje facial blanco; se recomienda fuerza 1.0. En las variantes Turbo el efecto puede ser mas fuerte y conviene bajar la fuerza. La direccion y la pose varian segun la semilla. El text encoder por defecto esta gated; para evitarlo hay que usar `--text-encoder prism-60m`.
- El repositorio tiene un tamano de 0.0 GB y 0 descargas en el momento de la consulta, lo que sugiere un lanzamiento muy reciente.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-joker-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Repositorio del autor: https://github.com/thalismind
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Licencia Apache 2.0: https://huggingface.co/ThalisAI/solstice-joker-lora/blob/main/LICENSE
