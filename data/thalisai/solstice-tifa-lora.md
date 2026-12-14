# ThalisAI/solstice-tifa-lora

## Resumen

Solstice Tifa LoRA es un adaptador LoRA de bajo rango (rank 16) entrenado sobre el modelo de difusion de pixel art Solstice 62M, desarrollado por ThalisAI (thalismind). Su proposito es especializar el modelo base en la generacion de sprites pixel art de 32x32 del personaje Tifa Lockhart, de Final Fantasy VII, manteniendo la capacidad del modelo base para seguir instrucciones de vestuario, pose y encuadre.

El adaptador se activa mediante la mencion del nombre del personaje en el prompt y permite alternar entre dos proporciones corporales mediante las palabras clave `game proportions` (cabeza grande, cuerpo corto, estilo sprite clasico) y `film proportions` (figura esbelta de unas siete cabezas de altura). Se entreno sobre 252 sprites sinteticos generados localmente con Krea 2 Turbo y los LoRA de pixel art del propio autor, sin usar frames de videojuegos ni imagenes de terceros.

Es relevante porque demuestra un flujo de trabajo de entrenamiento completamente sintetico para LoRA de personajes en modelos de difusion pequenos (62M parametros), lo que reduce costes de computo y riesgos de derechos de autor en la generacion de assets de pixel art.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion Solstice 62M |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image; no aplica ventana de contexto) |
| Tipos de cuantizacion | No disponible (pesos en fp32) |
| Idiomas soportados | No disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 para los pesos; derechos del personaje sujetos a la seccion Sources and rights |
| Formato de pesos | safetensors (rank 16, alpha 16, fp32) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 16 aplicado sobre todas las capas lineales de atencion y MLP (`all`) del modelo base Solstice 62M, un modelo de difusion text-to-image especializado en pixel art de 32x32. El entrenamiento se realizo con AdamW a una tasa de aprendizaje de 2e-4, con 100 pasos de warmup y batch size 1.

El conjunto de datos consta de 288 sprites RGBA de 32x32 generados localmente con Krea 2 Turbo y los LoRA de pixel art del autor. Cada outfit se dibujo en ocho direcciones, como retrato de cabeza y hombros y como sprite de cuerpo completo en dos builds (proporcion de juego y proporcion de pelicula). Se reservaron 36 sprites para validacion, dejando 252 de entrenamiento. Las captions comienzan con el nombre del personaje; los sprites de cuerpo completo incluyen `game proportions` o `film proportions`, mientras que los retratos no llevan ninguna de las dos. No se anadio ningun trigger global adicional por parte del entrenador. El LoRA solo es compatible con los pesos d62-1211 del modelo base.

## Capacidades

- Generacion de sprites pixel art de 32x32 de Tifa Lockhart a partir de descripciones textuales.
- Control de proporciones corporales mediante las palabras clave `game proportions` y `film proportions`.
- Seguimiento de instrucciones de vestuario: outfits de entrenamiento (tank top blanco con tirantes negros, vestido azul-violeta, sombrero vaquero, qipao negro, bikini blanco con pareo azul, chaleco negro con shorts) y outfits nuevos no vistos en entrenamiento.
- Soporte de vistas frontales, tres cuartos, laterales y traseras.
- Soporte de encuadres de cuerpo completo y de retrato de cabeza y hombros.
- Capacidad de generar acciones y poses variadas segun la semilla.
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de audio o video.

## Casos de uso

- Generacion de assets para videojuegos indie: el LoRA permite producir sprites de un personaje concreto en multiples direcciones y proporciones para prototipado rapido de personajes en un pipeline de pixel art, sin necesidad de dibujar manualmente cada frame.
- Creacion de hojas de personaje (character sheets): combinando `game proportions` y `film proportions` con vistas frontales, laterales y traseras se pueden generar hojas de referencia coherentes para un mismo personaje.
- Prototipado de vestuario alternativo: el LoRA transfiere la identidad facial y del cabello a outfits nuevos descritos en el prompt (por ejemplo, un abrigo verde de invierno con bufanda roja), util para explorar variantes de personaje antes de producir arte final.
- Integracion en ComfyUI: mediante el nodo LoRA de Pixel Art Nodes se puede encadenar el adaptador con el modelo base en flujos de trabajo visuales de generacion por lotes.
- Generacion de retratos pixel art para avatares o iconos: los retratos de cabeza y hombros son el punto mas fuerte del adaptador segun la model card, y resultan adecuados para avatares de 32x32.
- Investigacion sobre entrenamiento sintetico de LoRA: el flujo completo (datos generados con Krea 2 Turbo, captions estructuradas, validacion con holdouts) sirve como referencia reproducible para entrenar adaptadores de personajes en modelos de difusion pequenos.
- Generacion de sprites para mods o fan projects: util para comunidades que necesitan sprites de personajes concretos en estilo retro, siempre que se respeten los derechos del personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta una metrica interna: en 256 sprites ordinarios de validacion (holdout), el LoRA incrementa la loss del modelo base en un 4,0% cuando el prompt no menciona el nombre del personaje, lo que indica cierto drift sobre prompts genericos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 62M parametros y el adaptador es un LoRA de rank 16 en fp32, por lo que la huella es muy reducida y cabe en practicamente cualquier GPU consumer.
- GPU recomendadas: no se especifican en la informacion proporcionada; por el tamano del modelo base (62M), cualquier GPU consumer reciente (RTX 3060 o superior) deberia ser suficiente.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos unos pocos GB de VRAM, aunque no se da una cifra concreta.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base, y ComfyUI mediante el nodo LoRA de Pixel Art Nodes. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (LoRA de personajes sobre modelos de difusion de pixel art de 32x32).

## Limitaciones y advertencias

- El LoRA solo es compatible con los pesos d62-1211 del modelo base Solstice 62M; no funciona con otras versiones.
- Drift sobre prompts genericos: en 256 sprites ordinarios de validacion, el LoRA aumenta la loss del modelo base un 4,0% cuando no se menciona el nombre del personaje.
- Los prompts sin `Tifa Lockhart` que describen personajes cercanos (mujer de pelo oscuro, artista marcial) permanecen genericos y no activan la identidad del personaje.
- La direccion y la pose varian segun la semilla, por lo que no hay control determinista sobre la orientacion exacta.
- Los retratos de cabeza y hombros se entrenaron sin palabra clave de proporciones; incluir `game proportions` o `film proportions` en un retrato no es el uso previsto.
- El encoder de texto por defecto del modelo base esta gated, lo que anade un paso de acceso restringido en el quickstart.
- Licencia Apache 2.0 para los pesos, pero los derechos sobre el personaje Tifa Lockhart (propiedad de Square Enix) estan sujetos a la seccion Sources and rights de la model card; el uso comercial del personaje puede estar restringido.
- Riesgo de alucinacion visual: al ser un modelo de difusion de 62M sobre sprites de 32x32, los detalles finos (rostro, manos) son limitados, especialmente en `film proportions` donde la cara ocupa solo unos pocos pixeles.
- No se han publicado datos de benchmarks ni evaluaciones cuantitativas de calidad mas alla de la metrica de loss mencionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-tifa-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Repositorio del autor: https://github.com/thalismind
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
