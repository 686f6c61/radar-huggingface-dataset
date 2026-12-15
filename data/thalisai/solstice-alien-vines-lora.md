# ThalisAI/solstice-alien-vines-lora

## Resumen

Solstice Alien Vines LoRA es un adaptador de estilo (LoRA) de rango 16 desarrollado por ThalisAI para el modelo generativo de pixel art Solstice 62M (release d62-1211). Su funcion es anadir un motivo visual concreto —musgo verde azulado en la base, enredaderas violeta oscuro y racimos de perlas luminosas— alrededor y sobre el sujeto descrito en el prompt, sin alterar la forma ni los colores originales del sprite. Se activa anteponiendo la frase "alien vines and glowing pearls" a la descripcion del sujeto.

El adaptador tiene 2,5 millones de parametros en fp32 y se distribuye como un unico archivo `alien-vines.safetensors` de 0,0 GB de tamano de repositorio declarado. Se entreno sobre 239 pares de sprites de 32x32 generados por el propio modelo base y redibujados con un modelo de imagen externo (Krea 2 con un LoRA de pixel art del mismo autor). Es relevante para desarrolladores que generan sprites de videojuego con Solstice 62M y necesitan un acabado tematico coherente sin reentrenar el modelo base.

La ficha cubre un adaptador LoRA, no un modelo fundacional: la mayoria de especificaciones de arquitectura, contexto e idiomas corresponden al modelo base o no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base Solstice 62M; rango 16 en todas las capas lineales de atencion y MLP, mas las capas de pixel |
| Parametros totales | 2,5 millones (adaptador); el modelo base tiene 62 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el adaptador se publica en fp32 |
| Idiomas soportados | no disponible (el prompt se escribe en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`alien-vines.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado a todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel. El modelo base Solstice 62M es un generador de pixel art de 62 millones de parametros con pipeline text-to-image, aunque la model card no detalla su arquitectura interna (transformer, difusion u otra). El LoRA solo es compatible con los pesos del release d62-1211 y funciona tambien sobre las variantes Turbo del modelo base, donde el efecto puede resultar mas intenso.

Los datos de entrenamiento son 239 sprites generados por el propio modelo base a partir de captions planas; cada sprite se amplio y redibujo con Krea 2 (con un LoRA de pixel art del autor, image-to-image a fuerza 0,75) usando el caption original mas una descripcion del crecimiento, y se releyo a 32x32. El LoRA se entreno sobre el sprite redibujado con el caption plano precedido del trigger; los sprites planos con el mismo caption sin trigger forman el conjunto prior. Se reservaron 24 pares para validacion y ninguno de los 16 sujetos de las imagenes de muestra esta en el conjunto. La receta usa AdamW a 2e-4, batch 16, 1.500 pasos con mirroring activado, y la mitad de cada batch es el conjunto prior. La perdida de validacion bajo de 0,2056 (modelo base) a 0,1818 a 750 pasos y se mantuvo en 0,1812 a 1.500 pasos; se publica el checkpoint de 1.500 pasos. El muestreo de las imagenes de muestra uso 30 pasos Heun, guidance 4,0 y semillas 42 y 43.

## Capacidades

- Generacion de sprites de pixel art de 32x32 con un motivo tematico de enredaderas alienigenas, musgo y perlas luminosas.
- Aplicacion del motivo mediante la frase trigger "alien vines and glowing pearls" antepuesta a cualquier caption.
- Control de intensidad del efecto mediante la fuerza del LoRA: 0,5 anade unas pocas perlas y musgo, 0,75 produce un envoltorio parcial y 1,0 el crecimiento completo; por encima de 1,0 el crecimiento domina y a 1,25 los sujetos pequenos empiezan a desaparecer.
- Preservacion de la forma y los colores del sujeto original (una manzana sigue siendo roja, un pato sigue siendo amarillo).
- Sin trigger, los prompts se mantienen cercanos al modelo base, con pequenos cambios en el dibujo en algunos casos.
- Integracion en ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues documentadas.

## Casos de uso

- Generacion de assets para videojuegos con tematica organica o alienigena: anteponiendo el trigger a captions de objetos, armas o personajes se obtienen sprites de 32x32 con musgo, enredaderas y perlas coherentes entre si, listos para un tileset o atlas.
- Variantes tematicas de un catalogo existente: el mismo caption sin trigger produce el sprite base y con trigger produce la version "colonizada por enredaderas", lo que permite generar dos skins del mismo objeto manteniendo la forma y los colores.
- Prototipado rapido en ComfyUI: el LoRA se carga con el nodo de Pixel Art Nodes y se ajusta la fuerza entre 0,5 y 1,0 para calibrar cuanto crecimiento se quiere sin reentrenar nada.
- Composicion de escenas pixel art: como el musgo y las perlas sobresalen del contorno del sujeto, el sprite resultante sirve para decorar escenarios con vegetacion alienigena; conviene dejar margen alrededor al integrarlo.
- Sujetos delgados con envoltorio visible: espadas, arcos y objetos alargados reciben enredaderas a lo largo de su longitud, utiles para items de fantasia o ciencia ficcion.
- Experimentacion con adaptadores LoRA de bajo rango: con 2,5 millones de parametros y una receta documentada en `train-config.json`, sirve como referencia para entrenar adaptadores de estilo sobre modelos de pixel art pequenos.
- Despliegue en entornos con poca VRAM: junto al modelo base y el text encoder Prism 60M, la inferencia cabe en 1,0 a 1,4 GB de memoria de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la perdida de validacion del entrenamiento: 0,2056 para el modelo base, 0,1818 a 750 pasos y 0,1812 a 1.500 pasos sobre 24 pares reservados.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0 a 1,4 GB de GPU usando el text encoder Prism 60M (`--text-encoder prism-60m`); con el text encoder por defecto, que es gated, no se indica la VRAM necesaria.
- GPU recomendadas: no disponible; el rango de memoria indicado cabe en cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superiores), aunque no se especifican modelos concretos.
- Cabe en GPU consumer: si, segun el rango de 1,0 a 1,4 GB indicado.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M y nodo LoRA de ComfyUI en Pixel Art Nodes; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un generador de imagenes de este tipo).
- Latencia y throughput: no disponible. El muestreo de las imagenes de muestra uso 30 pasos Heun con guidance 4,0.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El unico punto de referencia es el propio modelo base Solstice 62M sin el LoRA y el LoRA de pixel art de Krea 2 usado para generar los datos de entrenamiento, pero no hay cifras comparativas publicadas.

## Limitaciones y advertencias

- El LoRA solo es compatible con los pesos del release d62-1211 de Solstice 62M; no funciona con otras versiones.
- El sprite crece: el musgo y las perlas se extienden mas alla del contorno del sujeto, por lo que hay que dejar margen al componer sprites en una escena.
- A fuerzas superiores a 1,0 el crecimiento domina la imagen y a 1,25 los sujetos pequenos empiezan a desaparecer.
- En las variantes Turbo del modelo base el efecto puede ser mas fuerte; hay que bajar la fuerza si se sobrepasa.
- Sin el trigger, el LoRA introduce pequenos cambios en el dibujo en algunos prompts respecto al modelo base.
- Los sujetos delgados (espadas, arcos) quedan envueltos en mayor medida que los compactos.
- Los datos de entrenamiento proceden de sprites generados por el propio modelo base y redibujados por un modelo externo (Krea 2), lo que puede introducir sesgos estilisticos de ese modelo.
- El conjunto de entrenamiento es pequeno (239 pares) y el autor solo documenta resultados en semillas 42 y 43; el comportamiento en otros prompts o semillas no esta validado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el text encoder por defecto tienen sus propias condiciones (el text encoder por defecto es gated).
- No hay informacion sobre sesgos, idiomas ni riesgo de alucinacion, ya que se trata de un generador de imagenes y no de un modelo de lenguaje.

## Enlaces

- Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-alien-vines-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder alternativo Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Repositorio del autor en GitHub: https://github.com/thalismind
- Nodos de ComfyUI para pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
- Listado de LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
