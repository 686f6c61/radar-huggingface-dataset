# ThalisAI/solstice-van-gogh-lora

## Resumen

Solstice Van Gogh LoRA es un adaptador de bajo rango (LoRA) de tipo estilo para el modelo generativo de imagenes Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es repintar sprites de pixel art con pinceladas arremolinadas en amarillo y azul al estilo de las ultimas obras de Van Gogh, manteniendo la forma, el contorno y el fondo transparente del sprite original. Se activa anteponiendo el prefijo `van gogh painting, ` al prompt de texto.

El adaptador tiene rango 16, 2,5 millones de parametros en fp32 (con version bf16 de la mitad de tamano) y esta entrenado sobre la release d62-1211 del modelo base Solstice 62M, un modelo de difusion de ~62 millones de parametros para generacion de pixel art. La relevancia practica es que permite anadir un estilo pictorico concreto a un pipeline de generacion de sprites sin reentrenar el modelo base, con un coste de memoria adicional minimo (1,0 a 1,4 GB de VRAM en inferencia con el text encoder ligero Prism 60M).

La ficha se redacta a partir de la model card publicada; no hay datos de benchmarks ni de descargas (0 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image Solstice 62M |
| Parametros totales | 2,5 M (adaptador LoRA); modelo base ~62 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo text-to-image) |
| Tipos de cuantizacion | fp32 y bf16 en los pesos del adaptador; no se documentan cuantizaciones GGUF/INT8 |
| Idiomas soportados | no disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`van-gogh.safetensors` fp32 y `van-gogh.bf16.safetensors` bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel. El modelo base Solstice 62M es un modelo de difusion text-to-image orientado a pixel art de 32 px, con un text encoder por defecto que es gated y una alternativa ligera, Solstice Prism 60M, que permite ejecutar en 1,0 a 1,4 GB de VRAM.

El entrenamiento uso 267 pares de sprites: cada sprite plano generado por el modelo base (239 sujetos ordinarios y 28 figuras adultas vestidas) fue repintado mediante image-to-image con un prompt de estilo Van Gogh usando Krea 2, un LoRA de pixel art propio y un LoRA de estilo de terceros de Krea 2. El LoRA se entreno sobre el sprite pintado de cada par bajo el caption plano con el trigger antepuesto, y los sprites planos con el mismo caption sin trigger formaron el conjunto prior. Se reservaron 27 pares para validacion y ninguno de los 16 sujetos mostrados en las imagenes de ejemplo esta en el conjunto de entrenamiento. Receta: AdamW a 2e-4, batch 16, 1.500 pasos, mirroring activado, con la mitad de cada batch compuesta por el conjunto prior. La perdida de validacion bajo de 0,1795 (modelo base) a 0,1577 a 750 pasos y 0,1570 a 1.500 pasos; se eligio el checkpoint de 750 pasos por inspeccion visual porque el de 1.500 pinta con mas fuerza y desplaza mas sujetos hacia el azul. Sobre 256 sprites ordinarios de validacion sin trigger, la perdida del checkpoint elegido es un 2,7 % superior a la del modelo base (4,5 % en el de 1.500 pasos).

## Capacidades

- Generacion de imagenes text-to-image con estilo pictorico Van Gogh aplicado sobre sprites de pixel art.
- Control de intensidad del estilo mediante el parametro `--lora-strength` (rango util recomendado de 0,75 a 1,0; a 0,5 aparecen solo algunas pinceladas amarillas).
- Preservacion de la forma, la silueta, el contorno oscuro y el fondo transparente del sprite original.
- Activacion por trigger textual: el prefijo `van gogh painting, ` antepuesto al caption; sin el trigger el resultado se mantiene cercano al modelo base.
- Compatibilidad con los modelos Regular y Turbo de Solstice 62M (en Turbo el efecto puede ser mas fuerte y conviene bajar la fuerza).
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento (no aplica a este tipo de modelo).

## Casos de uso

- Generacion de assets para videojuegos indie con estetica pictorica: el LoRA repinta sprites de 32 px manteniendo silueta y transparencia, lo que permite producir sets de personajes y objetos coherentes con un estilo Van Gogh sin trabajo manual de pintura.
- Prototipado rapido de direccion artistica: con fuerza 0,5 se obtiene una variante sutil y con 1,0 el look completo, de modo que un equipo puede comparar intensidades sobre el mismo seed antes de fijar el estilo final.
- Creacion de packs tematicos para marketplaces de assets: al mantener el fondo transparente y el contorno, los sprites generados se integran directamente en motores 2D sin postprocesado de recorte.
- Variaciones de estilo sobre un catalogo existente: partiendo de captions ya definidos para el modelo base, basta anteponer el trigger para obtener la version pintada del mismo sujeto, lo que facilita generar variantes A/B de un mismo asset.
- Uso en pipelines de ComfyUI: el nodo LoRA de Pixel Art Nodes permite encadenar el adaptador con el modelo base y otros LoRAs de Solstice 62M dentro de un grafo de generacion automatizada.
- Educacion y demostraciones tecnicas: el caso ilustra como un LoRA de estilo de solo 2,5 M de parametros modifica la salida de un modelo de difusion pequeno (62 M) con un coste de VRAM de 1,0 a 1,4 GB usando el text encoder Prism 60M.
- Exploracion de estilos pictoricos para ilustracion: sujetos con colores rojos o naranjas conservan su tono bajo las pinceladas, mientras grises, marrones y verdes viran a azul y amarillo, lo que resulta util para paletas dominadas por azul y amarillo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de perdida de validacion durante el entrenamiento:

| Metrica | Modelo base | LoRA 750 pasos | LoRA 1.500 pasos |
|---|---|---|---|
| Perdida de validacion en pares reservados | 0,1795 | 0,1577 | 0,1570 |
| Perdida en 256 sprites ordinarios sin trigger (respecto al base) | referencia | +2,7 % | +4,5 % |

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0 a 1,4 GB de GPU usando el text encoder ligero `prism-60m`; con el text encoder por defecto (gated) el consumo es mayor y no se detalla en la model card.
- GPU recomendadas: no se especifican modelos concretos; por el rango de VRAM, cabe en cualquier GPU consumer con al menos 2 GB (por ejemplo, GTX 1650, RTX 3050, RTX 4060) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: si, con el text encoder Prism 60M.
- Opciones de despliegue: script `generate.py` del repositorio Solstice 62M; ComfyUI mediante Pixel Art Nodes; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo).
- Latencia y throughput estimados: no disponibles. La model card indica los parametros de muestreo usados para las imagenes de ejemplo: 30 pasos Heun, guidance 4,0, seeds 42 y 43.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas comparables en la informacion proporcionada. La comparativa se limita a los datos estructurales disponibles:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Van Gogh LoRA (este) | LoRA de estilo sobre difusion text-to-image | 2,5 M (adaptador); base ~62 M | no aplica | Apache 2.0 | Hugging Face, repo de 0,0 GB, 0 descargas |
| Solstice 62M (modelo base) | Difusion text-to-image para pixel art | ~62 M | no aplica | no disponible en la informacion | Hugging Face (ThalisAI/solstice-62m-pixel-art) |
| Solstice Prism 60M | Text encoder ligero para Solstice | 60 M | no aplica | no disponible en la informacion | Hugging Face (ThalisAI/solstice-prism-60m-t5gemma2b) |

Otras alternativas de LoRA de estilo para modelos de difusion de mayor tamano (por ejemplo, sobre Stable Diffusion) no se comparan por falta de datos en la informacion disponible.

## Limitaciones y advertencias

- La paleta virа hacia los colores de la pintura: los trazos azul profundo y amarillo cubren cualquier sujeto; rojos y naranjas conservan su color, pero grises, marrones y verdes se desplazan a azul y amarillo.
- A fuerza 1,5 o superior el efecto no se intensifica de forma util; se recomienda no superar 1,0.
- Pueden aparecer pixeles sueltos aislados justo fuera del sprite de forma ocasional.
- El LoRA solo encaja con los pesos de la release d62-1211 del modelo base; no es portable a otras versiones.
- En los modelos Turbo el efecto puede ser mas fuerte y sobrepasar el resultado deseado si no se reduce la fuerza.
- El checkpoint de 1.500 pasos desplaza mas sujetos hacia el azul (el cangrejo rojo vira a azul); el checkpoint publicado se eligio por inspeccion visual a 750 pasos.
- Sin el trigger `van gogh painting, ` el resultado se mantiene cercano al modelo base; el modelo base por si solo no pinta al estilo Van Gogh a partir de las palabras.
- La perdida en sprites ordinarios sin trigger es un 2,7 % superior a la del modelo base, lo que indica una ligera degradacion de la fidelidad fuera del estilo aprendido.
- Riesgo de sesgo y alucinacion: no se documentan analisis especificos; al ser un modelo de difusion de 62 M y un adaptador entrenado con 267 pares, la diversidad de sujetos y composiciones es limitada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el text encoder por defecto tienen condiciones propias (el text encoder por defecto es gated) que deben verificarse por separado.
- El dataset de entrenamiento se genero con Krea 2 y un LoRA de estilo de terceros; las condiciones de uso de esas herramientas no se detallan en la model card.

## Enlaces

- Repositorio Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-van-gogh-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder ligero Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Repositorio GitHub del autor: https://github.com/thalismind
- Nodos de ComfyUI para pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
- Licencia Apache 2.0: https://huggingface.co/ThalisAI/solstice-van-gogh-lora/blob/main/LICENSE
- Configuracion de entrenamiento: https://huggingface.co/ThalisAI/solstice-van-gogh-lora/blob/main/train-config.json
- Imagen de ejemplo (seed 42): https://huggingface.co/ThalisAI/solstice-van-gogh-lora/blob/main/images/showcase.png
- Imagen de ejemplo (seed 43): https://huggingface.co/ThalisAI/solstice-van-gogh-lora/blob/main/images/showcase-seed43.png
- Comparativa con y sin trigger: https://huggingface.co/ThalisAI/solstice-van-gogh-lora/blob/main/images/untriggered.png
