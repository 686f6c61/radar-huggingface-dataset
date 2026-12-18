# ThalisAI/solstice-jungle-lora

## Resumen

Solstice Jungle LoRA es un adaptador de estilo (LoRA) de rango 16 desarrollado por ThalisAI (thalismind) para el modelo de generacion de imagenes pixel art Solstice 62M. Su funcion es transformar cualquier prompt de sprite pixelado en una escena ambientada en una selva tropical densa: hojas grandes, lianas, helechos, troncos, rayos de sol, sombra verde o noche con luciernagas, ocupando el tile completo de 32x32 mientras el sujeto principal permanece centrado con sus propios colores.

El adaptador pesa 2,5 millones de parametros en fp32 (con version bf16 de la mitad de tamano) y se distribuye en formato safetensors. Se activa anteponiendo la palabra clave `jungle` al caption, con una fuerza recomendada de 0,75. Es relevante porque demuestra un flujo de entrenamiento de LoRA sobre un modelo base pequeno (62M) mediante datos sinteticos generados con un modelo de imagen externo (Krea 2) y un LoRA de pixel art propio, un patron reproducible para especializacion de estilo con recursos minimos.

La licencia es Apache 2.0 y el adaptador solo es compatible con los pesos de la release d62-1211 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base Solstice 62M, un modelo text-to-image de pixel art |
| Parametros totales | 2,5 millones (adaptador LoRA, rango 16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en fp32 y bf16) |
| Idiomas soportados | No disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`jungle.safetensors` en fp32, `jungle.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador aplica rango 16 sobre todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixeles. Se entreno con AdamW a tasa de aprendizaje 2e-4, batch de 16, 1.500 pasos y aumento de datos por espejo (mirroring). La mitad de cada batch corresponde al conjunto previo (prior set): sprites planos sin la palabra clave, para preservar el comportamiento original del modelo base cuando no se usa el trigger. Un 10% de los pares se reservo para validacion y ningun sujeto de las imagenes aparece en el conjunto de entrenamiento. La configuracion completa esta en `train-config.json`.

Los datos de entrenamiento se generaron a partir de los propios sprites del modelo base, redibujados por un modelo de imagen externo: cada sprite se amplio y redibujo con Krea 2 usando el LoRA de pixel art de ThalisAI, en modo image-to-image con fuerza 0,9, con prompts que describian el sujeto en una selva tropical densa (combinando opciones de follaje, iluminacion y ambiente), y despues se reescalo de vuelta a 32x32. El LoRA se entreno sobre el sprite redibujado con el caption plano correspondiente (incluyendo palabras de color) precedido del trigger `jungle`.

## Capacidades

- Generacion de imagenes pixel art de 32x32 con fondos de selva tropical: hojas gigantes, lianas colgantes, troncos, raices, helechos, cascadas, caminos entre palmeras y flores tropicales.
- Variacion de iluminacion y ambiente: rayos de sol, sombra brumosa, noche con luciernagas o resplandor de atardecer.
- Control de intensidad del estilo mediante el parametro de fuerza del LoRA (0,5 a 1,0 y superiores), que regula cuanto ocupa la selva el tile.
- Preservacion del sujeto: a fuerza 0,75 el sujeto permanece centrado y conserva su forma y colores.
- Compatibilidad con el modelo base Solstice 62M (release d62-1211 Regular y modelos Turbo, con efecto potencialmente mas fuerte en estos ultimos).
- Integracion en ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Prompts sin el trigger mantienen el comportamiento cercano al modelo base (sprites con fondo transparente).
- No dispone de tool calling, razonamiento multi-paso ni capacidades de audio o video: es un adaptador de estilo para generacion de imagen.

## Casos de uso

- Generacion de fondos para videojuegos pixel art: anteponiendo `jungle` a cualquier caption de personaje u objeto se obtiene un tile opaco de 32x32 con escena selvática completa, util como tarjeta de escena, icono con fondo o fondo de nivel.
- Creacion de escenarios ambientales para prototipos: con fuerza 0,75 el sujeto queda centrado sobre la selva, lo que permite generar rapidamente variaciones de un mismo personaje en distintos entornos tropicales (dia, noche, atardecer) cambiando solo el prompt.
- Produccion de assets para juegos con tematica tropical: combinando el trigger con descripciones de flora y fauna se obtienen sprites de escena coherentes en estilo y paleta, sin necesidad de disenar cada fondo manualmente.
- Iteracion rapida de arte conceptual: el flujo con `generate.py` y `--lora-strength` permite probar distintas intensidades del estilo (0,5, 0,75, 1,0) sobre un mismo seed para elegir el equilibrio entre sujeto y fondo.
- Integracion en pipelines de ComfyUI: el adaptador se carga con el nodo LoRA de Pixel Art Nodes, lo que facilita incorporarlo a flujos de generacion por lotes de sprites ambientados.
- Investigacion sobre entrenamiento de LoRA con datos sinteticos: la receta documentada (redibujado con Krea 2, prior set del 50%, rango 16, 1.500 pasos) sirve como referencia reproducible para especializar modelos pequenos de text-to-image.
- Generacion de tarjetas de escena para juegos de rol o narrativos: al producir tiles opacos a fuerza 0,75 o superior, el resultado funciona directamente como ilustracion de escena sin recorte adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,0 y 1,4 GB de GPU usando el text encoder Solstice Prism 60M (`--text-encoder prism-60m`), segun la model card. El text encoder por defecto es gated y no se especifica su requisito de memoria.
- El adaptador en si ocupa 2,5 millones de parametros en fp32 (o la mitad en bf16), por lo que su huella adicional es minima.
- Cabe en cualquier GPU consumer con al menos 1,5 GB de VRAM libre; no se indican modelos concretos de GPU recomendados.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base (PyTorch) y ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Solstice Jungle LoRA | LoRA de estilo sobre Solstice 62M | 2,5M (adaptador) | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face |
| Solstice 62M (base) | Text-to-image pixel art | 62M | No disponible | Sin benchmarks publicados | No disponible en la informacion | Hugging Face |
| Krea-2-Pixel-Art-LoRAs | LoRA de pixel art para Krea 2 | No disponible | No disponible | Sin benchmarks publicados | No disponible en la informacion | Hugging Face |
| Solstice Prism 60M | Text encoder alternativo para Solstice | 60M | No disponible | Sin benchmarks publicados | No disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento cuantitativos para establecer una comparativa numerica con alternativas de la misma categoria.

## Limitaciones y advertencias

- A fuerza 0,75 o superior el sprite es un tile opaco: no hay fondo transparente, por lo que no sirve como sprite recortable en ese rango.
- Los sujetos verdes o finos (arboles, helechos, briznas de hierba) pueden fundirse con las hojas, y los sujetos oscuros pueden perderse en la sombra.
- A partir de fuerza 1,0 pueden aparecer rayos de resplandor naranja en la parte superior del tile en algunos seeds; a 1,25 son frecuentes y el sujeto se reduce aun mas.
- El LoRA solo es compatible con los pesos de la release d62-1211 del modelo base; no funciona con otras versiones.
- En los modelos Turbo el efecto puede ser mas fuerte de lo esperado, por lo que puede requerir reducir la fuerza.
- El text encoder por defecto del modelo base es gated; para evitar la descarga restringida hay que usar `--text-encoder prism-60m`.
- Los prompts de ejemplo estan en ingles; no se documenta soporte multilingue.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de sus terminos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-jungle-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas de Solstice: https://thalismind.github.io/solstice-lora-atlas/#lora=jungle
- Embedding Atlas de Solstice: https://thalismind.github.io/solstice-embedding-atlas/
- Text encoder Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Nodos de ComfyUI para pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Listado de todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
