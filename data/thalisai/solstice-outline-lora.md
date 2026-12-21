# ThalisAI/solstice-outline-lora

## Resumen

Solstice Outline LoRA es un adaptador de bajo rango (LoRA) de tipo estilo para el modelo de generacion de imagenes Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es convertir cualquier prompt de texto a imagen en un dibujo de contorno: lineas oscuras de un pixel sobre fondo transparente, sin rellenos de color, con algunas lineas interiores. Se activa anteponiendo la etiqueta "outline only" al caption.

El adaptador tiene rango 16, 2,5 millones de parametros y se distribuye en safetensors en fp32 (con variante bf16). Esta pensado para el modelo base Solstice 62M (release d62-1211), un modelo de difusion text-to-image de 62 millones de parametros orientado a pixel art de 32 px. La relevancia practica es que permite generar sprites de contorno limpios y transparentes para pipelines de arte pixelado sin reentrenar el modelo base.

La licencia es Apache 2.0, lo que facilita su uso comercial y su integracion en herramientas como ComfyUI mediante el nodo LoRA de Pixel Art Nodes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image Solstice 62M |
| Parametros totales | 2,5 millones (rango 16) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | fp32 (principal) y bf16 (variante `outline.bf16.safetensors`) |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador aplica rango 16 sobre todas las capas lineales de atencion y MLP, ademas de las capas de pixel del modelo base. Se entreno con AdamW a 2e-4, batch de 16, 1.500 pasos y mirroring activado. El conjunto de datos se genero a partir de sprites del propio modelo base: 253 sujetos dibujados desde captions simples, a los que se aplico una edicion de imagen exacta que conservaba el contorno y las lineas oscuras mas fuertes como tinta y limpiaba el resto a transparente. Se retuvieron 239 pares para entrenamiento y 24 para validacion.

Cada batch mezclaba al 50 % el conjunto de entrenamiento (sprites de contorno con la etiqueta "outline only") y un conjunto previo de 239 sprites planos sin la etiqueta, para preservar el comportamiento del modelo base cuando el trigger no esta presente. La perdida de validacion bajo de 0,2231 en el modelo base a 0,1482 a los 1.500 pasos; el checkpoint de 750 pasos es cercano, pero el de 1.500 borra los rellenos de forma mas completa. Las imagenes de muestra se generaron con 30 pasos Heun, guidance 4.0 y semillas 42 y 43.

## Capacidades

- Generacion de sprites de contorno a partir de texto: lineas oscuras de un pixel con interior transparente y algunas lineas interiores.
- Control mediante etiqueta trigger: "outline only" al inicio del prompt activa el estilo; sin ella, el modelo base apenas cambia.
- Compatibilidad con el modelo base Solstice 62M (release d62-1211) y con las variantes Turbo, donde el efecto puede ser mas fuerte.
- Integracion en ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Preservacion del comportamiento del modelo base para otros sprites cuando el trigger no se usa.
- No dispone de tool calling, agentes, vision ni capacidades multilingues documentadas (es un adaptador de estilo para generacion de imagenes).

## Casos de uso

- Generacion de sprites de contorno para videojuegos 2D: anteponiendo "outline only" a captions de objetos (tetera, seta, silla) se obtienen contornos limpios y transparentes listos para usar como capa de linea en pipelines de arte pixelado.
- Creacion de assets para colorear o rellenar en herramientas de edicion: el interior transparente permite aplicar colorizacion posterior por capas sin tener que recortar.
- Prototipado rapido de iconos y objetos de 32 px: el modelo base esta orientado a pixel art de 32 px y el LoRA reduce el coste de producir variantes de contorno para revision de estilo.
- Integracion en ComfyUI para artistas: cargando el LoRA con el nodo de Pixel Art Nodes se puede mantener cargado y activar el estilo solo cuando el prompt incluye el trigger, sin cambiar de modelo.
- Generacion de conjuntos de lineas interiores (hojas, cuencas, tapas, listones): util para documentar o comparar variantes de un mismo objeto con distintas semillas.
- Evaluacion de estilos en investigacion: al ser un LoRA pequeno (2,5 M de parametros) y con receta reproducible, sirve como caso de estudio para tecnicas de adaptacion de bajo rango en modelos de difusion pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de rendimiento es la perdida de validacion: 0,2231 para el modelo base frente a 0,1482 a los 1.500 pasos del LoRA, sobre 24 pares retenidos.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0 a 1,4 GB de memoria GPU si se usa el text encoder `prism-60m` (Solstice Prism 60M) en lugar del encoder por defecto, que es gated.
- GPU recomendadas: no se especifican modelos concretos; por el rango de memoria, cabe en GPUs consumer de gama media y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: si, con el text encoder `prism-60m` el requisito es de 1,0 a 1,4 GB de VRAM.
- Opciones de despliegue: script `generate.py` del modelo base, integracion en ComfyUI mediante Pixel Art Nodes; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de imagen).
- Latencia y throughput estimados: no disponibles.
- Nota de compatibilidad: el LoRA solo encaja con los pesos d62-1211 del modelo base.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros LoRA de estilo ni de modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- El LoRA funciona como interruptor, no como dial: a fuerza 0,5 aproximadamente la mitad de los sujetos salen como contorno y el resto conserva color; a 0,75 algunos aun tienen color residual. Se recomienda fuerza 1,0.
- Los objetos funcionan mejor que las figuras: el caballero y el arquero se fragmentan.
- Pueden quedar restos pequenos a fuerza 1,0, como el pico naranja de un pato, pixeles blancos o un punto de tinta suelto junto a la figura.
- El resultado es tinta oscura sobre fondo transparente; debe visualizarse sobre fondo claro.
- Los prompts sin "outline only" se dejan casi intactos, pero no estan garantizados al 100 %: en las pruebas se observan cambios pequenos en algunos sprites.
- El LoRA solo es compatible con los pesos d62-1211 del modelo base; en las variantes Turbo el efecto puede ser mas fuerte y conviene bajar la fuerza.
- El encoder de texto por defecto es gated; para evitar la descarga restringida hay que usar `prism-60m`.
- No hay datos sobre sesgos, alucinaciones, idiomas soportados ni evaluaciones formales de calidad mas alla de la perdida de validacion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el encoder gated tienen sus propias condiciones que deben revisarse.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-outline-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=outline
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio de nodos para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Listado de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
