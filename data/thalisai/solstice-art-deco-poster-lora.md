# ThalisAI/solstice-art-deco-poster-lora

## Resumen

Solstice Art Deco Travel Poster LoRA es un adaptador de bajo rango (rank 4, 0,63 millones de parámetros) para el modelo generativo de imágenes Solstice 62M (versión d62-1224 / 1.0) de ThalisAI. Su función es transformar cualquier subtítulo descriptivo en una composición estilo cartel turístico art decó: fondos con rayos de sol, montañas o perfiles escalonados, palmeras y cielos con degradado plano, todo renderizado en baldosas de 32×32 píxeles con etiquetas pixel art.

El adaptador no crea un modelo nuevo ni añade parámetros al backbone: se aplica sobre los pesos de Solstice 62M mediante el nodo LoRA de ComfyUI (Pixel Art Nodes) o el script generate.py del repositorio base. Activado con la cadena prestativa "art deco poster" y una fuerza de 0,75 a 1,0, el modelo mantiene al sujeto centrado con sus colores originales y añade un escenario completo que llega a ocupar toda la baldosa opaca, con un margen crema fino similar al borde de un cartel impreso.

Es relevante por su tamaño reducido (62 millones de parámetros en el backbone, 0,63 M en el adaptador) y porque permite generar escenas ambientales coherentes en un modelo de pixel art de bolsillo, ejecutable en 1,0-1,4 GB de GPU con el codificador de texto Solstice Prism 60M. Licencia Apache 2.0, sin datos de benchmarks ni descargas todavía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion Solstice 62M |
| Parametros totales | 0,63 M en el adaptador (rank 4); 62 M en el modelo base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo pesos fp32 y bf16 en el repo) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 4 que se inyecta en las capas de atención del backbone Solstice 62M 1.0 (d62-1224). Se distribuye en dos formatos: `art-deco-poster.safetensors` en fp32 y `art-deco-poster.bf16.safetensors` en bf16, ambos compatibles con el script `generate.py` y con el nodo LoRA de Pixel Art Nodes para ComfyUI. Existe una versión beta previa (`d62-1211/`) con pesos distintos que solo funcionan sobre la versión beta del modelo base.

Datos de entrenamiento: los sprites del propio modelo base, redibujados por un modelo de imagen externo (Krea 2 con el LoRA pixel-art del autor). Para la versión 1.0 se usaron todos los sprites del conjunto público `ThalisAI/solstice-prior-d62-1224-dataset`, descartando a ojo las redibujadas que perdían o alteraban el sujeto. Cada sprite se amplió y volvió a dibujar en modo imagen a imagen con fuerza 0,9 y un prompt que describía un cartel de viaje art decó de los años 1930 (rayo de sol dorado sobre montañas escalonadas, transatlántico aerodinámico, perfil urbano escalonado al atardecer, palmeras en una bahía curva), con degradado plano, formas geométricas limpias y paleta limitada, y luego se releyó a 32×32. El guardado usado es el paso 4.000 sobre el conjunto previo. No se indica si hubo RLHF, DPO ni otras técnicas de ajuste por preferencias.

## Capacidades

- Generacion de imagenes text-to-image en resolución 32×32 píxeles con estética pixel art.
- Aplicacion de estilo cartel de viaje art deco: rayos de sol, montañas o perfiles escalonados, palmeras, cielos con degradado plano.
- Control de fuerza de estilo (0,5 a 1,0): por debajo de 0,75 el efecto es parcial y variable segun el sujeto; 0,75-1,0 genera escena completa en toda la baldosa.
- Mantiene el sujeto centrado con sus colores originales cuando se usa la cadena prestativa.
- Generacion de escenas ambientales y fondos para sprites, no recortes con fondo transparente a partir de fuerza 0,75.
- Sin soporte de tool calling, agentes ni razonamiento multilingüe (modelo de imagen, no de texto).
- Compatible con el script generate.py y con el nodo LoRA de ComfyUI.

## Casos de uso

- Iconos y tarjetas de escena para videojuegos: usar el LoRA con fuerza 1,0 sobre captions de objetos (cofres, árboles, personajes) para obtener cada sprite con un fondo de cartel coherente, útil como tarjetas de objeto, misiones o coleccionables.
- Fondos de pantalla y escenarios de 32×32: generar fondos ambientales de estilo art decó para juegos de puzles o RPG de píxeles con una paleta limitada y consistente entre escenas.
- Prototipado rápido de dirección de arte: comparar fuerza 0,5, 0,75 y 1,0 sobre la misma semilla para decidir si el sujeto debe conservar transparencia o ir sobre escenario, sin reentrenar el modelo base.
- Generación masiva de sprites temáticos: integrar `generate.py` con `--lora` y `--lora-strength 1.0` en un pipeline por lotes que recorra captions de objetos y produzca un set coherente con margen crema de cartel impreso.
- ComfyUI en producción de assets: cargar el LoRA con Pixel Art Nodes y encadenarlo a nodos de escalado y reescalado para generar packs de iconos de viaje o decoración retro en 32×32.
- Maquetas de carteles decorativos o estampados: usar la estética de cartel art decó para generar miniaturas de muestra antes de producir ilustraciones de mayor resolución con otro modelo.
- Demostraciones de LoRA sobre modelos pequeños: caso didáctico para ilustrar cómo un adaptador de 0,63 M de parámetros cambia el estilo de un modelo de 62 M sin reentrenar el backbone.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia con el codificador de texto Solstice Prism 60M (`--text-encoder prism-60m`): 1,0 a 1,4 GB de memoria GPU, segun la documentación del autor.
- El codificador de texto por defecto está gated y requiere descarga autenticada; el autor no indica su huella de memoria.
- No se especifican GPU recomendadas (A100, H100, RTX 4090, etc.); dado el tamaño (62 M en el backbone), el modelo cabe en cualquier GPU consumer con al menos 1,5-2 GB de VRAM.
- Despliegue mediante `generate.py` del repositorio de Solstice 62M y mediante ComfyUI con el nodo LoRA de Pixel Art Nodes. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este modelo de difusión).
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (LoRA de estilo sobre modelos de difusión de 62M), por lo que no es posible establecer una comparativa con datos.

## Limitaciones y advertencias

- A fuerza 0,5 el efecto es irregular: en estudios con semilla 42 algunos sujetos (árbol, silla, arquero, mago) no se modifican; se recomienda 0,75 o más.
- A partir de 0,75 el sprite es una baldosa opaca completa: no hay fondo transparente, por lo que no sirve como sprite recortable.
- En los modelos Turbo el efecto puede ser más fuerte; hay que bajar la fuerza si se sobrepasa el estilo.
- Los archivos de este repositorio solo funcionan con los pesos d62-1224 (1.0); la versión beta requiere los archivos de `d62-1211/`.
- Si el prompt no incluye la cadena prestativa "art deco poster", la salida se mantiene muy cercana al modelo base y apenas cambia el estilo.
- El conjunto de entrenamiento se filtró "a ojo", sin métrica objetiva publicada; existe riesgo de sesgo hacia los sujetos representados en el prior set del modelo base.
- No hay datos de benchmarks, idiomas ni cuantizaciones, y el repo no registra descargas ni likes, por lo que no existe validación comunitaria.
- Apache 2.0 permite uso comercial, pero el modelo base y el dataset de entrenamiento tienen sus propias licencias y hay que respetarlas por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-art-deco-poster-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Dataset de sprites: https://huggingface.co/datasets/ThalisAI/solstice-prior-d62-1224-dataset
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Atlas de LoRAs de Solstice: https://thalismind.github.io/solstice-lora-atlas/#lora=art-deco-poster
- Atlas de embeddings de Solstice: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio de nodos ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor en GitHub: https://github.com/thalismind
- Listado de todos los LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
