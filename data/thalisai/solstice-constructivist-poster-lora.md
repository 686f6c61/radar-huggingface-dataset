# ThalisAI/solstice-constructivist-poster-lora

## Resumen

Solstice Constructivist Poster LoRA es un adaptador de bajo rango (LoRA) de tipo estilo para el modelo de generacion de imagenes Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es transformar la salida del modelo base en composiciones que imitan la estetica de carteles constructivistas y de propaganda: bandas diagonales rojas y negras, rayos radiales, estrellas rojas y circulos negros sobre papel crema, ocupando todo el tile de 32x32 pixeles. El sujeto principal se mantiene centrado con su forma y colores originales.

El adaptador se activa anteponiendo el texto `constructivist poster` a cualquier caption del modelo base, y esta entrenado sobre la version d62-1211 de Solstice 62M. El modelo resuelve un problema concreto de control de estilo en un modelo de difusion pequeno: permite obtener fondos de escena completos y opacos sin cambiar el sujeto, algo que el modelo base no produce de forma fiable. Es relevante porque demuestra que un LoRA de rango 16 y 2,5 M de parametros puede imponer un estilo global coherente en un modelo de solo 62 M de parametros, con inferencia en 1,0 a 1,4 GB de VRAM.

La ficha describe el adaptador, no el modelo base. Los datos de arquitectura, entrenamiento y capacidades del modelo base no se detallan en la informacion disponible y se indican como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base Solstice 62M; rango 16 en todas las capas lineales de atencion y MLP mas las capas de pixeles |
| Parametros totales | 2,5 M de parametros (solo el adaptador LoRA) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; pesos del adaptador en fp32 y bf16 |
| Idiomas soportados | no disponible (el modelo es text-to-image; los prompts de ejemplo estan en ingles) |
| Licencia | Apache License 2.0 |
| Formato de pesos | safetensors (`constructivist-poster.safetensors` en fp32 y `constructivist-poster.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixeles. Se entrenó con AdamW a una tasa de aprendizaje de 2e-4, batch de 16, durante 1.500 pasos, con mirroring activado. La mitad de cada batch corresponde al conjunto prior: sprites planos del modelo base sin el trigger. El checkpoint final elegido fue el de 750 pasos, porque a partir de ahi el efecto apenas cambia y el drift aumenta; a 750 pasos el diseño del poster llena el tile desde una fuerza de 0,75 con el menor drift observado.

Los datos de entrenamiento se generaron a partir de los propios sprites del modelo base, redibujados por un modelo de imagen (Krea 2 con el LoRA de pixel-art de ThalisAI) mediante image-to-image a fuerza 0,9, con prompts que describian el caption original delante de un fondo de poster constructivista. Cada sprite recibio una opcion de cada conjunto entre corchetes (bandas diagonales rojas y negras, rayos, estrella roja, circulo negro, rayas en zigzag), sin texto. Las imagenes resultantes se leyeron de vuelta a 32x32. Un 10 % de los pares se reservo para validacion y ningun sujeto de las imagenes aparece en el conjunto de entrenamiento. El LoRA se entrenó sobre el sprite redibujado de cada par con el caption plano (incluidas las palabras de color) y el trigger antepuesto.

## Capacidades

- Generacion de imagenes text-to-image en resolucion 32x32 pixeles mediante el modelo base Solstice 62M.
- Transferencia de estilo: aplica la estetica de cartel constructivista (rojo, negro y crema, bandas diagonales, rayos, estrellas) anteponiendo `constructivist poster` al caption.
- Preservacion del sujeto: el sujeto se mantiene centrado, con el mismo tamano y colores que sin el LoRA.
- Generacion de fondos de escena opacos: a fuerza 0,75 o superior el tile es completamente opaco, sin fondo transparente, util como scene card o icono con fondo.
- Control de intensidad: la fuerza del LoRA regula el efecto; a 0,5 el efecto es tenue (un tinte rojo o una pequena mancha del diseño), a 0,75-1,0 el diseño llena el tile.
- Compatibilidad con los modelos Turbo de Solstice 62M, donde el efecto puede ser mas fuerte y conviene reducir la fuerza.
- Sin trigger: los prompts sin `constructivist poster` se mantienen cerca del modelo base, con sprites transparentes.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues documentadas; no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de iconos y scene cards para videojuegos en pixel-art: el LoRA produce tiles opacos de 32x32 con fondo de poster, adecuados como iconos de inventario o tarjetas de escena sin necesidad de componer capas manualmente.
- Fondos para sprites de personajes: al mantener el sujeto centrado y con sus colores, se puede usar para generar fichas de personaje con fondo tematico coherente y estilo uniforme en toda una coleccion.
- Prototipado rapido de estetica retro-propagandistica: para explorar direcciones visuales de un juego o proyecto antes de producir assets finales, con inferencia en 1,0-1,4 GB de VRAM en consumer GPU.
- Generacion masiva de variantes controladas: fijando la seed y cambiando el caption, se obtienen variantes del mismo sujeto con fondos distintos, util para datasets sinteticos o catalogos de assets.
- Integracion en pipelines de ComfyUI: el LoRA se carga con el nodo LoRA de Pixel Art Nodes, de modo que puede encadenarse en flujos de trabajo existentes de generacion de pixel-art.
- Creacion de material grafico tematico para prototipos de interfaz o presentaciones: los tiles opacos de 32x32 pueden escalarse como iconos de seccion o miniaturas con un estilo visual reconocible.
- Experimentacion en investigacion sobre adaptadores de bajo rango: con 2,5 M de parametros y un recetario documentado (rank 16, 750 pasos, batch 16), sirve como caso reproducible para estudiar transferencia de estilo en modelos de difusion pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta observaciones cualitativas sobre seeds 42 y 43: el sujeto se mantiene centrado y con sus colores, el fondo varia segun el sujeto (bandas diagonales rojas y negras, rayos radiales, estrellas rojas y circulos negros sobre crema), los sujetos rojos pueden quedar cerca del fondo rojo y a fuerza 0,5 el efecto es tenue.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0 a 1,4 GB de GPU si se usa el text encoder `prism-60m` (Solstice Prism 60M) en lugar del text encoder por defecto, que esta gated.
- GPU recomendadas: no se especifican modelos concretos; por el rango de VRAM, cabe en cualquier GPU consumer con al menos 2 GB de memoria.
- Cabe en consumer GPU: si, con el text encoder prism-60m; el text encoder por defecto requiere descarga gated y no se detalla su requisito de memoria.
- Opciones de despliegue: script `generate.py` del modelo base con flags `--lora` y `--lora-strength`; nodo LoRA de Pixel Art Nodes en ComfyUI. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo text-to-image de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (LoRA de estilo para modelos text-to-image de pixel-art de 32x32). Como referencia interna, el propio autor publica otros LoRA para Solstice 62M en el LoRA Atlas, pero no se aportan datos de rendimiento comparativo.

## Limitaciones y advertencias

- El LoRA solo encaja con los pesos de la version d62-1211 de Solstice 62M; no es compatible con otras versiones del modelo base.
- A fuerza 0,75 o superior el tile es completamente opaco: no sirve para sprites con fondo transparente en ese rango; para cut-outs hay que usar fuerzas menores o prescindir del trigger.
- Los sujetos rojos (cangrejo, manzana roja) pueden quedar poco contrastados con el fondo rojo; suele aparecer un area crema o negra que los enmarca, pero no esta garantizado.
- A fuerza 0,5 el efecto es tenue, por lo que no se obtiene el estilo completo.
- En los modelos Turbo el efecto puede ser mas fuerte de lo esperado y requiere bajar la fuerza.
- El modelo base usa un text encoder gated por defecto; sin el, hay que usar prism-60m para evitar la descarga restringida.
- No hay datos publicados sobre sesgos, tasas de alucinacion, cobertura de idiomas ni rendimiento cuantitativo; las observaciones son cualitativas y limitadas a dos seeds.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el text encoder tienen sus propias condiciones que deben verificarse por separado.
- El repo figura con 0 descargas y 0 likes en el momento de la consulta; el tamano del repo aparece como 0.0 GB, lo que sugiere que los pesos pueden no estar subidos o no son accesibles.

## Enlaces

- Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-constructivist-poster-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA de pixel-art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=constructivist-poster
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio de ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Listado de todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
