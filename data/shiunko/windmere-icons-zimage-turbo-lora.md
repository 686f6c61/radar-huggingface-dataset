# shiunko/windmere-icons-zimage-turbo-lora

## Resumen

Windmere Icons es un LoRA de generacion de texto a imagen entrenado por el usuario shiunko sobre el modelo base Tongyi-MAI/Z-Image-Turbo, un transformer de difusion S3-DiT de 6.000 millones de parametros bajo licencia Apache 2.0. El adaptador esta especializado en iconos de inventario para videojuegos RPG con un estilo pictorico consistente de ilustracion de libro infantil: contornos en tinta marron oscuro, sombreado suave de aguada y acuarela, acentos dorados y verde azulado, y composicion centrada sobre fondo blanco puro, pensada para recortes RGBA sin halos.

El modelo resuelve un problema muy concreto en produccion de videojuegos: conseguir coherencia visual en cientos de iconos de objetos del juego sin depender de un ilustrador por pieza. Con 97 iconos curados como dataset y un rango LoRA de 32, el adaptador se aplica con la palabra de activacion `wmr_icon` sobre el modelo base y funciona tanto con prompts en ingles como en chino. Su relevancia practica radica en que cabe en equipos de consumo: el autor documenta inferencia en un Apple M4 de 16 GB con un pico de memoria unificada de 6,45 a 6,61 GB y unos 42 segundos por icono de 512x512 en 9 pasos.

El checkpoint publicado es el paso 600 de entrenamiento, elegido para conservar la pincelada de acuarela antes de que el modelo tienda a un acabado cel-shading demasiado liso en pasos avanzados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer de difusion S3-DiT (Z-Image-Turbo, 6B) |
| Parametros totales | 240 modulos lineales, 480 tensores en bf16 (162 MB de pesos LoRA); el modelo base tiene 6.000 millones de parametros |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de texto a imagen por difusion, sin ventana de contexto textual) |
| Tipos de cuantizacion | El LoRA se distribuye en bf16 (safetensors); el modelo base puede ejecutarse en FP8, GGUF Q4_K_M o MLX 4 bits |
| Idiomas soportados | Ingles y chino en los prompts (segun la model card); metadatos de idioma no disponibles en el repositorio |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`windmere_icons_zimage_turbo.safetensors`), compatible con diffusers, ComfyUI y mflux |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 32 aplicado sobre 240 modulos lineales del modelo base Tongyi-MAI/Z-Image-Turbo, un transformer de difusion de arquitectura S3-DiT con 6.000 millones de parametros. El entrenamiento se realizo con `ostris/ai-toolkit` usando la arquitectura `zimage:turbo` y el adaptador de entrenamiento `ostris/zimage_turbo_training_adapter/zimage_turbo_training_adapter_v2.safetensors`. Las claves de los tensores siguen el formato `diffusion_model.layers.*`, lo que permite cargarlo directamente en ComfyUI y en diffusers.

El dataset consta de 97 iconos pintados a mano de Windmere (relics, harvest, glyph, chimes y title_icons), escalados 4x con `RealESRGAN_x4plus` y aumentados con volteo horizontal, lo que da 194 muestras efectivas. No se documenta el numero de tokens de entrenamiento ni el uso de RLHF o DPO, algo esperable en un adaptador de difusion. La model card indica que el paso 600 fue seleccionado como punto optimo frente al suavizado tipo cel-shading que aparece en pasos tardios. Note que las etiquetas think no aparecen en esta model card porque no es un modelo de lenguaje.

## Capacidades

- Generacion de iconos de objetos RPG con un estilo pictorico coherente (contornos de tinta marron oscuro, aguada y acuarela, acentos dorados y verde azulado).
- Composicion centrada de un unico activo de juego sobre fondo blanco puro, disenada para recorte RGBA transparente sin halos.
- Prompts nativos en ingles y en chino.
- Palabra de activacion `wmr_icon` para invocar el estilo del LoRA.
- Control de intensidad del adaptador mediante escala (recomendada entre 0,75 y 0,95; por defecto 0,85).
- Inferencia en modo Turbo destilado con 8-9 pasos y CFG 1.0.
- Integracion con ComfyUI, diffusers, mflux (MLX en Apple Silicon) y scripts propios del autor.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso ni vision de entrada.

## Casos de uso

- Produccion de inventario para un RPG: generar cientos de iconos de armas, reliquias y objetos de cosecha con el mismo estilo aplicando `wmr_icon` con la plantilla de prompt del autor, manteniendo coherencia visual sin trabajo de ilustrador.
- Pipeline de exportacion de activos: usar el script `tools/icon_gen/generate.py` que envuelve el prompt, descarga el LoRA, elimina el fondo blanco con desbordamiento de color en los bordes y exporta PNG transparente o WebP sin perdida de 160x160 listo para el motor.
- Prototipado rapido en ComfyUI: cargar el LoRA junto al modelo base en FP8 o GGUF Q4_K_M en una GPU de 8-12 GB de VRAM y generar variantes a escala 0,85 en 8-9 pasos para iterar sobre disenos antes de encargar arte final.
- Generacion local en portatil Apple Silicon: ejecutar con `mflux` y el modelo base MLX de 4 bits pasando `--no-bake-lora` para preservar el 100% del delta del LoRA y mantener el pico de memoria en 6,45-6,61 GB, apto para un M4 de 16 GB.
- Localizacion de prompts: reutilizar la plantilla en chino para equipos de arte con esa lengua, ya que el adaptador soporta ambos idiomas de forma nativa sin cambios en el checkpoint.
- Generacion masiva por lotes para tiendas o prototipos: producir sets de iconos en 42 segundos por pieza en M4 (25-30 s en M3 Pro) a 512x512 y 9 pasos, suficiente para llenar una tabla de objetos de prueba en una sesion.
- Pruebas de estilo comparativas: evaluar el efecto del paso de entrenamiento comparando el paso 0 (base Z-Image-Turbo) con el paso 600 publicado, util para decidir si conviene reentrenar el LoRA con mas datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica cuantitativa documentada es de inferencia: en un Apple M4 de 16 GB con `mflux` y el modelo base MLX 4 bits, con `--no-bake-lora`, la carga del modelo tarda unos 4,2 s, el pico de memoria unificada se mantiene entre 6,45 y 6,61 GB, y un icono de 512x512 en 9 pasos tarda unos 42 s (25-30 s en M3 Pro). Si se hornea el LoRA en los pesos cuantizados a 4 bits, el autor advierte que se produce una recuantizacion q8 que eleva el pico a unos 9,9 GB y pierde alrededor del 68% del delta del LoRA por redondeo.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor indica que el modelo base en FP8 o GGUF Q4_K_M cabe con holgura en 8-12 GB de VRAM en NVIDIA; el LoRA anade 162 MB en bf16.
- GPU recomendadas: no constan GPU NVIDIA concretas probadas por el autor; si aparecen Apple M4 (16 GB) y M3 Pro como entornos validados con `mflux`.
- Cabe en consumer GPU: si, segun la model card, con cuantizaciones FP8 o GGUF Q4_K_M en tarjetas de 8-12 GB; en Apple Silicon, un M4 de 16 GB de memoria unificada con pico de 6,45-6,61 GB.
- Opciones de despliegue: ComfyUI (copiar el safetensors en `models/loras/`), diffusers, mflux con MLX en Apple Silicon (usar `--no-bake-lora`), y el script `tools/icon_gen/generate.py` del autor.
- Latencia y throughput: unos 42 s por imagen en M4 a 512x512 y 9 pasos (25-30 s en M3 Pro); la carga del modelo en mflux es de unos 4,2 s. No hay datos de throughput en NVIDIA.
- Ajustes recomendados: escala del LoRA entre 0,75 y 0,95 (0,85 por defecto), 8-9 pasos, CFG 1.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Windmere Icons (este LoRA) | LoRA r32 sobre base de 6.000 M | 512x512 recomendado, 8-9 pasos | Apache 2.0 | Hugging Face, repo de 0,2 GB |
| Tongyi-MAI/Z-Image-Turbo (base) | 6.000 M, S3-DiT | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| Modelos de difusion especializados en iconos RPG | No disponible | No disponible | No disponible | No disponible |
| Otros LoRA de estilo pictorico sobre Z-Image-Turbo | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion en la busqueda web sobre alternativas equivalentes para iconos RPG con las que comparar parametros, contexto o rendimiento. La comparativa mas directa posible es con el propio modelo base Z-Image-Turbo, cuyo checkpoint tambien esta bajo Apache 2.0 y sobre el que este LoRA aplica un estilo especifico.

## Limitaciones y advertencias

- Dominio muy restringido: el LoRA esta entrenado para iconos de objetos RPG de un solo activo centrado sobre fondo blanco; no se garantiza un buen comportamiento en escenas, personajes completos, retratos o composiciones complejas.
- Dataset pequeno: 97 imagenes originales aumentadas a 194 muestras mediante volteo horizontal y reescalado; el riesgo de sobreajuste a los estilos y objetos presentes en el conjunto es alto.
- Riesgo de alucinacion de detalles: como modelo de difusion, puede producir objetos con geometrias o adornos incoherentes sin aviso, por lo que hace falta revision humana antes de usar los activos en produccion.
- El ajuste `--bake-lora` debe evitarse en MLX 4 bits: perderia cerca del 68% del delta del LoRA por redondeo y subiria el pico de memoria a ~9,9 GB.
- El paso de entrenamiento importa: pasos posteriores al 600 tienden a un suavizado tipo cel-shading que elimina la pincelada de acuarela; usar el checkpoint publicado tal cual.
- El repo registra 0 descargas y 0 likes y fue creado en diciembre de 2026; es un adaptador reciente sin validacion externa por la comunidad.
- La eliminacion del fondo y el recorte RGBA dependen del script auxiliar del autor para evitar halos; el modelo por si solo genera fondo blanco, no transparencia.
- Licencia Apache 2.0 permite uso comercial, pero la model card no detalla restricciones sobre el dataset de entrenamiento original de Windmere; conviene verificar los derechos del arte de origen.
- No se documenta el comportamiento con prompts fuera de los idiomas ingles y chino, ni con el LoRA a escalas superiores a 1,0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shiunko/windmere-icons-zimage-turbo-lora
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Adaptador de entrenamiento: https://huggingface.co/ostris/zimage_turbo_training_adapter
- Repositorio de ai-toolkit: https://github.com/ostris/ai-toolkit
- Script de generacion y recorte: https://github.com/shiunko/zthc-world/blob/main/tools/icon_gen/generate.py
- Modelo base MLX 4 bits para Apple Silicon: https://huggingface.co/filipstrand/Z-Image-Turbo-mflux-4bit
