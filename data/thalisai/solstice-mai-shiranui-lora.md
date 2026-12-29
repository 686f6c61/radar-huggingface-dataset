# ThalisAI/solstice-mai-shiranui-lora

## Resumen
Solstice Mai Shiranui LoRA es un adaptador de bajo rango (LoRA) para el modelo de generacion de imagenes Solstice 62M Pixel Art, desarrollado por ThalisAI. Su proposito concreto es incorporar la representacion en pixel art de la personaje Mai Shiranui (de Fatal Fury y The King of Fighters) a la salida del modelo base, manteniendo el estilo de sprites de 32x32 y distintos encuadres (cuerpo completo, busto, retrato y de cintura para arriba).

El adaptador esta optimizado para funcionar tanto con el modo Regular (normal) del modelo base como con Turbo, y se activa colocando el token "Mai" al principio del prompt. Su relevancia radica en que demuestra un flujo de personalizacion de personajes mediante LoRA sobre un modelo generativo pequeno (62M de parametros), con control fino de proporciones ("game proportions" frente a "film proportions"), vistas (frontal, trasera) y vestuario definido por prompt.

Al haberse publicado en diciembre de 2026 con 0 descargas y 0 likes, se trata de un adaptador recien liberado y de nicho, orientado a creadores que generan sprites de personajes para proyectos de videojuego o pixel art.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base de difusion de imagenes Solstice 62M; rango 4 (entrenado a rango 16, alfa 16) en capas de atencion y MLP |
| Parametros totales | No disponible (adaptador LoRA, no se especifica recuento de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image, sin contexto textual de LLM) |
| Tipos de cuantizacion | No disponible; pesos en fp32 y bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (sobre los pesos del adaptador) |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento
El adaptador es un LoRA entrenado sobre capas de atencion y MLP de todos los bloques ("all") del modelo base Solstice 62M Pixel Art, a rango 16 y alfa 16, y posteriormente reducido a rango 4 con el comando `reduce` del entrenador de liberacion. Se entreno con AdamW a 2e-4 (100 pasos de calentamiento y luego constante), batch 16 y "mirroring" activado. Se aplico un 50% de preservacion previa (las propias imagenes del modelo base para los subtitulos de entrenamiento sin el nombre).

Los datos de entrenamiento son sprites sinteticos de Krea 2 (cuerpo completo, cintura hacia arriba, busto y retrato), con aproximadamente uno de cada diez reservado para validacion. De un total de 5.000 pasos, la version publicada corresponde al paso 2.500, seleccionado por inspeccion visual sobre hojas con semilla fija. La perdida de validacion paso de 0,2046 (modelo base) a 0,1486 con el adaptador. El usuario coloca el token "Mai" al principio del prompt y ajusta la fuerza (por defecto se recomienda 1.0) para controlar la intensidad del personaje.

## Capacidades
- Generacion de imagenes text-to-image de pixel art a partir de prompts descriptivos.
- Representacion del personaje Mai Shiranui en sprites de 32x32, en vistas frontal y trasera.
- Control de encuadre: retrato, busto, cintura hacia arriba y cuerpo completo.
- Control de proporciones: "game proportions" (cabeza grande y cuerpo corto) y "film proportions" (figura mas alta).
- Control de vestuario mediante prompt (traje rojo y blanco, vestido rojo, pantalones negros, chaqueta negra, etc.).
- Compatibilidad con modo Regular y Turbo del modelo base, con fuerza de LoRA ajustable.
- Mantiene el rasgo caracteristico de la coleta larga marron y la cinta blanca en todos los trajes, con coleta visible en vistas traseras.

## Casos de uso
- Generacion de sprites de personaje para juegos de pixel art: el prompt con token "Mai" y "game proportions" produce sprites frontales y traseros en 32x32 listos para usar como assets de juego.
- Creacion de hojas de personaje (cuerpo completo, busto y retrato): util para prototipar direccion de arte y variantes de vestuario antes de encargar arte final.
- Variantes de vestuario rapida para diseno de personajes: cambiar las palabras de vestuario en el prompt genera conjuntos de trajes distintos manteniendo la identidad del personaje.
- Ilustraciones para portadas o merchandising de fan art: con "film proportions" y encuadre de busto o cuerpo completo se obtienen imagenes de mayor presencia estetica.
- Prototipado en pipelines automatizados de generacion de sprites: el LoRA funciona sobre el modelo base de 62M, lo que facilita incluirlo en scripts de generacion por lotes con semillas fijas.
- Comparacion y control de apariencia en estudios de personaje: usar la misma semilla en diferentes prompts permite comparar vistas y vestuarios de forma reproducible.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

| Metrica | Valor |
|---|---|
| Version publicada | Paso 2.500 de una ejecucion de 5.000 pasos |
| Tamano del LoRA | Rango 4 (entrenado a rango 16, alfa 16, luego reducido) |
| Tasa de aprendizaje, batch | 2e-4, batch 16 |
| Imagenes de preservacion previa | 0,5 de cada batch (dibujos del base para los subtitulos sin el nombre) |
| Perdida de validacion | 0,2046 base frente a 0,1486 con la version publicada |
| Deriva sin el disparador | +2,1% (bueno, por debajo del 3%) |

## Requisitos de hardware
- El adaptador es ligero (pesos en fp32 y bf16; el repo ocupa 0.0 GB segun la ficha), pero se ejecuta sobre el modelo base Solstice 62M, por lo que el requisito real de VRAM depende del base.
- No se proporciona VRAM estimada ni GPU recomendadas en la informacion disponible.
- No se indica si cabe en GPU de consumo; al tratarse de un modelo de 62M, es esperable que quepa en GPU de consumo, pero no hay dato confirmado.
- Opciones de despliegue: nodo LoRA de Pixel Art Nodes (comfyui-pixel-art-nodes) o ejecucion con `generate.py` desde el checkout del modelo base; no se detallan otras herramientas como vLLM, llama.cpp u Ollama (poco aplicables a text-to-image).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. No se han encontrado en la informacion proporcionada modelos comparables de la misma categoria (LoRA de personaje en pixel art sobre modelo de 62M).

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Solstice Mai Shiranui LoRA | No disponible (LoRA de rango 4 sobre base 62M) | No aplica (text-to-image) | Apache 2.0 (adapter) | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Los trajes no entrenados (por ejemplo, un impermeable amarillo) tienden a volver hacia su traje rojo y blanco; "red dress" se confunde con el traje base.
- Las vistas traseras con proporciones de juego del vestido pueden girar hacia el lado.
- La medicion de deriva (+2,1%) mide desplazamiento, no semejanza de identidad.
- Licencia Apache 2.0 sobre los pesos del adaptador, pero no otorga derechos sobre el personaje, nombre o imagen de Mai Shiranui (propiedad de SNK); el repositorio no esta afiliado ni avalado por SNK.
- Riesgo de que la representacion generada se desvie de la apariencia canonica del personaje en prompts ambiguos; se recomienda seguir las palabras de encuadre y proporciones recomendadas.
- Los idiomas no estan declarados; no se documenta soporte multilingue en prompts.
- Poca actividad y validacion comunitaria (0 descargas, 0 likes) al ser un lanzamiento reciente.

## Enlaces
- Hugging Face: https://huggingface.co/ThalisAI/solstice-mai-shiranui-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=mai-shiranui
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes (ComfyUI): https://github.com/thalismind/comfyui-pixel-art-nodes
- Repositorio de LoRAs de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
