# ThalisAI/solstice-gemma-lora

## Resumen
Solstice Gemma LoRA es un adaptador LoRA (Low-Rank Adaptation) para el modelo generador de imágenes pixel-art Solstice 62M, desarrollado por ThalisAI. Su propósito es generar sprites y retratos pixel-art consistentes de un personaje concreto llamado Gemma, una herrera con martillo, gafas y coleta rubia, en múltiples outfits (traje de herrera, armadura de bronce, abrigo rojo, bañador naranja, túnica verde y conjunto de crema). El LoRA se entrenó sobre el modelo base ThalisAI/solstice-62m-pixel-art y funciona tanto con el modelo Regular como con el Turbo, y con los text encoders Prism 60M, Prism 140M y T5Gemma 2B.

Este lanzamiento es relevante porque los pesos publicados corresponden al rank completo de entrenamiento, con un archivo safetensors en fp32 y otro en bf16, y el modelo se publica bajo licencia Apache 2.0. Aunque las descargas registradas son 0 y el repositorio figura con un tamaño de 0.0 GB en los metadatos de Hugging Face, los archivos referenciados (`gemma.safetensors` y `gemma.bf16.safetensors`) están pensados para cargarse directamente en pipelines de generación de imágenes con nodos LoRA o con el script de inferencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un modelo de difusion text-to-image (Solstice 62M) |
| Parametros totales | 62M en el modelo base; los parametros del adaptador no se indican en la informacion disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp32 y bf16 en los pesos publicados del LoRA |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`gemma.safetensors`, `gemma.bf16.safetensors`) |

## Arquitectura y entrenamiento
El LoRA se entrena sobre el modelo base de generacion pixel-art Solstice 62M. Segun la model card, el adaptador tiene rank y alpha 16 y se aplica a las capas de atención y MLP, incluyendo los dos bloques de pixeles de 32×32. El entrenamiento usa preservacion previa del 50% (prior preservation) con sprites ordinarios generados por el modelo base sin el nombre del personaje, para limitar el arrastre sobre prompts no relacionados. El optimizador es AdamW con learning rate 2e-4, 100 pasos de warmup y tasa constante, batch 16 y mirroring activado.

El dataset de entrenamiento son sprites sinteticos de Krea 2, de cuerpo completo y retratos, con aproximadamente un 10% reservado para validacion. Cada pie de imagen de entrenamiento se codifico con uno de tres text encoders elegidos al azar: T5Gemma 2B para la mitad de las filas, Prism 60M para una cuarta parte y Prism 140M para la otra cuarta parte. El checkpoint publicado corresponde al paso 5.000 de 5.000, y la perdida de validacion paso de 0.1841 a 0.1120.

## Capacidades
- Generacion text-to-image de sprites pixel-art de 32×32 con coherencia de personaje en cinco vistas: frontal de juego, trasera de juego, frontal de pelicula, trasera de pelicula y retrato.
- Control de proporciones mediante palabras clave (`game proportions`, `film proportions` o retrato sin modificador).
- Soporte de varios outfits y variantes de vestuario (chaqueta de herrera, armadura de bronce, abrigo rojo, bañador naranja, tunica verde, conjunto crema).
- Compatibilidad con los modos Regular (normal) y Turbo, y con los text encoders Prism 60M, Prism 140M y T5Gemma 2B.
- Control mediante seeds para reproducibilidad de las vistas.
- El adaptador no ofrece generacion de texto, razonamiento, codigo, matematicas, tool calling ni capacidades de agente; su alcance es exclusivamente text-to-image.

## Casos de uso
- Generacion de sprites para videojuegos 2D: el modelo produce hojas de sprites 32×32 en vistas frontal y trasera, utiles para personajes jugables en juegos de rol o plataformas retro; se usaria con un prompt de `Gemma, game proportions, <outfit>, full body, standing, front view` y seed fija para cada pose.
- Creacion de retratos de personaje: con el modificador `portrait` y sin proporciones de juego, el modelo genera retratos de busto o hasta hombros del personaje, utiles en pantallas de dialogo o fichas de personaje.
- Prototipado visual de variantes de vestuario: cambiando la frase del outfit en el prompt se obtienen variantes de ropa sobre el mismo personaje, lo que acelera la iteracion de direccion de arte sin reentrenar.
- Generacion de animaciones por pares de vistas: combinando las vistas frontal y trasera con seeds fijas (0 y 1 en la showcase) se pueden construir frames de referencia para animaciones simples de caminar o girar.
- Integracion en ComfyUI: mediante el nodo LoRA de `comfyui-pixel-art-nodes`, el adaptador se puede enchufar en un flujo de generacion de pixel-art para producir assets de forma por lotes.
- Exploracion de prompts y embeddings: los atlases de LoRA y embeddings publicados por ThalisAI permiten inspeccionar como el adaptador modifica la generacion antes de integrarlo, util para disenar prompts de produccion.
- Generacion de assets bajo demanda: con el modelo Turbo de 20 pasos y el text encoder Prism 60M, la generacion es lo suficientemente ligera para lanzarse localmente en un flujo de contenido de un juego indie.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta perdida de validacion: 0.1841 a 0.1120 durante el entrenamiento.

## Requisitos de hardware
- VRAM estimada para inferencia: no se indica explicitamente; con un modelo base de 62M y un adaptador LoRA conviene presupuestar aproximadamente 4-8 GB de VRAM para inferencia en fp32 y la mitad para bf16, dependiendo del text encoder (Prism 60M es ligero; T5Gemma 2B incrementa notablemente el consumo).
- GPU recomendadas: no se especifican; por tamano del modelo base, cualquier GPU consumer con al menos 8 GB de VRAM deberia ser suficiente en bf16 con el encoder Prism 60M.
- Cabe en GPU consumer: si; las estimaciones anteriores son orientativas y no estan confirmadas por el autor.
- Opciones de despliegue: los scripts de inferencia del repositorio del modelo base Solstice 62M (`generate.py`), el nodo LoRA de ComfyUI (`comfyui-pixel-art-nodes`), y carga directa de los safetensors. No se mencionan soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion).
- Latencia y throughput: no disponibles. El modo Turbo de 20 pasos con Prism 60M se presenta como el ajuste rapido por defecto, y el modo Regular con T5Gemma 2B como la opcion de mayor calidad pero mas lenta.

## Comparativa con modelos similares
No disponible. No se han identificado en la informacion proporcionada otros adaptadores LoRA de personajes pixel-art directamente comparables con este modelo base y estos text encoders.

## Limitaciones y advertencias
- Riesgo de contaminacion de prompts no relacionados: segun la model card, un prompt de mujer con tunica verde es cercano a los outfits de entrenamiento y adquiere en algunas seeds rasgos del personaje (coleta rubia y gafas); el prompt de chaqueta amarilla sin el nombre del personaje permanece como una persona ordinaria.
- Inconsistencias conocidas: el martillo puede separarse de la mano o duplicarse; la armadura de bronce en vista frontal con `film proportions` tapa la cara; las vistas trasera a tres cuartos se generan mas cerca de una vista de lado; un retrato puede incluir los hombros.
- El adaptador esta condicionado al nombre "Gemma" al inicio del prompt; sin el, el control sobre el personaje se degrada.
- La generacion de vistas traseras y de pelicula depende de seeds fijas y tiene mayor variabilidad que la vista frontal.
- No hay informacion sobre sesgos del modelo, idiomas de los prompts ni comportamiento fuera del ambito pixel-art.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el text encoder T5Gemma 2B tienen sus propias condiciones; T5Gemma 2B es una descarga con acceso restringido (gated), lo que puede afectar a despliegues de produccion.
- El repositorio figura con 0 descargas y 0.0 GB de tamano en los metadatos de Hugging Face, por lo que conviene verificar la disponibilidad real de los archivos antes de integrarlo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-gemma-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=gemma
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio de nodos ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Configuracion de entrenamiento: `train-config.json` (en el repositorio del modelo)
- Prompts de la showcase: `prompts.txt` (en el repositorio del modelo)
