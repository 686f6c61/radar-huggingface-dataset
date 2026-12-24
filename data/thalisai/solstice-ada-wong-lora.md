# ThalisAI/solstice-ada-wong-lora

## Resumen

Solstice Ada Wong LoRA es un adaptador LoRA para generacion de sprites y retratos en pixel art de 32x32, creado por ThalisAI y montado sobre el modelo base ThalisAI/solstice-62m-pixel-art (62 millones de parametros). El adaptador permite generar a Ada Wong, personaje de Resident Evil, en seis conjuntos de ropa distintos, con proporciones de videojuego o de pelicula, tanto en cuerpo completo como en retrato.

El adaptador se distribuye en formato safetensors (fp32 y bf16) y funciona con la variante Regular y Turbo del modelo base, con una fuerza recomendada de 1.0 y el nombre del personaje al inicio del prompt. Su relevancia es acotada: se trata de un ejemplo practico de personalizacion de un modelo de difusion pequeno para un personaje concreto, con documentacion detallada del proceso de entrenamiento y del drift introducido sobre el modelo base.

El modelo fue creado el 16 de diciembre de 2026 y actualizado el 19 de diciembre de 2026. No registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image de 62 M de parametros |
| Parametros totales | No disponible para el adaptador; modelo base de 62 M de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image) |
| Tipos de cuantizacion | Pesos en fp32 y bf16; cuantizaciones adicionales no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (pesos del adaptador) |
| Formato de pesos | safetensors (`ada-wong.safetensors` en fp32 y `ada-wong.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango y alpha 16 aplicado a las capas de atencion y MLP del modelo base Solstice 62M, un modelo de difusion text-to-image entrenado para pixel art de 32x32. El entrenamiento se realizo sobre 304 sprites sinteticos generados con Krea 2, de los cuales 266 se usaron para entrenar (incluidos 84 retratos) y 38 quedaron como conjunto de retencion. Se aplico una preservacion previa del 50% para reducir el olvido de las capacidades originales del modelo base.

El entrenamiento se detuvo en el paso 1.500 de 2.000. La perdida de validacion evoluciono de 0,1064 a 0,0650. Sobre 256 sprites ordinarios sin el nombre del personaje en el prompt, la perdida aumento un 3,59% respecto al modelo base, una medida de drift y no de fidelidad al personaje. No se detalla el regimen de aprendizaje, el optimizador ni el numero de tokens o imagenes vistas por epoca mas alla de los datos indicados.

## Capacidades

- Generacion de sprites en pixel art de 32x32 de Ada Wong en seis conjuntos de ropa: vestido rojo sin mangas con abertura lateral, vestido de punto rojo con cuello alto, gabardina beige sobre camisa negra, mono de cuero negro con bufanda roja, vestido rojo con cuello halter y minivestido negro con espalda baja.
- Soporte de dos proporciones: `game proportions` (cabeza mas grande y cuerpo mas corto) y `film proportions` (figura mas alta), ademas de retratos sin modificador de proporcion.
- Generacion de vistas de cuerpo completo y retratos en vistas frontal, trasera, de tres cuartos y de perfil.
- Control de poses y encuadre mediante texto: cuerpo completo, de pie, vista frontal, mirando al espectador.
- Compatibilidad con las variantes Regular y Turbo del modelo base.
- Inyeccion de estilo por el prompt: un vestido rojo puede evocar el corte bob de Ada aun sin mencionar su nombre.
- No se documenta soporte de tool calling, razonamiento multi-paso, agentes, vision de entrada ni audio.

## Casos de uso

- Generacion de sprites para prototipos de videojuegos 2D: el adaptador produce sprites de 32x32 de un personaje concreto en varias ropas y vistas, lo que permite poblar un catalogo de assets coherente sin dibujar cada pose a mano.
- Creacion de retratos de dialogo para juegos indie: el modo retrato con vistas de tres cuartos y frente cubre las necesidades tipicas de una ventana de dialogo en un RPG de pixel art.
- Pruebas de concepto de personajes con derechos: el repositorio sirve como demostracion tecnica de personalizacion de un modelo de difusion pequeno con LoRA, replicable con personajes propios.
- Pipelines de generacion de assets por lotes: al ejecutarse con `generate.py` y parametros de semilla, se puede automatizar la generacion de conjuntos de imagenes para validar coherencia de estilo y vestuario.
- Investigacion sobre drift y preservacion previa: el repositorio documenta perdida de validacion y drift medido sobre el modelo base, lo que lo convierte en un caso de estudio reproducible sobre regularizacion en LoRA.
- Integracion en ComfyUI: mediante el nodo LoRA de Pixel Art Nodes, el adaptador se puede encadenar en flujos de trabajo de generacion de pixel art con otros controles de estilo y encuadre.
- Comparacion de variantes Regular y Turbo: permite evaluar en la practica el compromiso entre calidad y velocidad de muestreo de ambas variantes del modelo base sobre un mismo personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos del entrenamiento son la perdida de validacion (0,1064 a 0,0650) y el drift del 3,59% sobre 256 sprites ordinarios sin el nombre del personaje.

## Requisitos de hardware

- VRAM estimada no disponible de forma explicita en la informacion proporcionada. Con un modelo base de 62 M de parametros y un LoRA de rango 16, el consumo de memoria es bajo y cabe con holgura en GPU de consumo.
- GPU recomendadas: no disponibles. Por el tamano del modelo base, cualquier GPU consumer con al menos 4-6 GB de VRAM deberia ser suficiente segun la resolucion de muestreo, aunque no se aporta una cifra confirmada.
- Cabe en consumer GPU: si, por el tamano del modelo base; no se especifican modelos concretos.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base y nodo LoRA de Pixel Art Nodes para ComfyUI. Compatibilidad con vLLM, llama.cpp, Ollama o TGI no aplica ni se documenta para un modelo de difusion de imagenes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Estado |
|---|---|---|---|---|---|
| ThalisAI/solstice-ada-wong-lora | LoRA sobre modelo de difusion text-to-image | 62 M (modelo base) | Sprites 32x32 | Apache 2.0 (adaptador) | Publicado, 0 descargas |
| ThalisAI/solstice-62m-pixel-art | Modelo de difusion text-to-image | 62 M | Sprites 32x32 | No disponible | Modelo base |
| Krea-2-Pixel-Art-LoRAs | LoRA de pixel art sobre Krea 2 | No disponible | No disponible | No disponible | Repositorio de referencia de estilo |
| Otros modelos de difusion generalistas (p. ej. Stable Diffusion) | Difusion text-to-image | No disponible | No disponible | No disponible | No comparable en resolucion |

No se dispone de datos de rendimiento ni de parametros de los modelos alternativos en la informacion proporcionada, por lo que la comparativa se limita a tipo, tamano conocido y licencia.

## Limitaciones y advertencias

- Riesgo legal sobre el personaje: Ada Wong pertenece a Capcom. El repositorio no esta afiliado ni respaldado por Capcom y la licencia Apache 2.0 de los pesos no concede derechos sobre el personaje, el nombre ni la imagen. El uso comercial del personaje puede requerir autorizacion de Capcom.
- Licencia: los pesos del adaptador se distribuyen bajo Apache 2.0, pero las licencias de Krea 2 y del LoRA de pixel art aplican por separado a esas herramientas.
- Entrenamiento solo con imagenes sinteticas: no se usaron fotogramas de juego ni imagenes con derechos de autor; el parecido con el personaje depende de la generacion sintetica y puede ser limitado.
- Fase de entrenamiento incompleta: el adaptador se detuvo en el paso 1.500 de 2.000, por lo que no es el resultado de un entrenamiento finalizado.
- Drift medido: la perdida sobre sprites ordinarios sin el nombre aumento un 3,59% respecto al modelo base, lo que indica una deriva leve pero real en prompts no relacionados.
- Confusion entre atuendos: los dos vestidos rojos (manga sin y halter) pueden resultar similares en retratos; la diferencia se aprecia mejor en las vistas de cuerpo completo.
- Activacion accidental: un vestido rojo puede evocar el corte bob de Ada sin mencionar su nombre, lo que puede introducir sesgos de estilo no deseados.
- Configuracion de prompt sensible: el adaptador recomienda fuerza 1.0 y el nombre del personaje al inicio; no se documenta el comportamiento fuera de ese rango.
- Idiomas soportados no disponibles: no hay informacion sobre el idioma de los prompts, aunque los ejemplos estan en ingles.
- No se documentan sesgos demograficos, limites de contexto ni evaluaciones de seguridad del adaptador.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ThalisAI/solstice-ada-wong-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA de pixel art de Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Repositorio de nodos para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=ada-wong
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Licencia: https://huggingface.co/ThalisAI/solstice-ada-wong-lora/blob/main/LICENSE
