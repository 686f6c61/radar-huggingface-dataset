# ThalisAI/solstice-lucy-lora

## Resumen

Solstice Lucy LoRA es un adaptador LoRA de bajo rango (rank 16) para el modelo de generacion de imagenes Solstice 62M, especializado en pixel art de 32x32. Lo desarrolla ThalisAI (thalismind) y permite generar sprites del personaje Lucy, de la serie Cyberpunk: Edgerunners, con su pelo corto pastel con puntas rosas, azules y verdes, a partir de prompts de texto. El adaptador se entrena sobre 308 sprites sinteticos y se publica como pesos safetensors en fp32 y bf16.

El modelo resuelve un problema muy concreto: la generacion consistente de un personaje concreto en un formato artistico muy restringido (sprites de 32x32 pixeles) sin necesidad de reentrenar el modelo base. Es relevante ahora porque demuestra un flujo completo de personalizacion via LoRA sobre un modelo pequeno (62M de parametros) que puede ejecutarse en 1.0-1.4 GB de VRAM con el text encoder ligero Solstice Prism 60M, lo que lo hace viable en GPUs de consumo.

La ficha cubre el adaptador, no el modelo base. La informacion disponible sobre arquitectura, datos de entrenamiento y benchmarks del modelo base es limitada; los detalles que no aparecen se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Solstice 62M (arquitectura del modelo base no disponible) |
| Parametros totales | No disponible (el LoRA tiene rank 16; el modelo base tiene 62M de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; pesos publicados en fp32 y bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 para los pesos (ver "Sources and rights" para el personaje) |
| Formato de pesos | safetensors (`lucy.safetensors` en fp32, `lucy.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rank 16 disenado para encajar exclusivamente con los pesos d62-1211 del modelo base Solstice 62M. El modelo base es un generador texto-a-imagen de 62M de parametros; su arquitectura interna no se detalla en la informacion disponible. El LoRA se aplica sobre el modelo en modo Regular y tambien funciona sobre las variantes Turbo, donde el efecto puede ser mas fuerte y conviene reducir la fuerza si se sobrepasa.

El entrenamiento se realizo con 308 sprites sinteticos de 32x32 en RGBA, generados para el personaje Lucy. El LoRA aprende la cara y el pelo del personaje, mientras que la ropa se toma del prompt. Se documenta que en 256 sprites ordinarios de validacion el LoRA incrementa la loss del modelo base un 3,9% cuando el prompt no incluye el nombre del personaje, lo que indica cierto grado de deriva sobre prompts ajenos. La version del adaptador es d62-1211 (2026-12-14). No se especifican hiperparametros de entrenamiento, numero de pasos ni composicion detallada del dataset.

## Capacidades

- Generacion de sprites pixel art de 32x32 del personaje Lucy a partir de prompts de texto.
- Control de proporciones mediante palabras clave: `game proportions` (cabeza grande, cuerpo corto) y `film proportions` (figura esbelta de unas siete cabezas).
- Generacion de vistas frontales, tres cuartos, laterales y traseras, tanto en cuerpo completo como en retratos de cabeza y hombros.
- Aprendizaje de la cara y el pelo del personaje; la ropa, pose y encuadre se controlan desde el prompt.
- Acepta outfits nuevos no vistos en entrenamiento (por ejemplo, un impermeable amarillo con botas marrones).
- Funciona sobre el modelo base Regular y sobre las variantes Turbo.
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues, al ser un modelo texto-a-imagen.

## Casos de uso

- Generacion de sprites para videojuegos 2D: el adaptador produce sprites de 32x32 de un personaje concreto en distintas vistas y poses, listos para integrar en un atlas de sprites o en un pipeline de animacion. La consistencia de cara y pelo entre semillas lo hace adecuado para mantener identidad visual.
- Prototipado rapido de personajes: con `game proportions` o `film proportions` el disenador puede generar variantes de proporcion y encuadre sin reentrenar, acelerando la exploracion de estilos.
- Creacion de assets para mods o fan games: al aceptar outfits nuevos desde el prompt, se pueden generar variantes de vestuario del personaje sin datos adicionales.
- Generacion de retratos para interfaces o avatares: los retratos de cabeza y hombros son la parte mas solida del adaptador y llenan el encuadre con claridad.
- Experimentacion academica con LoRA sobre modelos pequenos: el flujo completo (62M de parametros, 1.0-1.4 GB de VRAM con Prism 60M) permite estudiar personalizacion de modelos generativos en hardware de consumo.
- Automatizacion de pipelines de arte pixelado en ComfyUI: mediante Pixel Art Nodes se puede encadenar el LoRA en flujos de generacion por lotes con semillas fijas para reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de rendimiento es que el LoRA incrementa la loss del modelo base un 3,9% en 256 sprites ordinarios de validacion cuando el prompt no incluye el nombre del personaje.

## Requisitos de hardware

- VRAM estimada: 1.0 a 1.4 GB de GPU con el text encoder ligero Solstice Prism 60M (`--text-encoder prism-60m`). Con el text encoder por defecto (gated) el requisito no esta detallado.
- GPU recomendadas: no se especifican modelos concretos; por el rango de VRAM, cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: si, con el text encoder Prism 60M.
- Opciones de despliegue: script `generate.py` del modelo base, ComfyUI con Pixel Art Nodes. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo texto-a-imagen de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (LoRA de pixel art sobre modelos texto-a-imagen pequenos). Como referencia interna, el propio modelo base Solstice 62M sin LoRA sigue las palabras de ropa pero no dibuja el personaje, y el LoRA anade la identidad de Lucy con una deriva del 3,9% de loss en prompts ajenos.

## Limitaciones y advertencias

- El LoRA solo encaja con los pesos d62-1211 del modelo base Solstice 62M; no es portable a otras versiones.
- A fuerza 0.5 el pelo sale blanco o marron plano y el personaje apenas se reconoce; se recomienda fuerza 1.0.
- En las variantes Turbo el efecto puede ser mas fuerte y conviene bajar la fuerza si se sobrepasa.
- Deriva sobre prompts ajenos: en 256 sprites ordinarios de validacion la loss del modelo base sube un 3,9% sin el nombre del personaje.
- Un prompt que describe el aspecto de Lucy sin su nombre (pelo blanco corto con puntas rosas y azules, chaqueta blanca corta) tambien activa el personaje, lo que puede ser indeseado.
- Los retratos de cabeza y hombros se entrenaron sin palabra clave de proporciones; incluirla en retratos puede degradar el resultado.
- La direccion y la pose varian segun la semilla.
- La licencia Apache 2.0 cubre los pesos, pero los derechos sobre el personaje Lucy se rigen por la seccion "Sources and rights" de la model card; para uso comercial hay que revisar esa seccion.
- El text encoder por defecto es gated; sin el, hay que usar `--text-encoder prism-60m`.
- No hay datos sobre sesgos, alucinacion o soporte multilingue del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-lucy-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=lucy
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio Pixel Art Nodes para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
