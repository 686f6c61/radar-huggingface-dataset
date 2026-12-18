# ThalisAI/solstice-tileset-lora

## Resumen

Solstice Tileset LoRA es un adaptador LoRA de bajo rango (rank 16) desarrollado por ThalisAI para el modelo base Solstice 62M, un generador de imágenes de pixel art de 62 millones de parámetros. El LoRA está especializado en la generación de tilesets de terreno de 32×32 píxeles siguiendo el layout Wang de 16 tiles (también conocido como marching squares), donde cada tile representa una combinación específica de dos materiales que deben encajar de forma continua con sus vecinos.

El adaptador recibe como entrada los nombres de dos materiales (el superior y el inferior) y genera el conjunto completo de 16 tiles que forman un tileset cohesivo y sin costuras visibles. Una de sus características destacadas es la capacidad de generalizar a materiales que no aparecieron durante el entrenamiento, como monedas de oro, arándanos, miel o slime tóxico, lo que lo hace útil para prototipado rápido de assets en videojuegos 2D.

El modelo se publica bajo licencia Apache 2.0, con pesos en formato safetensors (fp32 y bf16), y dispone de integración con ComfyUI mediante un nodo específico. Su tamaño reducido (2,4 millones de parámetros el LoRA) y el hecho de que el modelo base pueda ejecutarse en 1,0-1,4 GB de VRAM lo hacen accesible en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre modelo de difusión text-to-image Solstice 62M |
| Parametros totales | 2,4 millones (LoRA, rank 16) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp32 y bf16 (pesos del LoRA); el modelo base admite cuantizaciones adicionales no detalladas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El LoRA se aplica sobre Solstice 62M, un modelo de generación de imágenes de pixel art de 62 millones de parámetros. El adaptador tiene rango 16 y 2,4 millones de parámetros, y se distribuye en dos variantes: `tileset.safetensors` en fp32 y `tileset.bf16.safetensors` en bf16 (la mitad de tamaño). La versión actual es d62-1211 (fecha 2026-12-13) y está diseñada para usarse con la versión Regular del modelo base Solstice 62M (release d62-1211).

El entrenamiento se realizó con captions que describen cada material junto con las esquinas que ocupa en el tile, siguiendo el orden top-left, top-right, bottom-right, bottom-left. Por ejemplo: "pixel art, 32px, tileset, gold coins top-left and top-right, red velvet fabric bottom-right and bottom-left". El LoRA aprende a generar los 16 tiles del layout Wang (marching squares), donde el bit N indica qué esquinas contienen el material superior. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

Una innovación destacable es la capacidad de generalización a materiales no vistos durante el entrenamiento (monedas de oro, arándanos, miel, slime tóxico, nieve, lava, etc.), lo que sugiere que el modelo base ya contiene conocimiento visual suficiente y el LoRA actúa principalmente como un mecanismo de estructuración espacial del layout Wang.

## Capacidades

- Generación de tilesets de pixel art de 32×32 píxeles en formato RGBA, con 16 tiles por conjunto siguiendo el layout Wang (marching squares).
- Generación de mapas aleatorios a partir de los tiles generados para verificar que encajan sin costuras.
- Tres modos de muestreo: `sheet` (por defecto, los 16 tiles se dibujan juntos en una hoja con bordes compartidos), `compose` (tile0 y tile15 se dibujan para envolverse sobre sí mismos y el resto se reconstruye a partir de ellos) y `plain` (cada tile se dibuja de forma independiente).
- Generalización a materiales no vistos en entrenamiento, incluyendo colores planos ("solid black", "solid red") útiles para máscaras de layout o bases de palette-swap.
- Integración con ComfyUI mediante el nodo Pixel Art Tileset Sampler del repositorio Pixel Art Nodes, con los mismos tres modos y resultados idénticos píxel a píxel para la misma semilla.
- No dispone de capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio; es exclusivamente un modelo text-to-image especializado.

## Casos de uso

- Prototipado rápido de assets para videojuegos 2D: un desarrollador puede generar en segundos un tileset completo de 16 piezas para un terreno concreto (por ejemplo, "hierba" sobre "tierra") y usarlo directamente en un editor de mapas basado en autotiles Wang, acelerando la iteración de arte.
- Generación de mapas de prueba para validar mecánicas de juego: el script `make_tileset.py` produce un `map.png` aleatorio a partir de los tiles generados, lo que permite comprobar visualmente que las uniones son correctas antes de integrar el tileset en el motor.
- Creación de paletas y máscaras de layout: usando materiales de color plano ("solid black", "solid red") se pueden generar tilesets que sirvan como base para aplicar paletas de color o como máscaras en pipelines de post-procesado.
- Variaciones temáticas de terrenos existentes: el LoRA generaliza a materiales no vistos, por lo que se pueden generar tilesets temáticos (por ejemplo, "monedas de oro" sobre "terciopelo rojo") para eventos estacionales o mods sin reentrenar el adaptador.
- Integración en flujos de trabajo con ComfyUI: el nodo Pixel Art Tileset Sampler permite incorporar la generación de tilesets dentro de grafos de ComfyUI junto con otros nodos de post-procesado, facilitando pipelines reproducibles para artistas técnicos.
- Generación de assets para juegos roguelike o procedurales: los tilesets generados se pueden usar como entrada para algoritmos de generación procedural de mapas que seleccionan cada tile según los valores de las cuatro esquinas, aprovechando que el layout Wang garantiza que cualquier par de tiles que coincida en sus esquinas compartidas encaja.
- Exploración de materiales y estilos: los atlas de LoRA y de embeddings publicados por el autor permiten explorar visualmente los resultados antes de ejecutar el modelo, útil para seleccionar combinaciones de materiales prometedoras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0-1,4 GB de GPU si se usa el codificador de texto Solstice Prism 60M (`--text-encoder prism-60m`) en lugar del codificador por defecto, que está gated.
- GPU recomendadas: no se especifican modelos concretos; por el rango de VRAM indicado, cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores.
- Cabe en consumer GPU: sí, según el dato de 1,0-1,4 GB de VRAM con el codificador Prism 60M.
- Opciones de despliegue: scripts propios del repositorio (`make_tileset.py`, `generate.py`), integración con ComfyUI mediante el nodo Pixel Art Tileset Sampler del repositorio Pixel Art Nodes. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión text-to-image).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base Solstice 62M y este LoRA son proyectos específicos del autor ThalisAI, y no se han encontrado referencias a alternativas directas en la información disponible.

## Limitaciones y advertencias

- El LoRA fue evaluado únicamente con la versión Regular de Solstice 62M (release d62-1211). Con la versión anterior (l62-1204) y los modelos Turbo, el seguimiento del layout de esquinas era peor: los materiales se difuminaban y algunas esquinas quedaban mal colocadas.
- El codificador de texto por defecto está gated, lo que requiere aceptar condiciones de acceso; como alternativa se puede usar Solstice Prism 60M con `--text-encoder prism-60m`.
- En el modo `plain`, cada tile se dibuja de forma independiente, por lo que pueden aparecer cuadrados tenues en un mapa; para tiles que encajen en cualquier mapa se recomienda el modo `sheet` (por defecto).
- Los nombres de materiales simples funcionan mejor que descripciones complejas; el modelo lee con más fiabilidad colores y materiales.
- No se dispone de información sobre sesgos, riesgo de alucinación, limitaciones de idioma ni restricciones adicionales de licencia más allá de Apache 2.0.
- Al ser un LoRA de un modelo de 62M de parámetros, la calidad y diversidad de los resultados están acotadas por las capacidades del modelo base.
- El repositorio tiene un tamaño de 0,1 GB y 0 descargas en el momento de la consulta, lo que indica que es un modelo recién publicado sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-tileset-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=tileset
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor en GitHub: https://github.com/thalismind
- Lista de todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
