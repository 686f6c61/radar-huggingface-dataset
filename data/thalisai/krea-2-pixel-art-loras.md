# ThalisAI/Krea-2-Pixel-Art-LoRAs

## Resumen

Krea-2-Pixel-Art-LoRAs es una coleccion de adaptadores LoRA para el modelo de difusion de imagenes Krea 2, desarrollada por ThalisAI (thalismind). Su proposito es generar sprites de pixel art para videojuegos sobre un fondo magenta plano, con una correspondencia exacta entre el tamano del render y la rejilla del sprite: un render de 512x512 produce un sprite de 32x32 pixeles (un pixel de sprite por bloque de 16x16 de imagen).

El repositorio incluye la version v5 del LoRA (archivo `pixel_krea_v5.safetensors`, 218 MB) y una variante reducida a rango 4 (`pixel_krea_v5_rank4.safetensors`, 28 MB) con el mismo comportamiento. Esta construido sobre Krea 2 Turbo y se apoya en un codificador de texto `qwen3vl_4b_fp8_scaled` y el VAE `qwen_image_vae`. Se publica el 6 de diciembre de 2026 y se actualiza el 17 de diciembre del mismo ano, con un tamano total de repositorio de 0,3 GB.

Su relevancia radica en que resuelve un problema especifico del arte de videojuegos: obtener sprites con pixeles reales (sin interpolacion ni antialiasing) a partir de un modelo de difusion generalista, combinando el LoRA con nodos de post-procesado en ComfyUI para recortar el fondo magenta y reducir la rejilla. Ademas, sirve como generador de datos de entrenamiento para Solstice 62M, un modelo texto-a-sprite de 62 millones de parametros del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion Krea 2 Turbo; codificador de texto `qwen3vl_4b_fp8_scaled` (tipo `krea2`) y VAE `qwen_image_vae` |
| Parametros totales | No disponible (adaptador LoRA; el archivo completo ocupa 218 MB y la variante rango 4, 28 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo texto-a-imagen; la ventana relevante es la del codificador de texto, no especificada) |
| Tipos de cuantizacion | Formato fp8 escalado en los componentes base (`krea2_turbo_fp8_scaled`, `qwen3vl_4b_fp8_scaled`); pesos del LoRA en safetensors |
| Idiomas soportados | No disponibles (las indicaciones son prompts en ingles en los ejemplos) |
| Licencia | krea-2-community-license (licencia de la comunidad de Krea 2; texto completo en LICENSE y atribucion en NOTICE) |
| Formato de pesos | safetensors (`pixel_krea_v5.safetensors`, `pixel_krea_v5_rank4.safetensors`) |

## Arquitectura y entrenamiento

El componente principal es un LoRA de bajo rango entrenado sobre Krea 2 Turbo (`krea2_turbo_fp8_scaled`). El adaptador no introduce una arquitectura nueva: modula las capas del modelo base para que aprenda un patron visual concreto, el de pixel art de sprites sobre fondo magenta plano. La version v5 tiene 218 MB y su variante rango 4 reduce el peso a 28 MB manteniendo, segun el autor, el mismo resultado. No se describe el rango exacto de la v5 ni el numero de tokens o imagenes usadas en el entrenamiento.

Un aspecto tecnico destacable es el diseno de la rejilla: el LoRA dibuja un pixel de sprite por cada bloque de 16x16 pixeles de la imagen. Por eso el tamano del render determina la resolucion del sprite (512x512 da 32x32; 256x256 da 16x16). La generacion se hace con 8 pasos, sampler Euler, scheduler simple y CFG 1,0 con condicionamiento negativo a cero, y una fuerza de LoRA recomendada de 0,7 (rango util de 0,5 a 1,0). El entrenamiento de datos no se detalla en la informacion disponible. El autor senala que estos LoRA se construyen junto a Solstice 62M beta, de modo que las imagenes generadas se revisan, se etiquetan a mano y se usan como datos de entrenamiento de esa red.

## Capacidades

- Generacion de texto a imagen especializada en pixel art y sprites de videojuegos.
- Sprites de rejilla N x N a 16·N pixeles: 32x32 con renders de 512x512 y 16x16 con renders de 256x256.
- Generacion sobre fondo magenta plano, pensado para recortar el fondo y obtener transparencia con post-procesado.
- Dibujo con contorno oscuro y detalles del sujeto segun el prompt, con la plantilla `pixel art 32x32 game icon, <subject>, dark outline, plain magenta background`.
- Sin palabra activadora (trigger word): el patron de prompt actua como condicion.
- Compatible con el ecosistema ComfyUI mediante nodos de pixel art experimentales.
- No soporta capacidades de vision, audio, tool calling, agentes ni razonamiento multi-paso: es un adaptador de generacion de imagenes.
- No se documenta soporte multilingue especifico.

## Casos de uso

- Generacion de sprites para prototipado de videojuegos: con un prompt de la plantilla y un render de 512x512 se obtiene un sprite de 32x32 listo para un atlas o una hoja de sprites, sin trabajo manual de pixelado.
- Creacion de iconos de interfaz y objetos de juego: los ejemplos del repositorio (mago, guerrero, caballero, soldado con mascara de gas) encajan en la necesidad de iconos pequenos e identicos en estilo.
- Produccion de conjuntos de personajes coherentes: al compartir el mismo LoRA y plantilla, multiples sprites de un mismo juego mantienen un estilo de contorno oscuro y paleta consistente.
- Pipeline de post-procesado en ComfyUI: el flujo anunciado (`Connected Corner Chroma Key`, `Grid Downsample (NumPy)` y `Sprite Border Repair`) convierte el render de 512 px en un sprite RGBA real de 32x32, utilizable directamente en un motor.
- Generacion de datos de entrenamiento: el autor usa estas imagenes revisadas y etiquetadas a mano como datos para Solstice 62M, de modo que terceros pueden usarlo para ampliar datasets de sprite.
- Exploracion de estilo para artistas y desarrolladores independientes: permite iterar rapidamente sobre variantes de un personaje con el ajuste de fuerza del LoRA y la semilla, antes de dedicar trabajo manual.
- Variante ligera para entornos con poca memoria: el archivo de rango 4 (28 MB) reduce el peso del adaptador para ejecutarse en el mismo flujo con menos sobrecarga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 218 MB (v5) y 28 MB (variante rango 4); el requisito real proviene del modelo base Krea 2 Turbo y del codificador `qwen3vl_4b_fp8_scaled`.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base, cuantizado en fp8 escalado, y de la resolucion de render (512x512 o 256x256).
- GPU recomendadas: no disponible. El repositorio no declara minimos ni GPUs probadas.
- No se indica si cabe en GPU de consumo; no disponible.
- Despliegue: ComfyUI con los nodos Pixel Art del autor (flujo documentado); otros motores (vLLM, llama.cpp, Ollama, TGI) no tienen sentido para un modelo texto-a-imagen y no aparecen en la informacion.
- Latencia y throughput: no disponibles. La configuracion publicada es de 8 pasos con sampler Euler y scheduler simple.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Base | Licencia | Notas |
|---|---|---|---|---|---|
| Krea-2-Pixel-Art-LoRAs (v5) | LoRA de texto a imagen | 218 MB (28 MB en rango 4) | Krea 2 Turbo | krea-2-community-license | Sprites N x N a 16·N px |
| Solstice 62M beta | Modelo texto a sprite | 62 M de parametros | Propio | No disponible en la informacion | Genera sprites RGBA nativos de 32x32; mismo autor |
| Krea 2 Turbo (base) | Modelo de difusion texto a imagen | No disponible | — | krea-2-community-license | Modelo generalista; sin capacidad especifica de pixel art |

No se han identificado en la informacion proporcionada otras alternativas comparables de LoRA de pixel art. Los datos de rendimiento frente a estas alternativas son no disponibles.

## Limitaciones y advertencias

- La tarjeta incluye la etiqueta `not-for-all-audiences`; el contenido generado puede ser inapropiado en segun que contextos y el modelo debe filtrarse o revisarse en produccion.
- La licencia krea-2-community-license impone condiciones de uso sobre el modelo base; conviene revisar el texto completo en el enlace antes de un uso comercial.
- El formato de salida no es un sprite directamente utilizable: hay que recortar el fondo magenta, reducir la rejilla 16x y reparar bordes con los nodos de ComfyUI.
- La resolucion del sprite depende estrictamente del tamano del render; usar una resolucion distinta de 256 o 512 da rejillas inesperadas.
- No se documenta la composicion del dataset de entrenamiento ni el rango exacto del LoRA v5; esto limita evaluar sesgos y riesgos de sobreajuste.
- No hay datos de benchmarks ni de evaluacion humana publicados, mas alla de 17 imagenes de muestra en la galeria.
- No se especifica el soporte multilingue: las plantillas y ejemplos estan en ingles.
- El repositorio tiene 0 descargas en el momento de la consulta, aunque 3 likes; la comunidad de usuarios es todavia minima.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Licencia: https://krea.ai/krea-2-licensing
- Solstice 62M beta: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Nodos Pixel Art para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
