# ThalisAI/solstice-national-park-poster-lora

## Resumen

Solstice National Park Poster LoRA es un adaptador de estilo (LoRA) de rango 4 desarrollado por ThalisAI para el modelo de generacion de imagenes Solstice 62M, un difusor de pixel art de 62 millones de parametros que genera tiles de 32x32 pixeles. El adaptador anade un estilo visual concreto: carteles de parques nacionales de estilo serigrafico de los anos treinta, con montanas, canones, lagos y bosques en capas planas de colores terrosos que ocupan todo el tile.

El problema que resuelve es la incorporacion de un estilo de fondo escenico coherente sin reentrenar el modelo base: basta anteponer la frase "national park poster" a cualquier caption para que el sujeto se mantenga centrado con su forma y colores originales mientras se dibuja detras un paisaje completo. Es relevante como ejemplo de adaptacion ligera y de bajo coste (0,63M de parametros, 0,0 GB en el repositorio, licencia Apache 2.0) para modelos pequenos de generacion de sprites y activos de videojuego.

La version publicada es la d62-1224 (27 de diciembre de 2026), compatible con Solstice 62M 1.0 (d62-1224) y con los modelos Turbo de esa familia. El idioma de los prompts no esta declarado; los ejemplos de la model card estan en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de difusion (adaptador de bajo rango) sobre el modelo base Solstice 62M de pixel art |
| Parametros totales | 0,63M (solo el adaptador LoRA); parametros del modelo base: no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica / no disponible (modelo text-to-image) |
| Tipos de cuantizacion | No se documentan cuantizaciones; pesos en fp32 y bf16 |
| Idiomas soportados | no disponible (prompts de ejemplo en ingles) |
| Licencia | Apache License 2.0 |
| Formato de pesos | safetensors (`national-park-poster.safetensors` en fp32 y `national-park-poster.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 4 con 0,63 millones de parametros en fp32 (version bf16 a la mitad de tamano) disenado para inyectarse en el modelo base Solstice 62M, un generador text-to-image de pixel art con salida de tiles de 32x32 pixeles. La arquitectura interna del modelo base no se detalla en la informacion disponible.

Los datos de entrenamiento son los sprites del propio modelo base redibujados por un modelo de imagen: para la version 1.0 se usaron todos los sprites del conjunto publico prior de d62-1224 (`ThalisAI/solstice-prior-d62-1224-dataset`, generados por d62-1224) y se descartaron a mano los redibujados que perdian o alteraban el sujeto. Cada imagen se amplio y redibujo con Krea 2 usando el LoRA de pixel art del autor (`ThalisAI/Krea-2-Pixel-Art-LoRAs`) en image-to-image con strength 0,9, con el caption delante de la indicacion de poster de parque nacional serigrafico de los anos treinta. Existe una version beta en `d62-1211/` entrenada sobre el modelo beta d62-1211. El checkpoint publicado corresponde al guardado de 2.000 pasos sobre el conjunto previo.

## Capacidades

- Generacion de sprites pixel art de 32x32 con un paisaje de parque nacional de fondo (picos nevados sobre lagos, bosques de pinos y secuoyas, canones de roca roja) en colores planos y en capas tipo serigrafia.
- Estilo controlable mediante la fuerza del LoRA: 0,75 a 1,0 produce una escena completa en todos los sujetos; 0,5 llena casi todos los tiles con una escena mas ligera.
- El sujeto principal se mantiene centrado, con su forma y colores originales, delante del fondo escenico.
- El resultado es un tile opaco completo (sin fondo transparente a partir de 0,5 en la mayoria de sujetos), util como tarjeta de escena o icono con fondo.
- Los prompts sin la frase activadora ("national park poster") permanecen cercanos al modelo base y conservan el fondo transparente.
- Compatible con los modelos Turbo de Solstice 62M, donde el efecto puede ser mas fuerte y conviene reducir la fuerza.
- No soporta tool calling, agentes, vision, audio ni razonamiento multi-paso: es exclusivamente text-to-image.
- Carga en ComfyUI mediante el nodo LoRA de Pixel Art Nodes (`comfyui-pixel-art-nodes`).

## Casos de uso

- Activos para videojuegos pixel art: generar iconos de objetos, personajes y criaturas (gato, seta, mago) ya enmarcados en una escena de paisaje, utiles como tarjetas de inventario, sellos o cartas coleccionables a 32x32.
- Decoracion de interfaz y fondos de menu: producir tiles opacos con motivos naturales como fondos de boton, cabeceras de tienda o separadores de UI sin trabajo adicional de composicion.
- Prototipado de estetica retro para proyectos indie: validar rapidamente una direccion visual de cartel serigrafico antes de invertir en ilustracion manual, ajustando la fuerza entre 0,75 (sujeto mas limpio) y 1,0 (aspecto de poster mas marcado).
- Generacion masiva de variantes de escena: con un modelo pequeno (62M) y un LoRA de 0,63M, es viable ejecutar lotes grandes de sprites con la misma consigna de estilo para un catalogo o una hoja de sprites tematica.
- Educacion y demostraciones de adaptacion de modelos: sirve como caso practico para explicar LoRA, ajuste de fuerza, prompts activadores y el efecto del entrenamiento sintetico sobre modelos pequenos.
- Edicion y redibujado de sprites existentes: encadenar el flujo image-to-image (como en el entrenamiento, con strength 0,9) para convertir bocetos o sprites simples en versiones con fondo de parque nacional coherente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio del LoRA ocupa 0,0 GB: dos ficheros safetensors (fp32 de 0,63M de parametros y su version bf16 de la mitad de tamano).
- Con el codificador de texto Prism 60M sin acceso restringido, el quickstart indica que la inferencia completa (modelo base 62M mas LoRA) cabe en 1,0 a 1,4 GB de memoria de GPU.
- El codificador de texto por defecto del modelo base esta restringido; para evitarlo hay que anadir `--text-encoder prism-60m` (Solstice Prism 60M).
- Cabe en cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) y probablemente en GPU integrada o CPU, aunque no se han publicado cifras de latencia ni throughput.
- Opciones de despliegue: script `generate.py` del modelo base (con flags `--lora`, `--lora-strength`, `--prompt`, `--seed`, `--output`) y ComfyUI mediante `comfyui-pixel-art-nodes`.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).

## Comparativa con modelos similares

No se dispone de datos numericos suficientes para una comparativa de rendimiento con otros adaptadores de estilo. Comparativa estructural con alternativas de la misma categoria (LoRA para modelos de difusion pequenos):

| Modelo | Tipo | Parametros del adaptador | Modelo base | Licencia | Resultado |
|---|---|---|---|---|---|
| Solstice National Park Poster LoRA | LoRA de estilo | 0,63M (rango 4) | Solstice 62M | Apache 2.0 | Tile pixel art 32x32 con escena de parque nacional |
| Otros LoRA de Solstice 62M (catalogo del autor) | LoRA de estilo | no disponible | Solstice 62M | Apache 2.0 (segun repositorio) | Estilos alternativos; disponibles en el LoRA Atlas |
| Krea-2-Pixel-Art-LoRAs | LoRA de estilo pixel art | no disponible | Krea 2 | no disponible en la informacion dada | Estilo pixel art usado para redibujar el dataset de entrenamiento |
| LoRA genericos para Stable Diffusion (SD 1.5 / SDXL) | LoRA de estilo | decenas de millones | SD 1.5 / SDXL | diversas | Requieren modelos base mucho mayores, con mayor coste de memoria |

## Limitaciones y advertencias

- El tile generado es opaco a partir de fuerza 0,5 en la mayoria de sujetos: no sirve como sprite recortado con fondo transparente.
- A fuerza 1,0 los fondos se recargan y los sujetos delgados (espada, arquero) se mezclan con la escena; 0,75 ofrece un sujeto mas claro.
- Los prompts sin el activador "national park poster" quedan cerca del modelo base, aunque en algunos casos el activador sin LoRA puede introducir un marco o papel de fondo; sin activador ni LoRA el resultado depende del comportamiento del modelo base.
- Al trabajar sobre los modelos Turbo el efecto puede excederse: hay que bajar la fuerza.
- Los ficheros de este repositorio solo son compatibles con los pesos d62-1224 (1.0); para el modelo beta hay que usar la carpeta `d62-1211/`.
- Los sujetos se mantienen centrados y con su forma original, lo que limita composiciones fuera de ese esquema; el LoRA no controla encuadres arbitrarios.
- Modelo de 62M de parametros: la calidad de detalle fino, anatomias complejas y texto en la imagen es limitada por el tamano del modelo base (no se documenta con datos).
- No se declaran sesgos demograficos ni evaluaciones de seguridad; como en todo modelo generativo existe riesgo de outputs no deseados y de sobreajuste al dataset sintetico del autor.
- El codificador de texto por defecto del modelo base esta restringido; esto puede afectar la reproducibilidad si no se documenta el entorno exacto.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero conviene revisar la licencia del modelo base y de los datos (el LoRA incluye redibujados producidos con Krea 2) antes de usarlo en produccion.

## Enlaces

- Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-national-park-poster-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas de Solstice (variantes): https://thalismind.github.io/solstice-lora-atlas/#lora=national-park-poster
- Embedding Atlas de Solstice: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio del autor: https://github.com/thalismind
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Conjunto de datos de entrenamiento (prior set): https://huggingface.co/datasets/ThalisAI/solstice-prior-d62-1224-dataset
- Krea-2 Pixel Art LoRAs: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Codificador de texto alternativo: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Listado de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
