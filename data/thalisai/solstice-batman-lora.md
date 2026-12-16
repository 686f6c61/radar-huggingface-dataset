# ThalisAI/solstice-batman-lora

## Resumen
Solstice Batman LoRA es un adaptador LoRA de bajo rango (rank 16) para el modelo de generacion de imagenes pixel art Solstice 62M, desarrollado por ThalisAI (thalismind). Su proposito concreto es incorporar al personaje Batman de DC Comics como sprite pixel art de 32x32, tanto con capucha y capa como en su identidad civil de Bruce Wayne, permitiendo controlar la constitucion fisica del sprite mediante palabras clave en el prompt.

El adaptador se entrena sobre 182 sprites sinteticos y se distribuye en formato safetensors (fp32 y bf16), con licencia Apache 2.0 para los pesos. Es relevante porque demuestra un flujo de personalizacion de personajes con LoRA sobre un modelo base muy pequeno (62M de parametros), lo que permite inferencia en menos de 1,4 GB de VRAM y despliegue en GPUs de consumo.

No se dispone de informacion sobre arquitectura del modelo base, contexto, idiomas ni resultados de benchmarks en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango, rank 16) sobre el modelo base Solstice 62M |
| Parametros totales | no disponible (adaptador LoRA rank 16; el modelo base tiene 62M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 y bf16 (pesos del adaptador) |
| Idiomas soportados | no disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 (pesos); derechos del personaje sujetos a la seccion Sources and rights |
| Formato de pesos | safetensors (`batman.safetensors` en fp32 y `batman.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento
El adaptador es un LoRA de rank 16 que se acopla exclusivamente a los pesos de la release d62-1211 del modelo base Solstice 62M (variante Regular). Segun la model card, el LoRA se entrena sobre 182 sprites sinteticos de Batman, generados para cubrir distintas combinaciones de vestuario, encuadre y vista (cuerpo completo y retrato de busto, vistas frontal, tres cuartos, lateral y trasera).

El entrenamiento introduce dos palabras clave de control de proporciones: `game proportions` (cabeza grande y cuerpo corto, estilo sprite clasico de videojuego) y `film proportions` (figura esbelta con cabeza pequena). Los retratos se entrenaron sin palabra clave de proporciones. El adaptador tambien funciona sobre las variantes Turbo del modelo base, donde el efecto puede ser mas intenso y conviene reducir la fuerza del LoRA.

## Capacidades
- Generacion text-to-image de sprites pixel art de 32x32 con el personaje Batman.
- Control de vestuario mediante vocabulario especifico: traje gris con capucha azul (firma), traje blindado negro, y Bruce Wayne con traje de negocios o camisa blanca.
- Control de proporciones con `game proportions` y `film proportions`.
- Soporte de vistas y encuadres: frontal, tres cuartos, lateral y trasera, tanto en cuerpo completo como en retrato de busto.
- Efecto de activacion por contexto: la descripcion del vestuario sin nombrar al personaje tiende a generar igualmente a Batman.
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues.

## Casos de uso
- Generacion de sprites para videojuegos retro: el modelo produce sprites de 32x32 de Batman en vistas frontal, lateral y trasera, adecuados como assets base para prototipos o juegos de estilo pixel art.
- Prototipado de personajes con control de estilo: las palabras clave `game proportions` y `film proportions` permiten generar dos variantes estilisticas del mismo personaje para comparar direccion de arte.
- Creacion de retratos de busto para dialogos o fichas de personaje: los retratos se entrenaron sin palabra clave de proporciones y llenan el encuadre con claridad.
- Generacion de variantes de vestuario: el vocabulario de la tabla de outfits permite producir al personaje con traje de firma, traje blindado o como Bruce Wayne, util para ilustrar escenas o estados narrativos.
- Integracion en pipelines de ComfyUI: mediante Pixel Art Nodes se puede encadenar el LoRA con otros nodos para lotes de sprites con semillas controladas.
- Experimentacion con personalizacion LoRA de bajo coste: el adaptador sirve como ejemplo reproducible de entrenamiento de LoRA sobre un modelo de 62M con menos de 1,4 GB de VRAM.
- Generacion de material de referencia para artistas: las hojas de muestra con nueve prompts y dos semillas permiten evaluar rapidamente la variabilidad del personaje antes de producir assets finales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: entre 1,0 y 1,4 GB de GPU si se usa el text encoder `prism-60m` (Solstice Prism 60M) en lugar del encoder por defecto, que esta restringido (gated).
- GPU recomendadas: no se especifican modelos concretos; por el rango de VRAM, cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en consumer GPU: si, con el text encoder `prism-60m`.
- Opciones de despliegue: script `generate.py` del modelo base Solstice 62M; nodo LoRA de Pixel Art Nodes en ComfyUI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (LoRA de personajes sobre modelos de pixel art de ~62M).

## Limitaciones y advertencias
- El LoRA solo encaja con los pesos de la release d62-1211 del modelo base; no es compatible con otras versiones.
- En las variantes Turbo del modelo base el efecto puede ser mas fuerte y conviene bajar la fuerza del LoRA.
- La direccion y la pose varian segun la semilla, por lo que no hay control determinista de la pose.
- El cambio de proporciones es sutil en los trajes con capa, segun la model card.
- Los prompts de ejemplo estan en ingles; no se documenta soporte multilingue.
- Riesgo de artefactos en prompts no activados: la model card menciona pixeles sueltos junto a una manzana y una capa roja inesperada en un caballero en prompts sin `Batman`.
- La licencia Apache 2.0 cubre los pesos, pero los derechos sobre el personaje Batman de DC Comics se remiten a la seccion Sources and rights de la model card; el uso comercial del personaje puede estar restringido.
- El modelo base tiene solo 62M de parametros, lo que limita la fidelidad y el detalle de los sprites frente a modelos generativos de mayor tamano.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion textual ni evaluaciones de calidad.

## Enlaces
- Hugging Face: https://huggingface.co/ThalisAI/solstice-batman-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder alternativo: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Repositorio del autor: https://github.com/thalismind
- Nodos ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Listado de LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
