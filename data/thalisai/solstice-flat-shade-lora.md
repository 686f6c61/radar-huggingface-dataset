# ThalisAI/solstice-flat-shade-lora

## Resumen
Solstice Flat Shade LoRA es un adaptador de bajo rango (LoRA) experimental para el modelo de generacion de imagenes Solstice 62M, desarrollado por ThalisAI. Su funcion concreta es transformar el estilo de sombreado de los sprites de pixel art generados por el modelo base, sustituyendo los degradados de sombra por rellenos planos de color aplanados, manteniendo los contornos oscuros.

El adaptador se activa mediante el prefijo de texto "flat colours" en el prompt. Tiene 0,63 millones de parametros con rango 4, un tamano muy reducido en comparacion con el modelo base de 62 millones de parametros. La version actual, d62-1224 (2026-12-27), es compatible con los pesos 1.0 de Solstice 62M y existe una version beta anterior para d62-1211.

Es relevante para la comunidad de pixel art procedimental porque demuestra como una edicion de imagen determinista puede servir como dato de entrenamiento para un LoRA de estilo sobre un modelo generativo pequeno, sin necesidad de un dataset anotado manualmente. Al ser un adaptador sobre un modelo de 62M, puede ejecutarse en GPU de consumo en un rango de 1,0 a 1,4 GB de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango sobre transformer de difusion/text-to-image Solstice 62M) |
| Parametros totales | 0,63M (LoRA, rango 4) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image) |
| Tipos de cuantizacion | fp32, bf16 (pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`flat-shade.safetensors`, `flat-shade.bf16.safetensors`) |

## Arquitectura y entrenamiento
El LoRA se aplica sobre Solstice 62M (release d62-1224, 1.0), un modelo text-to-image de pixel art. El adaptador tiene rango 4 y 0,63 millones de parametros en fp32, con una variante bf16 de la mitad de tamano. Es compatible con la version 1.0 del modelo base y funciona tambien sobre las variantes Turbo, donde el efecto puede ser mas intenso.

El entrenamiento se realizo sobre los propios sprites del modelo base (el conjunto publico `ThalisAI/solstice-prior-d62-1224-dataset`, dibujado por d62-1224) a los que se aplico una edicion de imagen exacta para aplanar las sombras: en cada area conexa de color no oscuro se sustituyo la rampa de sombreado por un relleno plano. No se usaron pares de imagenes anotados manualmente, sino una transformacion determinista sobre las salidas del propio modelo. Existe una version beta para d62-1211 en el directorio `d62-1211/`, marcada como experimental.

## Capacidades
- Transformacion de estilo: aplana las rampas de sombreado de los sprites en rellenos de color planos, conservando contornos oscuros y marcas (manchas, bandas).
- Activacion por prefijo: el efecto se activa con el prefijo "flat colours" en el caption; sin el prefijo, los sprites se mantienen cercanos al modelo base.
- Intensidad ajustable: la fuerza recomendada es 1,0; a 0,5 el efecto es muy leve.
- Compatibilidad con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Generacion de sprites de pixel art de 32px (el script anade el prefijo "pixel art, 32px," automaticamente).
- Integracion con el modelo base Solstice 62M y sus variantes Turbo.
- No dispone de capacidades de vision, audio, tool calling ni razonamiento multi-paso (es un LoRA de estilo para text-to-image).

## Casos de uso
- Generacion de assets de pixel art con estetica retro plana: usar el prefijo "flat colours" para obtener sprites con rellenos planos y contornos marcados, utiles para juegos con paleta limitada.
- Pipeline de arte procedimental en videojuegos: integrar el LoRA con Solstice 62M en una herramienta de generacion por lotes de sprites (frogs, patos, sillas, arboles, etc.) para prototipado rapido de assets.
- Prototipado de paletas y estilos: comparar el mismo capitulo con y sin el LoRA para evaluar variantes de sombreado sin rediseñar los sprites desde cero.
- Estudio de ediciones deterministas como dato de entrenamiento: reproducir la receta de editar salidas del modelo base para entrenar adaptadores de estilo de bajo rango.
- Uso en ComfyUI: cargar el adaptador con Pixel Art Nodes dentro de un flujo grafico de generacion para artistas que trabajan con nodos.
- Generacion en GPU de consumo: ejecutar el modelo base en 1,0-1,4 GB de VRAM con el text encoder alternativo Prism 60M, usando el LoRA para estilizar sin recursos de datacenter.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: 1,0 a 1,4 GB de GPU usando el text encoder alternativo `prism-60m` en lugar del encoder por defecto (que esta restringido).
- GPU recomendadas: cabe en GPU de consumo; no se especifican modelos concretos en la informacion disponible.
- Cabe en consumer GPU: si, el rango de 1,0-1,4 GB de memoria es compatible con tarjetas de gama media y alta.
- Opciones de despliegue: script `generate.py` del modelo base, ComfyUI mediante Pixel Art Nodes; no se mencionan vLLM, llama.cpp ni Ollama (no aplicables a text-to-image).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Flat Shade LoRA (este) | 0,63M (LoRA r4) | Adaptador de estilo | no disponible | Apache 2.0 | Hugging Face, repo publicado |
| Solstice 62M (base) | 62M | Text-to-image pixel art | no disponible | no disponible en la informacion | Hugging Face |
| Solstice Prism 60M | 60M | Text encoder auxiliar | no disponible | no disponible en la informacion | Hugging Face |
| Otros LoRA de Solstice 62M | no disponible | Adaptadores de estilo | no disponible | variable | Hugging Face (coleccion de LoRA de Solstice) |

No se dispone de datos comparativos de rendimiento ni de modelos de la misma categoria alternativos con cifras verificables.

## Limitaciones y advertencias
- El efecto es suave: a fuerza 1,0 el aplanado es moderado; a 0,5 los sprites son casi identicos a los del modelo base.
- Los sujetos con mucho detalle (armaduras de caballero, capas de arquero, maquinaria, barcos) conservan parte de sus sombras y se aplanan menos.
- Dependencia estricta de la version del modelo base: los archivos de la raiz solo son compatibles con los pesos d62-1224 (1.0); los de `d62-1211/` solo con la beta.
- Sin el prefijo "flat colours", el adaptador apenas altera la salida, aunque puede hacer pequenos cambios en algunos sprites; el modelo base tampoco aplana las sombras solo por el texto.
- Puede haber pequenos desplazamientos de color (por ejemplo, el tallo palido de una seta volviendose ligeramente verde en una semilla).
- En las variantes Turbo el efecto puede intensificarse y sobreshootear; se recomienda bajar la fuerza.
- Los prompts sin el prefijo no garantizan invariancia total respecto al modelo base.
- No hay informacion sobre sesgos ni sobre idiomas soportados; el autor lo describe como experimental.

## Enlaces
- Hugging Face: https://huggingface.co/ThalisAI/solstice-flat-shade-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Dataset del prior set 1.0: https://huggingface.co/datasets/ThalisAI/solstice-prior-d62-1224-dataset
- Text encoder Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=flat-shade
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Coleccion de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
