# ThalisAI/solstice-console-era-lora

## Resumen

Solstice Console Era LoRA es un conjunto de cuatro adaptadores de bajo rango (LoRA) desarrollados por ThalisAI (thalismind) para el modelo de generacion de imagenes Solstice 62M, especializado en pixel art. Cada adaptador aplica un estilo visual de hardware retro concreto: 8 bits, 16 bits, consola portatil y PC de 16 colores. El modelo resuelve el problema de controlar de forma consistente la paleta, el sombreado y el contorno de los sprites generados, algo dificil de lograr solo con prompting sobre el modelo base.

Los LoRA se publican en formato safetensors con rango 16 y 2,5 millones de parametros cada uno en fp32, y se cargan sobre los pesos d62-1211 de Solstice 62M. La relevancia practica reside en que permiten obtener estilos retro coherentes en un modelo pequeno (62M de parametros) que puede ejecutarse en 1,0 a 1,4 GB de memoria GPU, lo que facilita la generacion local de assets para videojuegos. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango, rank 16) sobre el modelo base Solstice 62M de text-to-image |
| Parametros totales | 2,5M por archivo LoRA (cuatro archivos: 8-bit, 16-bit, handheld, 16-colour PC) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos LoRA en fp32; el modelo base soporta ejecucion en 1,0-1,4 GB de VRAM segun configuracion |
| Idiomas soportados | No disponible (prompts en ingles en los ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Cada archivo es un LoRA de rango 16 con 2,5M de parametros en fp32, entrenado sobre el modelo base Solstice 62M (release d62-1211, variante Regular). Los adaptadores se entrenaron de forma independiente: cada uno aprendio unicamente su propia era visual, por lo que el autor indica que no se ha probado cargar dos archivos a la vez. No se dispone de informacion sobre el dataset de entrenamiento, el numero de pasos ni la composicion de las imagenes utilizadas.

El comportamiento aprendido afecta exclusivamente a color, sombreado y contorno; la forma y la pose del sujeto siguen proviniendo del modelo base con la misma semilla. Los prompts sin las palabras de la era (por ejemplo, "8-bit era") se mantienen cercanos al modelo base, lo que permite dejar un LoRA cargado mientras se generan otros sprites.

## Capacidades

- Generacion de texto a imagen especializada en pixel art de 32 px (el script `generate.py` anade el prefijo `pixel art, 32px, ` automaticamente).
- Aplicacion de cuatro estilos retro diferenciados: 8-bit era (rellenos planos, paleta maestra de 54 colores, contorno negro solido), 16-bit era (sombreado de tres tonos, contornos coloreados), handheld era (cuatro tonos de verde) y 16-colour PC era (paleta fija de 16 colores con tramado a cuadros al 50%).
- Control de paleta y contorno mediante palabras clave de era al inicio del prompt.
- Compatibilidad con ComfyUI a traves del nodo LoRA de Pixel Art Nodes.
- Funcionamiento con el modelo base en variantes Regular y Turbo (en Turbo el efecto puede ser mas intenso).
- Capacidad de ejecucion local en 1,0 a 1,4 GB de VRAM usando el text encoder alternativo Solstice Prism 60M (`--text-encoder prism-60m`).
- No se documentan capacidades de tool calling, agentes, razonamiento multilingue ni vision.

## Casos de uso

- Generacion de sprites para videojuegos retro: cargando `8-bit-era.safetensors` con strength 0.75-1.0 y el prefijo "8-bit era", se obtienen sprites de relleno plano con contorno negro solido adecuados para juegos de estetica NES o similares.
- Creacion de assets para juegos de 16 bits: con `16-bit-era.safetensors` se logran sombreados de tres tonos y contornos coloreados que imitan la paleta de 15 bits de consolas como Mega Drive o SNES.
- Prototipado para juegos de Game Boy: `handheld-era.safetensors` convierte cualquier prompt en sprites de cuatro tonos de verde, util para maquetas o juegos con esa estetica.
- Generacion de arte con paleta restringida para PC retro: `16-colour-pc-era.safetensors` a strength 0.5-0.75 produce imagenes con la paleta fija de 16 colores y tramado, adecuada para portadas o fondos de estilo DOS.
- Integracion en pipelines de ComfyUI: mediante el nodo LoRA de Pixel Art Nodes se puede automatizar la generacion por lotes de sprites con un estilo fijo para un proyecto.
- Generacion local en equipos modestos: al requerir solo 1,0-1,4 GB de VRAM con el text encoder Prism 60M, es viable en GPUs de gama media o portatiles para iterar rapidamente sobre disenos.
- Exploracion de variantes de estilo manteniendo la composicion: al cambiar de LoRA con la misma semilla, la forma del sujeto se conserva y solo cambia el tratamiento de color, lo que permite comparar eras sobre un mismo diseno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 1,0 a 1,4 GB con el text encoder Solstice Prism 60M; el text encoder por defecto esta restringido (gated) y no se especifica su requisito de memoria.
- GPU recomendadas: no se indica una GPU concreta; por el consumo de memoria, cualquier GPU consumer con al menos 2 GB de VRAM deberia ser suficiente en la configuracion ligera.
- Cabe en GPU consumer: si, con el text encoder Prism 60M.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M y ComfyUI mediante Pixel Art Nodes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros modelos de LoRA de estilo pixel art ni de sus benchmarks para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Cada LoRA fue entrenado solo para su era; no se ha probado cargar dos archivos simultaneamente.
- Los LoRA solo son compatibles con los pesos d62-1211 de Solstice 62M.
- El LoRA de 16-colour PC era es el menos limpio: a strength 1.0 puede dispersar pixeles verdes o azules en areas grandes de color uniforme y dejar pixeles sueltos fuera del sprite; a 0.75 aun aparece moteado en algunos sujetos.
- A strength 1.25 o superior, el LoRA de 8-bit desplaza verdes hacia marron y amarillo, y el de 16-bit satura en exceso.
- El LoRA handheld sustituye los colores del prompt por verdes por diseno, y el de 16-colour PC mueve cada color al mas cercano de su paleta, por lo que tonos de piel y marrones suaves pueden volverse grises o naranjas.
- El LoRA de 8-bit puede alterar colores del prompt (el autor documenta un vestido verde que se volvio mostaza en la semilla 43).
- Riesgo de alucinacion y sesgos: no se documentan sesgos especificos, pero al ser un modelo de 62M de parametros la fidelidad a prompts complejos puede ser limitada.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- El text encoder por defecto esta restringido (gated), lo que anade un paso de solicitud de acceso antes de poder ejecutar el flujo por defecto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-console-era-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Repositorio GitHub de thalismind: https://github.com/thalismind
- Nodos de ComfyUI para pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
- Listado de todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
