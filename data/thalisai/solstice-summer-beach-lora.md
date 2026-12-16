# ThalisAI/solstice-summer-beach-lora

## Resumen

Solstice Summer Beach LoRA es un adaptador de bajo rango (LoRA) de estilo para el modelo de generacion de imagenes pixel art Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es anadir un motivo estacional concreto a cualquier sprite generado: gafas de sol oscuras y una lei de flores hawaiana de colores rosa, amarillo y rojo. El adaptador se activa anteponiendo la frase `summer beach` al pie de foto (caption), sin alterar la forma ni la paleta del sujeto original.

El modelo base tiene 62 millones de parametros y genera sprites de 32x32 pixeles a partir de texto. El LoRA ocupa 2,5 millones de parametros con rango 16 y se distribuye en safetensors en fp32 (y una variante bf16 de la mitad de tamano). Es relevante para quienes construyen pipelines de generacion de assets pixel art y necesitan variantes tematicas sin reentrenar el modelo base ni perder la coherencia estilistica del conjunto.

La ficha se basa exclusivamente en la informacion publicada en la model card y en los metadatos de Hugging Face; los datos no disponibles se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base Solstice 62M, un modelo text-to-image de pixel art |
| Parametros totales | 2,5 millones (adaptador LoRA, rango 16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; se distribuye en fp32 y bf16 |
| Idiomas soportados | no disponible (los prompts de ejemplo estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`summer-beach.safetensors` en fp32 y `summer-beach.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel. El modelo base Solstice 62M es un modelo de difusion text-to-image especializado en sprites pixel art de 32x32. El adaptador solo es compatible con los pesos de la release d62-1211 del modelo base y tambien funciona sobre las variantes Turbo, donde el efecto puede ser mas intenso y conviene reducir la fuerza.

Los datos de entrenamiento se construyeron a partir de los propios sprites del modelo base: se redibujaron con el modelo de imagen Krea 2 mediante un LoRA de pixel art propio, en modo image-to-image con fuerza 0,9, con el prompt del caption original mas gafas de sol oscuras y una lei hawaiana de flores, y se releyeron a 32x32. Se descartaron algunos redibujados en los que el sujeto se perdia bajo las gafas y las flores. El LoRA se entreno sobre el sprite redibujado de cada par usando el caption original (con palabras de color) y el trigger antepuesto. Un 10% de los pares se reservo para validacion y ningun sujeto de las imagenes aparece en el conjunto de entrenamiento.

La receta usa rango 16, AdamW con learning rate 2e-4, batch 16, 1.500 pasos y espejado (mirroring) activado. La mitad de cada batch es el conjunto previo (prior set): los sprites originales sin trigger. La perdida de validacion en los pares reservados bajo de 0,2172 (modelo base) a 0,1737 a los 750 pasos y 0,1727 a los 1.500. Se eligio el checkpoint de 1.500 pasos por inspeccion visual, porque el de 750 dejaba las gafas de sol fuera en sujetos delgados como una espada o una bota. En sprites reservados sin trigger, la perdida del LoRA es un 3,8% superior a la del modelo base.

## Capacidades

- Generacion de imagenes pixel art de 32x32 a partir de texto, heredada del modelo base Solstice 62M.
- Aplicacion de un estilo tematico concreto (playa de verano) mediante el trigger `summer beach` antepuesto al caption.
- Anade gafas de sol oscuras a sujetos con cara (animales, calaveras, personas) y a la parte frontal de la mayoria de objetos.
- Anade una lei de flores (rosa, amarillo, rojo) alrededor del cuello o de la base del sujeto; es el elemento mas fiable del adaptador.
- Preserva la forma y los colores del sujeto original.
- Los prompts sin trigger se mantienen cercanos al modelo base.
- No soporta tool calling, agentes, vision ni razonamiento multi-paso (es un adaptador de generacion de imagenes).
- Capacidades multilingues: no disponible; los ejemplos publicados estan en ingles.

## Casos de uso

- Generacion de assets para videojuegos con tematica de verano: anteponiendo `summer beach` a los captions de un catalogo de sprites, se obtiene una variante estacional coherente del conjunto sin reentrenar el modelo base ni mantener dos pipelines.
- Prototipado rapido de skins o variantes cosmeticas: el LoRA permite producir variantes de un mismo sprite (gato naranja, rana verde, calavera) con gafas y lei para evaluar direccion artistica antes de encargar arte final.
- Ilustracion de contenido estacional para redes o merchandising: sprites 32x32 con motivo playero para avatares, pegatinas o iconos de eventos de verano, con control por seed para reproducibilidad.
- Integracion en ComfyUI: el adaptador se carga con el nodo LoRA de Pixel Art Nodes, lo que permite encadenarlo en flujos de trabajo existentes de generacion de pixel art junto al modelo base.
- Experimentacion en investigacion sobre adaptadores de estilo: el caso documenta una receta completa (rango, datos sinteticos generados con image-to-image, prior set del 50%, validacion con 10% de pares) que sirve como referencia para entrenar LoRAs tematicos sobre modelos pequenos.
- Generacion de conjuntos de datos etiquetados: al conservar el caption original y solo anadir el trigger, los sprites generados sirven como pares imagen-texto para entrenar o evaluar otros modelos de pixel art.
- Pruebas de robustez estilistica: evaluar como un adaptador de estilo afecta a sujetos muy distintos (animales, objetos, calaveras) y a sujetos delgados (espadas, sillas) donde el efecto es parcial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (FID, CLIP score, MMLU, etc.) en la informacion disponible. Los unicos datos cuantitativos publicados son de entrenamiento y validacion:

| Metrica | Valor |
|---|---|
| Perdida de validacion, modelo base | 0,2172 |
| Perdida de validacion, checkpoint 750 pasos | 0,1737 |
| Perdida de validacion, checkpoint 1.500 pasos | 0,1727 |
| Perdida en sprites reservados sin trigger (LoRA vs base) | +3,8% sobre el modelo base |
| Configuracion de muestreo de las imagenes publicadas | 30 pasos Heun, guidance 4,0, seeds 42 y 43 |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,0 y 1,4 GB de GPU si se usa el codificador de texto alternativo Solstice Prism 60M (`--text-encoder prism-60m`), segun la model card. El codificador de texto por defecto esta restringido (gated) y su requisito de memoria no se detalla.
- GPU recomendadas: no se especifican modelos concretos; por el rango de memoria indicado, cabe en cualquier GPU consumer con al menos 2 GB de VRAM.
- Cabe en GPU consumer: si, segun el dato de 1,0 a 1,4 GB con el codificador Prism 60M.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base con los flags `--lora`, `--lora-strength` y `--text-encoder`; nodo LoRA en ComfyUI mediante Pixel Art Nodes. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo).
- Latencia y throughput: no disponibles. La model card solo indica 30 pasos Heun y guidance 4,0 para las imagenes de muestra.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el adaptador se compara con el propio modelo base:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Summer Beach LoRA | 2,5 M (adaptador) | no disponible | Perdida de validacion 0,1727 en pares con trigger | Apache 2.0 | Hugging Face |
| Solstice 62M (base) | 62 M | no disponible | Perdida de validacion 0,2172 en pares con trigger | no disponible en esta ficha | Hugging Face |
| Otros LoRA de Solstice 62M | no disponible | no disponible | no disponible | no disponible | Listado en Hugging Face con el tag `base_model:adapter:ThalisAI/solstice-62m-pixel-art` |

## Limitaciones y advertencias

- El adaptador solo encaja con los pesos de la release d62-1211 del modelo base; no es portable a otras versiones.
- El efecto depende de la fuerza: a 0,5 aparecen pocas flores en la base del sujeto; a 0,75 la lei se coloca y la mayoria de caras reciben gafas; a 1,0 casi todo lleva ambos elementos; a 1,25 la lei crece y tapa la mitad inferior de sujetos pequenos.
- Los sujetos delgados (espadas, sillas) a veces solo llevan flores y no gafas de sol.
- Los objetos sin cara (manzana, tetera, bota) reciben las gafas en la parte frontal, lo que puede resultar extrano segun el uso.
- El trigger sin el LoRA anade un parche de arena bajo algunos sujetos en el modelo base, por lo que conviene no mezclar prompts con trigger entre pipelines.
- En las variantes Turbo del modelo base el efecto puede ser mas fuerte y requerir reducir la fuerza.
- Riesgo de alucinacion y sesgos: no se documentan sesgos especificos; al ser un adaptador de estilo sobre sprites sinteticos, el riesgo se limita a artefactos visuales en sujetos poco representados.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de cambios; no se indican restricciones adicionales.
- El codificador de texto por defecto del modelo base esta restringido (gated), lo que anade un paso de solicitud de acceso; la alternativa Prism 60M evita esa descarga.
- Los prompts de ejemplo y el entrenamiento estan en ingles; el comportamiento con captions en castellano no esta documentado.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta y con un tamano de 0,0 GB reportado, lo que sugiere un lanzamiento muy reciente y sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-summer-beach-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRAs de pixel art para Krea 2 usados en la generacion de datos: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Nodos de ComfyUI (Pixel Art Nodes): https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor en GitHub: https://github.com/thalismind
- Listado de LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
