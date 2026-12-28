# ThalisAI/solstice-gwen-stacy-lora

## Resumen

Solstice Gwen Stacy LoRA es un adaptador de bajo rango (LoRA) para generacion de imagenes de pixel art con el modelo base ThalisAI/solstice-62m-pixel-art, desarrollado por ThalisAI. Su proposito es anadir al modelo base la capacidad de generar sprites de 32x32 y retratos del personaje Gwen Stacy en varias poses, vistas y vestimentas, sin necesidad de reentrenar el modelo completo.

El adaptador fue entrenado sobre imagenes sinteticas generadas con Krea 2 y adaptadores de personaje de la comunidad, con un proceso de preservacion previa del 50% para limitar el olvido de las capacidades originales del modelo base. La version 1.0 (d62-1224) se entrena a rango y alpha 16 y se reduce posteriormente a rango 6; el archivo de pesos se distribuye en safetensors en fp32 y bf16.

Es relevante ahora porque permite incorporar un personaje concreto a un modelo generativo de pixel art pequeno (62M de parametros) mediante un adaptador ligero, con licencia Apache 2.0 sobre los pesos del adaptador, aunque el personaje subyacente es propiedad de Marvel y su uso comercial debe revisarse con cuidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base de difusion text-to-image ThalisAI/solstice-62m-pixel-art |
| Parametros totales | No disponible (adaptador; el modelo base declarado es de 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image) |
| Tipos de cuantizacion | No disponible; pesos en fp32 y bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (sobre los pesos del adaptador) |
| Formato de pesos | safetensors (gwen-stacy.safetensors en fp32 y gwen-stacy.bf16.safetensors en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado sobre las capas de atencion y MLP del modelo base Solstice 62M. La version 1.0 (d62-1224) se entreno a rango y alpha 16, con preservacion previa del 50% (sprites ordinarios generados por el modelo base sin el nombre del personaje), optimizador AdamW con tasa de aprendizaje 2e-4 (100 pasos de warmup y luego constante), batch de 16 y mirroring activado. Posteriormente se redujo a rango 6 mediante el comando `reduce` del entrenador de la release; las hojas de semillas fijas coinciden visualmente con el archivo de rango 16.

Se entrenaron 5.000 pasos de 5.000 (ultima guardada, seleccionada visualmente sobre hojas de semillas fijas). La perdida de validacion evoluciono de 0,1678 a 0,1172, con minimo de 0,1078 en el paso 2.500. Sobre 156 sprites ordinarios retenidos generados por el modelo base 1.0 sin el nombre del personaje, la perdida cambio un +0,9% respecto al base, una medida de deriva (no de parecido). Existe tambien una version beta (d62-1211) en el paso 500 de 2.000, con su configuracion en `d62-1211/`.

## Capacidades

- Generacion de sprites de 32x32 y retratos en pixel art del personaje Gwen Stacy.
- Seis vestimentas distintas, cada una con variantes de cuerpo completo y de retrato (traje de arana blanco y negro con mangas rosas y zapatillas turquesa, cardigan naranja con camiseta rayada y pantalon corto vaquero, blazer azul marino con falda de cuadros, chaqueta negra con vaqueros azules, chaqueta punk rosa con pantalon cargo azul, y mono turquesa con zapatillas blancas).
- Control de proporciones mediante prefijos de prompt: `game proportions` (cabeza mas grande y cuerpo mas corto), `film proportions` (figura mas alta) y sin prefijo para retratos.
- Vistas y poses controlables por prompt: frontal, lateral, trasera, cuerpo completo, de pie, retrato de cabeza y hombros, vista de tres cuartos.
- Compatible con los modos Regular (normal) y Turbo del modelo base.
- Funciona con fuerza (strength) recomendada de 1.0 y con el nombre `Gwen Stacy` al inicio del prompt.
- Integracion con el nodo LoRA de Pixel Art Nodes para ComfyUI y con el script `generate.py` del modelo base.

## Casos de uso

- Generacion de assets para videojuegos indie: el modelo produce sprites de 32x32 en seis vestimentas y varias vistas (frontal, lateral, trasera), lo que permite poblar hojas de personaje para prototipos de juegos 2D en pixel art sin trabajo manual de pixelado.
- Creacion de retratos para dialogos: los prompts de retrato de cabeza y hombros con vista de tres cuartos generan avatares consistentes para sistemas de conversacion o menus de personaje.
- Iteracion rapida de conceptos de vestuario: al cambiar la descripcion de la ropa en el prompt se obtienen variantes de la misma personaje, util para explorar disenos antes de producir arte final.
- Pruebas de coherencia de personaje en pipelines de difusion: con semillas fijas (0 y 1) se comparan variantes de prompt para evaluar consistencia de rasgos y vestuario en un flujo de trabajo de ComfyUI.
- Integracion en herramientas de creadores de contenido: via el nodo LoRA de ComfyUI se puede incorporar el personaje a flujos de generacion por lotes de sprites y retratos en 32x32.
- Evaluacion de tecnicas de LoRA de bajo rango: el repositorio documenta el entrenamiento a rango 16 reducido a rango 6 y las metricas de deriva, lo que sirve como caso practico para investigacion sobre preservacion previa y reduccion de rango en adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de evaluacion aportados son la perdida de validacion (0,1678 a 0,1172, minimo 0,1078 en el paso 2.500) y el cambio de perdida del +0,9% sobre 156 sprites retenidos generados por el modelo base sin el nombre, que mide deriva y no parecido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo base de 62M de parametros, la huella es pequena y se distribuye en fp32 o bf16 (el archivo bf16 ocupa la mitad que el fp32).
- GPU recomendadas: no disponibles en la informacion proporcionada; cualquier GPU capaz de ejecutar el modelo base Solstice 62M es suficiente.
- Compatibilidad con GPU de consumo: previsiblemente si, por el tamano del modelo base (62M), aunque no se aporta lista concreta de tarjetas.
- Opciones de despliegue: nodo LoRA de Pixel Art Nodes en ComfyUI, o el script `generate.py` del checkout del modelo base con la opcion `--lora`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La alternativa mas directa es el propio modelo base ThalisAI/solstice-62m-pixel-art sin adaptador, que genera pixel art generico pero no el personaje Gwen Stacy; el LoRA anade el personaje con un coste de deriva del +0,9% en sprites ordinarios sin el nombre.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Gwen Stacy LoRA | No disponible (base de 62M) | No aplica | Perdida de validacion 0,1172; deriva +0,9% | Apache 2.0 (adaptador) | Hugging Face |
| solstice-62m-pixel-art (base) | 62M | No aplica | No disponible | No disponible en la informacion | Hugging Face |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Gwen Stacy es un personaje de Marvel; el repositorio no esta afiliado ni respaldado por Marvel y la licencia Apache 2.0 sobre los pesos del adaptador no otorga derechos sobre el personaje, el nombre ni la imagen subyacente.
- El uso comercial debe revisarse con atencion: las reglas aplicables al personaje y las licencias de Krea 2 y del LoRA de pixel art se aplican por separado.
- El modelo esta entrenado sobre imagenes sinteticas generadas con Krea 2 y adaptadores de personaje de la comunidad; no incluye fotogramas de juegos, fotogramas de pelicula ni otras imagenes fuente.
- El adaptador puede alterar prompts no relacionados: en las comparaciones sin el nombre, un traje de arana pasa de una figura con patas de arana a una persona con el traje, los caballeros apenas cambian y una manzana gana brillos extra.
- La evaluacion de calidad es visual sobre hojas de semillas fijas; no hay benchmarks cuantitativos de parecido ni de fidelidad al personaje.
- El modelo base es de 62M de parametros y resolucion de sprites de 32x32; no esta pensado para imagenes de alta resolucion ni para generacion fotorrealista.
- No se declaran idiomas soportados ni requisitos de hardware concretos en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-gwen-stacy-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=gwen-stacy
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes (ComfyUI): https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Archivos del repositorio citados en la model card: `gwen-stacy.safetensors`, `gwen-stacy.bf16.safetensors`, `train-config.json`, `prompts.txt`, `d62-1211/train-config.json`, `LICENSE`
