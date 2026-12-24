# ThalisAI/solstice-pokemon-lora

## Resumen

Solstice Pokémon LoRA es un adaptador LoRA de bajo rango (rank 16) para el modelo de generación de imágenes Solstice 62M, desarrollado por ThalisAI (thalismind). Su propósito es incorporar doce identidades de personajes tipo Pokémon al modelo base para generar sprites de pixel art de 32×32 píxeles RGBA. El adaptador añade 2,41 millones de parámetros entrenables sobre un modelo base de 62 millones, y se activa mediante doce nombres concretos en el prompt: Pikachu, Bulbasaur, Charmander, Squirtle, Eevee, Gengar, Snorlax, Jigglypuff, Mewtwo, Charizard, Psyduck y Magikarp.

El LoRA fue entrenado sobre 348 sprites sintéticos de 32×32 generados localmente con Krea 2 Turbo y el LoRA de pixel art del mismo autor, sin usar sprites de videojuegos, capturas ni imágenes de terceros. Es relevante porque demuestra un flujo completo de personalización de un modelo de difusión pequeño (62M) mediante adaptadores de bajo coste, con cuantización en fp32 y bf16, integración en ComfyUI y despliegue en menos de 1,5 GB de VRAM. La versión publicada es d62-1211 (14 de diciembre de 2026) y solo es compatible con los pesos d62-1211 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión text-to-image Solstice 62M |
| Parametros totales | 2,41 M (adaptador); modelo base: 62 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image, no de lenguaje) |
| Tipos de cuantizacion | fp32 y bf16 (dos ficheros: `pokemon.safetensors` y `pokemon.bf16.safetensors`) |
| Idiomas soportados | no disponible (prompts en inglés según los ejemplos de la model card) |
| Licencia | Apache 2.0 para los pesos; derechos de los personajes sujetos a la sección "Sources and rights" |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con 2,41 millones de parámetros en fp32, con una variante equivalente en bf16 de la mitad de tamaño. Se aplica sobre el modelo base Solstice 62M (release d62-1211, variante Regular) y también funciona sobre las variantes Turbo, donde el efecto puede ser más intenso y conviene reducir la fuerza. El adaptador solo encaja con los pesos d62-1211.

Los datos de entrenamiento son 372 sprites RGBA de 32×32 generados localmente con Krea 2 Turbo y el LoRA de pixel art de ThalisAI, a partir únicamente de prompts de texto: 32 sprites por nombre (cuatro grupos de pose en ocho direcciones) y 20 para Magikarp. Se reservaron 24 sprites para validación (dos por nombre), dejando 348 sprites de entrenamiento. Cada caption comienza con el nombre y describe pose, encuadre y dirección visibles; el aspecto de la criatura se delega al nombre, sin trigger global. Los sprites se revisaron visualmente contra sus captions, y Magikarp se volvió a dibujar con prompts de vista lateral tras los primeros renders. No se usaron sprites de juegos, capturas, imágenes en línea, imágenes privadas ni LoRAs de personajes de terceros.

## Capacidades

- Generación de sprites de pixel art de 32×32 píxeles RGBA a partir de prompts de texto.
- Doce identidades de personaje activables por nombre: Pikachu, Bulbasaur, Charmander, Squirtle, Eevee, Gengar, Snorlax, Jigglypuff, Mewtwo, Charizard, Psyduck y Magikarp.
- Control de pose, encuadre y dirección mediante el texto del prompt (vistas frontal, tres cuartos, lateral y trasera).
- Poses entrenadas por personaje: de pie, primer plano de cabeza y dos poses adicionales según la criatura (Charizard volando y rugiendo, Snorlax durmiendo y sentado, Jigglypuff cantando y saltando).
- Añadidos pequeños no vistos en entrenamiento, como una bufanda roja en Eevee o un paraguas azul en Squirtle, que se dibujan sobre la criatura correcta.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un adaptador text-to-image.
- Los nombres fuera de los doce no están aprendidos y producen lo que el modelo base genere a partir de esa palabra.

## Casos de uso

- Generación de sprites para prototipos de videojuegos: el LoRA produce sprites de 32×32 con vistas frontal, tres cuartos, lateral y trasera, adecuados para hojas de sprites de personajes en un prototipo jugable sin trabajo de arte manual.
- Creación de assets para juegos indie en itch.io o Game Jams: con 348 sprites de entrenamiento y despliegue en menos de 1,5 GB de VRAM, un equipo pequeño puede generar variantes de pose y dirección de forma local sin depender de servicios en la nube.
- Personalización de prompts en pipelines de arte pixelado: el LoRA se integra en ComfyUI mediante el nodo LoRA de Pixel Art Nodes, lo que permite encadenarlo con otros nodos de postproceso o upscaling.
- Generación de iconos y avatares retro: los sprites de 32×32 con fondo transparente (RGBA) sirven como avatares de perfil, iconos de aplicaciones o elementos de interfaz con estética de 8/16 bits.
- Investigación sobre adaptadores de bajo rango en modelos de difusión pequeños: el caso permite estudiar cómo un LoRA de rango 16 con 2,41M de parámetros aprende doce identidades distintas y cuantificar el drift sobre prompts no activados (7,5% de aumento de loss en 256 sprites retenidos).
- Evaluación de drift y fidelidad de personajes: los sprites de validación y las pruebas con semillas fijas (seeds 0 y 1) permiten comparar el comportamiento del modelo base frente al LoRA y medir la degradación en prompts genéricos.
- Demostraciones educativas de entrenamiento sintético: el flujo completo (generación de datos con Krea 2 Turbo, revisión manual de captions, entrenamiento del LoRA y publicación en el LoRA Atlas) sirve como caso práctico reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una métrica interna: en 256 sprites ordinarios retenidos, el LoRA incrementa la loss del modelo base un 7,5% cuando no se usa ninguno de los doce nombres, frente a aproximadamente un 4,5%–5% en los LoRAs de personajes más pequeños del mismo autor.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,0 y 1,4 GB de GPU usando el text encoder Solstice Prism 60M (`--text-encoder prism-60m`); el text encoder por defecto es de acceso restringido (gated).
- GPU recomendadas: no disponible de forma explícita; por el rango de memoria (1,0–1,4 GB) cabe en cualquier GPU consumer moderna, incluidas GTX 1060 6 GB, RTX 3060, RTX 4090, así como A100 y H100.
- Cabe en GPU consumer: sí, con el text encoder Prism 60M.
- Opciones de despliegue: script `generate.py` del repositorio base Solstice 62M; ComfyUI mediante el nodo LoRA de Pixel Art Nodes; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Pokémon LoRA (este) | LoRA sobre difusión text-to-image | 2,41 M de adaptador; base 62 M | no aplica | Apache 2.0 (pesos) | Hugging Face, ComfyUI |
| LoRAs de personajes de Solstice 62M (mismo autor) | LoRA sobre el mismo modelo base | no disponible (menores que 2,41 M según la model card) | no aplica | Apache 2.0 | Hugging Face (colección de LoRAs) |
| Krea 2 Pixel Art LoRAs | LoRA de pixel art sobre Krea 2 Turbo | no disponible | no aplica | no disponible | Hugging Face |
| Solstice 62M (modelo base) | Difusión text-to-image | 62 M | no aplica | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; el entrenamiento usa datos sintéticos generados por IA, lo que puede introducir sesgos del generador Krea 2 Turbo.
- Riesgo de alucinación: no aplica en el sentido de texto, pero sí hay variabilidad por semilla; dirección y pose se siguen "la mayoría de las veces, no siempre".
- Limitaciones de contexto o idioma: el adaptador solo reconoce doce nombres; cualquier otro nombre de Pokémon no está aprendido y produce la salida genérica del modelo base. Los prompts de ejemplo están en inglés.
- Restricciones de licencia: los pesos son Apache 2.0, pero los derechos sobre los personajes Pokémon quedan sujetos a la sección "Sources and rights" de la model card; el uso comercial de personajes de terceros puede estar restringido por los titulares de las marcas.
- Drift en prompts no activados: el LoRA eleva la loss del modelo base un 7,5% en 256 sprites retenidos sin nombre; conviene descargar el LoRA cuando se quiera la salida exacta del modelo base.
- Compatibilidad: el LoRA solo encaja con los pesos d62-1211 del modelo base; en las variantes Turbo el efecto puede ser más fuerte y requiere bajar la fuerza.
- Fuerza recomendada: usar strength 1.0; a 0.5 varios personajes salen a medio formar (Snorlax oscuro, Mewtwo gris).
- Magikarp es el personaje más limitado: entrenado solo con vistas frontal y lateral y con menos sprites que el resto.
- El text encoder por defecto es de acceso restringido; hay que usar `--text-encoder prism-60m` para evitar la descarga gated.

## Enlaces

- Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-pokemon-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Colección de todos los LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=pokemon
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de ComfyUI para pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor en GitHub: https://github.com/thalismind
