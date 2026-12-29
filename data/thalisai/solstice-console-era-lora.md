# ThalisAI/solstice-console-era-lora

## Resumen

Solstice Console Era LoRA es un conjunto de cuatro adaptadores LoRA de estilo para el modelo de generacion de imagenes Solstice 62M Pixel Art, desarrollado por ThalisAI (thalismind). Cada archivo reproduce la estetica de una consola o plataforma retro concreta: `8-bit era`, `16-bit era`, `handheld era` y `16-colour PC era`. El objetivo es aplicar un aspecto visual de epoca a cualquier prompt de pixel art sin reentrenar el modelo base.

Los LoRA son pequenos: entre 0,63 M y 1,26 M de parametros segun el rango (4 u 8), almacenados en safetensors en fp32 (con variantes bf16 de la mitad de tamano). Se cargan sobre Solstice 62M version d62-1224 (1.0) y se activan anteponiendo las palabras de disparo adecuadas al caption. El paquete esta publicado bajo licencia Apache 2.0 y es relevante ahora porque permite obtener estilos consistentes de hardware retro con un coste de almacenamiento minimo (0,2 GB de repo) y sin necesidad de ajustar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre Solstice 62M, modelo text-to-image |
| Parametros totales | 0,63 M (rango 4) o 1,26 M (rango 8) por archivo LoRA |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | fp32 (por defecto) y bf16 (variantes `.bf16.safetensors`) |
| Idiomas soportados | No disponible (prompts en ingles segun ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los archivos son adaptadores LoRA de rango reducido (rango 8 para `8-bit-era` y `16-colour-pc-era`, rango 4 para `16-bit-era` y `handheld-era`) que se acoplan a los pesos del modelo base Solstice 62M Pixel Art en su release d62-1224 (1.0). Cada LoRA se entreno de forma independiente para un unico estilo de epoca, y la model card advierte de que cargar dos archivos simultaneamente no fue probado. El archivo unificado `console-era-unified.safetensors`, que agrupa los cuatro estilos con cuatro disparadores propios, solo existe para la version beta d62-1211 y no se reentreno para la 1.0.

No se detallan en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset, la resolucion de las imagenes ni si se emplearon tecnicas de ajuste como RLHF o DPO. La documentacion indica que los LoRA solo modifican color, sombreado y contorno, mientras que la forma y la pose del sujeto provienen del caption y del modelo base con la misma semilla.

## Capacidades

- Generacion de imagenes text-to-image con estetica de pixel art retro sobre Solstice 62M.
- Cuatro estilos diferenciados mediante palabras de disparo: `8-bit era`, `16-bit era`, `handheld era` y `16-colour PC era`.
- Control de intensidad del estilo mediante `--lora-strength` (rango recomendado 0,75 a 1,0; menor en modelos Turbo).
- Aplicacion del estilo a cualquier caption sin cambiar la forma ni la pose del sujeto (determinadas por el base model y la semilla).
- Compatibilidad con ComfyUI a traves del nodo LoRA de Pixel Art Nodes.
- Compatibilidad con flujos CLI (`generate.py`) indicando la ruta del archivo safetensors.
- No dispone de capacidades de vision, audio, tool calling, agentes ni razonamiento multi-paso, al ser un adaptador de generacion de imagen.
- Capacidades multilingues no documentadas; los ejemplos de prompt estan en ingles.

## Casos de uso

- Prototipado de sprites para videojuegos retro: cargar `8-bit-era.safetensors` y anteponer `8-bit era` al caption para obtener rellenos planos con contorno negro solido, util para previsualizar assets de juegos estilo NES.
- Diseno de personajes para consolas portatiles: usar `handheld-era.safetensors` para generar variantes en cuatro tonos de verde (estilo Game Boy) a partir de un mismo prompt.
- Generacion de escenarios y fondos para juegos de PC de los anos 80 y 90: aplicar `16-colour-pc-era.safetensors` con su paleta fija de 16 colores y dithering en tablero para tilesets y fondos.
- Ilustracion para material promocional o merchandising nostálgico: emplear `16-bit-era.safetensors` para sombreado de tres tonos con contornos de color, manteniendo mejor los colores del caption que los otros estilos.
- Integracion en pipelines de generacion automatizada de assets: mediante el CLI `generate.py` con `--lora` y `--lora-strength` se pueden procesar lotes de captions con una semilla fija y mantener el estilo consistente.
- Flujos de trabajo en ComfyUI para artistas: cargar el nodo LoRA de Pixel Art Nodes y combinar con el modelo base d62-1224 para iterar estilos en un grafo visual.
- Experimentacion con la atlas de embeddings y LoRA: explorar pesos y prompts en Solstice LoRA Atlas y Embedding Atlas para comparar los cuatro estilos antes de integrarlos en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: segun la model card, el modelo base con `--text-encoder prism-60m` puede ejecutarse en 1,0 a 1,4 GB de GPU.
- Los LoRA son adaptadores pequenos (0,63 M a 1,26 M de parametros, repo total de 0,2 GB), por lo que anaden una sobrecarga de memoria despreciable respecto al modelo base.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; el requisito de 1-1,4 GB hace viable el uso en GPU consumer (por ejemplo, cualquier tarjeta con al menos 2 GB de VRAM disponible), aunque no se cita ninguna por nombre.
- Opciones de despliegue: script CLI `generate.py` con flags `--lora` y `--lora-strength`; ComfyUI con el nodo LoRA de Pixel Art Nodes. No se mencionan vLLM, llama.cpp ni TGI (no son soportes esperables para un modelo text-to-image).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables con especificaciones detalladas (parametros, contexto, rendimiento y disponibilidad) de la misma categoria. Los unicos elementos referenciados son el modelo base Solstice 62M y Solstice Prism 60M (text encoder alternativo), que no son adaptadores de estilo comparables.

## Limitaciones y advertencias

- Cada archivo LoRA se entreno solo para su propia era; cargar dos a la vez no ha sido probado y puede producir resultados impredecibles.
- El LoRA solo altera color, sombreado y contorno; no cambia la forma ni la pose del sujeto, que dependen del caption y del base model con la misma semilla.
- Deriva de color documentada: en `8-bit era` los marrones tienden a mostaza oscuro y algunos verdes y azules cambian de matiz; en `16-bit era` los marrones viran a naranja; en `handheld era` todos los colores pasan a tonos verdes; en `16-colour PC era` los blancos pueden adquirir flecos cyan y rosa y los sujetos recargados pueden presentar speckle.
- En `handheld era` partes finas como la cuerda de un arco pueden desvanecerse en el cuerpo; en `16-colour PC era` se recomienda usar fuerza 0,75 si se quiere preservar los colores del caption.
- En modelos Turbo el efecto puede ser mas fuerte; debe bajarse la fuerza si sobrepasa lo deseado.
- Compatibilidad de versiones: estos archivos solo encajan con los pesos d62-1224 (1.0). Los archivos en `d62-1211/` (incluido el unificado `console-era-unified.safetensors`) solo encajan con la version beta d62-1211 y no se reentrenaron para la 1.0.
- El text encoder por defecto del modelo base esta restringido (gated); para evitar la descarga restringida y operar con 1,0-1,4 GB de VRAM hay que usar `--text-encoder prism-60m`.
- Riesgo de alucinacion: no aplicable en el sentido textual; en generacion de imagen, el riesgo es la deriva estetica descrita (cambios de color no pedidos).
- Licencia Apache 2.0: no se indican restricciones adicionales para uso comercial en la informacion disponible, pero conviene revisar el archivo LICENSE del repositorio.
- Idiomas y contexto: no disponibles; los ejemplos de prompt estan en ingles y `generate.py` antepone automaticamente el prefijo `pixel art, 32px, `.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-console-era-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=console-era/16-bit-era
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Perfil del autor en GitHub: https://github.com/thalismind
- Pixel Art Nodes (ComfyUI): https://github.com/thalismind/comfyui-pixel-art-nodes
- Listado de todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Licencia Apache 2.0: https://huggingface.co/ThalisAI/solstice-console-era-lora/blob/main/LICENSE
