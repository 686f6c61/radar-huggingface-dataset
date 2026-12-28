# ThalisAI/solstice-princess-zelda-lora

## Resumen

Solstice Princess Zelda LoRA es un adaptador LoRA de bajo rango desarrollado por ThalisAI para el modelo de generacion de imagenes Solstice 62M, especializado en pixel art. Permite generar sprites y retratos de la princesa Zelda de la saga The Legend of Zelda en formato 32x32 píxeles, con seis conjuntos de ropa distintos y diferentes vistas y poses. El adaptador se publica en formato safetensors (fp32 y bf16) y se carga sobre el modelo base ThalisAI/solstice-62m-pixel-art sin que los pesos del modelo base se modifiquen.

El modelo resuelve un problema concreto: introducir un personaje concreto con coherencia visual en un pipeline de pixel art de tamano reducido (62 millones de parametros) sin reentrenar el modelo base. Es relevante para desarrolladores que generan assets 2D de estilo retro para videojuegos, prototipado o ilustracion de bajo coste computacional, y que necesitan incorporar personajes reconocibles o bien definidos en un modelo ligero.

La ficha se publica con fecha del 27 de diciembre de 2026 y el repositorio ocupa 0.0 GB, sin descargas ni likes registrados. La arquitectura detallada del adaptador (rank, capas objetivo, archivos) se describe en la model card; los parametros exactos del adaptador no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre un modelo de difusion text-to-image (Solstice 62M) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 62 millones) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de generacion de imagenes, no aplica contexto textual) |
| Tipos de cuantizacion | No disponible; se ofrecen pesos en fp32 y bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (solo sobre los pesos del adaptador) |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango que se aplica sobre el modelo base Solstice 62M Pixel Art. Segun la model card, la version 1.0 (etiquetada d62-1224) se entreno con rank y alpha 16 sobre capas de atencion y MLP, incluyendo los dos bloques de pixeles 32x32 (configuracion `all+pix`), con un 50% de prior preservation (sprites ordinarios generados por el modelo base sin el nombre del personaje). El optimizador fue AdamW con tasa de aprendizaje 2e-4 (100 pasos de calentamiento y luego constante), batch 16 y mirroring activado. Posteriormente los pesos se redujeron a rank 8 mediante el comando `reduce` del trainer de la release.

Los datos de entrenamiento fueron sprites sinteticos generados con Krea 2, con el LoRA de pixel art de ThalisAI y adaptadores de personajes de la comunidad, aproximadamente un 10% reservados para validacion. El entrenamiento alcanzo el paso 5.000 de 5.000 (ultimo checkpoint, seleccionado por inspeccion visual). La perdida de validacion paso de 0.1629 a 0.0856. Sobre 156 sprites ordinarios reservados generados por el modelo base sin el nombre del personaje, la perdida cambio un +0.2% respecto al base, lo que mide deriva (drift) del modelo base y no el parecido con el personaje. Existe tambien una version beta (d62-1211) correspondiente al paso 5.000 de 10.000.

## Capacidades

- Generacion de imagenes text-to-image de sprites y retratos en pixel art 32x32.
- Representacion del personaje Princess Zelda con seis conjuntos de ropa: tunica azul con mallas negras, vestido blanco, capa verde, vestido morado, abrigo azul marino y abrigo de invierno rojo.
- Diferentes vistas: frontal, lateral, tres cuartos posterior y de espaldas.
- Poses y proporciones configurables: `game proportions` (cabeza mas grande, cuerpo mas corto) y `film proportions` (figura mas alta).
- Retratos y bustos con vista frontal o lateral.
- Integracion con el nodo LoRA de Pixel Art Nodes para ComfyUI y con el script `generate.py` del modelo base.
- Compatible tanto con la variante Regular (normal) como con Turbo del modelo base.
- No se dispone de información sobre tool calling, agentes, capacidades multilingues, ni modos de razonamiento.

## Casos de uso

- Generacion de sprites para videojuegos 2D indie: el adaptador produce sprites 32x32 de Zelda en diversas ropas y vistas, listos para integrarse en hojas de sprites de un juego retro; el modelo base de 62M permite generar cientos de assets en hardware de consumo.
- Prototipado rapido de personajes conocidos: para equipos que iteran ideas visuales antes de encargar arte final, el LoRA permite generar al personaje en segundos con prompts reutilizables y semillas reproducibles.
- Creacion de retratos pixel art para fichas de personaje o dialogos: la variante `portrait` o `bust` produce caras reconocibles en 32x32 utiles para iconos de interfaz o cuadros de dialogo.
- Ilustracion para contenido editorial o articulos sobre retro gaming: el adaptador da una salida consistente del personaje para cabeceras o imagenes de apoyo.
- Set de variantes estacionales con un mismo personaje: los seis conjuntos de ropa permiten generar una serie tematica manteniendo coherencia de identidad, cambiando solo el prompt.
- Integracion en flujos de ComfyUI: mediante el nodo LoRA de Pixel Art Nodes, se puede automatizar la generacion por lotes de sprites con distintos prompts, semillas y controles, ideal para generar datasets o catalogos de assets.
- Comparacion con el modelo base: el LoRA permite entrenar estilos de personaje concretos sobre un modelo ligero de 62M, util para experimentos de research en adaptacion de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye metricas de entrenamiento: perdida de validacion 0.1629 → 0.0856, y cambio de perdida de +0.2% sobre 156 sprites ordinarios reservados (drift frente al base). Estas metricas miden deriva del modelo base y no fidelidad al personaje; no son comparables con benchmarks publicos de generacion de imagenes.

## Requisitos de hardware

- Los pesos del adaptador son de bajo tamano (fp32 y bf16; el repositorio ocupa 0.0 GB segun Hugging Face, aunque los archivos de pesos estan presentes en el repo).
- El requisito real lo marca el modelo base Solstice 62M (62 millones de parametros), por lo que deberia caber en cualquier GPU de consumo con VRAM moderada; no se especifica un minimo de VRAM en la informacion proporcionada.
- Opciones de despliegue: el script `generate.py` del modelo base (desde el checkout del base) y el nodo LoRA de Pixel Art Nodes en ComfyUI.
- No se dispone de datos de latencia ni throughput.
- No se especifican GPU recomendadas (A100, H100, RTX 4090, etc.) en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| Solstice Princess Zelda LoRA (ThalisAI) | LoRA sobre base de 62M | text-to-image pixel art 32x32 | Apache 2.0 (adaptador) | Hugging Face (ThalisAI) |
| Solstice 62M Pixel Art (base) | 62M | text-to-image pixel art generico | No disponible en la ficha | Hugging Face (ThalisAI) |
| Krea-2-Pixel-Art-LoRAs (ThalisAI) | No disponible | LoRAs de pixel art sobre Krea 2 | No disponible | Hugging Face (ThalisAI) |

No hay modelos directamente comparables documentados en la informacion proporcionada. El LoRA esta disenado especificamente para el modelo base Solstice 62M; no es compatible con otros modelos de difusion.

## Limitaciones y advertencias

- Propiedad intelectual: Princess Zelda es un personaje de Nintendo (The Legend of Zelda). El repositorio no esta afiliado ni respaldado por Nintendo y la licencia Apache 2.0 de los pesos del adaptador no concede derechos sobre el personaje, nombre o imagen. En especial, el uso comercial exige revisar las normas aplicables.
- Los sprites de entrenamiento fueron imagenes sinteticas generadas con Krea 2, el LoRA de pixel art de ThalisAI y adaptadores comunitarios; no se incluyen frames de juego ni imagenes de origen.
- Consistencia de la cara: la model card advierte que para una cara mas consistente conviene pedir `bust` en tunica azul; un retrato sonriente puede recortar el pelo y las orejas.
- Vistas: una vista de espaldas sin matiz puede salir como vista frontal; una vista tres cuartos posterior puede salir como vista lateral.
- Contaminacion del prompt: el arquero sin nombre puede adoptar el color de pelo de Zelda.
- Deriva del modelo base: se midio +0.2% de cambio de perdida sobre 156 sprites ordinarios; esta metrica evalua drift, no parecido al personaje.
- Uso recomendado: strength 1.0 y colocar `Princess Zelda` al principio del prompt.
- La version 1.0 corresponde al ultimo checkpoint (paso 5.000) seleccionado visualmente; no hay garantias de calidad fuera de las condiciones de entrenamiento.
- Licencia del modelo base y del LoRA de pixel art de Krea 2: sus avisos legales aplican por separado.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/ThalisAI/solstice-princess-zelda-lora
- Modelo base Solstice 62M Pixel Art: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=princess-zelda
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Krea-2-Pixel-Art-LoRAs: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
