# ThalisAI/solstice-popeye-lora

## Resumen

Solstice Popeye LoRA es un adaptador LoRA de bajo rango para el modelo de generacion de imagenes Solstice 62M, desarrollado por ThalisAI (thalismind). Su proposito es introducir el personaje de Popeye el marino como sprite pixel art de 32x32 cuando se incluye la palabra clave `popeye` en el prompt. El adaptador fue entrenado sobre 18 sprites derivados de recortes de dibujos animados de dominio publico de los anos 50.

Con un rango de 16 y 2,5 millones de parametros, el LoRA se aplica sobre las capas de atencion y MLP del modelo base, ademas de las capas de pixel. No es un modelo autonomo: requiere cargar Solstice 62M (release d62-1211) junto con los pesos del adaptador. Su relevancia radica en demostrar un flujo de personalizacion de personajes con muy pocos datos (18 imagenes) sobre un modelo de difusion pequeno, con impacto medido en el resto de prompts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base Solstice 62M |
| Parametros totales | 2,5 M (adaptador LoRA, rango 16, alpha 16) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 y bf16 (pesos del adaptador); el modelo base dispone de variantes Regular y Turbo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos); el personaje tiene consideraciones propias indicadas en "Sources and rights" |
| Formato de pesos | safetensors (`popeye.safetensors` en fp32 y `popeye.bf16.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado sobre todas las capas lineales de atencion y MLP del modelo base, asi como sobre las capas de pixel (configuracion `all+pix`). El modelo base Solstice 62M es un generador de imagenes de 62 millones de parametros orientado a pixel art de 32x32, con versiones Regular (d62-1211) y Turbo. El LoRA solo es compatible con los pesos d62-1211.

El entrenamiento uso 21 recortes de Popeye extraidos de cuatro cortos animados de dominio publico, redibujados como pixel art de 32x32 mediante un modelo de imagen (Krea 2 con el LoRA de pixel art de ThalisAI, image-to-image con fuerza 0,85). Tres recortes se reservaron para validacion, de modo que el entrenamiento efectivo fue de 18 sprites. Las leyendas describen variaciones de vestuario, pose, vista y orientacion. Se optimizo con AdamW a 2e-4 (100 pasos de calentamiento), batch de 16 y 350 pasos, seleccionados como el minimo de perdida de validacion de una ejecucion de 800 pasos.

## Capacidades

- Generacion de sprites pixel art de 32x32 del personaje Popeye mediante el disparador `popeye` en el prompt.
- Control de vestuario: uniforme de marinero blanco con gorra, chaqueta marron, camiseta blanca y pantalon oscuro, sombrero y abrigo de peregrino negro, sombrero vaquero con camisa roja, traje negro con bombin, entre otros.
- Control de vista: frontal, lateral (izquierda o derecha), tres cuartos y retratos de busto ("head and shoulders portrait").
- Generalizacion a vestuarios no vistos (armadura, caballero con espada): la cara y los antebrazos se transfieren.
- Prompts sin el disparador `popeye` se mantienen mayoritariamente intactos, lo que permite dejar el LoRA cargado para otros sprites.
- No soporta vistas de espaldas: el conjunto de entrenamiento no contiene ninguna.
- No dispone de tool calling, razonamiento multi-paso ni capacidades multilingues propias, al tratarse de un adaptador de generacion de imagenes.

## Casos de uso

- Generacion de sprites de personaje para videojuegos retro: el LoRA permite producir variantes de Popeye en distintas poses y vestuarios a 32x32, listas para hojas de sprites, usando prompts cortos con `popeye` y la vista deseada.
- Creacion de retratos para dialogos o interfaces: con la indicacion "head and shoulders portrait" se obtienen bustos reconocibles del personaje, utiles para iconos de dialogo o avatares en un juego pixel art.
- Prototipado rapido de personajes con pocos datos: el flujo de entrenamiento (18 sprites) sirve como plantilla para adaptar otros personajes de dominio publico con el mismo pipeline sobre Solstice 62M.
- Produccion de material promocional o fan art controlado: al especificar vestuario y orientacion, se generan imagenes coherentes del personaje en escenarios tematicos (por ejemplo, sosteniendo una lata de espinacas o flexionando el brazo).
- Integracion en ComfyUI: mediante el nodo LoRA de Pixel Art Nodes, el adaptador se carga en un pipeline de generacion de pixel art junto con el modelo base, permitiendo composicion con otros LoRA del ecosistema Solstice.
- Pruebas de evaluacion de adaptadores: el LoRA sirve como caso de estudio para medir el impacto de un adaptador de personaje en prompts ajenos (deriva del 5,0% en perdida sobre 256 sprites de validacion sin disparador) y para calibrar la fuerza del LoRA en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor reporta una metrica propia: sobre 256 sprites ordinarios de validacion, el LoRA incrementa la perdida del modelo base un 5,0% sin el disparador `popeye`, frente a menos del 1% de los LoRA de concepto del release. Este efecto se manifiesta como pixeles sueltos y, en prompts cercanos al personaje (por ejemplo, "old sailor with a pipe"), una leve aparicion de su rostro.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,0 y 1,4 GB de GPU si se usa el codificador de texto Solstice Prism 60M (`--text-encoder prism-60m`) en lugar del codificador por defecto, que esta restringido (gated).
- El LoRA en si ocupa 2,5 millones de parametros en fp32 (o la mitad en bf16), por lo que su huella de memoria es minima frente al modelo base.
- GPU recomendadas: no se especifican modelos concretos; por el rango de memoria indicado (1,0-1,4 GB), cabe en GPU de consumo como las de la gama RTX 30/40 con 8 GB o mas, y en cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: script `generate.py` del modelo base, ComfyUI mediante Pixel Art Nodes, y pesos safetensors compatibles con el ecosistema PyTorch del release.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Solstice Popeye LoRA | LoRA sobre Solstice 62M | 2,5 M (adaptador) | no disponible | Deriva del 5,0% en perdida sin disparador; reconocible a 32 px | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| LoRA de concepto de Solstice 62M | LoRA sobre Solstice 62M | no disponible | no disponible | Deriva inferior al 1% sin disparador | Apache 2.0 | Hugging Face (coleccion del release) |
| Solstice 62M (base) | Modelo text-to-image | 62 M | no disponible | Sin datos de benchmarks | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de generacion de pixel art en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos y artefactos: el conjunto de entrenamiento fue espejado (izquierda y derecha intercambiadas en las leyendas), por lo que el ojo entrecerrado y la pipa cambian de lado entre sprites.
- No genera vistas de espaldas: el conjunto de entrenamiento no contiene ninguna, y una peticion de vista trasera produce una vista frontal.
- Deriva en prompts ajenos: sin el disparador `popeye`, la perdida del modelo base aumenta un 5,0% en 256 sprites de validacion, con pixeles sueltos y contaminacion facial en prompts cercanos al personaje (por ejemplo, "old sailor with a pipe").
- Compatibilidad restringida: el LoRA solo encaja con los pesos d62-1211 del modelo base; en los modelos Turbo el efecto puede ser mas fuerte y conviene reducir la fuerza del adaptador.
- Restricciones de licencia: los pesos del adaptador son Apache 2.0, pero el personaje de Popeye tiene consideraciones de derechos propias indicadas en la seccion "Sources and rights" de la model card; conviene revisarlas antes de un uso comercial.
- El codificador de texto por defecto del modelo base esta restringido (gated), lo que anade un paso de autorizacion en el despliegue.
- El repositorio tiene 0 descargas y 0 likes, y un tamano de 0,0 GB reportado, lo que sugiere un lanzamiento muy reciente sin validacion de la comunidad.
- No se dispone de informacion sobre idiomas soportados ni sobre el rendimiento en prompts en idiomas distintos del ingles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-popeye-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Atlas de LoRA de Solstice: https://thalismind.github.io/solstice-lora-atlas/#lora=popeye
- Atlas de embeddings de Solstice: https://thalismind.github.io/solstice-embedding-atlas/
- Perfil del autor: https://github.com/thalismind
- Coleccion de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
