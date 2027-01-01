# ThalisAI/solstice-android-18-lora

## Resumen

Solstice Android 18 LoRA es un adaptador LoRA de bajo rango (rank y alpha 16) publicado por ThalisAI para el modelo de generacion de imagen text-to-image Solstice 62M en su variante pixel art. Su funcion es incorporar al modelo base la capacidad de generar sprites y retratos pixel art de 32×32 del personaje Android 18 en cinco conjuntos de ropa distintos y en varios encuadres (portrait, bust, waist-up y full body), con proporciones de videojuego o de pelicula.

El adaptador se publica como archivos safetensors en fp32 y bf16 (repo de 0,1 GB) y es compatible con el modelo base en sus variantes Regular y Turbo, asi como con tres codificadores de texto distintos: Prism 60M, Prism 140M y T5Gemma 2B. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales conocidas.

Su relevancia actual es acotada pero concreta: demuestra un flujo de entrenamiento de LoRA sobre un modelo difusor pequeno (62M de parametros) orientado a pixel art, con preservacion previa del 50% para limitar el drift sobre prompts ajenos al personaje y con metricas de validacion publicadas (perdida de validacion de 0,1473 a 0,0729; drift del +1,4% sobre sprites ordinarios del modelo base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo text-to-image Solstice 62M |
| Parametros totales | No disponible (adaptador LoRA de rank 16 y alpha 16; el modelo base tiene 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32 y bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`android-18.safetensors` en fp32 y `android-18.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rank 16 y alpha 16 aplicado sobre las capas de atencion y MLP del modelo base Solstice 62M pixel art. Se entreno con AdamW a una tasa de aprendizaje de 2e-4 (100 pasos de warmup y despues constante), batch 16 y mirroring activado, durante 5.000 pasos de un total de 5.000 (version d62-1224, publicada en el directorio raiz del repo). Existe tambien una version beta (d62-1211) en el subdirectorio `d62-1211/`, correspondiente al paso 1.500 de 2.000.

Los datos de entrenamiento fueron sprites sinteticos generados con Krea 2, con aproximadamente un octavo reservado para validacion. Se aplico un 50% de preservacion previa (sprites ordinarios generados por el modelo base 1.0 sin el nombre del personaje) para reducir el olvido catastrofico. Cada caption de entrenamiento se codifico con uno de tres codificadores de texto elegidos al azar: T5Gemma 2B para la mitad de las filas, Prism 60M para un cuarto y Prism 140M para el otro cuarto. La perdida de validacion bajo de 0,1473 a 0,0729 (minimo de 0,0712 en el paso 3.500) y el drift medido sobre sprites ordinarios del modelo base sin el nombre fue de +1,4%, por debajo del umbral del 3% que el autor considera aceptable.

## Capacidades

- Generacion de sprites pixel art de 32×32 del personaje Android 18, en cinco conjuntos de ropa predefinidos (vestido vaquero con mangas a rayas, chandal rosa, camiseta blanca con mangas negras, vestido negro de noche y top blanco con shorts vaqueros).
- Control de encuadre mediante palabras de framing: `portrait`, `bust`, `waist-up` y `full body`.
- Control de proporciones mediante `game proportions` (cabeza mas grande y cuerpo mas corto) y `film proportions` (figura mas alta).
- Compatibilidad con el modelo base en modo Regular y Turbo, y con los codificadores de texto Prism 60M, Prism 140M y T5Gemma 2B.
- Activacion mediante prompt, con el nombre `Android 18` al inicio del prompt; strength recomendado de 1.0.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Generacion de sprites para videojuegos 2D: el adaptador produce hojas de personaje de 32×32 con cinco vistas y cinco conjuntos de ropa de forma consistente a partir de prompts de texto, lo que permite poblar assets de personaje sin modelado manual.
- Prototipado rapido de personajes en estudios pequenos: con el modo Turbo de 20 pasos y el codificador Prism 60M se obtienen variantes de personaje en segundos, adecuadas para iterar sobre diseno antes de encargar arte final.
- Creacion de retratos y bustos para dialogos o UI de juego: las palabras de framing `portrait` y `bust` generan recortes de cara y hombros que se pueden usar directamente en cajas de dialogo.
- Generacion de variantes de vestuario para un mismo personaje: los cinco outfits documentados permiten mantener coherencia de personaje entre escenas o niveles con cambios de ropa.
- Integracion en pipelines de ComfyUI: el adaptador se carga mediante el nodo LoRA de Pixel Art Nodes, lo que permite encadenarlo con otros nodos de postproceso o upscaling en un flujo de produccion.
- Evaluacion y experimentacion con LoRA sobre modelos difusores pequenos: el repositorio publica configuracion de entrenamiento (`train-config.json`), prompts exactos (`prompts.txt`) y metricas de validacion, lo que lo convierte en un caso de estudio reproducible para investigacion sobre fine-tuning de difusores de 62M.
- Generacion de assets para prototipos de apps o demos: al ser un modelo de 62M con adaptador de 0,1 GB, se puede ejecutar en hardware modesto para generar iconos o avatares pixel art en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor publica unicamente metricas de entrenamiento y validacion del adaptador:

| Metrica | Valor |
|---|---|
| Save publicado | 5.000 pasos de una ejecucion de 5.000 |
| Tamano LoRA | rank 16, alpha 16 |
| Perdida de validacion | 0,1473 → 0,0729 (minimo 0,0712 en el paso 3.500) |
| Drift sobre sprites ordinarios del modelo base | +1,4% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo base de 62M de parametros con adaptador LoRA de 0,1 GB, la huella es muy reducida y cabe en GPU consumer de gama baja.
- GPU recomendadas: no disponible; por el tamano del modelo, cualquier GPU consumer moderna (incluidas RTX 3060, RTX 4060 o superiores) es suficiente.
- Cabe en GPU consumer: si, dado el tamano del modelo base (62M) y del adaptador (0,1 GB).
- Opciones de despliegue: script `generate.py` del repositorio del modelo base; nodo LoRA de Pixel Art Nodes para ComfyUI. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo text-to-image).
- Latencia y throughput estimados: no disponible; el autor menciona que el modo Turbo de 20 pasos con Prism 60M es la configuracion por defecto y que el modo Regular con T5Gemma 2B es mas lento, sin cifras concretas.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la misma categoria (LoRA de personaje sobre difusor pixel art de 62M).

## Limitaciones y advertencias

- El adaptador esta especializado en un unico personaje (Android 18) y en un unico estilo (pixel art de 32×32); fuera de ese dominio su efecto es limitado o puede introducir cambios no deseados.
- El propio autor documenta drift sobre prompts ajenos al personaje: en las comparativas sin el nombre, un caballero pierde el escudo, un musico cambia de cara y violin, y una manzana gana destellos verdes. Aunque el drift medido es del +1,4%, existe.
- Sin el nombre del personaje en el prompt, el vestido vaquero y las mangas a rayas se mantienen como conjunto sin cabeza y el pelo rubio corto no aparece; es necesario incluir `Android 18` al inicio del prompt.
- En poses de carrera, las piernas pueden solaparse; el autor recomienda probar una segunda semilla.
- El resultado depende del codificador de texto y del modo del modelo base (Regular o Turbo); las imagenes de muestra usan Turbo 20 pasos con Prism 60M.
- T5Gemma 2B es una descarga con acceso restringido (gated), lo que anade friccion al uso del modo Regular de calidad completa.
- Licencia Apache 2.0: permite uso comercial, pero el personaje Android 18 es propiedad intelectual de terceros (franquicia Dragon Ball), lo que puede afectar al uso comercial de las imagenes generadas con ese personaje.
- No hay informacion disponible sobre sesgos, idiomas soportados ni evaluaciones de calidad subjetiva independientes.

## Enlaces

- Repositorio Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-android-18-lora
- Modelo base Solstice 62M pixel art: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Nodos de ComfyUI para pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
