# ThalisAI/solstice-eldritch-monsters-lora

## Resumen

Solstice Eldritch Monsters LoRA es un adaptador de bajo rango (LoRA) de rango 8 para el modelo de generacion de imagenes Solstice 62M, orientado a la generacion de sprites pixel-art de criaturas eldritch y horrores cosmicos. Lo desarrolla ThalisAI (thalismind) y se publica bajo la misma licencia Apache 2.0 que el modelo base. Su funcion es activar la estetica eldritch (tentaculos, ojos multiples, bocas dentadas, formas fusionadas) cuando el prompt incluye el token disparador `eldritch`, manteniendo el comportamiento del modelo base para el resto de prompts.

El adaptador se distribuye en dos ficheros safetensors: `eldritch.safetensors` en fp32 y `eldritch.bf16.safetensors` en bf16, aproximadamente la mitad de tamano. La version del adaptador es d62-1224 (2026-12-29) y corresponde a Solstice 62M 1.0 (release d62-1224). El modelo base es un generador text-to-image de 62 millones de parametros que acompania a un codificador de texto Prism 60M (o T5Gemma 2B en la variante Regular).

La relevancia de este adaptador es acotada: no es un modelo autonomo, sino un complemento para un modelo de 62M parametros pensado para sprites de 32 px. Su utilidad practica se limita a pipelines de juego indie, prototipado rapido de assets pixel-art y experimentacion con adaptadores de bajo rango sobre modelos pequenos. El repo figura con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 8) sobre modelo base text-to-image Solstice 62M |
| Parametros totales | No disponible (adaptador LoRA rank 8; modelo base 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; pesos del adaptador distribuidos en fp32 y bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`eldritch.safetensors` fp32, `eldritch.bf16.safetensors` bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 aplicado sobre el modelo base Solstice 62M (release d62-1224, version 1.0), un generador text-to-image de 62 millones de parametros. El modelo base dispone de dos variantes de inferencia: Regular (teacher) y Turbo (student de 20 pasos). Segun la model card, el LoRA se entreno sobre el modelo Regular y se recomienda usar el student Turbo de 20 pasos para la generacion, acompanado del codificador de texto Prism 60M (que consume entre 1,0 y 1,4 GB de VRAM) o del T5Gemma 2B en la variante Regular.

Los datos de entrenamiento consisten en sprites de una sola criatura generados con Krea 2 y el LoRA de pixel-art propio del autor, a partir de prompts escritos que cubren disenos eldritch (criaturas con cara de tentaculos, masas de ojos, bocas dentadas, gusanos gigantes, hombres-pez, idolos, cultistas, sacerdotes y hechiceros). No se especifican en la informacion disponible el numero de imagenes, las horas de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO. Tampoco se detallan innovaciones tecnicas en el adaptador mas alla del rango 8 y la doble publicacion en fp32 y bf16.

## Capacidades

- Generacion text-to-image de sprites pixel-art de criaturas eldritch y horrores cosmicos (tentaculos, ojos multiples, bocas dentadas, formas fusionadas).
- Activacion mediante token disparador `eldritch` al inicio del prompt.
- Control de color mediante palabras de color explicitas en el prompt; sin color, el modelo tiende a paletas verdes palidas, caqui y tonos hueso.
- Soporte de vistas frontal, lateral y tres cuartos, segun se indique en el prompt.
- Generacion de figuras humanoides tematicas: cultistas, sacerdotes y hechiceros con tunica, capucha, mascaras, antorchas, faroles, bastones y orbes luminosos.
- Compatibilidad con el modelo base sin disparador: los prompts sin `eldritch` permanecen proximos al comportamiento del modelo base, permitiendo mantener cargado el LoRA para otros sprites.
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Generacion de enemigos para videojuegos indie: el adaptador produce sprites de 32 px de criaturas eldritch con detalle consistente en una sola pasada, adecuado para prototipado rapido de bestiarios.
- Prototipado de assets en pipelines de diseno: con el prefijo `pixel art, 32px, ` que anade `generate.py`, se pueden generar variantes de un mismo enemigo cambiando color, vista y props en el prompt.
- Creacion de sprites para juegos de terror o roguelike: la estetica eldritch, con contorno oscuro y sombreado marcado, encaja con paletas oscuras y escenarios de mazmorra.
- Generacion de cultistas, sacerdotes y hechiceros como NPCs: el LoRA mantiene los atributos tematicos (tunica, capucha, mascara, antorcha, baston) y permite integrar PNJs coherentes con el bestiario.
- Composicion de escenas por lotes con semilla fija: con seed 42 y Turbo 20 pasos se obtienen resultados reproducibles, util para generar catalogos de sprites controlados.
- Integracion en ComfyUI para artistas tecnicos: mediante Pixel Art Nodes se puede cargar el LoRA a fuerza 1.0 y combinarlo con otros prompts del modelo base, manteniendo la estetica del proyecto.
- Experimentacion con adaptadores LoRA de bajo rango: la publicacion en fp32 y bf16 y el rango 8 lo hacen un caso de estudio para probar tecnicas de fine-tuning ligero sobre modelos de 62M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del adaptador: no disponible de forma aislada; el adaptador LoRA rank 8 en fp32 o bf16 ocupa una fraccion pequena del modelo base de 62M.
- VRAM del modelo base y del codificador de texto: segun la model card, el codificador Prism 60M consume entre 1,0 y 1,4 GB de GPU; no se detalla la VRAM total del modelo base de 62M.
- GPU recomendadas: no disponibles; por el tamano de los componentes, cualquier GPU consumer moderna deberia poder ejecutar el conjunto, aunque no se especifica un modelo concreto.
- Cabe en consumer GPU: si, previsiblemente, dado el tamano del modelo base (62M) y del codificador (60M), aunque no se detalla una lista de GPU verificadas.
- Opciones de despliegue: script `generate.py` del repo del modelo base, con soporte de `--text-encoder prism-60m`, `--lora`, `--lora-strength`, `--prompt`, `--seed` y `--output`; integracion en ComfyUI mediante Pixel Art Nodes; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles; la model card referencia Turbo 20 pasos y Regular 30 pasos (Heun) como configuraciones de inferencia.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (LoRA de pixel-art sobre modelos de generacion de imagen pequenos).

## Limitaciones y advertencias

- El adaptador depende del modelo base Solstice 62M y de su codificador de texto (Prism 60M o T5Gemma 2B); no funciona de forma autonoma.
- Las criaturas de color negro son dificiles de leer sobre fondos oscuros; se recomienda indicar un color de resaltado mas claro en el prompt.
- Las criaturas altas y delgadas, como el horror de tallo con ojos palidos azules, se dibujan de forma simplificada.
- Sin palabra de color en el prompt, los resultados salen en verdes palidos, caqui y tonos hueso, lo que puede no ser deseable si se busca una paleta concreta.
- La fuerza recomendada es 1.0; no se documentan efectos de otras fuerzas.
- Los prompts sin el token `eldritch` permanecen proximos al modelo base, pero pueden aparecer cambios menores (por ejemplo, un encuadre mas cercano en la mujer pelirroja a seed 42 con el LoRA cargado).
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar el cumplimiento de las licencias y condiciones de los datos de entrenamiento (sprites generados con Krea 2).
- No se dispone de informacion sobre sesgos, idiomas soportados, contexto de texto, alucinaciones o riesgos de contenido para este modelo en la documentacion proporcionada.
- El repo figura con 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria.
- La model card esta redactada en ingles; no se ha verificado el rendimiento en prompts en castellano.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/ThalisAI/solstice-eldritch-monsters-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Repositorio del autor: https://github.com/thalismind
- Nodos de ComfyUI para pixel-art: https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRA de pixel-art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Listado de LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Fichero de prompts de ejemplo: prompts.txt (referenciado en la model card del repo)
