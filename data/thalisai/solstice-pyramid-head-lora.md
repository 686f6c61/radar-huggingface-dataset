# ThalisAI/solstice-pyramid-head-lora

## Resumen
Solstice Pyramid Head LoRA es un adaptador de bajo rango (LoRA) para generacion de imagenes de pixel art, disenado para anadir el personaje Pyramid Head de Silent Hill 2 al modelo base ThalisAI/solstice-62m-pixel-art. Lo desarrolla ThalisAI y se publica en Hugging Face bajo el identificador ThalisAI/solstice-pyramid-head-lora.

El adaptador permite generar sprites de 32x32 (cuerpo completo y retratos) del personaje con tres variantes de vestuario (delantal de carnicero blanco roto, mono de mecanico carbon y chaqueta de trabajo oliva) y dos proporciones (juego y pelicula). Se entrena mediante LoRA de rango 16 sobre capas de atencion y MLP, con preservacion previa del 50% y posterior reduccion a rango 6.

Su relevancia radica en que demuestra un flujo de personalizacion ligero y de bajo coste sobre un modelo base pequeno de 62M de parametros, con pesos en FP32 y BF16 listos para usar en nodos de ComfyUI o en el generador propio del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base de difusion text-to-image |
| Parametros totales | No disponible para el adaptador; modelo base: 62M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (text-to-image) |
| Tipos de cuantizacion | No disponible; pesos publicados en FP32 y BF16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pyramid-head.safetensors, pyramid-head.bf16.safetensors) |

## Arquitectura y entrenamiento
El adaptador es un LoRA de rango y alfa 16 aplicado sobre capas de atencion y MLP del modelo base Solstice 62M. Durante el entrenamiento se uso preservacion previa del 50% (es decir, mitad de los datos son sprites ordinarios generados por el modelo base sin el nombre del personaje). Se optimizo con AdamW a tasa de aprendizaje 2e-4 (100 pasos de calentamiento y luego constante), batch de 16 y aumento por espejo. Tras el entrenamiento se aplico el comando `reduce` del trainer de release para reducir el rango a 6.

El dataset de entrenamiento consistio en sprites sinteticos generados con Krea 2, de cuerpo completo y retratos, con aproximadamente una septima parte reservada para validacion. Se completo el paso 5.000 de 5.000 (ultimo checkpoint seleccionado visualmente sobre hojas de semilla fija). La perdida de validacion paso de 0,1147 a 0,0783 (minimo de 0,0734 en el paso 2.000). Sobre 156 sprites ordinarios retenidos generados por el modelo base, la perdida cambio un +0,6% frente al base, lo que indica que la deriva es baja (por debajo del 1%). Existe tambien una version beta en `d62-1211/` con el paso 1.500 de 2.000.

## Capacidades
- Generacion de sprites de pixel art de 32x32 a partir de texto, tanto de cuerpo completo como retratos.
- Control de proporciones del personaje mediante prompts ("game proportions" para una figura mas robusta, "film proportions" para una figura mas alta; sin ninguna de ellas para retratos).
- Tres variantes de vestuario controlables por prompt: delantal de carnicero blanco roto sobre camisa de trabajo clara, mono de mecanico carbon y chaqueta de trabajo oliva.
- Vista frontal, trasera y retratos; las vistas traseras pueden interpretarse como anguladas.
- Compatible con el nodo LoRA en Pixel Art Nodes (ComfyUI) y con generate.py del modelo base.
- Compatible con los modos Regular (fuerza 1.0) y Turbo del cargador LoRA de Solstice.
- Soporte para dos versiones de base: d62-1224 (version 1.0) y d62-1211 (beta).
- No dispone de capacidades de tool calling, razonamiento, codigo ni multilingues, al ser un adaptador de texto a imagen.

## Casos de uso
- Creacion de hojas de sprites para videojuegos retro: se pueden generar distintas poses y orientaciones del personaje con prompts fijos, lo que acelera el prototipado de hojas de sprites para un juego de terror 2D o un RPG.
- Diseno de retratos para dialogos o fichas de personaje: con el prompt adecuado se generan retratos de 32x32 centrados en el casco rust rojizo, utiles para pantallas de dialogo o tarjetas de personaje.
- Prototipado de variantes de vestuario: las tres combinaciones de ropa permiten explorar rapidamente distintas apariencias antes de decidir el diseno final sin reentrenar el modelo.
- Composicion de escenas de juego: combinar sprites generados con fondos tambien generados por Solstice 62M en un pipeline de ComfyUI para construir escenarios a partir de texto.
- Generacion de assets para mods o contenido derivado de Silent Hill: al estar entrenado sobre un personaje concreto, se puede usar como base para sprites en proyectos de fans siempre que no se comercialicen sin derechos del personaje.
- Aplicacion en investigacion sobre LoRAs de bajo rango: el repositorio documenta configuracion, rango, preservacion previa y metrica de deriva, lo que lo hace util como caso de estudio reproducible para evaluar tecnicas de adaptacion de modelos text-to-image pequenos.
- Integracion en ComfyUI con Pixel Art Nodes: el nodo LoRA propio del autor permite aplicar el adaptador directamente sobre el modelo base y encadenar con otros nodos de pixel art del mismo ecosistema.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos numericos reportados son la perdida de validacion durante el entrenamiento (descenso de 0,1147 a 0,0783, minimo de 0,0734 en el paso 2.000) y la variacion de perdida del +0,6% sobre 156 sprites ordinarios retenidos (es decir, deriva respecto al modelo base por debajo del 1%). Ambos datos miden deriva, no similitud con el personaje.

## Requisitos de hardware
- VRAM del adaptador en si: muy baja, al estar publicado en FP32 y BF16; el BF16 ocupa la mitad que el FP32. El modelo base Solstice 62M es tambien pequeno, por lo que el conjunto cabe holgadamente en cualquier GPU.
- GPU recomendadas: no se indican; por el tamano del modelo base (62M), cabe en GPUs consumer como RTX 3060, RTX 4060, GTX 1650 o incluso en CPU para inferencia puntual.
- Cabe en GPU consumer: si, dado el tamano reducido del adaptador y del modelo base.
- Opciones de despliegue: Pixel Art Nodes (ComfyUI) via nodo LoRA; script `generate.py` del modelo base con parametro `--lora`; la API de ComfyUI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No se dispone de datos publicados sobre modelos comparables en la informacion proporcionada. Se puede mencionar como referencia el modelo base ThalisAI/solstice-62m-pixel-art (62M, text-to-image, Apache 2.0, misma familia) y la version beta del propio adaptador en `d62-1211/` con el paso 1.500 de 2.000 en lugar del paso final 5.000 de 5.000.

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Solstice Pyramid Head LoRA (este) | LoRA text-to-image | No disponible (base 62M) | No disponible | Apache 2.0 | Rank 16 reducido a rank 6, version 1.0 y beta |
| Solstice 62M pixel art | Base text-to-image | 62M | No disponible | Apache 2.0 | Modelo base de la familia |
| Solstice Pyramid Head LoRA beta (`d62-1211/`) | LoRA text-to-image | No disponible | No disponible | Apache 2.0 | Paso 1.500 de 2.000, base d62-1211 |

## Limitaciones y advertencias
- Licencia solo sobre los pesos del adaptador: Apache 2.0 cubre los pesos, pero no concede derechos sobre el personaje Pyramid Head, su nombre ni su imagen, propiedad de los titulares de Silent Hill 2. El proyecto es independiente y no esta afiliado ni respaldado por los titulares.
- Idoneidad comercial: los pesos son Apache 2.0, pero la generacion de imagenes comercializables del personaje puede requerir derechos adicionales.
- Riesgo de deriva: el entrenamiento uso preservacion previa y la deriva medida es del +0,6% sobre sprites ordinarios, pero los datos no miden la similitud con el personaje en sprites nuevos.
- Fidelidad variable en interrogacion: las vistas traseras directas pueden aparecer anguladas; se recomienda mantener fuerza 1.0 para el casco y la hoja mas claros.
- Casco: segun el autor, sale de color rojo oxidado a naranja en vistas frontal y trasera y ocupa la mayor parte del retrato, lo que puede limitar el encuadre en retratos.
- Contexto y prompts: no se documentan limites de longitud de prompt en la informacion disponible; se recomienda usar el prefijo de pixel art que anade el script `generate.py`.
- Idiomas: la model card no documenta idiomas soportados; los prompts mostrados estan en ingles.
- Tamano de sprite fijo: la generacion se orienta a 32x32, por lo que no es adecuada para resoluciones mayores sin reentrenar.
- Uso en produccion: al ser un adaptador especifico de un unico personaje y un unico tamano de sprite, no sirve como generador generalista fuera de ese caso de uso.

## Enlaces
- Pagina de Hugging Face del adaptador: https://huggingface.co/ThalisAI/solstice-pyramid-head-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas de Solstice: https://thalismind.github.io/solstice-lora-atlas/
- Embedding Atlas de Solstice: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio Pixel Art Nodes para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Configuracion de entrenamiento 1.0: https://huggingface.co/ThalisAI/solstice-pyramid-head-lora/blob/main/train-config.json
- Version beta (d62-1211): https://huggingface.co/ThalisAI/solstice-pyramid-head-lora/tree/main/d62-1211
- Configuracion de entrenamiento beta: https://huggingface.co/ThalisAI/solstice-pyramid-head-lora/blob/main/d62-1211/train-config.json
- Prompts de ejemplo (prompts.txt): https://huggingface.co/ThalisAI/solstice-pyramid-head-lora/blob/main/prompts.txt
- Licencia: https://huggingface.co/ThalisAI/solstice-pyramid-head-lora/blob/main/LICENSE
