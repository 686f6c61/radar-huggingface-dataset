# ThalisAI/solstice-nico-robin-lora

## Resumen

Solstice Nico Robin LoRA v2 es un adaptador LoRA de bajo rango (rank 16) entrenado sobre el modelo base ThalisAI/solstice-62m-pixel-art, un modelo de difusion text-to-image de 62 millones de parametros especializado en pixel art. Lo desarrolla ThalisAI y genera sprites y retratos en 32x32 pixeles del personaje Nico Robin (One Piece) en seis conjuntos de ropa distintos y cinco vistas por conjunto (game front, game rear, film front, film rear y retrato). El adaptador es compatible tanto con la variante Regular como con la Turbo del modelo base y con los encoders de texto Prism 60M, Prism 140M y T5Gemma 2B.

Su relevancia practica es que demuestra un flujo de personalizacion de un modelo de difusion compacto (62M de parametros, repo de 0,1 GB) con un LoRA de un solo fichero safetensors, lo que permite generar sprites de un personaje concreto en equipos de consumo y con latencia baja. El adaptador ocupa un espacio minimo y se aplica sin reentrenar el modelo base, lo que lo hace util para pipelines de generacion de assets de videojuego por lotes.

La informacion disponible no incluye datos de idiomas soportados, benchmarks comparativos con otros modelos ni requisitos de hardware publicados, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion text-to-image; no se especifica la arquitectura interna del modelo base |
| Parametros totales | Modelo base: 62M de parametros; LoRA: rank 16, alpha 16 (no se detalla el numero exacto de parametros del adaptador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se ofrecen pesos fp32 y bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`nico-robin.safetensors` en fp32 y `nico-robin.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El LoRA se entrena sobre el modelo base Solstice 62M (version 1.0, d62-1224), que usa un pipeline de difusion text-to-image con encoders de texto intercambiables. El adaptador aplica rank y alpha 16 en las capas de atencion y MLP, se publica a su rango completo entrenado y emplea preservacion previa del 50% (sprites ordinarios generados por el modelo base sin la palabra clave del personaje). El entrenamiento uso optimizador AdamW con tasa de aprendizaje 2e-4, 100 pasos de calentamiento y luego tasa constante, batch 16 y data augmentation por espejo. Los datos son sprites sinteticos generados con Krea 2, con aproximadamente un octavo reservado para validacion. Cada caption de entrenamiento se codifico aleatoriamente con uno de tres encoders: T5Gemma 2B (mitad de las filas), Prism 60M (un cuarto) y Prism 140M (un cuarto).

La version publicada en la raiz del repositorio corresponde al paso 5.000 de 5.000 de la ejecucion. La perdida de validacion paso de 0,1228 a 0,0694, con minimo de 0,0687 en el paso 4.250. Sobre sprites ordinarios no relacionados generados por el modelo base, la perdida cambio un +1,2% respecto al base (criterio de deriva aceptable: por debajo del 3%). Existe tambien una version beta (d62-1211, paso 1.250 de 2.000) en el subdirectorio `d62-1211/`.

## Capacidades

- Generacion de sprites pixel art en 32x32 pixeles con cinco vistas por personaje: game front, game rear, film front, film rear y retrato.
- Generacion de retratos de busto o de medio cuerpo con prompt de tipo portrait y vistas de 3/4.
- Control de proporciones: `game proportions` (cabeza mayor y cuerpo mas corto), `film proportions` (figura mas alta) o ninguna para retratos.
- Personalizacion de personaje: seis conjuntos de ropa documentados (blusa azul, kimono Wano violeta, chaqueta khaki, vestido esmeralda, bikini morado y halter negro).
- Compatibilidad con dos modos del modelo base: Regular (calidad completa, con T5Gemma 2B) y Turbo (20 pasos, con Prism 60M por defecto).
- Compatibilidad con los encoders de texto Prism 60M, Prism 140M y T5Gemma 2B.
- Funcionamiento sin la palabra clave "Nico Robin": actua como control de estilo y altera solo detalles menores en prompts no relacionados (segun los ejemplos publicados).
- No dispone de tool calling, modo thinking, vision, audio ni capacidades de agente; es un modelo text-to-image puro.

## Casos de uso

- Generacion de assets para videojuegos indie: permite producir hojas de sprites de un personaje con vistas front/back y retrato a partir de prompts de texto, en 32x32, lo que reduce el trabajo de pixel art manual para prototipos.
- Prototipado rapido de personajes: con `game proportions` y `film proportions` se pueden generar variantes de estilo y comprobar visualmente la coherencia del diseno antes de encargar el sprite final.
- Variantes de vestuario por lotes: los seis conjuntos documentados permiten generar un catalogo de apariencias del mismo personaje manteniendo coherencia de identidad, usando la misma seed y cambiando solo el prompt de ropa.
- Retratos para dialogos o interfaces: los prompts de tipo `head-and-shoulders portrait` y vista 3/4 generan iconos de dialogo o avatares coherentes con el sprite de cuerpo completo.
- Integracion en ComfyUI: el nodo LoRA de Pixel Art Nodes permite aplicar el adaptador dentro de un grafo de nodos para generar variaciones en serie y comparar seeds.
- Generacion de material de referencia para animacion: las vistas front y rear sirven como base para dibujar fotogramas de animacion de caminar o correr.
- Evaluacion y docencia sobre LoRA: el repositorio incluye configuracion de entrenamiento, prompts exactos y metricas de deriva, por lo que sirve como ejemplo reproducible de fine-tuning con preservacion previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos son de entrenamiento: perdida de validacion 0,1228 -> 0,0694 (minimo 0,0687 en el paso 4.250) y un aumento del +1,2% de perdida sobre sprites no relacionados del modelo base.

## Requisitos de hardware

- El modelo base tiene 62M de parametros y el repositorio del LoRA ocupa 0,1 GB, por lo que la inferencia es viable en cualquier GPU de consumo con varios GB de VRAM; no se publican cifras exactas de VRAM.
- Se ofrecen pesos en fp32 y bf16; el bf16 ocupa la mitad que el fp32.
- GPU recomendadas: no especificadas por el autor. Por tamano del modelo (62M) cabe en RTX 3060, RTX 4060, RTX 4090 o superiores, aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base y nodo LoRA de Pixel Art Nodes para ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de este tipo).
- Latencia y throughput: no disponibles. El modo Turbo usa 20 pasos con Prism 60M y el modo Regular usa T5Gemma 2B, descrito por el autor como mas lento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Nico Robin LoRA v2 | Base 62M + LoRA rank 16 | No disponible | Sin benchmarks publicados; perdida de validacion 0,0694 | Apache 2.0 | Hugging Face |
| Solstice 62M pixel art (base) | 62M | No disponible | Modelo base sin personalizacion | Apache 2.0 (segun el repositorio base) | Hugging Face |
| Otros LoRA de pixel art | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo genera sprites de 32x32 y retratos; no es un modelo de generacion de alta resolucion ni de imagenes fotorrealistas.
- El personaje esta limitado a Nico Robin y a los seis conjuntos de ropa documentados; prompts fuera de ese repertorio pueden degradar la fidelidad.
- Las gafas de sol se representan en cuerpo completo como una banda naranja en la cabeza desde delante y como unos pocos pixeles naranjas desde atras, lo que puede no ser fiel al concepto.
- El bikini morado anade reflejos morados en el pelo negro, un artefacto documentado por el autor.
- Sin la palabra clave "Nico Robin" el adaptador no queda inerte: altera ligeramente los prompts no relacionados (segun los controles publicados, la blusa azul se aclara y adelgaza, y el musico, el caballero y la manzana cambian en detalles menores).
- La metrica de deriva (+1,2%) mide desplazamiento del modelo base, no la fidelidad al personaje.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion en la informacion disponible.
- Licencia Apache 2.0: uso comercial permitido, pero conviene revisar los terminos del modelo base ThalisAI/solstice-62m-pixel-art y del encoder T5Gemma 2B (descarga con acceso restringido, gated).
- El modelo tiene 0 descargas y 15 likes en Hugging Face, por lo que la validacion de la comunidad es escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-nico-robin-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Encoder de texto Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Nodo ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Prompts exactos del showcase: prompts.txt (en el repositorio del modelo)
- Configuracion de entrenamiento: train-config.json (en el repositorio del modelo)
- Version beta: d62-1211/ (en el repositorio del modelo)
