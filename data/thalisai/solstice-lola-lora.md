# ThalisAI/solstice-lola-lora

## Resumen
Solstice Lola LoRA es un adaptador LoRA de bajo rango (rank 16, fp32) para el modelo de generacion de imagenes Solstice 62M, especializado en generar sprites pixel art de 32x32 del personaje Lola Bunny en distintas poses, vistas y vestimentas. Lo desarrolla ThalisAI (thalismind) y se distribuye bajo licencia Apache 2.0 en formato safetensors, con un unico archivo `lola.safetensors`.

El adaptador resuelve un problema acotado: fijar la identidad visual de un personaje concreto (cara, pelo y orejas) en el espacio latente de un modelo base de 62 millones de parametros, de modo que el usuario pueda cambiar vestuario y encuadre mediante prompt sin perder el reconocimiento del personaje. Se entreno sobre 266 sprites sinteticos de 32x32 generados localmente con Krea 2 Turbo y los LoRA de pixel art del mismo autor, sin usar fotogramas de pelicula, imagenes de internet ni LoRA de terceros.

Es relevante ahora porque demuestra un flujo completo de destilacion de personajes en modelos de imagen pequenos (62M) para pipelines de videojuegos y prototipado rapido, con control explicito de proporciones mediante palabras clave (`game proportions` y `film proportions`) y soporte directo en ComfyUI a traves de sus nodos de pixel art. El modelo base y el adaptador estan publicados en diciembre de 2026 (version d62-1211).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image Solstice 62M; rank 16, fp32 |
| Parametros totales | No disponible (el adaptador es rank 16; el modelo base tiene 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en fp32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 para los pesos; derechos del personaje segun la seccion "Sources and rights" |
| Formato de pesos | safetensors (`lola.safetensors`) |

## Arquitectura y entrenamiento
El adaptador es un LoRA de rango 16 en precision fp32 compatible unicamente con los pesos d62-1211 del modelo base Solstice 62M (variante Regular). El modelo base es un generador text-to-image de 62 millones de parametros con un codificador de texto restringido (gated) y un pipeline propio (`generate.py`, `model.py`, `config.json`, `configs/` y `pytorch/d62-1211/teacher.safetensors`).

El entrenamiento utilizo 304 sprites RGBA de 32x32 generados localmente con Krea 2 Turbo y los LoRA de pixel art del autor, a partir de prompts que nombran al personaje y describen el vestuario. Cada outfit se dibujo en ocho direcciones, como retrato de cabeza y hombros y como sprite de cuerpo completo en dos builds: tal cual y con una frase que pedia cabeza grande y cuerpo corto. Los renders con detalle mas fino que la rejilla del sprite se regeneraron. Se reservaron 38 sprites para validacion (cubriendo todas las direcciones, encuadres y vestuarios), quedando 266 sprites de entrenamiento. Las captions comienzan siempre con el nombre del personaje y los sprites de cuerpo completo anaden la palabra clave de proporcion. No se emplearon fotogramas de juego o pelicula, imagenes online, imagenes privadas ni LoRA de personajes de terceros.

## Capacidades
- Generacion text-to-image de sprites pixel art de 32x32 con el personaje Lola Bunny identificable por cara, pelo y orejas.
- Control de proporciones mediante palabras clave: `game proportions` (cabeza grande, cuerpo corto) y `film proportions` (figura esbelta de unas siete cabezas de altura).
- Cambio de vestuario por prompt, incluyendo outfits no vistos en entrenamiento (el ejemplo documentado es un abrigo rojo de invierno con botas marrones).
- Multiples vistas y encuadres: frontal, tres cuartos, lateral y trasera; cuerpo completo y retrato de cabeza y hombros.
- Direccion y pose variables segun semilla.
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No es un modelo de lenguaje: no soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues en el sentido conversacional.

## Casos de uso
- Prototipado de sprites para videojuegos: generar variantes de un personaje en ocho direcciones y dos encuadres para hojas de animacion preliminares, sustituyendo trabajo de pixel art manual en fases de preproduccion.
- Consistencia de personaje en un catalogo: producir un conjunto de sprites con identidad fija (cara y pelo) mientras se itera el vestuario por prompt, util para validar direcciones de arte antes de encargar arte final.
- Creacion de assets para game jams: obtener sprites 32x32 listos para motores 2D en minutos, con control de proporcion mediante `game proportions` o `film proportions` segun la perspectiva del juego.
- Generacion de retratos para dialogos o fichas de personaje: los retratos de cabeza y hombros son la parte mas solida segun el autor, adecuados para UI de conversacion o pantallas de seleccion.
- Pruebas de concepto de LoRA sobre modelos pequenos: sirve como referencia reproducible de entrenamiento de un adaptador de personaje con 266 sprites y validacion de 38, para equipos que quieran replicar el flujo con otros personajes.
- Automatizacion en ComfyUI: integrar el nodo LoRA de Pixel Art Nodes en un grafo que genere lotes de sprites con semillas y prompts variados para revision de arte.
- Evaluacion de deriva de adaptadores: usar el conjunto de 256 sprites ordinarios de held-out documentado por el autor para medir el impacto del LoRA en prompts ajenos al personaje (subida de loss del 4,0% sin el nombre).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (FID, CLIP score, MMLU u otros) en la informacion disponible. El autor reporta una metrica interna: sobre 256 sprites ordinarios de held-out, el LoRA incrementa la loss del modelo base en un 4,0% cuando el prompt no incluye el nombre del personaje. Tambien documenta cualitativamente que los retratos son la parte mas fuerte, que los outfits nuevos y acciones funcionan, y que las palabras clave de proporcion alteran menos al personaje que a un personaje humano porque ya tiene cabeza grande (`game proportions` la hace algo mas baja y ancha).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo base de 62M parametros y un adaptador rank 16 en fp32, la huella es muy reducida y cabe en GPU consumer.
- GPU recomendadas: no disponible; por tamano del modelo base, cualquier GPU consumer moderna es suficiente en teoria, aunque el autor no publica requisitos.
- Cabe en consumer GPU: si, por el tamano del modelo base (62M), si bien no se detallan modelos concretos.
- Opciones de despliegue: pipeline propio del repositorio base (`generate.py` con `--lora`), y ComfyUI mediante el nodo LoRA de Pixel Art Nodes. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de imagen).
- Latencia y throughput: no disponibles. El codificador de texto por defecto esta restringido (gated), lo que anade un paso de acceso previo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Solstice Lola LoRA | LoRA sobre text-to-image | rank 16 (base 62M) | No disponible | Sin benchmarks publicos; loss +4,0% en held-out sin nombre | Apache 2.0 (pesos) | Hugging Face, ComfyUI |
| Solstice 62M pixel art (base) | Text-to-image | 62M | No disponible | Sin benchmarks publicos; no dibuja el personaje sin el LoRA | No disponible en la informacion | Hugging Face |
| Krea 2 Pixel Art LoRAs | LoRA de pixel art | No disponible | No disponible | No disponible | No disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la informacion proporcionada; la comparativa se limita a tipo, disponibilidad y licencia conocidos.

## Limitaciones y advertencias
- El LoRA solo es compatible con los pesos d62-1211 del modelo base Solstice 62M (variante Regular); no funciona con otras versiones.
- Deriva en prompts ajenos al personaje: sobre 256 sprites ordinarios de held-out, la loss del modelo base sube un 4,0% sin el nombre; se observan pixeles sueltos junto a la segunda manzana en un prompt de prueba y cambios de pose en un caballero.
- Un prompt que describa una coneja marron con flequillo rubio y camiseta de baloncesto, sin nombrar al personaje, captura parcialmente la identidad.
- Las palabras clave de proporcion tienen menos efecto en este personaje que en personajes humanos, porque ya tiene cabeza grande.
- Visto desde atras, la parte posterior de la cabeza se dibuja como una forma crema plana.
- Los retratos no deben llevar palabra clave de proporcion (se entrenaron sin ella).
- La direccion y la pose varian segun la semilla, lo que reduce la reproducibilidad exacta entre ejecuciones.
- Riesgo legal sobre el personaje: los pesos son Apache 2.0, pero los derechos del personaje Lola Bunny se rigen por la seccion "Sources and rights" de la model card; no se detalla en la informacion disponible si el uso comercial del personaje esta permitido.
- El codificador de texto por defecto del modelo base esta restringido (gated), lo que condiciona el despliegue.
- No hay datos publicados de sesgos, idiomas soportados ni rendimiento cuantitativo.

## Enlaces
- Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-lola-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA de pixel art de Krea 2 usados en la generacion de datos: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Repositorio de nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
