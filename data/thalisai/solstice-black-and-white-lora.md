# ThalisAI/solstice-black-and-white-lora

## Resumen

Solstice black and white LoRA es un adaptador de bajo rango (LoRA) de tipo estilo para el modelo de generacion de imagenes Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es convertir en blanco y negro cualquier sprite generado por el modelo base: basta anteponer la expresion "black and white" al prompt para que el resultado se dibuje en dos tonos, con formas blancas, contornos negros y unas pocas lineas interiores negras, independientemente de los colores que mencione la descripcion.

El adaptador tiene rango 4 y 0,63 millones de parametros, se distribuye en formato safetensors (fp32 y bf16) y se publica bajo licencia Apache 2.0. Requiere los pesos de la version 1.0 del modelo base (release d62-1224) y esta pensado para integrarse en flujos de pixel art mediante el nodo LoRA de Pixel Art Nodes para ComfyUI o mediante el script `generate.py` del repositorio base.

Su relevancia es practica: aporta un control de estilo monocromo sin reentrenar el modelo base, con un adaptador muy pequeno (menos de 1 MB en bf16) que puede permanecer cargado sin afectar a los prompts que no incluyen la palabra clave.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion text-to-image de pixel art |
| Parametros totales | 0,63 M (rango 4) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en fp32 y bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`black-and-white.safetensors` en fp32; `black-and-white.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 4 acoplado a Solstice 62M, un modelo de generacion de imagenes de pixel art de 62 millones de parametros. El adaptador se aplica en inferencia sobre los pesos del modelo base (release d62-1224, version 1.0, modelo Regular), con la misma estructura de LoRA que los adaptadores propios de la release. La version beta para el release d62-1211 se conserva en el subdirectorio `d62-1211/`.

Los datos de entrenamiento son los propios sprites del modelo base, a los que se anadio el estilo mediante una edicion de imagen exacta. Esta version (d62-1224, 2026-12-27) parte del conjunto de datos publico de la release 1.0 (`ThalisAI/solstice-prior-d62-1224-dataset`). El numero de tokens, la composicion del dataset y si se empleo RLHF o DPO no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de imagenes de pixel art en estilo monocromo (blanco y negro) mediante texto.
- Aplicacion selectiva por palabra clave: los prompts que incluyen "black and white" activan el estilo; los que no la incluyen permanecen mayoritariamente iguales al modelo base.
- Control de intensidad del estilo mediante `--lora-strength` o el parametro equivalente en ComfyUI, recomendado entre 0.75 y 1.0.
- Compatibilidad con los modelos Regular y Turbo de Solstice 62M (en Turbo el efecto puede ser mas intenso, por lo que se sugiere reducir la fuerza).
- Conservacion de la forma y la pose del sprite del modelo base con la misma semilla, con pequenos desplazamientos de pose.
- Preservacion de lineas interiores (barbas, capuchas, placas de armadura, cordones de botas) en figuras, aunque los objetos tienden a quedar como formas blancas planas.
- Soporte de generacion orientada a sprites de 32 px (el prefijo `pixel art, 32px, ` lo anade `generate.py`).
- Capacidad de prompt negativo y de seleccion de semilla, heredadas del pipeline base.
- No se dispone de datos sobre soporte multilingue, tool calling, agentes, vision o audio.

## Casos de uso

- Generacion de sprites monocromos para juegos con estetica retro: anteponiendo "black and white" al prompt se obtienen sprites de 32 px con contornos negros y formas blancas, utiles para prototipado de assets o para estilos de alto contraste.
- Integracion en pipelines de pixel art con ComfyUI: el nodo LoRA de Pixel Art Nodes permite cargar el adaptador y controlar la fuerza sin modificar la configuracion del modelo base, indicado para flujos de trabajo con variantes de estilo encadenadas.
- Prototipado rapido en entornos con VRAM limitada: el modelo base, usando el codificador de texto Prism 60M, puede ejecutarse en 1,0 a 1,4 GB de memoria GPU, por lo que cabe en tarjetas de consumo y permite iterar sobre assets monocromos sin infraestructura dedicada.
- Produccion de variantes de assets por semilla: con la misma semilla y distinta fuerza (0.25, 0.5, 0.75, 1.0) se obtienen grados intermedios de conversion, util para generar hojas de estilo de un mismo sprite.
- Generacion de iconografia monocroma para interfaces y mapas tiles: los objetos (manzanas, setas, teteras, peces) se convierten en formas blancas planas con contorno negro, adecuadas para pictogramas de bajo detalle.
- Investigacion sobre adaptadores de bajo rango para modelos generativos pequenos: el adaptador de 0,63 M de parametros sobre un base de 62 M es un caso de estudio manejable para analizar como una palabra clave condiciona el espacio latente (el atlas de embeddings del autor permite explorar esta relacion).
- Control de estilo en produccion sin reentrenar: el adaptador puede permanecer cargado porque los prompts sin la palabra clave apenas cambian, lo que permite alternar sprites monocromos y a color en la misma sesion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas evaluaciones cualitativas descritas son hojas de muestra con semillas fijas (semillas 0, 1, 42 y 43) sobre 16 prompts de sujetos, que muestran conversion total a blanco y negro a fuerza 1.0 en todos los sujetos en las semillas 42 y 43, con excepcion de detalles pequenos (por ejemplo, pico naranja de un pato en la semilla 43).

## Requisitos de hardware

- VRAM estimada: 1,0 a 1,4 GB de memoria GPU para el modelo base usando el codificador de texto Prism 60M (sin descargar el codificador gated por defecto). El adaptador LoRA en si ocupa menos de 1 MB en bf16.
- GPU recomendadas: no se indican modelos concretos; por el rango de memoria, cabe en cualquier GPU de consumo con al menos 2 GB de VRAM.
- Cabe en GPU de consumo: si, en tarjetas con 2 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060).
- Opciones de despliegue: script `generate.py` del repositorio Solstice 62M; nodo LoRA en ComfyUI via Pixel Art Nodes. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de imagen).
- Latencia y throughput: no disponible.
- Requisito adicional: el codificador de texto por defecto esta gated; la alternativa Prism 60M (`ThalisAI/solstice-prism-60m-t5gemma2b`) evita esa descarga gated.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/Resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Solstice black and white LoRA (ThalisAI) | LoRA de estilo sobre modelo de difusion de pixel art | 0,63 M (rango 4) | no disponible (sprites de 32 px) | cualitativo, 16 sujetos en semillas 42 y 43 | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Solstice 62M (base) | Modelo text-to-image de pixel art | 62 M | no disponible | no disponible | no disponible | Hugging Face |
| Otros LoRA de estilo para Solstice 62M | Adaptadores LoRA | no disponible | no disponible | no disponible | no disponible | listados en Hugging Face bajo `base_model:adapter:ThalisAI/solstice-62m-pixel-art` |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia estricta de version: los archivos de este repositorio solo funcionan con los pesos d62-1224 (1.0) del modelo base; para la version beta d62-1211 deben usarse los archivos de `d62-1211/`.
- El estilo puede sobresalir en los modelos Turbo, donde el efecto es mas fuerte; se recomienda bajar la fuerza.
- Con fuerza 0.25 o 0.5 la conversion es parcial: algunos sujetos conservan color (capa verde del arquero, tunica azul del mago, pez, sombrero rojo de la seta en la semilla 42; hoja verde de la manzana a 0.75).
- Con fuerza 1.0 los objetos pierden casi todas las lineas interiores (manzana, seta, tetera, pez) y pasan a ser formas blancas planas, lo que puede eliminar detalle util para ciertos usos.
- Pequenos detalles de color pueden persistir en algunas semillas (cereza roja, jardinera, manchas de color).
- Los prompts sin la palabra clave "black and white" no quedan completamente intactos: se observan cambios pequenos en algunos sujetos (escudo de caballero, empunadura de espada).
- La pose puede variar ligeramente respecto al modelo base aunque se conserve la semilla.
- No hay datos publicados sobre sesgos, idiomas soportados ni evaluaciones cuantitativas de calidad o fidelidad.
- El repositorio figura con 0 descargas y 0 likes y un tamano de 0.0 GB, lo que sugiere un lanzamiento muy reciente (creado el 2026-12-14, actualizado el 2026-12-27) sin validacion comunitaria.
- El codificador de texto por defecto del modelo base esta gated, lo que puede complicar el despliegue automatizado si no se usa la alternativa Prism 60M.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-black-and-white-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto alternativo Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Dataset de la release 1.0: https://huggingface.co/ThalisAI/solstice-prior-d62-1224-dataset
- Todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=black-and-white
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos LoRA para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Licencia Apache 2.0: se incluye en el repositorio como `LICENSE`
