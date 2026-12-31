# ThalisAI/solstice-panam-palmer-lora

## Resumen

Solstice Panam Palmer LoRA es un adaptador LoRA de generacion de imagenes texto-a-imagen desarrollado por ThalisAI, especializado en generar sprites y retratos en pixel art del personaje Panam Palmer (personaje de Cyberpunk 2077) en formato 32×32. El adaptador se aplica sobre el modelo base ThalisAI/solstice-62m-pixel-art, un modelo de difusion de 62 millones de parametros disenado para pixel art.

El LoRA permite generar al personaje en seis conjuntos de ropa distintos, con vistas de cuerpo completo (frontales y traseras) y retratos, tanto con proporciones de videojuego como cinematograficas. Es compatible con las variantes Regular (normal) y Turbo del modelo base, y con tres codificadores de texto distintos: Prism 60M, Prism 140M y T5Gemma 2B.

Su relevancia radica en que demuestra un flujo de trabajo de ajuste fino de bajo coste (LoRA rank 16 sobre un modelo de 62M) para generacion de assets de videojuego en pixel art, con la particularidad de que cada caption de entrenamiento fue codificada por uno de tres codificadores de texto elegidos aleatoriamente, lo que permite al adaptador funcionar con multiples encoders.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion Solstice 62M |
| Parametros totales | Modelo base: 62M; LoRA: rank 16, alpha 16 en capas de atencion y MLP (incluidos los dos bloques de pixel 32×32, configuracion "all+pix") |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion texto-a-imagen, no de lenguaje) |
| Tipos de cuantizacion | fp32 y bf16 (archivos panam-palmer.safetensors y panam-palmer.bf16.safetensors) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado sobre las capas de atencion y MLP del modelo base Solstice 62M, incluyendo los dos bloques de pixel de 32×32 (configuracion "all+pix"). Se publica a su rango completo de entrenamiento.

Los datos de entrenamiento consisten en sprites sinteticos de Krea 2 (cuerpo completo y retratos), con aproximadamente una decima parte reservada para validacion. Se aplico un 50% de preservacion de conocimiento previo (prior preservation) usando sprites ordinarios generados por el modelo base 1.0 sin el nombre del personaje. El entrenamiento uso AdamW con tasa de aprendizaje 2e-4 (100 pasos de calentamiento y despues constante), tamano de lote 16 y espejado (mirroring) activado. Cada caption de entrenamiento fue codificada por uno de tres codificadores de texto elegidos aleatoriamente: T5Gemma 2B para la mitad de las filas, Prism 60M para un cuarto y Prism 140M para un cuarto. Se selecciono el paso 4.500 de 5.000; la perdida de validacion evoluciono de 0,1337 a 0,0791 (minimo de 0,0777 en el paso 4.000).

## Capacidades

- Generacion de imagenes texto-a-imagen en pixel art de 32×32 (sprites y retratos del personaje Panam Palmer).
- Generacion del personaje en seis conjuntos de ropa distintos: chaqueta roja y carbon con pantalones cargo grises; malla oliva y pantalones tacticos grises; abrigo de montar marron con botas negras; mono de trabajo azul; chaqueta racer negra con pantalones cortos rojos; y bano de dos piezas rojo.
- Control de proporciones mediante etiquetas de prompt: "game proportions" (cabeza mas grande y cuerpo mas corto) y "film proportions" (figura mas alta).
- Vistas multiples: cuerpo completo frontal, cuerpo completo trasero, vista lateral, vista de tres cuartos trasera, y retrato (incluye hombros; un busto produce un primer plano que recorta el mono de pelo).
- Compatibilidad con las variantes Regular y Turbo del modelo base, y con los codificadores de texto Prism 60M, Prism 140M y T5Gemma 2B.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues verificadas (no es un modelo de lenguaje).

## Casos de uso

- Generacion de sprites para videojuegos pixel art: el LoRA produce sprites de 32×32 en cinco vistas (frontal, trasera, lateral, tres cuartos y retrato) del personaje en seis atuendos, lo que permite poblar directamente una hoja de sprites de un personaje jugable o NPC.
- Creacion de retratos de dialogo: indicando "Panam Palmer" primero y anadiendo "portrait, front view, facing the viewer", el adaptador genera retratos consistentes con hombros incluidos, utiles para cajas de dialogo de juegos retro.
- Consistencia de personaje entre atuendos: el mismo personaje mantiene rasgos (mono de pelo, chaqueta) a traves de los seis conjuntos de ropa, lo que sirve para variaciones de skin o estados de progresion del personaje.
- Prototipado rapido de assets con el modelo Turbo: con Turbo 20 pasos y el codificador Prism 60M se obtienen imagenes en un flujo ligero (modelo base de 62M), adecuado para iterar ideas de vestuario antes de un render de mayor calidad con el modelo Regular y T5Gemma 2B.
- Integracion en ComfyUI: mediante el nodo LoRA de Pixel Art Nodes (comfyui-pixel-art-nodes), el adaptador se incorpora en grafos de generacion de pixel art para pipelines de produccion de assets.
- Exploracion de embeddings y prompts: los atlas de LoRA y de embeddings de Solstice permiten inspeccionar visualmente el efecto del adaptador y de los prompts antes de integrarlos en un proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 62M de parametros, por lo que el adaptador (rank 16) es muy ligero y cabe con holgura en GPUs de consumo. El archivo LoRA existe en fp32 y en bf16 (la mitad de tamano).
- GPU recomendadas: no se especifican en la informacion disponible. Por el tamano del modelo base (62M), cualquier GPU consumer moderna deberia ser suficiente, aunque no hay datos confirmados.
- Cabe en GPU de consumo: si, previsiblemente cualquier GPU de consumo actual, dado el tamano del modelo base; no hay requisitos oficiales publicados.
- Opciones de despliegue: script generate.py del repositorio del modelo base (con flags --text-encoder y --lora), y nodo LoRA de ComfyUI (comfyui-pixel-art-nodes). No se mencionan vLLM, llama.cpp ni Ollama (no aplican a un modelo de difusion).
- Latencia y throughput estimados: no disponible. Se menciona que el modo Regular con T5Gemma 2B es mas lento que Turbo 20 pasos con Prism 60M, y que T5Gemma 2B requiere una descarga con acceso restringido (gated).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (LoRA de personaje sobre modelos de difusion de pixel art).

## Limitaciones y advertencias

- El LoRA esta ligado a un personaje concreto (Panam Palmer) y a un modelo base concreto (Solstice 62M); no es un adaptador generico.
- Sesgos conocidos: la model card advierte de artefactos especificos, como que una parte superior oliva puede tenizar la cara de verde en un retrato (columna 5 del showcase), que la vista trasera a tres cuartos se aproxima a una vista lateral, y que un gesto de saludo solo funciono en una de dos semillas.
- Riesgo de alucinacion: al ser un modelo generativo de imagenes, puede producir detalles inconsistentes (por ejemplo, objetos rojos no solicitados junto al personaje en una semilla).
- El retrato con sonrisa incluye los hombros; un busto se convierte en un primer plano ajustado que recorta el mono de pelo.
- La preservacion de conocimiento previo al 50% implica que el adaptador puede alterar ligeramente prompts no relacionados; la model card incluye comparaciones sin el nombre del personaje para evaluar este efecto.
- Restricciones de licencia: Apache 2.0, permite uso comercial, pero conviene verificar la licencia del modelo base y del personaje representado (Panam Palmer es propiedad intelectual de terceros).
- Para calidad maxima se recomienda el modelo Regular con T5Gemma 2B, que es mas lento y cuyo codificador de texto es una descarga con acceso restringido (gated).
- El repo tiene un tamano de 0.0 GB reportado y 0 descargas en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-panam-palmer-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=panam-palmer
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos ComfyUI Pixel Art: https://github.com/thalismind/comfyui-pixel-art-nodes
