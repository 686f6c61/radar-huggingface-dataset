# ThalisAI/Krea-2-Pixel-Art-LoRAs

## Resumen

Krea-2-Pixel-Art-LoRAs es una coleccion de adaptadores LoRA para el modelo de difusion texto-a-imagen Krea 2 Turbo, desarrollada por ThalisAI (thalismind). Su proposito concreto es generar sprites de pixel art para videojuegos con una rejilla nativa de 32x32 pixeles (o 16x16), renderizando a 512x512 px y aplicando un post-procesado de reduccion de rejilla y eliminacion del fondo magenta. No es un modelo fundacional, sino un adaptador de bajo rango entrenado sobre Krea 2 Raw/Turbo que anade una capacidad muy especifica: la generacion de iconos de juego con contorno oscuro y fondo plano.

El adaptador se entrena a partir de los sprites producidos por Solstice 80M, un modelo texto-a-sprite del mismo autor que dibuja pixel art RGBA nativo de 32x32. Esto crea un ciclo de retroalimentacion: Solstice genera sprites de entrenamiento, el LoRA de Krea 2 produce nuevos sprites que, tras revision y etiquetado manual, vuelven a alimentar a Solstice. La version actual es la v5, publicada en dos variantes de rango (completa y rango 4).

Es relevante para estudios pequenos y desarrolladores de juegos independientes que necesitan generar assets de sprites de forma masiva y consistente sin depender de un artista pixel por cada icono, integrandolo en un pipeline de ComfyUI con nodos especificos de post-procesado. La licencia es la Krea 2 Community License, que impone limites al uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion texto-a-imagen Krea 2 Turbo |
| Parametros totales | no disponible (adaptador; el modelo base no reporta cifra en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; sin ventana de texto definida) |
| Tipos de cuantizacion | no disponible; el base se referencia como `krea2_turbo_fp8_scaled` y el text encoder como `qwen3vl_4b_fp8_scaled` |
| Idiomas soportados | no disponible |
| Licencia | Krea 2 Community License (limits on commercial use) |
| Formato de pesos | safetensors (`pixel_krea_v5.safetensors`, 218 MB; variante rango 4 de 28 MB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango que se aplica sobre Krea 2 Turbo (referenciado como `krea2_turbo_fp8_scaled`), con text encoder `qwen3vl_4b_fp8_scaled` de tipo `krea2` y VAE `qwen_image_vae`. La fuerza recomendada del LoRA es 0,7 (rango util 0,5-1,0). La generacion se realiza con 8 pasos, sampler Euler, scheduler simple y CFG 1.0 con condicionamiento negativo a cero, lo que es coherente con un modelo Turbo destilado para pocos pasos.

El entrenamiento se basa en los sprites generados por Solstice 80M. No se especifica en la informacion disponible el numero de imagenes de entrenamiento, el numero de pasos ni la composicion exacta del dataset. La innovacion tecnica principal no esta en la arquitectura del adaptador sino en el diseno del pipeline: el modelo aprende a colocar un pixel de sprite por cada bloque de 16x16 pixeles de la imagen renderizada, de modo que un render a 512x512 produce un sprite de 32x32, y un render a 256x256 produce uno de 16x16. El post-procesado con los nodos de ComfyUI (Connected Corner Chroma Key, Grid Downsample y Sprite Border Repair) convierte el render en un sprite RGBA real con transparencia.

## Capacidades

- Generacion de sprites de pixel art de 32x32 (a 512x512 px) y de 16x16 (a 256x256 px).
- Creacion de iconos de juego con contorno oscuro y fondo magenta plano listo para chroma key.
- Control de la rejilla del sprite mediante el tamano de render, no mediante el prompt.
- Consistencia estilistica gracias a una plantilla de prompt fija: `pixel art 32x32 game icon, <subject>, dark outline, plain magenta background`.
- Generacion por lotes (batch) para producir multiples variantes por prompt.
- Integracion con ComfyUI mediante nodos de post-procesado especificos.
- No soporta tool calling, agentes, vision ni audio; es un adaptador de imagen puro.
- Capacidades multilingues: no disponible.

## Casos de uso

- Generacion de iconos de inventario para juegos indie: el LoRA produce sprites de 32x32 con contorno oscuro y fondo magenta que, tras aplicar Chroma Key y Grid Downsample, se convierten en PNG con transparencia listos para importar en Unity, Godot o GameMaker.
- Prototipado rapido de personajes: un disenador describe un personaje (por ejemplo, "soldado con mascara de gas y lanzallamas") y obtiene en segundos un sprite coherente con el estilo del juego, acelerando la fase de concepto.
- Generacion masiva de assets para juegos de rol o roguelikes: con batch de 2 por prompt y plantilla fija, se pueden producir cientos de iconos de objetos, enemigos y NPC con estilo homogeneo.
- Ampliacion del dataset de Solstice 80M: los sprites generados por el LoRA, tras revision y captioning manual, se incorporan como datos de entrenamiento del modelo texto-a-sprite, mejorando iterativamente ambos modelos.
- Creacion de sets de tiles y elementos de interfaz: la rejilla controlada por tamano de render permite generar iconos de HUD, botones y marcos con la misma resolucion nativa.
- Iteracion artistica en ComfyUI: el flujo con los tres nodos de Pixel Art permite ajustar fuerza del LoRA (0,5-1,0), semilla y prompt para refinar un sprite hasta obtener el resultado deseado sin salir del entorno.
- Generacion de variantes de un mismo personaje: cambiando la semilla con el mismo prompt se obtienen poses y detalles alternativos, util para animaciones o sets de enemigos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al ejecutarse sobre Krea 2 Turbo en fp8 y con text encoder Qwen3-VL 4B en fp8, se requiere una GPU con memoria suficiente para el modelo base completo, no solo para el adaptador (218 MB en rango completo, 28 MB en rango 4).
- GPU recomendadas: no disponible en la informacion; el uso de fp8 sugiere GPUs con soporte de precision reducida (serie RTX 40xx, A100, H100).
- Compatibilidad con GPU de consumo: no confirmada; depende del modelo base Krea 2 Turbo, no del LoRA.
- Despliegue: ComfyUI (entorno de referencia, con los nodos Pixel Art Nodes); otros backends no disponibles en la informacion.
- Latencia y throughput: no disponibles; con 8 pasos Euler y CFG 1.0 el coste por imagen es bajo para un modelo de difusion Turbo, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Enfoque | Rejilla nativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea-2-Pixel-Art-LoRAs (v5) | LoRA sobre Krea 2 Turbo | Sprites de juego con fondo magenta | 32x32 / 16x16 | Krea 2 Community License | Hugging Face |
| Solstice 80M | Modelo texto-a-sprite | Pixel art RGBA nativo | 32x32 | no disponible en la informacion | Hugging Face (ThalisAI) |
| Alternativas genericas texto-a-imagen | Modelos fundacionales | Imagen general | no nativa | variable | variable |

No se dispone de datos de benchmarks ni de especificaciones de terceros en la informacion proporcionada para una comparativa cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- La licencia Krea 2 Community License impone limites al uso comercial; es obligatorio revisar sus terminos antes de usar los sprites en un producto comercial.
- El LoRA esta entrenado para una plantilla de prompt concreta; desviarse de ella puede degradar la calidad o romper la rejilla de 32x32.
- El fondo magenta debe eliminarse con chroma key; si el sprite contiene magenta en su interior, el nodo Connected Corner Chroma Key mitiga el problema pero no lo elimina por completo.
- La rejilla del sprite depende del tamano de render (512 px para 32x32, 256 px para 16x16); usar otras resoluciones produce resultados incorrectos.
- Riesgo de alucinacion visual: detalles anatomicos o de vestuario pueden salir inconsistentes entre generaciones.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre sprites generados por otro modelo, puede heredar sesgos de representacion de Solstice 80M.
- El tag `not-for-all-audiences` sugiere que el modelo puede generar contenido no apto para todos los publicos; no se detallan filtros.
- Idiomas soportados no disponibles; la plantilla de prompt esta en ingles.
- El repo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validacion de la comunidad.
- No hay benchmarks publicados que respalden la calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Solstice 80M: https://huggingface.co/ThalisAI/solstice-80m
- ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Licencia Krea 2: https://krea.ai/krea-2-licensing
