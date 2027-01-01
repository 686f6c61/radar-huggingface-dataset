# ThalisAI/solstice-pokemon-lora

## Resumen

Solstice Pokémon LoRA es un adaptador LoRA de bajo rango para generación de imágenes de texto (text-to-image) creado por ThalisAI sobre el modelo base Solstice 62M, un modelo de difusión de 62 millones de parámetros especializado en pixel art. Su función concreta es la de incorporar doce personajes de la saga Pokémon —Pikachu, Bulbasaur, Charmander, Squirtle, Eevee, Gengar, Snorlax, Jigglypuff, Mewtwo, Charizard, Psyduck y Magikarp— como disparadores por nombre en el prompt, produciendo sprites de 32×32 píxeles en lugar de una generación genérica.

El adaptador se ha entrenado con sprites sintéticos y permite controlar la pose, el encuadre (retrato, busto, cintura, cuerpo entero) y la vista (frontal posterior, vista de juego o de película) mediante texto, además de añadir accesorios como bufandas, sombreros, gafas o capas. Su relevancia ahora radica en que demuestra que un LoRA muy ligero (el repositorio completo ocupa 0,1 GB) puede especializar de forma fiable un modelo generativo pequeño, abriendo la puerta a pipelines de arte pixelado para desarrollo de videojuegos con requisitos de hardware muy modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adapter de bajo rango) sobre el modelo base de difusión Solstice 62M |
| Parametros totales | No disponible (el repo ocupa 0,1 GB; parámetros del adaptador no detallados) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo text-to-image) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (las instrucciones del prompt son en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | ThalisAI/solstice-62m-pixel-art |
| Pipeline | text-to-image |
| Resolucion de salida | 32×32 píxeles |
| Disparadores | 12 nombres de personaje Pokémon |

## Arquitectura y entrenamiento

El componente publicado es un adaptador LoRA, no un modelo completo: se acopla al modelo de difusión base Solstice 62M, que genera imágenes pixel art a partir de texto. El LoRA añade representaciones específicas de los doce personajes entrenando un subconjunto de matrices de bajo rango, sin modificar los pesos originales del modelo base. La generación se apoya en un codificador de texto que puede ser Prism 60M (configuración Turbo de 20 pasos) o T5Gemma 2B en el llamado Regular model, que ofrece mayor fidelidad en color y forma.

El entrenamiento se realizó sobre sprites sintéticos de los doce personajes, lo que reduce costes de anotación y permite cubrir múltiples poses, encuadres y accesorios. La model card indica que el adaptador funciona a fuerza 1.0 y documenta cuadrículas de muestra de 12 accesorios por personaje en cinco vistas (frontal de juego, trasera de juego, frontal de película, trasera de película y busto), con semillas fijas 0 y 1. No se han publicado detalles sobre el número de pasos de entrenamiento, rango del LoRA, learning rate ni composición exacta del dataset.

## Capacidades

- Generación de sprites pixel art de 32×32 de doce personajes Pokémon mediante su nombre como disparador en el prompt.
- Control del encuadre con palabras como `portrait`, `bust`, `waist-up` y `full body`.
- Control de la vista y orientación (frontal, posterior, de juego, de película, lateral) mediante texto.
- Incorporación de accesorios por prompt (bufandas, gorras, gafas, sombreros, capas, armaduras, lazos, etc.).
- Combinación de varios personajes en una misma imagen (hasta tres por figura en los ejemplos).
- Generación reproducible con semillas fijas.
- Compatible con dos codificadores de texto distintos (Prism 60M en modo Turbo de 20 pasos y T5Gemma 2B en el Regular model).
- No dispone de tool calling, agentes, razonamiento multietapa, visión ni audio: es un modelo text-to-image puro.

## Casos de uso

- **Prototipado de videojuegos retro**: generar sprites de 32×32 de personajes concretos para validar estética y escala antes de producir arte final, gracias a los disparadores por nombre y al control de encuadre.
- **Creación de hojas de personaje (character sheets)**: producir al mismo personaje en vistas frontal y posterior o en formato busto para fichas de diseño o documentación interna de un proyecto.
- **Variantes con accesorios (customización estética)**: generar al personaje con bufanda, gafas o sombrero para explorar cosméticos o variantes de vestuario sin modelar desde cero.
- **Arte para prototipos de UI y documentación**: ilustrar guías o wikis internas con sprites coherentes a 32×32 aprovechando la resolución nativa y la paleta pixel art.
- **Generación de assets para mods o demos no comerciales**: producir rápidamente recursos visuales para prototipos personales, con licencia Apache 2.0 para el adaptador.
- **Investigación sobre LoRAs ligeros**: servir como caso de estudio sobre cómo un adaptador de 0,1 GB puede especializar un modelo de difusión de 62M con entrenamiento sintético.
- **Exploración de prompts y embeddings**: el autor ofrece un LoRA Atlas y un Embedding Atlas en web pública para inspeccionar las representaciones entrenadas y comparar prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente cuadrículas cualitativas de ejemplo (showcase con 12 accesorios por personaje) y observaciones sobre fallos conocidos, sin métricas numéricas como FID, CLIP score u otras.

## Requisitos de hardware

- **VRAM estimada**: no disponible explícitamente; al tratarse de un LoRA sobre un modelo base de 62M de parámetros, la inferencia es muy ligera (rango típico de pocos GB en GPU consumer, pero sin dato oficial).
- **GPU recomendadas**: no disponible; por tamaño del modelo base, cualquier GPU consumer moderna (por ejemplo RTX 30xx/40xx) debería ejecutarlo.
- **Cabe en GPU consumer**: sí, previsiblemente en cualquier GPU con unos pocos GB de VRAM, dado el tamaño del modelo base (62M) y del adaptador (repo de 0,1 GB). Sin cifras oficiales.
- **Opciones de despliegue**: no se detallan en la información; el formato safetensors y el pipeline text-to-image sugieren compatibilidad con librerías de difusión estándar, pero no se confirman herramientas concretas (vLLM, llama.cpp, Ollama, TGI no aplican a un modelo de difusión de esta naturaleza).
- **Latencia y throughput**: no disponible. La model card menciona que Turbo usa Prism 60M con 20 pasos de muestreo, y el Regular model usa T5Gemma 2B.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThalisAI/solstice-pokemon-lora | LoRA sobre difusión | No disponible (repo 0,1 GB) | 32×32 | Apache 2.0 | Hugging Face |
| ThalisAI/solstice-62m-pixel-art | Difusión pixel art | 62M | No disponible | No disponible en esta ficha | Hugging Face (modelo base) |
| Otros LoRA de personajes | LoRA | No disponible | Variable | Variable | No disponible |

No se dispone de datos de benchmarks ni de parámetros de alternativas comparables en la información proporcionada; la comparativa se limita al modelo base publicado por el mismo autor.

## Limitaciones y advertencias

- **Magikarp** sale como un monstruo rojo redondeado en vistas frontales con Prism 60M; solo funciona razonablemente en vista lateral, o bien usando el Regular model con T5Gemma 2B.
- **Bulbasaur** tiende a tonos verdiazules (teal) en lugar de su color canónico.
- **Los accesorios pueden teñir el cuerpo**: un lazo rojo vuelve rojo a Jigglypuff, un sombrero de copa negro vuelve negro a Gengar y una corona vuelve dorado a Magikarp; el Regular model con T5Gemma 2B conserva mejor los colores del cuerpo.
- **Idioma**: las instrucciones de la model card están en inglés y no se documentan capacidades multilingües; los prompts deberían escribirse en inglés.
- **Fidelidad limitada a 32×32**: es un formato pixel art, no adecuado para ilustraciones de alta resolución.
- **Dataset sintético**: el entrenamiento con sprites sintéticos puede producir artefactos y estilos alejados del canon oficial.
- **Riesgo de alucinación**: como todo modelo generativo, puede inventar detalles o deformar anatomía que no se correspondan con el personaje real.
- **Advertencia legal sobre propiedad intelectual**: aunque la licencia del adaptador es Apache 2.0, los personajes Pokémon son marcas registradas de Nintendo, Game Freak y The Pokémon Company; el uso comercial de imágenes generadas con esos personajes puede infringir derechos de propiedad intelectual.
- **Metadatos incompletos**: no se detallan parámetros del adaptador, VRAM recomendada ni benchmarks, lo que dificulta su evaluación rigurosa en producción.

## Enlaces

- [Hugging Face: ThalisAI/solstice-pokemon-lora](https://huggingface.co/ThalisAI/solstice-pokemon-lora)
- [Modelo base: ThalisAI/solstice-62m-pixel-art](https://huggingface.co/ThalisAI/solstice-62m-pixel-art)
- [Solstice LoRA Atlas](https://thalismind.github.io/solstice-lora-atlas/#lora=pokemon)
- [Solstice Embedding Atlas](https://thalismind.github.io/solstice-embedding-atlas/)
- `prompts.txt` (referenciado en la model card del repositorio)
