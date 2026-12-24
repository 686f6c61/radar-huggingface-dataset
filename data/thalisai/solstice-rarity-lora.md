# ThalisAI/solstice-rarity-lora

## Resumen

Solstice Rarity LoRA es un adaptador de bajo rango (LoRA) de estilos para el modelo de generacion de imagenes Solstice 62M, especializado en pixel art. Lo desarrolla ThalisAI (autor: thalismind) y se publica bajo licencia Apache 2.0. Su funcion concreta es anadir un contorno luminoso (glow) de color a los sprites segun la "rareza" del objeto, con cuatro niveles predefinidos: comun (blanco-gris), raro (azul), epico (purpura) y legendario (naranja-dorado).

El adaptador tiene rango 16 y 2,5 millones de parametros, y se aplica sobre los pesos de atencion, MLP y las capas de pixel del modelo base Solstice 62M (release d62-1211). Se entrena con 900 sprites generados a partir de 225 sujetos del propio modelo base, a los que se les anade un glow de dos pixeles mediante una edicion de imagen exacta. El resultado es un control fino del estilo sin modificar los colores, el sombreado ni el contorno oscuro del sprite original.

Es relevante ahora porque demuestra un flujo de trabajo de personalizacion de modelos generativos pequenos (62M de parametros) mediante LoRA, con un caso de uso muy especifico del sector de videojuegos: variantes de iconos y sprites con codificacion visual de rareza, algo que en pipelines de produccion de juegos indie suele requerir tarjetas o scripts de post-procesado. Su publicacion es muy reciente (14 de diciembre de 2026) y el repositorio tiene un tamano de 0,0 GB, lo que indica que los pesos son muy ligeros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base Solstice 62M, un modelo text-to-image de pixel art |
| Parametros totales | 2,5 millones (adaptador LoRA; rango 16) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen); longitud de los prompts no disponible |
| Tipos de cuantizacion | fp32 (archivo `rarity.safetensors`) y bf16 (`rarity.bf16.safetensors`) |
| Idiomas soportados | no disponible (los prompts de ejemplo estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`rarity.safetensors` y `rarity.bf16.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel del decodificador de imagen. Se entrena sobre los pesos concretos del release d62-1211 de Solstice 62M; segun la model card, el adaptador solo encaja con esos pesos. La variante bf16 es la misma LoRA con la mitad de tamano.

El conjunto de datos se construye a partir de sprites generados por el propio modelo base: 225 sujetos dibujados desde captions sin trigger, copiados cuatro veces con un glow de dos pixeles fuera del contorno, una copia por color de tier, lo que da 900 sprites. Cada copia se etiqueta con su tier y con la caption plana, sin un unico trigger obligatorio. Los 225 sprites sin glow actuan como conjunto de continuidad (prior set) para que el modelo no olvide el estilo base. 90 sprites se reservan para validacion y ninguno de los 16 sujetos mostrados en las imagenes de ejemplo pertenece al conjunto de entrenamiento. El reparto de entrenamiento usa AdamW con learning rate 2e-4, batch 16, 3000 pasos y *mirroring* activado; la mitad de cada lote son sprites sin trigger del prior set. La perdida de validacion baja de 0,1980 (modelo base) a 0,0967 en el paso 3000, y seguia descendiendo en la informacion disponible.

## Capacidades

- Generacion de sprites de pixel art con contorno luminoso de color, cuatro tiers diferenciados: `common rarity glow`, `rare rarity glow`, `epic rarity glow` y `legendary rarity glow`.
- Aplicacion selectiva: las captions sin tier dejan el sprite esencialmente igual, por lo que la LoRA puede permanecer cargada para otros sprites.
- El glow sigue el contorno del sujeto, incluidos huecos entre piernas y objetos sostenidos; los sujetos que llenan el encuadre tienen menos espacio para el efecto.
- Los colores, el sombreado y el contorno oscuro del sprite base se mantienen; la pose puede variar ligeramente con la misma semilla.
- No se han documentado capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio en la informacion disponible. Es un modelo texto-a-imagen.

## Casos de uso

- Generacion de iconos con rareza para juegos RPG o de coleccion: poner `epic rarity glow, red mushroom with white spots` en la caption genera un sprite con contorno purpura listo para la interfaz de inventario, sin post-procesado manual en la pipeline.
- Produccion de assets en lote: con 3000 pasos de entrenamiento y soporte de control por fuerza de LoRA (0,75 a 1,0), se pueden generar conjuntos de sprites coherentes para varias rarezas manteniendo la semilla y la caption.
- Prototipado rapido de tiendas o loot boxes: los cuatro tiers mapeados a colores (blanco-gris, azul, purpura, naranja-dorado) permiten iterar visualmente sobre la jerarquia de rareza de un catalogo de objetos.
- Integracion en ComfyUI: la LoRA se carga con el nodo LoRA de Pixel Art Nodes, lo que facilita encadenarla con flujos existentes de generacion de pixel art y validar variantes de rareza en un grafo visual.
- Generacion con recursos muy limitados: combinada con Solstice Prism 60M como text encoder (opcion `--text-encoder prism-60m`), el conjunto funciona en 1,0 a 1,4 GB de memoria GPU, adecuado para portatiles o entornos de desarrollo sin GPU de gama alta.
- Evaluacion de estilos en un atlas: el proyecto publica un LoRA Atlas y un Embedding Atlas, utiles para comparar el efecto de esta LoRA frente a otras del mismo modelo base antes de adoptarla en produccion.
- Documentacion y catalogos de assets internos: mantener la LoRA cargada y activar el tier solo cuando haga falta genera sistematicamente sprites con y sin glow coherentes con la misma semilla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos cuantitativos publicados son de entrenamiento: perdida de validacion en sprites retenidos de 0,1980 para el modelo base frente a 0,0967 en el paso 3000 de la LoRA, con descenso aun en curso segun el autor.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa para la LoRA aislada; el modelo base mas la LoRA con el text encoder `prism-60m` se ejecuta en 1,0 a 1,4 GB de memoria GPU segun la model card.
- GPU recomendadas: no disponibles; por el rango de memoria, cabe en GPU consumer de gama media y alta (incluidas NVIDIA RTX 20/30/40 y superiores con al menos 2 GB de VRAM libre) y en cualquier GPU de centro de datos (A100, H100) sin necesidad de optimizacion adicional.
- Si cabe en consumer GPU: si, dentro del rango de 1,0 a 1,4 GB citado con el text encoder Prism 60M. El text encoder por defecto esta restringido en Hugging Face.
- Opciones de despliegue: script `generate.py` del modelo base con `--lora` y `--lora-strength`; ComfyUI mediante el nodo LoRA de Pixel Art Nodes. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplica, es texto-a-imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Rarity LoRA | LoRA de estilo sobre modelo de pixel art | 2,5M (rango 16) | no aplica | Apache 2.0 | Hugging Face (ThalisAI) |
| Solstice 62M (modelo base) | Text-to-image de pixel art | 62M | no aplica | no disponible en la informacion | Hugging Face (ThalisAI) |
| Otras LoRA de Solstice 62M | LoRA de estilo | no disponible | no aplica | no disponible | LoRA Atlas y Hugging Face |

No se dispone de datos de rendimiento ni de modelos alternativos comparables fuera del ecosistema Solstice en la informacion proporcionada.

## Limitaciones y advertencias

- **Compatibilidad estricta de pesos:** la LoRA solo encaja con los pesos del release d62-1211. Usarla con otra version o con otros modelos no esta soportado.
- **Fuerza de aplicacion:** funciona entre 0,75 y 1,0; a 0,5 el glow es mas fino y un tier puede tomar el color de otro. A 0,25 y 0,5 algunos sujetos no muestran glow o lo muestran mal coloreado.
- **Una sola rareza por prompt:** no se probo la combinacion de varios tiers en una misma caption.
- **Pose variable:** aunque los colores, el sombreado y el contorno oscuro se conservan, la pose puede desplazarse ligeramente con la misma semilla.
- **Sprites demasiado grandes:** los sujetos que llenan el encuadre tienen menos espacio para el glow; durante el entrenamiento se descartaron sprites demasiado grandes para el efecto.
- **Modelos Turbo:** segun la model card, el efecto puede ser mas fuerte en las variantes Turbo del modelo base, por lo que conviene bajar la fuerza si se sobrepasa.
- **Idiomas:** no hay informacion sobre soporte multilingue; los ejemplos de la model card son en ingles y el script `generate.py` anade automaticamente el prefijo `pixel art, 32px, `.
- **Text encoder gated:** el codificador de texto por defecto del modelo base requiere aceptar condiciones de acceso en Hugging Face; la alternativa documentada es Solstice Prism 60M.
- **Riesgo de alucinacion de sprites:** al ser un modelo generativo de imagenes pequeno, no hay garantia de que el objeto pedido en la caption se represente fielmente; la model card no documenta tasas de acierto.
- **Sesgos:** no hay informacion sobre sesgos del conjunto de entrenamiento ni evaluaciones al respecto.
- **Licencia:** Apache 2.0 permite uso comercial, pero conviene revisar tambien la licencia del modelo base Solstice 62M, que no aparece en la informacion proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ThalisAI/solstice-rarity-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder alternativo (Solstice Prism 60M): https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=rarity
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Fermin autor: https://github.com/thalismind
- Todas las LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
