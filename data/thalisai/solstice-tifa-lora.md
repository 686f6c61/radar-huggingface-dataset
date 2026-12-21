# ThalisAI/solstice-tifa-lora

## Resumen

Solstice Tifa LoRA es un adaptador LoRA de bajo rango para el modelo de generacion de imagenes Solstice 62M, especializado en generar sprites de pixel art de 32×32 del personaje Tifa Lockhart (Final Fantasy VII). Lo desarrolla ThalisAI (thalismind) y se distribuye bajo licencia Apache 2.0 en formato safetensors. El adaptador fija la identidad del personaje (rostro, pelo oscuro largo, ojos) y delega la ropa, la pose y el encuadre al prompt de texto.

Tecnicamente es un LoRA de rango 16 en fp32 (con variante bf16 de la mitad de tamano) entrenado sobre 252 sprites sinteticos de 32×32 RGBA generados con Krea 2 Turbo y los LoRA de pixel art del mismo autor. El adaptador solo es compatible con los pesos d62-1211 del modelo base Solstice 62M, tanto en la variante Regular como en las Turbo (donde el efecto puede ser mas intenso y conviene bajar la fuerza).

Su relevancia es acotada pero concreta: demuestra un flujo completo de personalizacion de un modelo de difusion pequeno (62M de parametros) para pixel art de personajes, con control de proporciones mediante palabras clave (`game proportions` / `film proportions`) y soporte en ComfyUI a traves del nodo LoRA de Pixel Art Nodes. El repo pesa 0.0 GB segun Hugging Face y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image Solstice 62M |
| Parametros totales | No disponible (el modelo base tiene 62M; el LoRA es rango 16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | fp32 (archivo principal) y bf16 (variante `tifa.bf16.safetensors`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (pesos); ver seccion de derechos del personaje en la model card |
| Formato de pesos | safetensors (`tifa.safetensors`, `tifa.bf16.safetensors`) |
| Modelo base | ThalisAI/solstice-62m-pixel-art (release d62-1211) |
| Version | d62-1211 (2026-12-14) |
| Resolucion de salida | 32×32 sprites RGBA |
| Fuerza recomendada | 1.0 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 que se aplica sobre los pesos del modelo base Solstice 62M (release d62-1211). La model card indica que el LoRA "solo encaja con los pesos d62-1211", por lo que no es portable a otras versiones del modelo base. El formato de archivo coincide con el de los LoRA propios del release.

El entrenamiento se realizo sobre 252 sprites sinteticos de 32×32 RGBA generados localmente con Krea 2 Turbo text-to-image y los LoRA de pixel art del autor (ThalisAI/Krea-2-Pixel-Art-LoRAs), a partir de prompts que nombran al personaje y describen la ropa. Cada outfit se dibujo en ocho direcciones. Los outfits incluidos en el entrenamiento son: camiseta blanca corta con tirantes negros, minifalda, guantes y botas rojas; chaleco negro con cremallera, shorts y media falda; vestido azul-violeta oscuro; sombrero vaquero con chaleco y falda de cuero marron; vestido qipao negro sin mangas; y bikini blanco con pareo azul. La model card indica que el LoRA aprendio el rostro y el pelo del personaje y toma la ropa del prompt, de modo que outfits nuevos tambien funcionan.

No se documentan detalles de hiperparametros, numero de pasos, learning rate ni funcion de perdida en la informacion disponible.

## Capacidades

- Generacion de sprites de pixel art de 32×32 de Tifa Lockhart a partir de prompts de texto.
- Control de proporciones mediante palabras clave: `game proportions` (cabeza grande, cuerpo corto, estilo sprite clasico) y `film proportions` (figura esbelta de unas siete cabezas, rostro de pocos pixeles).
- Encuadres soportados: cuerpo completo y retratos de cabeza y hombros; vistas frontal, tres cuartos, lateral y trasera.
- Transferencia de ropa desde el prompt: el LoRA mantiene identidad (rostro y pelo) y aplica el vestuario descrito, incluidos outfits no vistos en entrenamiento.
- Acciones y poses descritas en texto (por ejemplo, caminar), aunque la direccion y la pose varian segun la semilla.
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un adaptador de generacion de imagen.

## Casos de uso

- Generacion de sprites para videojuegos 2D: el LoRA produce sprites de 32×32 de un personaje concreto en varias vistas y encuadres, listos para integrarse en hojas de sprites de un juego retro o pixel art.
- Prototipado rapido de personajes: permite iterar sobre vestuario y pose cambiando solo el prompt, manteniendo la identidad del personaje fijada por el LoRA, lo que acelera la exploracion de disenos.
- Creacion de assets para mods y fan games: al fijar el rostro y el pelo de Tifa, se pueden generar variantes de ropa (por ejemplo, abrigo verde de invierno y bufanda roja) sin reentrenar.
- Control de estilo de proporciones: la eleccion entre `game proportions` y `film proportions` permite generar el mismo personaje en estilo sprite clasico o en estilo mas realista, util para comparar estilos en un mismo proyecto.
- Flujos de trabajo en ComfyUI: el adaptador se carga con el nodo LoRA de Pixel Art Nodes, lo que permite encadenarlo con otros nodos de postproceso o con el modelo base en un pipeline de generacion por lotes.
- Investigacion sobre personalizacion de modelos pequenos: sirve como caso de estudio de un LoRA de rango 16 entrenado con datos sinteticos sobre un modelo de difusion de 62M, con medicion del drift (3.8% de aumento de loss en 256 sprites ordinarios sin el nombre del personaje).
- Generacion de retratos de personaje: la model card senala que los retratos de cabeza y hombros son la parte mas solida del adaptador, utiles para avatares o iconos de 32×32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una medida cualitativa de drift: en 256 sprites ordinarios mantenidos fuera del entrenamiento, el LoRA incrementa la loss del modelo base un 3.8% cuando el prompt no incluye el nombre del personaje.

## Requisitos de hardware

- VRAM estimada: entre 1.0 y 1.4 GB de GPU si se usa el text encoder alternativo `prism-60m` (Solstice Prism 60M), segun la model card.
- El text encoder por defecto esta restringido (gated) y requiere descarga autenticada; el autor recomienda `--text-encoder prism-60m` para evitar esa descarga y reducir el consumo de memoria.
- GPU recomendadas: no se especifican modelos concretos. Por el consumo indicado (1.0-1.4 GB), cabe en GPU de consumo como RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base; integracion en ComfyUI via Pixel Art Nodes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la informacion de la busqueda. Como referencia estructural, el propio autor publica otros LoRA para el mismo modelo base (listados en Hugging Face bajo `base_model:adapter:ThalisAI/solstice-62m-pixel-art`), pero no se incluyen sus especificaciones.

## Limitaciones y advertencias

- El LoRA solo es compatible con los pesos d62-1211 del modelo base Solstice 62M; no funciona con otras versiones.
- En las variantes Turbo del modelo base el efecto del LoRA puede ser mas intenso; la model card recomienda reducir la fuerza si se sobrepasa.
- Drift medido: en 256 sprites ordinarios fuera del entrenamiento, el LoRA aumenta la loss del modelo base un 3.8% cuando el prompt no incluye el nombre del personaje.
- En prompts sin `Tifa Lockhart`, el LoRA puede generar figuras genericas proximas al personaje (mujer de pelo oscuro, artista marcial) y aparecen pixeles sueltos junto a algunos objetos (se menciona una manzana).
- La direccion y la pose varian segun la semilla, incluso con el mismo prompt.
- En retratos no se debe usar la palabra clave de proporciones: los retratos se entrenaron sin ella.
- La licencia Apache 2.0 cubre los pesos, pero la model card remite a la seccion "Sources and rights" para los derechos del personaje Tifa Lockhart; conviene revisarla antes de uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0.0 GB, lo que sugiere una publicacion muy reciente o sin traccion.
- El text encoder por defecto esta restringido (gated), lo que anade un paso de autenticacion al despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-tifa-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder alternativo (Solstice Prism 60M): https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=tifa
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Listado de todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
