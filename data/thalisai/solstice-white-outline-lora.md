# ThalisAI/solstice-white-outline-lora

## Resumen

Solstice White Outline LoRA es un adaptador de bajo rango (LoRA) de tipo estilo para el modelo de generacion de imagenes pixel art Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es anadir un borde blanco de un pixel alrededor del sprite generado, con apariencia de pegatina, sin alterar los colores, el sombreado ni el contorno oscuro original del sprite. El adaptador se activa anteponiendo el texto `white outline` a cualquier caption, y deja practicamente intactas las generaciones que no incluyen ese disparador.

El modelo base es Solstice 62M (release d62-1224, version 1.0), un modelo texto-a-imagen de 62 millones de parametros especializado en sprites pixel art de 32 píxeles. El LoRA tiene rango 4, 0,63 millones de parametros y se distribuye en safetensors en fp32 (y una variante bf16 de la mitad de tamano) bajo licencia Apache 2.0. Segun la model card, funciona desde fuerza 0,5 (con todas las pruebas mostrando el anillo en dos seeds) y empieza a aparecer de forma parcial a 0,25.

Es relevante porque demuestra un patron de personalizacion muy ligero y controlable (0,63M de parametros sobre un modelo de 62M, aproximadamente un 1 % adicional) aplicado a un modelo pequeno que cabe en 1,0-1,4 GB de VRAM con el codificador de texto ligero, lo que permite ejecutar generacion de sprites con estilos especificos en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango, rank 4) sobre el modelo base de difusion/transformador texto-a-imagen Solstice 62M |
| Parametros totales | 0,63 millones (adaptador LoRA); modelo base: 62 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en fp32 y bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 4 (0,63 millones de parametros) disenado para el modelo base Solstice 62M en su release d62-1224 (version 1.0), en la variante Regular, y compatible tambien con los modelos Turbo (donde el efecto puede ser mas intenso y conviene reducir la fuerza). Los pesos se publican en fp32 con el mismo formato que los LoRA propios del release, y existe una variante bf16 de la mitad de tamano.

Los datos de entrenamiento se construyen a partir de los propios sprites del modelo base: se parte del conjunto prior publico de la version 1.0 (`ThalisAI/solstice-prior-d62-1224-dataset`, generado por d62-1224) y se aplica una edicion exacta de imagen que copia cada sprite anadiendo un anillo blanco de un pixel por fuera del contorno (si el sprite toca el borde del marco se desplaza un pixel hacia dentro; si toca dos bordes opuestos se descarta). El LoRA se entrena sobre la copia con anillo usando el caption original del sprite con el disparador `white outline` antepuesto. Los mismos sprites sin editar, sin disparador, forman el conjunto prior. Un 10 % de los pares se reservo para validacion. No se reportan numero de pasos, tasa de aprendizaje ni detalles de optimizacion.

## Capacidades

- Aplicacion de un borde blanco de un pixel alrededor del sprite generado, siguiendo el contorno oscuro, incluidos huecos entre patas y alrededor de objetos sostenidos.
- Control mediante el disparador textual `white outline` antepuesto al caption; sin disparador, las generaciones quedan practicamente iguales al modelo base.
- Control de intensidad del efecto mediante la fuerza del LoRA: avisos de aparicion parcial a 0,25 y del anillo en todos los sujetos probados desde 0,5, con incrementos pequenos de grosor a fuerzas mayores.
- Preservacion de la paleta, el sombreado y el contorno oscuro del modelo base; la pose puede variar ligeramente para la misma seed.
- Generacion texto-a-imagen de sprites pixel art (pipeline `text-to-image`), con prefijo `pixel art, 32px, ` anadido automaticamente por `generate.py`.
- Compatibilidad con ComfyUI mediante el nodo LoRA del paquete Pixel Art Nodes.
- No se reportan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Creacion de sprites con aspect de pegatina para juegos 2D: cargar el LoRA a fuerza 0,5-1,0 y anteponer `white outline` al caption produce de forma consistente un sprite con borde blanco, util para iconos de inventario o fichas coleccionables.
- Generacion de assets para packs de stickers o merchandising retro: el anillo blanco aislado del sprite facilita recortes y presentacion sobre fondos variados sin retoque manual.
- Produccion de conjuntos coherentes de enemigos, objetos y escenarios: la model card confirma el anillo en figuras, animales, edificios, barcos y objetos, lo que permite generar familias completas con un unico estilo de contorno.
- Uso mixto en un mismo pipeline: al dejar casi intactas las generaciones sin disparador, el LoRA puede permanecer cargado mientras se generan sprites normales y solo aplicarlo cuando se escribe `white outline`.
- Integracion en ComfyUI para diseno iterativo de sprites: el nodo LoRA de Pixel Art Nodes permite ajustar la fuerza y comparar resultados con distintas seeds (la model card documenta seeds 42 y 43).
- Generacion en equipos de VRAM limitada: con el codificador de texto ligero Solstice Prism 60M (`--text-encoder prism-60m`) el pipeline completo cabe en 1,0-1,4 GB de GPU, util para prototipado en portatiles o GPUs de consumo.
- Prototipado de estilos derivados: el training recipe (edicion exacta de imagenes del prior set + LoRA rango 4) sirve como plantilla para entrenar otros bordes o contornos (por ejemplo, de otro color) sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta evaluaciones cualitativas: hojas de imagen con 16 captions, seeds 42 y 43, y fuerza de 0,25 a 1,0, donde se reporta anillo de un pixel en los 16 sujetos con ambos seeds desde fuerza 0,5.

## Requisitos de hardware

- VRAM estimada: 1,0-1,4 GB de GPU para el pipeline completo con el codificador `prism-60m`; no se especifica el requisito con el codificador de texto por defecto (gated).
- GPU recomendadas: no disponibles en la informacion; el rango de 1,0-1,4 GB cabe en cualquier GPU de consumo moderna (GTX 1070/RTX 2060 y superiores por VRAM), aunque no se publican pruebas concretas.
- Cabe en GPU de consumo: si, segun los datos de la model card con `prism-60m`.
- Opciones de despliegue: script `generate.py` del repo base con `--lora` y `--lora-strength`; ComfyUI mediante Pixel Art Nodes; no se mencionan vLLM, llama.cpp, Ollama ni TGI (el modelo es texto-a-imagen, no un modelo de lenguaje).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ThalisAI/solstice-white-outline-lora | LoRA estilo sobre modelo texto-a-imagen | 0,63M (adaptador) | no disponible | evaluacion cualitativa (16 captions, seeds 42/43) | Apache 2.0 | Hugging Face, descargas 0, likes 0 |
| ThalisAI/solstice-62m-pixel-art | Modelo base texto-a-imagen pixel art | 62M | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| ThalisAI/solstice-prism-60m-t5gemma2b | Codificador de texto ligero | 60M | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Otros LoRA de Solstice 62M | LoRA de estilo | no disponible | no disponible | no disponible | no disponible | listados en HF con el filtro `base_model:adapter:ThalisAI/solstice-62m-pixel-art` |

No se dispone de datos sobre modelos comparables externos de la misma categoria y tamano en la informacion proporcionada.

## Limitaciones y advertencias

- Sujetos anchos y con muchos elementos pueden recoger pixeles blancos sueltos alrededor del anillo (la model card cita un pumpjack o una casa como ejemplos).
- La pose del sprite puede cambiar ligeramente para la misma seed en comparacion con el modelo base.
- En modelos Turbo el efecto puede ser mas fuerte; conviene reducir la fuerza para evitar sobreaplicacion.
- A fuerza 0,25 algunos sujetos (espada, tetera, mago) aun no muestran el anillo.
- Los sujetos que tocan dos bordes opuestos del marco se descartan durante la generacion del conjunto de entrenamiento, lo que puede sesgar el estilo hacia sprites centrados.
- Los ficheros corresponden solo a los pesos d62-1224 (1.0); la version beta requiere los ficheros de `d62-1211/`.
- El codificador de texto por defecto es gated, con la dependencia de acceso que ello implica; la alternativa es usar `prism-60m`.
- El modelo base es pequeno (62M) y de un dominio muy concreto (sprites de 32 px); no se documentan metricas cuantitativas ni calidad fuera de ese dominio.
- Licencia Apache 2.0, sin restricciones adicionales publicadas para uso comercial.
- El repositorio figura con 0,0 GB de tamano reportado y 0 descargas al momento del registro; la disponibilidad de los ficheros no esta verificada por descarga real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-white-outline-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Conjunto de datos prior: https://huggingface.co/datasets/ThalisAI/solstice-prior-d62-1224-dataset
- Listado de todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=white-outline
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio de nodos ComfyUI (Pixel Art Nodes): https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor en GitHub: https://github.com/thalismind
