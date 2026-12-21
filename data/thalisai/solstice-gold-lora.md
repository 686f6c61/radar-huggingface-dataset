# ThalisAI/solstice-gold-lora

## Resumen

Solstice Gold LoRA es un adaptador LoRA de bajo rango (rank 16, 2,5 millones de parametros) desarrollado por ThalisAI para el modelo de generacion de imagenes pixel art Solstice 62M. Su funcion es forzar que cualquier sujeto descrito en un prompt se renderice en oro macizo cuando se antepone la palabra clave `solid gold` al caption, independientemente de los colores que el propio caption mencione.

El adaptador resuelve un problema concreto de control estilistico: el modelo base ya puede dibujar objetos dorados si se le pide explicitamente, pero al hacerlo pierde el resto de detalles del caption o solo funciona con algunos sujetos. Este LoRA hace que el material oro prevalezca sobre las palabras de color sin sacrificar forma, pose ni detalles del sprite.

Es relevante para flujos de generacion de assets pixel art en videojuegos, donde se necesita variantes de material (oro, madera, metal) de un mismo sujeto manteniendo coherencia visual, y para experimentar con adaptadores de bajo coste sobre modelos pequenos (62M de parametros) que caben en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base de difusion text-to-image Solstice 62M |
| Parametros totales | 2,5 M (adaptador); modelo base 62 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; no aplica contexto textual formal) |
| Tipos de cuantizacion | fp32 (archivo principal) y bf16 (version reducida a la mitad) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`gold.safetensors`, `gold.bf16.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel. El modelo base Solstice 62M es un modelo de difusion text-to-image especializado en sprites pixel art de 32 px, con un codificador de texto por defecto (gated) y una alternativa abierta, Solstice Prism 60M.

El entrenamiento se realizo con datos generados por el propio modelo base: 253 sujetos dibujados dos veces con la misma semilla, una desde un caption plano con sus colores y otra como "<sujeto> hecho de oro macizo". Tras revision visual se conservaron 219 pares. El LoRA aprendio a generar el sprite dorado bajo el caption plano con el trigger antepuesto, de modo que aprende a sobrescribir los colores del caption. Se reservaron 22 pares para validacion y los 16 sujetos mostrados en las imagenes de ejemplo quedan fuera del conjunto. La receta usa AdamW con tasa 2e-4, batch 16, 750 pasos (guardado de una ejecucion de 1500 pasos) y mirroring activado; la mitad de cada batch es el conjunto previo (sprites planos sin trigger) para preservar el comportamiento base cuando no se usa el trigger.

## Capacidades

- Generacion de sprites pixel art en oro macizo mediante el trigger `solid gold` antepuesto al caption.
- Control de intensidad del efecto como slider entre 0.25 y 1.0: a 1.0 todos los sujetos se vuelven dorados; a valores menores se transforman menos sujetos.
- Preservacion de forma, pose y detalles del caption (espada, escudo, capucha, arco, sombrero, barba, baston, etc.).
- Comportamiento selectivo por sujeto: algunos sujetos cambian a 0.25 y otros (personas, arquero, mago) requieren 0.75-1.0.
- Compatibilidad con prompts sin trigger: los captions sin `solid gold` quedan mayoritariamente inalterados, permitiendo mantener el LoRA cargado para otros sprites.
- Compatible con los modelos Regular y Turbo de Solstice 62M (en Turbo el efecto puede ser mas fuerte y conviene bajar la intensidad).
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues documentadas (es un adaptador de generacion de imagen).

## Casos de uso

- Generacion de assets de videojuego con variantes de material: cargar el LoRA y anteponer `solid gold` a captions existentes para obtener la version dorada de cada sprite (mushroom, knight, chair) manteniendo la misma semilla y composicion, util para objetos de recompensa o items legendarios.
- Creacion de iconos y objetos de inventario en oro: generar sprites de armas, armaduras o tesoros con acabado dorado coherente usando el trigger y una intensidad de 1.0, sin reescribir los captions.
- Prototipado rapido de sets tematicos: mantener el LoRA cargado y alternar prompts con y sin trigger para producir en una misma sesion sprites normales y sprites dorados del mismo sujeto, gracias a que los prompts sin trigger quedan casi intactos.
- Integracion en pipelines de ComfyUI: usar el nodo LoRA de Pixel Art Nodes para encadenar la generacion base y la variante dorada en un grafo de produccion de assets.
- Experimentacion con adaptadores de bajo coste: el adaptador de 2,5 M de parametros y el modelo base de 62 M permiten iterar en GPU de consumo (1,0-1,4 GB de VRAM con el text encoder abierto), adecuado para investigacion sobre control de material en modelos pequenos.
- Generacion de sprites para prototipos de juego indie: producir rapidamente variantes doradas de enemigos, personajes y objetos para mockups o demos sin entrenar un modelo propio.
- Evaluacion de robustez del trigger: usar el slider de intensidad (0.25 a 1.0) para estudiar el umbral de cambio por sujeto y documentar el comportamiento del adaptador en distintos seeds.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe cualitativamente el comportamiento del trigger (que sujetos cambian a cada intensidad, preservacion de forma y detalles, y comparacion con el modelo base sin LoRA), pero no incluye metricas numericas como FID, CLIP score ni tasas de exito cuantificadas.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0 a 1,4 GB de GPU con el text encoder abierto Solstice Prism 60M (`--text-encoder prism-60m`); el text encoder por defecto es gated y no se especifica su huella.
- GPU recomendadas: cualquier GPU consumer con al menos ~2 GB de VRAM efectiva; no se requieren A100 ni H100.
- Cabe en GPU consumer: si, con el text encoder abierto; el modelo base es de 62 M de parametros.
- Opciones de despliegue: script `generate.py` del repositorio base, ComfyUI mediante Pixel Art Nodes, y carga directa de los safetensors (fp32 o bf16).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Gold LoRA (este) | 2,5 M (adaptador) + 62 M base | no aplica | cualitativo, sin benchmarks | Apache 2.0 | Hugging Face, repo publico |
| Solstice 62M (base) | 62 M | no aplica | genera sprites pixel art; sin trigger no garantiza oro | Apache 2.0 | Hugging Face |
| Otros LoRA de Solstice 62M | no disponible | no aplica | no disponible | no disponible | listados en la coleccion de LoRA del autor |
| Alternativas de text-to-image pixel art de 62M | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables de la misma categoria con metricas publicadas en la informacion proporcionada.

## Limitaciones y advertencias

- El efecto es selectivo por sujeto: cada sujeto cambia dentro de un paso de ~0.25 de intensidad; las personas, el arquero y el mago requieren 0.75-1.0, por lo que a intensidades bajas no todos los sujetos se vuelven dorados.
- En los modelos Turbo el efecto puede ser mas fuerte de lo esperado y conviene reducir la intensidad para evitar sobrepasar el resultado.
- El LoRA solo encaja con los pesos de la version d62-1211 del modelo base; no es compatible con otras versiones.
- Pueden quedar pequenos acentos de color (por ejemplo, la hoja verde de una manzana) incluso a intensidad 1.0.
- Los prompts sin trigger quedan mayoritariamente inalterados, pero se observan pequenos cambios en algunos sprites (marcas del gato, pose del caballero, respaldo de la silla).
- El text encoder por defecto del modelo base es gated; para evitar la descarga restringida hay que usar `--text-encoder prism-60m`.
- No hay datos de sesgos, alucinacion ni rendimiento cuantitativo; el adaptador es un LoRA de material, no un modelo de lenguaje, por lo que no aplican capacidades de razonamiento ni multilingues.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion y aviso de licencia; no se documentan restricciones adicionales.

## Enlaces

- Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-gold-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Solstice Prism 60M (text encoder abierto): https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=gold
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio del autor: https://github.com/thalismind
- Pixel Art Nodes para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Coleccion de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
