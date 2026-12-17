# ThalisAI/solstice-grime-slider

## Resumen

Solstice Grease and Grime Slider es un adaptador LoRA de tipo slider para el modelo de generacion de imagenes pixel art Solstice 62M (release d62-1211), desarrollado por ThalisAI (thalismind). Su funcion es controlar la cantidad de suciedad, oxido, musgo, grasa y pintura desconchada en las superficies de los sprites generados: las fuerzas positivas anaden desgaste y las negativas pulen y abrillantan la superficie. No requiere palabra de activacion; la fuerza del LoRA es el unico control.

El adaptador se entren6 con 534 pares de sprites del propio modelo base (objetos fabricados: herramientas, muebles, vehiculos, armaduras y edificios), manteniendo por construccion la silueta y las lineas de contorno originales. Es relevante porque ofrece un control continuo y reversible del acabado superficial sin modificar la forma del sprite, algo util para pipelines de generacion de assets pixel art con variantes de estado (nuevo frente a deteriorado).

El LoRA tiene rango 16 y 2,5 millones de parametros en fp32 (con version bf16 de la mitad de tamano), se distribuye en formato safetensors y solo es compatible con los pesos d62-1211 del modelo Regular (teacher).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base Solstice 62M, text-to-image pixel art |
| Parametros totales | 2,5 millones (rango 16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 y bf16 (ficheros `grime-slider.safetensors` y `grime-slider.bf16.safetensors`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 acoplado al modelo base Solstice 62M en su version Regular (teacher), release d62-1211. El entrenamiento emplea un unico adaptador para los dos extremos del slider: los sprites sucios se entrenan con el adaptador a fuerza +1 y los pulidos a fuerza -1, con la mitad de cada lote dedicada a cada extremo, de modo que la fuerza 0 reproduce el modelo base pixel a pixel.

Los datos consisten en 534 pares de sprites generados por el propio modelo base sobre 104 objetos fabricados (objetos, herramientas, muebles, vehiculos, armaduras y edificios). Para el extremo sucio se redibujo cada sprite con suciedad mixta y, por separado, con oxido, musgo, grasa, barro y pintura desconchada, anadiendo la palabra correspondiente a la leyenda; el redibujado se compuso sobre el original conservando exactamente la transparencia y todos los pixeles de contorno y lineas de seccion oscuras, tomando el color del redibujado sobre la luminosidad original con un oscurecimiento limitado. Para el extremo pulido se aplico un redibujado pulido con la misma mascara, mas contraste, color y un brillo blanco. Se reservaron 47 sprites para validacion y ninguno de los 16 objetos mostrados en las imagenes de ejemplo pertenece al conjunto de entrenamiento.

## Capacidades

- Control continuo del acabado superficial de sprites pixel art mediante la fuerza del LoRA, en rango recomendado de -1 (pulido) a +1,5 (sucio), con -1,5 a +2 probados.
- Seleccion del tipo de suciedad mediante palabras en el prompt: *rusty*, *mossy*, *greasy*, *dirty* o *with chipped paint*; musgo y oxido son los mas marcados, mientras que *greasy* y *dirty* producen manchas oscuras similares.
- Conservacion de la forma: el contorno, las lineas de seccion internas y la silueta se mantienen; en los objetos de prueba el solapamiento de silueta con el dibujo base es de 0,96 a +1 y 0,94 a -1.
- Sin palabra de activacion: cualquier fuerza distinta de cero afecta a todos los prompts.
- Generacion text-to-image heredada del modelo base Solstice 62M; el prefijo `pixel art, 32px, ` lo anade `generate.py` automaticamente.
- Compatibilidad con ComfyUI mediante el nodo LoRA de Pixel Art Nodes, que admite fuerzas de -8 a 8.
- No dispone de tool calling, razonamiento multi-paso ni capacidades multilingues documentadas.

## Casos de uso

- Generacion de variantes de estado de assets: un mismo sprite puede producirse en version nueva, ligeramente usada o muy deteriorada manteniendo la misma semilla, lo que permite crear conjuntos coherentes de assets para un videojuego.
- Produccion de tilesets y sprites para juegos con sistema de desgaste: aplicar fuerza +1 o +1,5 a objetos de escenario (barriles, bancos, vehiculos) para representar entornos abandonados o en ruinas.
- Creacion de iconos de inventario con niveles de calidad: usar fuerzas negativas (-0,5 a -1) para objetos recien fabricados o mejorados y positivas para objetos danados.
- Automatizacion de pipelines de arte pixel art: integrar el LoRA en un flujo con `generate.py` o ComfyUI para generar lotes de sprites con parametros de suciedad controlados por configuracion.
- Prototipado rapido de direccion artistica: comparar el mismo objeto a distintas fuerzas para decidir el grado de desgaste de un estilo visual antes de encargar arte final.
- Generacion de assets para prototipos y game jams: al ser un LoRA ligero (2,5 M de parametros) sobre un modelo de 62 M, el coste computacional es bajo y permite iterar rapidamente en equipos con recursos limitados.
- Efectos de envejecimiento selectivo en escenas: aplicar el LoRA a objetos concretos de una escena (por ejemplo, solo a la maquinaria) mientras el resto se mantiene limpio, siempre que se genere por objetos separados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas cualitativas y de conservacion de forma: solapamiento de silueta con el dibujo base de 0,96 a fuerza +1 y 0,94 a fuerza -1 en los objetos de prueba.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el LoRA anade solo 2,5 M de parametros (unos 10 MB en fp32, la mitad en bf16) sobre el modelo base Solstice 62M, por lo que el requisito dominante es el del modelo base, no el del adaptador.
- GPU recomendadas: no disponible; al tratarse de un modelo base de 62 M de parametros, es previsible que quepa en GPU de consumo, aunque la model card no especifica modelos concretos.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del modelo base, sin datos concretos en la informacion disponible.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M con los flags `--lora` y `--lora-strength`; ComfyUI mediante el nodo LoRA de Pixel Art Nodes; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo text-to-image de este tipo).
- Latencia y throughput estimados: no disponible.
- Nota de compatibilidad: el LoRA solo encaja con los pesos d62-1211 del modelo Regular (teacher); los modelos Turbo no han sido probados.

## Comparativa con modelos similares

No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (LoRA slider de desgaste para pixel art). Como referencia del ecosistema del propio modelo base:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Grease and Grime Slider | LoRA slider sobre Solstice 62M | 2,5 M (rango 16) | no disponible | Apache 2.0 | Hugging Face (ThalisAI/solstice-grime-slider) |
| Solstice 62M | Modelo base text-to-image pixel art | 62 M | no disponible | no disponible en esta ficha | Hugging Face (ThalisAI/solstice-62m-pixel-art) |
| Otros LoRA para Solstice 62M | Adaptadores LoRA | no disponible | no disponible | no disponible | Listado en Hugging Face con el filtro `base_model:adapter:ThalisAI/solstice-62m-pixel-art` |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; el entrenamiento se limita a 104 objetos fabricados, por lo que el comportamiento en otras categorias (personas, animales) no esta probado.
- Riesgo de alucinacion: a fuerza +2 (el maximo probado) algunos sprites pierden pequenos detalles, como una mancha extrana en una silla; el guardado de 1.500 pasos se rompe a +2.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: Apache 2.0, permite uso comercial con las obligaciones de la licencia; el modelo base tiene su propia licencia, no detallada en esta informacion.
- El LoRA solo es compatible con los pesos d62-1211 del modelo Regular (teacher); los modelos Turbo no han sido probados.
- No tiene palabra de activacion: cualquier fuerza distinta de cero modifica todos los prompts, por lo que debe cargarse solo cuando se desee el efecto.
- El tipo de suciedad se controla con palabras en el prompt, pero *greasy* y *dirty* producen resultados muy parecidos (manchas oscuras); musgo y oxido son los mas marcados.
- La fuerza recomendada es de -1 a +1,5; fuera de ese rango (-1,5 a +2 probados) el comportamiento se degrada.
- El repo figura con 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo aparece como 0.0 GB, lo que puede indicar que los pesos no estaban subidos o no eran visibles en ese momento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-grime-slider
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder alternativo Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=grime
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de ComfyUI (Pixel Art Nodes): https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Listado de todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
