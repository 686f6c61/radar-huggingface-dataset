# ThalisAI/solstice-mavis-dracula-lora

## Resumen

Solstice Mavis Dracula LoRA es un adaptador de bajo rango (LoRA) para generacion de imagenes de pixel art, desarrollado por ThalisAI sobre su modelo base Solstice 62M, un modelo de difusion de 62 millones de parametros especializado en sprites y retratos de 32×32 píxeles. El adaptador incorpora el personaje Mavis Dracula con seis conjuntos de ropa distintos y vistas de cuerpo completo (frontal y trasera) y retrato.

El modelo resuelve un problema muy concreto: generar sprites coherentes de un personaje concreto dentro de un pipeline de pixel art de baja resolucion, manteniendo consistencia de diseno entre vistas y variantes de vestuario. Es relevante porque demuestra que un LoRA de rango 16 sobre un modelo de difusion de apenas 62M de parametros puede fijar un personaje con fidelidad visual suficiente para prototipado de videojuegos, sin necesidad de modelos de miles de millones de parametros.

El adaptador es compatible tanto con la variante Regular (normal) como con la variante Turbo del modelo base, y con tres codificadores de texto distintos: Solstice Prism 60M, Prism 140M y T5Gemma 2B. La fuerza recomendada de aplicacion es 1.0 y el disparador es la cadena "Mavis Dracula" al inicio del prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion Solstice 62M; rank 16, alpha 16, aplicado a capas de atencion y MLP |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 62M de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion text-to-image; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | Pesos publicados en fp32 y bf16 (safetensors); no se documentan cuantizaciones GGUF ni int8/int4 |
| Idiomas soportados | No disponible (prompts en ingles en todos los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`mavis-dracula.safetensors` en fp32 y `mavis-dracula.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado a las capas de atencion y MLP del modelo base Solstice 62M, que es un modelo de difusion text-to-image especializado en pixel art de 32×32. El entrenamiento se realizo sobre sprites sinteticos generados con Krea 2, incluyendo cuerpo completo y retratos, con aproximadamente un octavo de los datos reservado para validacion.

La configuracion de entrenamiento usa preservacion previa del 50% (sprites ordinarios generados por el modelo base sin el nombre del personaje), optimizador AdamW con tasa de aprendizaje 2e-4 (100 pasos de warmup y luego constante), tamano de batch 16 y aumento por espejo activado. Cada caption de entrenamiento fue codificada por uno de tres codificadores de texto elegidos al azar: T5Gemma 2B para la mitad de las filas, Prism 60M para una cuarta parte y Prism 140M para la otra cuarta parte. El adaptador se publica con su rango completo de entrenamiento tras 5.000 pasos de 5.000, validado lado a lado con T5Gemma 2B y Prism 60M.

## Capacidades

- Generacion de sprites de pixel art de 32×32 píxeles del personaje Mavis Dracula en seis conjuntos de ropa distintos.
- Vistas de cuerpo completo frontal y trasera, y retrato (cabeza y hombros) en vista de tres cuartos.
- Control de proporciones mediante palabras clave en el prompt: `game proportions` (cabeza mas grande y cuerpo mas corto), `film proportions` (figura mas alta) y sin palabra clave para retratos.
- Control de pose y orientacion mediante texto: `standing`, `front view`, `side view facing left`, `three-quarter view facing left`, `facing the viewer`, prompts de asiento (`seated`).
- Compatibilidad con Turbo 20-step y Regular, y con los codificadores de texto Prism 60M, Prism 140M y T5Gemma 2B.
- Disparador unico `Mavis Dracula` como primera cadena del prompt, a fuerza 1.0 por defecto.
- Reproducibilidad mediante `--seed` (los ejemplos usan seed 0 para vistas frontales y seed 1 para traseras y retratos).
- Integracion con nodo LoRA de Pixel Art Nodes para ComfyUI y con el script `generate.py` del modelo base.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de audio o vision; es exclusivamente text-to-image.

## Casos de uso

- Prototipado de personajes para videojuegos: generar hojas de sprites en cinco vistas (frontal y trasera de juego, frontal y trasera de pelicula, y retrato) del mismo personaje manteniendo coherencia de diseno entre ellas, lista para integrar en un atlas de texturas.
- Generacion de variantes de vestuario: producir el mismo personaje con seis conjuntos de ropa predefinidos (vestido de cuello alto negro con medias rayadas rojas, vestido gotico largo, sueter morado con vaqueros, abrigo rojo de viaje, vestido de gala morado con motivos de murcielago, chaqueta roja y negra con alas) para menus de seleccion de personaje o fichas de rol.
- Integracion en flujos de trabajo de ComfyUI: usar el nodo LoRA de Pixel Art Nodes para encadenar el adaptador dentro de grafos de generacion existentes con el modelo base Solstice 62M.
- Iteracion rapida de diseno en artistas independientes: gracias a los 62M de parametros del modelo base y al adaptador bf16 (mitad de tamano que fp32, repo de 0.1 GB), el coste de experimentacion es bajo y cabe en hardware modesto.
- Generacion de retratos de personaje para dialogos: prompts de tipo `Mavis Dracula, black turtleneck, head-and-shoulders portrait, three-quarter view facing left` para obtener avatares de 32×32 coherentes con el resto de sprites.
- Validacion comparativa frente al modelo base: la model card incluye comparativas con el modelo base sin adaptador (imagenes `base-model.png` y `untriggered.png`) para evaluar que cambia el LoRA en prompts no relacionados con el personaje, util para auditoria de adaptadores.
- Educacion e investigacion sobre LoRA en modelos de difusion de baja escala: la configuracion completa de entrenamiento (`train-config.json`) y el script de generacion (`prompts.txt`, `generate.py`) publicados permiten reproducir el procedimiento en un caso didactico de 62M de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye metricas cuantitativas (FID, CLIP score, LPIPS, MMLU ni equivalentes para difusion). Solo aporta valiacion visual cualitativa: las imagenes comparativas entre el adaptador a 1.0 y el modelo base con los mismos prompts y semillas, y observaciones cualitativas del autor sobre artefactos (el murcielago pequeno se fusiona con la mano en una mancha marron; las alas de murcielago de la chaqueta roja salen claras; desde atras, el pelo bob negro y el vestido negro se confunden en una forma oscura; los prompts `seated` sientan al personaje).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El modelo base tiene 62M de parametros y el repo del adaptador ocupa 0.1 GB; con pesos en fp32 o bf16 la huella de memoria del modelo es pequena y los requisitos dominantes vendran del codificador de texto elegido (Prism 60M, Prism 140M o T5Gemma 2B).
- GPU recomendadas: no disponibles en la informacion proporcionada. El autor no publica requisitos minimos ni configuraciones de GPU concretas.
- Cabe en GPU de consumo: no confirmado; el tamano de 62M de parametros y un adaptador de 0.1 GB sugieren compatibilidad con GPU de consumo, pero no hay dato publicado que lo confirme.
- Opciones de despliegue: script `generate.py` del modelo base (con flags `--text-encoder`, `--lora`, `--prompt`, `--seed`, `--output`), y nodo LoRA del repositorio `comfyui-pixel-art-nodes`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (son frameworks de LLM, no aplicables a un modelo de difusion).
- Latencia y throughput: no disponibles. La model card indica el numero de pasos de muestreo (Turbo 20-step) y que la variante Regular con T5Gemma 2B es mas lenta, sin cifras concretas.

## Comparativa con modelos similares

No se han documentado modelos comparables en la informacion proporcionada. El campo de estudio es un LoRA sobre un modelo de difusion de 62M de parametros no estandar; la model card no menciona alternativas como adaptadores equivalentes sobre modelos de pixel art de otros autores, y no consta que existan otros adaptadores de personaje para el mismo base model Solstice 62M aparte de otros LoRA del propio autor ThalisAI (el repositorio Solstice LoRA Atlas, referenciado en la cabecera, lista varios).

| Criterio | Solstice Mavis Dracula LoRA | Modelo base Solstice 62M | Otras alternativas |
|---|---|---|---|
| Parametros | LoRA de rango 16 sobre base de 62M | 62M | No disponible |
| Contexto / resolucion | 32×32 píxeles | 32×32 píxeles | No disponible |
| Rendimiento | Validacion visual sin metricas | Sin metricas | No disponible |
| Licencia | Apache 2.0 | No disponible en la ficha | No disponible |
| Disponibilidad | Hugging Face, repo de 0.1 GB | Hugging Face | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: la model card no documenta sesgos, pero el personaje esta orientado a la representacion de un unico diseno (Mavis Dracula) con rasgos bobalo negro, tez palida y vestuario femenino; el adaptador no esta disenado para generalizar a otros personajes ni a otras etnias o corporaciones.
- Riesgo de alucinacion visual: el autor documenta artefactos especificos: el murcielago pequeno se fusiona con la mano en una mancha marron, y la parte trasera del personaje fusiona el pelo bob negro con el vestido negro en una unica forma oscura. Los prompts de asiento (`seated`) pueden producir resultados pobres.
- Limitaciones de contexto e idioma: no se documentan idiomas soportados; todos los ejemplos de prompts estan en ingles y el disparador `Mavis Dracula` debe ir al inicio del prompt. No hay garantia de comportamiento con prompts en castellano.
- Restricciones de licencia: el adaptador se distribuye bajo Apache 2.0, pero la licencia del modelo base `ThalisAI/solstice-62m-pixel-art` no consta en la informacion proporcionada; conviene verificar su licencia antes de uso comercial.
- Caveat importante en produccion: el peso se valida a fuerza 1.0 y con semillas concretas (seed 0 para vistas frontales, seed 1 para traseras y retratos); otros valores de fuerza o semilla pueden degradar la fidelidad del personaje. La model card no documenta comportamiento fiable fuera de este rango.
- Dependencia de codificador de texto: T5Gemma 2B es una descarga con acceso restringido (gated), lo que limita el uso de la configuracion de maxima calidad en entornos sin autenticacion.
- Diferencias de nomenclatura: la tabla de outfits completa incluye una correspondencia adicional entre fila y prompt (por ejemplo, `long black gothic gown` en cuerpo completo frente a `black neckline` en retrato); usar el prompt exacto de la tabla de outfits es necesario para reproducir las imagenes de la model card.
- Escala muy pequena: con 62M de parametros y 32×32 píxeles, el modelo no produce texturas de alta resolucion; cualquier uso que exija detalle por encima de 32×32 requerira ampliacion externa y pierde la fidelidad del LoRA.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ThalisAI/solstice-mavis-dracula-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=mavis-dracula
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de ComfyUI para pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
- Configuracion de entrenamiento: `train-config.json` (incluido en el repo de Hugging Face)
- Prompts de ejemplo: `prompts.txt` (incluido en el repo de Hugging Face)
