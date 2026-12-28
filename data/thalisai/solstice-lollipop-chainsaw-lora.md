# ThalisAI/solstice-lollipop-chainsaw-lora

## Resumen

Solstice Lollipop Chainsaw LoRA es un adaptador LoRA de texto a imagen desarrollado por ThalisAI que se aplica sobre el modelo base ThalisAI/solstice-62m-pixel-art. Su funcion es especializar ese generador de pixel art en dos personajes concretos, Juliet Starling y Cordelia Starling, con seis conjuntos de ropa por personaje y en formato de sprites de 32x32 y retratos. El adaptador se activa escribiendo el nombre del personaje al inicio del prompt y funciona tanto con la variante Regular (normal) como con Turbo.

El modelo base tiene 62 millones de parametros, una escala propia de generacion de pixel art, y el LoRA esta entrenado a rango y alpha 16 sobre capas de atencion y MLP, con un 50% de preservacion previa para no degradar el comportamiento del modelo original en prompts ajenos a los personajes. Tras el entrenamiento se redujo a rango 6 mediante el comando `reduce` del entrenador de la release.

Es relevante ahora porque muestra un flujo de trabajo completo y reproducible de especializacion de personajes mediante LoRA sobre un modelo pequeno, con validacion cuantitativa de deriva (loss +0,7% frente al base en 156 sprites no relacionados) y con publicacion de pesos en fp32 y bf16 junto con revisualizaciones en un atlas interactivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre un modelo de difusion de texto a imagen (Solstice 62M pixel art) |
| Parametros totales | 62 millones en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo pesos en fp32 y bf16) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`lollipop-chainsaw.safetensors` en fp32 y `lollipop-chainsaw.bf16.safetensors` en bf16) |

Detalles adicionales del adaptador:

| Parametro | Valor |
|---|---|
| Modelo base | ThalisAI/solstice-62m-pixel-art |
| Rango LoRA inicial | 16 (alpha 16) |
| Rango LoRA tras reduccion | 6 |
| Tarea | text-to-image |
| Tamano del repo | 0,0 GB |
| Descargas | 0 |
| Fecha de creacion | 2026-12-17 |
| Ultima actualizacion | 2026-12-27 |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado sobre las capas de atencion y MLP del modelo base Solstice 62M, un generador de pixel art de texto a imagen. Se entreno en rango y alpha 16, con un 50% de preservacion previa empleando sprites ordinarios dibujados por el propio modelo base 1.0 sin ninguno de los nombres de los personajes. El optimizador fue AdamW con tasa de aprendizaje 2e-4, 100 pasos de calentamiento y tasa constante, batch 16 y aumento de datos por espejo (mirroring) activado. Tras el entrenamiento se redujo el adaptador a rango 6; segun el autor, las hojas de resultados con semilla fija coinciden visualmente entre el archivo de rango 16 y el de rango 6.

Los datos de entrenamiento son sprites sinteticos generados con Krea 2, con aproximadamente un octavo reservado para validacion. La version 1.0 (d62-1224) se entreno durante 5.000 de 5.000 pasos, tomando como checkpoint final la ultima guardada, elegida a ojo sobre hojas de resultados con semilla fija. La loss de validacion paso de 0,1509 a 0,0877, con un minimo de 0,0871 en el paso 4.250. Sobre 156 sprites ordinarios no relacionados generados por el modelo base 1.0, la loss cambio un +0,7% respecto al base, una deriva catalogada por el autor como buena (por debajo del 1%), que mide deriva y no semejanza. Existe tambien una version beta (d62-1211) entrenada hasta el paso 1.750 de 2.000, sin datos de loss publicados.

## Capacidades

- Generacion de sprites de pixel art de 32x32 y retratos de personajes a partir de texto.
- Generacion de dos personajes concretos: Juliet Starling y Cordelia Starling, invocados escribiendo el nombre al inicio del prompt.
- Seis conjuntos de ropa por personaje, con variantes descritas para cuerpo completo y para retrato.
- Control de proporciones mediante el prompt: `game proportions` (cabeza mas grande y cuerpo mas corto), `film proportions` (figura mas alta) y ninguna de las dos para retratos.
- Vista controlable: cuerpo completo, plano medio, tres cuartos hacia la izquierda, vista frontal y trasera.
- Funciona con las variantes Regular y Turbo del modelo base, a fuerza de LoRA recomendada de 1.0.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- No se documentan capacidades multilingues, vision de entrada, audio ni modo de pensamiento.

## Casos de uso

- Generacion de sprites para un videojuego de aventuras con Juliet y Cordelia como protagonistas: el adaptador produce el personaje en seis conjuntos de ropa y en vista frontal, trasera, tres cuartos y retrato, lo que cubre hojas de sprites basicas sin necesidad de dibujo manual.
- Prototipado rapido de personajes en diseno de juegos: con prompts cortos y un unico adaptador se obtienen variantes de vestuario (uniforme de animadora, cazadora universitaria, traje de moto, jumpsuit, ropa deportiva, vestido) para evaluar el look del personaje antes de encargar arte final.
- Iteracion de vestuario en un pipeline creativo: el autor indica que los vestuarios alternativos son variaciones creativas, por lo que el adaptador sirve para explorar colores y prendas nuevas partiendo de las seis base; se cambiaria el color en el prompt y se contrastarian resultados con semillas distintas.
- Retratos para menus o dialogos de juego: el modo retrato, sin `game proportions` ni `film proportions`, genera planos de cabeza y hombros en tres cuartos, utiles como avatares o ilustraciones de interfaz.
- Integracion en ComfyUI mediante el nodo LoRA de Pixel Art Nodes: permite montar un flujo node-based con el modelo base y el adaptador para generar hojas de personaje en lote en un entorno visual.
- Generacion por linea de comandos desde el checkout del modelo base: el `generate.py` con el parametro `--lora` acepta el archivo safetensors, una semilla y un prompt, lo que facilita scripts de generacion automatizada en un pipeline de arte.
- Pruebas comparativas de especializacion de personajes: al ejecutar los mismos prompts y semillas con y sin el adaptador se obtiene una referencia visual del cambio de comportamiento, util para evaluar tecnicas de LoRA en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos numericos de validacion son del entrenamiento: loss de validacion de 0,1509 a 0,0877 en 5.000 pasos (minimo 0,0871 en el paso 4.250) y un cambio de loss de +0,7% frente al modelo base en 156 sprites no relacionados. No hay resultados de FID, CLIP score ni metricas de semejanza de personaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo base tiene 62 millones de parametros y el adaptador pesa aproximadamente 0,0 GB segun el tamano de repositorio notificado, por lo que se espera que quepa con holgura en cualquier GPU consumer, pero no se publican cifras.
- GPU recomendadas: no disponibles. No se indican modelos concretos (A100, H100, RTX 4090, etc.) en la informacion proporcionada.
- Cabe en GPU consumer: muy probable por el tamano del modelo base (62M) y del adaptador, aunque la documentacion no lo confirma explicitamente.
- Opciones de despliegue documentadas: ComfyUI mediante el nodo LoRA de Pixel Art Nodes (github.com/thalismind/comfyui-pixel-art-nodes) y linea de comandos con `generate.py` del modelo base usando el parametro `--lora`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Formato de pesos: usar un unico archivo, `lollipop-chainsaw.safetensors` (fp32) o `lollipop-chainsaw.bf16.safetensors` (bf16, aproximadamente la mitad de tamano).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica referencia directa es el modelo base sin adaptador, que actua como control:

| Modelo | Tipo | Parametros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ThalisAI/solstice-lollipop-chainsaw-lora | LoRA de texto a imagen (pixel art) | Base 62M; adaptador no disponible | No disponible | Sin benchmarks; loss de validacion 0,0877 | Apache 2.0 | Hugging Face |
| ThalisAI/solstice-62m-pixel-art | Texto a imagen (pixel art) | 62M | No disponible | Referencia de control del adaptador | No disponible | Hugging Face |

## Limitaciones y advertencias

- Una sola hermana por prompt: el autor indica que las pruebas no cubrieron escenas con dos personas.
- Sin el nombre del personaje en el prompt, el uniforme de animadora tiende a recoger el pelo rubio con coleta de Juliet y las coletas rosas, y la cazadora de moto puede recoger el pelo rubio de Cordelia. Es decir, el adaptador puede contaminar prompts que no invoquen nombre.
- Los colores de la ropa pueden tenar el pelo.
- Los props pequenos, como la motosierra o el rifle, no son fiables.
- Los vestuarios alternativos son variaciones creativas, no reproducciones exactas de disenos oficiales.
- Riesgo de alucinacion de detalles de personaje: la validacion publicada mide deriva frente al modelo base, no semejanza con el personaje real.
- No hay informacion sobre sesgos demograficos ni sobre comportamiento multilingue.
- La licencia es Apache 2.0, lo que permite uso comercial, pero la informacion no detalla restricciones adicionales del modelo base.
- El repositorio no registra descargas ni likes en el momento de la consulta, lo que indica que el adaptador acaba de publicarse y tiene poca validacion externa.
- El autor indica que el checkpoint final se eligio visualmente con hojas de semilla fija, no por un criterio automatico de seleccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-lollipop-chainsaw-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Atlas de LoRAs de Solstice: https://thalismind.github.io/solstice-lora-atlas/#lora=lollipop-chainsaw
- Atlas de embeddings de Solstice: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de pixel art para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Prompts exactos de la galeria: https://huggingface.co/ThalisAI/solstice-lollipop-chainsaw-lora/blob/main/prompts.txt
- Configuracion de entrenamiento: https://huggingface.co/ThalisAI/solstice-lollipop-chainsaw-lora/blob/main/train-config.json
- Imagen de galeria: https://huggingface.co/ThalisAI/solstice-lollipop-chainsaw-lora/blob/main/images/showcase.png
- Comparativa con el modelo base: https://huggingface.co/ThalisAI/solstice-lollipop-chainsaw-lora/blob/main/images/base-model.png
- Controles sin nombre de personaje: https://huggingface.co/ThalisAI/solstice-lollipop-chainsaw-lora/blob/main/images/untriggered.png
