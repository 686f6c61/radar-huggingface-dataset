# ThalisAI/solstice-candy-cane-lora

## Resumen
Solstice Candy Cane Stripes LoRA es un adaptador de bajo rango (LoRA) de tipo estilo para el modelo generador de imagenes pixel art Solstice 62M, desarrollado por ThalisAI (thalismind). Resuelve un problema acotado de control estilistico: aplicar un patron de rayas rojas y blancas con remolinos de menta (candy cane / peppermint) sobre cualquier sujeto descrito en el prompt, manteniendo la forma original del objeto. El adaptador se inserta en los modulos de atencion y MLP del transformers, asi como en las capas de pixel del modelo base, y se activa anteponiendo la frase `candy cane stripes` al caption.

Con 2,5 millones de parametros adicionales y rango 16, el LoRA se distribuye en `safetensors` (fp32 y bf16) bajo licencia Apache 2.0. Es relevante ahora porque demuestra un flujo de trabajo reproducible de destilacion de estilo: sprites del propio modelo base redibujados medianamente por un modelo de imagenes (Krea 2 con un LoRA de pixel art), releidos a 32x32 y utilizados como pares de entrenamiento supervisado. El repositorio no registra descargas ni likes y no ofrece datos de benchmarks.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base text-to-image Solstice 62M |
| Parametros totales | 2,5 M (LoRA, rango 16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos distribuidos en fp32 y bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`candy-cane-stripes.safetensors` fp32 y `.bf16.safetensors`) |

## Arquitectura y entrenamiento
El adaptador aplica rango 16 sobre todas las lineales de atencion y MLP del modelo base, ademas de las capas de pixel. Se entrenó con AdamW a tasa 2e-4, batch 16, durante 1.500 pasos, con aumento de datos por espejo horizontal. La mitad de cada batch corresponde al conjunto previo: los sprites planos del modelo base con sus captions originales y sin la frase activadora; la otra mitad son los sprites redibujados con el patron de menta y la frase activadora al frente. Un 10 % de los pares se reservo para validacion, y ninguno de los sujetos de las imagenes de validacion aparece en el conjunto de entrenamiento.

Los datos se generaron a partir de sprites propios del modelo base, ampliados y redibujados por Krea 2 con un LoRA de pixel art mediante image-to-image a fuerza 0,9, con el prompt del caption mas la descripcion de rayas de caramelo y remolinos de menta; despues se redujeron de nuevo a 32x32. Se descartaron los redibujados en los que el sujeto original se sustituia por un caramelo redondo de menta. Se guardaron checkpoints cada 250 pasos; la perdida de validacion paso de 0,1659 en el modelo base a 0,1517 en el paso 750 (minimo) y subio ligeramente a 0,1539 en el paso 1.500. Se eligio el checkpoint de 750 pasos por inspeccion visual, al quedar mas cerca del modelo base.

## Capacidades
- Transferencia de estilo condicionada por texto: aplica patrones de rayas diagonales rojas y blancas o remolinos de menta sobre el sujeto descrito en el prompt.
- Preservacion de la forma: los objetos, animales y personas mantienen su silueta; la ropa y la armadura reciben el patron mientras las caras permanecen sin el.
- Control de intensidad: a fuerza 0,5 aparecen bandas rojas y blancas; a partir de 0,75 la mayor parte de la superficie muestra el remolino de menta; a 1,25 el sujeto queda cubierto por completo.
- Compatibilidad con prompts: el LoRA funciona anteponiendo `candy cane stripes` a un caption escrito como se haria sin el adaptador; sin la frase activadora, la salida se mantiene cercana al modelo base.
- Ajuste de color: el rojo y el blanco sustituyen al color principal del sujeto donde cae el patron, mientras los detalles pequenos (cola amarilla, cabeza verde, pico) conservan su color.
- Generacion de imagen pixel art a 32x32 (prefijo `pixel art, 32px,` anadido por `generate.py`).
- Sin capacidades de tool calling, agentes, vision o audio: es un adaptador exclusivamente text-to-image.

## Casos de uso
- Generacion de sprites tematicos navidenos: anteponiendo `candy cane stripes` a captions de objetos, el modelo produce sprites de 32x32 con aspecto de caramelo de menta, adecuados para packs de assets estacionales.
- Prototipado rapido de variantes de estilo: para un mismo caption y una misma semilla, la fuerza del LoRA permite obtener desde bandas sutiles (0,5) hasta cobertura total (1,25) sin retocar el prompt.
- Integracion en pipelines de ComfyUI: el nodo LoRA del paquete Pixel Art Nodes permite aplicar el adaptador a flujos de generacion existentes sobre Solstice 62M.
- Creacion de conjuntos de datos de estilo: combinando captions y fuerzas, se pueden generar pares de imagenes para entrenar clasificadores o modelos de estilo adicionales.
- Demos e ilustraciones para videojuegos indie: la salida en 32x32 encaja en tilesets y spritesheets de juegos retro sin reescalado.
- Educacion y experimentacion con LoRA: con 2,5 M de parametros y un recetario completo en `train-config.json`, sirve como ejemplo reproducible de adaptacion de estilo sobre un modelo pequeno de 62 M.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: 1,0 a 1,4 GB de memoria GPU ejecutando con el codificador de texto alternativo `--text-encoder prism-60m` (Solstice Prism 60M), segun la model card, lo que permite omitir la descarga del codificador gated.
- GPU recomendadas: no se especifican; por el rango de memoria necesario, el modelo cabe en GPU de consumo actuales.
- Cabe en GPU de consumo: si, con al menos 1,4 GB de VRAM disponible segun la cifra anterior.
- Opciones de despliegue: script `generate.py` del modelo base; nodo LoRA en ComfyUI mediante `comfyui-pixel-art-nodes`; vLLM, llama.cpp, Ollama y TGI no estan soportados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Candy Cane Stripes LoRA (este modelo) | 2,5 M (LoRA, rango 16) | No disponible | Perdida de validacion 0,1517 en paso 750 | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Otros LoRA de Solstice 62M | No disponible | No disponible | No disponible | Apache 2.0 segun el repositorio base | Listados en Hugging Face bajo `base_model:adapter:ThalisAI/solstice-62m-pixel-art` |
| Solstice 62M (modelo base) | 62 M | No disponible | Perdida de validacion 0,1659 | No disponible en la informacion proporcionada | Hugging Face (`ThalisAI/solstice-62m-pixel-art`) |
| Krea 2 + Krea-2-Pixel-Art-LoRAs (herramienta usada para generar datos) | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada | Hugging Face (`ThalisAI/Krea-2-Pixel-Art-LoRAs`) |

## Limitaciones y advertencias
- El LoRA encaja solo con los pesos de Solstice 62M release d62-1211 (modelo Regular); no es portable a otras versiones ni a otros modelos base.
- En los modelos Turbo el efecto puede ser mas fuerte de lo esperado, requiriendo bajar la fuerza.
- El patron sustituye el color principal de los sujetos alli donde aparece; sujetos marrones o verdes cambian mas que los claros.
- Sin la frase activadora `candy cane stripes`, el adaptador apenas modifica la salida, pero con la frase y sin entrenamiento de estilo el modelo base anade bandas rojas y blancas planas, lo que puede confundir en evaluaciones.
- No hay datos sobre sesgos, idiomas soportados ni rendimiento cuantitativo; la evaluacion reportada es visual y sobre dos semillas (42 y 43).
- Licencia Apache 2.0 permitida para uso comercial, pero el uso conjunto con un codificador de texto gated depende de las condiciones de ese componente.
- Las cifras de VRAM (1,0 a 1,4 GB) provienen de la model card y no han sido verificadas con mediciones independientes.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/ThalisAI/solstice-candy-cane-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=candy-cane
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio del autor: https://github.com/thalismind
- Nodos ComfyUI Pixel Art: https://github.com/thalismind/comfyui-pixel-art-nodes
- Codificador de texto alternativo: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
