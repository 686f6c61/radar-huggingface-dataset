# ThalisAI/solstice-carved-pumpkin-lora

## Resumen

Solstice Carved Pumpkin LoRA es un adaptador de bajo rango (LoRA) de estilo para el modelo generativo de pixel art Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es convertir el sujeto de cualquier descripcion en una calabaza tallada tipo jack-o'-lantern: corteza naranja acanalada, cara tallada con ojos y sonrisa luminosos en amarillo, y un tallo verde corto, conservando el contorno y la pose originales del sujeto.

El adaptador resuelve un problema concreto de los modelos de difusion pequenos: el modelo base conoce el concepto "carved pumpkin" pero tiende a sustituir el sujeto completo por una calabaza. Este LoRA corrige ese comportamiento y ensena al modelo a tallar el sujeto en lugar de reemplazarlo. Es relevante como ejemplo de destilacion de estilo mediante LoRA sobre modelos de 62M de parametros, un tamano que permite inferencia en 1,0-1,4 GB de VRAM.

El adaptador tiene 2,5M de parametros (rank 16) y se distribuye en safetensors en dos precisiones (fp32 y bf16), bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16) sobre un modelo text-to-image de pixel art (Solstice 62M) |
| Parametros totales | 2,5M (solo el adaptador LoRA) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, bf16 (pesos del adaptador) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`carved-pumpkin.safetensors` en fp32 y `carved-pumpkin.bf16.safetensors`) |

## Arquitectura y entrenamiento

El adaptador aplica rank 16 sobre todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel. Se entreno con AdamW a 2e-4, batch 16, durante 1.500 pasos, con mirroring activado y la mitad de cada batch dedicada al conjunto prior (sprites sin trigger, para evitar deriva del estilo base).

Los datos de entrenamiento proceden de sprites del propio modelo base redibujados por un modelo de imagen (Krea 2 con un LoRA de pixel art propio de ThalisAI), en image-to-image a fuerza 0,9 y devueltos a 32x32. Se descartaron los redibujados en los que el sujeto habia sido reemplazado por una calabaza plana, de modo que el LoRA aprende a tallar en lugar de sustituir. Un 10 % de los pares se reservo para validacion. La perdida de validacion bajo de 0,1309 (modelo base) a 0,1126 en el paso 500 y 0,1129 en el 750, subiendo ligeramente a 0,1142 en el 1.500.

## Capacidades

- Generacion de imagenes de pixel art a 32x32 con control de estilo mediante el trigger `carved pumpkin`.
- Transformacion de sujetos existentes (objetos, animales, figuras humanas y armadas) manteniendo su contorno y pose.
- Sobrescritura del estilo: objetos y animales adoptan corteza y cara de calabaza; personas y figuras armadas reciben cabeza de jack-o'-lantern conservando ropa y props.
- Control de intensidad del efecto mediante `--lora-strength` (0,5 a 1,25; rango completo en 0,75 a 1,0).
- Compatibilidad con los modelos Regular y Turbo de Solstice 62M (en Turbo el efecto puede ser mas fuerte).
- Sin trigger, el comportamiento permanece cercano al modelo base.
- Integracion en ComfyUI mediante el nodo LoRA de Pixel Art Nodes.

## Casos de uso

- Generacion de sprites tematicos de Halloween: insertando `carved pumpkin, ` al inicio de la descripcion se obtienen sprites 32x32 con estilo de calabaza tallada, utiles para assets de videojuegos.
- Variantes de personajes para juegos: figuras humanas y armadas reciben cabeza de jack-o'-lantern manteniendo ropa y props, lo que permite crear enemigos o NPCs tematicos a partir de sprites existentes.
- Ilustracion de objetos decorativos: teteras, botas o frutas se convierten en calabazas talladas conservando su forma (una tetera redonda mantiene su silueta y tapa), adecuado para packs de decoracion.
- Creacion rapida de iconos y avatares: con 32x32 y VRAM minima, el modelo permite generar lotes de iconos en hardware modesto para tiendas o redes.
- Prototipado de estilos en pipelines de investigacion: como caso de estudio de adaptacion LoRA sobre modelos de difusion pequenos (62M), sirve para evaluar tecnicas de destilacion de estilo.
- Produccion asistida en ComfyUI: el nodo LoRA de Pixel Art Nodes permite integrar el adaptador en grafos de generacion por lotes para contenido estacional.
- Docencia y demostraciones: el rango de fuerza (0,5 a 1,25) y la comparativa sin trigger ilustran de forma clara como actua un LoRA de estilo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (FID, CLIP score, etc.) en la informacion disponible. Los unicos datos cuantitativos son la perdida de validacion del entrenamiento:

| Paso | Perdida de validacion |
|---|---|
| Modelo base | 0,1309 |
| 500 | 0,1126 |
| 750 | 0,1129 |
| 1.500 | 0,1142 |

## Requisitos de hardware

- VRAM estimada: 1,0 a 1,4 GB de GPU si se usa el text encoder alternativo `prism-60m` (Solstice Prism 60M); el text encoder por defecto esta gated y no se especifica su requisito.
- Cabe en cualquier GPU consumer con mas de 2 GB de VRAM; el cuello de botella es el modelo base, no el adaptador (2,5M de parametros).
- GPU recomendadas: no se especifican modelos concretos; basta una GPU consumer moderna por la baja huella de memoria.
- Despliegue: `generate.py` del repositorio base con `--lora` y `--lora-strength`, o ComfyUI mediante Pixel Art Nodes.
- Latencia y throughput: no disponibles. El peso fp32 del adaptador es de aproximadamente 2,5M parametros; la version bf16 ocupa la mitad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Carved Pumpkin LoRA | 2,5M (LoRA rank 16) | no disponible | validacion 0,1129 (paso 750) | Apache 2.0 | Hugging Face (rolo) |
| Solstice 62M base | 62M | no disponible | validacion 0,1309 | no disponible | Hugging Face |
| Otros LoRA de Solstice 62M (Atlas) | variable | no disponible | no disponible | no disponible | Hugging Face |
| Krea 2 Pixel Art LoRAs | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El adaptador fits solo con los pesos d62-1211 de Solstice 62M; no es portable a otras versiones ni a otros modelos base.
- En los modelos Turbo el efecto puede ser mas fuerte de lo esperado; conviene reducir la fuerza.
- Las figuras con barba o capucha cambian menos: el mago conserva la cara y solo adquiere tonos naranjas.
- El color tiende al naranja en todos los sujetos; los detalles azules o verdes (aletas, tapas) quedan solo como acentos.
- Riesgo de sustitucion completa del sujeto por una calabaza si se usa el trigger sin el LoRA, o si la fuerza se eleva por encima de 1,25.
- El efecto se evaluo con semillas 42 y 43; el comportamiento en otras semillas puede variar.
- El text encoder por defecto es gated; sin el, hay que usar `prism-60m`.
- La model card no documenta sesgos ni idiomas; las descripciones de entrada son en ingles segun los ejemplos.
- En produccion conviene fijar semillas y fuerza para obtener resultados reproducibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-carved-pumpkin-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Krea 2 Pixel Art LoRAs: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=carved-pumpkin
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Listado de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
