# ThalisAI/solstice-bulma-lora

## Resumen

Solstice Bulma LoRA es un adaptador de bajo rango (LoRA) para generacion de imagenes de pixel art, desarrollado por ThalisAI y disenado para funcionar sobre el modelo base ThalisAI/solstice-62m-pixel-art. Su proposito concreto es incorporar el personaje de Bulma (de la franquicia Dragon Ball) al repertorio del modelo base, de modo que genere sprites de 32x32 pixeles y bustos con pelo corto verde azulado y ojos azules grandes, manteniendo la estetica de pixel art del modelo subyacente.

El adaptador se presenta en formato safetensors, con una variante fp32 y otra bf16 de la mitad de tamano, y se entrena con rango y alpha 16 sobre las capas de atencion y MLP, reducido posteriormente a rango 4 para el lanzamiento. La ficha destaca por su documentacion de entrenamiento poco habitual (metricas de validacion, deriva sin trigger y preservacion previa del 50%), lo que permite evaluar el impacto del adaptador sobre el comportamiento del modelo base en prompts no relacionados.

Es relevante ahora, a finales de 2026, como ejemplo de micro-modelo de pixel art con adaptadores de personaje ligeros y altamente documentados, orientados a flujos de generacion de assets 2D en pipelines de desarrollo indie. No obstante, la licencia Apache 2.0 solo cubre los pesos del adaptador y no los derechos sobre el personaje ni la marca.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo base de difusion para pixel art; rango 4 en la publicacion (entrenado a rango 16, alpha 16), aplicado a capas de atencion y MLP (`all` blocks) |
| Parametros totales | No disponible para el adaptador; el modelo base se denomina solstice-62m-pixel-art (62 millones, segun el nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de generacion de imagen text-to-image) |
| Tipos de cuantizacion | No disponible; se distribuyen fp32 y bf16 |
| Idiomas soportados | No disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 (solo pesos del adaptador) |
| Formato de pesos | safetensors (`bulma.safetensors` en fp32 y `bulma.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA de rango 4 tras reduccion desde un entrenamiento original a rango 16 con alpha 16, aplicado a las capas de atencion y MLP del modelo base (`all` blocks). El entrenamiento se realizo con AdamW a tasa 2e-4, 100 pasos de warmup seguidos de tasa constante, batch 16 y mirroring activado. El conjunto de datos consistio en sprites sinteticos generados con Krea 2 (cuerpo completo, waist-up, busto y retrato), con aproximadamente uno de cada diez reservado para validacion.

Uno de los rasgos tecnicos mas destacables es la preservacion previa del 50%: la mitad de cada batch se compone de imagenes del propio modelo base generadas a partir de las cadenas de entrenamiento sin el nombre del personaje, lo que reduce la deriva sobre prompts ajenos. La publicacion corresponde al paso 3000 de una ejecucion de 5000, elegido por inspeccion visual en hojas de semilla fija. La perdida de validacion baja de 0,1547 (modelo base) a 0,1045 (guardado publicado), y la deriva sin trigger se mide en +2,2% sobre 256 sprites ordinarios retenidos generados por el modelo base 1.0 con semilla 1234.

## Capacidades

- Generacion de sprites pixel art de 32x32 pixeles en vistas frontal y trasera, ademas de bustos y retratos.
- Control de proporciones mediante los modificadores `game proportions` (cabeza mas grande y cuerpo mas corto) y `film proportions` (figura mas alta).
- Control de encuadre con las palabras `portrait`, `bust`, `waist-up` y `full body`.
- Generacion de diversas vestimentas a partir del prompt: traje de bano naranja, vestido morado, mono naranja con botas negras, bata blanca con pantalon azul, chaqueta amarilla con vaqueros y botas amarillas, y top verde azulado con pantalon corto azul.
- Generalizacion moderada a vestimentas no vistas, como un impermeable amarillo (el pelo tiende a desplazarse hacia tonos mas verdes).
- Funcionamiento tanto con el modelo base en modo Regular (normal) como en modo Turbo, a fuerza 1.0 y colocando `Bulma` al inicio del prompt.
- No dispone de capacidades de texto, codigo, tool calling, agentes ni vision; es exclusivamente text-to-image.

## Casos de uso

- Generacion de sprites de personaje para videojuegos 2D indie: el adaptador produce sprites consistentes de 32x32 en vistas frontal y trasera con distintas vestimentas, lo que acelera la creacion de hojas de personaje en un pipeline de desarrollo de juegos.
- Prototipado rapido de assets de pixel art: para equipos que validan direcciones artisticas antes de encargar arte final, el adaptador permite generar varios conjuntos de vestimenta y encuadres en segundos sobre un modelo de 62 millones de parametros.
- Creacion de avatares y bustos para foros o comunidades: los encuadres `bust` y `portrait` permiten obtener retratos de personaje coherentes con la estetica pixel art para uso en perfiles o interfaces.
- Integracion en ComfyUI como nodo de LoRA: mediante Pixel Art Nodes, el adaptador se carga en un flujo de trabajo de generacion por lotes para producir variantes de personaje con semillas fijas y comparativas reproducibles.
- Investigacion sobre adaptadores ligeros y preservacion previa: la documentacion detallada de deriva y metricas lo convierte en un caso de estudio para quienes analizan como los LoRA afectan a prompts no relacionados.
- Generacion de material de fan art no comercial y demostraciones tecnicas: util para mostrar la capacidad de un modelo de 62M con adaptadores de personaje en entornos educativos o de investigacion, siempre respetando las restricciones de derechos del personaje.
- Comparativas de evaluacion de LoRA: las hojas de comparacion frente al modelo base y frente a prompts sin trigger permiten auditar visualmente la calidad y los artefactos del adaptador en entornos de investigacion.

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar (como FID, CLIP score, MMLU o HumanEval, no aplicables en su mayoria a un modelo de imagen). Si aporta metricas de entrenamiento y deriva:

| Metrica | Valor |
|---|---|
| Paso publicado | 3000 de una ejecucion de 5000 |
| Tamano del LoRA | Rango 4 (reducido desde rango 16, alpha 16) |
| Tasa de aprendizaje, batch | 2e-4, batch 16 |
| Imagenes previas por batch | 0,5 (dibujos del modelo base sobre las cadenas de entrenamiento sin el nombre) |
| Perdida de validacion | 0,1547 en el modelo base frente a 0,1045 con el guardado publicado, sobre sprites retenidos de este conjunto |
| Deriva sin trigger | +2,2% (considerado bueno): perdida sobre 256 sprites ordinarios retenidos generados por el modelo base 1.0, sin trigger, frente a la perdida del modelo base con los mismos sprites y ruido (semilla 1234) |

No se han publicado resultados de benchmarks comparativos estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al tratarse de un modelo base de 62 millones de parametros mas un adaptador LoRA de rango 4, la huella deberia ser muy reducida, pero no se publican cifras.
- GPU recomendadas: no disponibles; no se especifican modelos de GPU en la documentacion.
- Compatibilidad con GPU de consumo: no confirmada explicitamente, si bien el tamano del modelo base (62M) sugiere viabilidad en GPUs de consumo; no hay datos que lo acrediten.
- Opciones de despliegue: carga directa mediante el script `generate.py` del checkout del modelo base, o mediante el nodo LoRA de Pixel Art Nodes para ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables en la informacion proporcionada. La unica referencia directa es el modelo base ThalisAI/solstice-62m-pixel-art, sobre el que se aplica este adaptador y con el que se realizan las comparativas visuales de la model card.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThalisAI/solstice-bulma-lora | LoRA de personaje sobre modelo text-to-image | No disponible (base de 62M segun el nombre) | No aplica | Apache 2.0 (pesos del adaptador) | Hugging Face |
| ThalisAI/solstice-62m-pixel-art | Modelo base text-to-image de pixel art | 62 millones (segun el nombre) | No aplica | No disponible en la informacion proporcionada | Hugging Face |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Punto debil documentado: con el prompt `yellow jacket`, el encuadre de busto puede dibujar una figura de cuerpo completo pequena en lugar de un busto, y los bustos tienden a quedar muy cerca del borde superior.
- La generalizacion a vestimentas no vistas existe pero es imperfecta: con un impermeable amarillo, el pelo deriva hacia tonos mas verdes.
- El adaptador esta ligado al modelo base ThalisAI/solstice-62m-pixel-art; no se ha verificado su funcionamiento con otros modelos base.
- No se documentan sesgos conocidos ni tasas de alucinacion; al ser un modelo de imagen, los artefactos visuales y las inconsistencia de encuadre son los riesgos principales.
- Restriccion legal importante: la licencia Apache 2.0 cubre unicamente los pesos del adaptador. Bulma es un personaje de Dragon Ball y el repositorio no esta afiliado ni respaldado por Bird Studio, Shueisha ni Toei Animation; la licencia no otorga derechos sobre el personaje, el nombre ni la imagen. Debe revisarse la normativa aplicable antes de cualquier uso comercial.
- El repositorio no incluye fotogramas de juego, stills de pelicula ni otras imagenes fuente; los sprites de entrenamiento son sinteticos generados con Krea 2 y adaptadores de personaje de la comunidad, cuyos pesos no se incluyen ni se fusionan.
- El adaptador se publico en el paso 3000 de 5000; la model card no detalla por que se detuvo el entrenamiento antes de completarse.
- No se especifican idiomas soportados en los metadatos; los ejemplos de prompt estan en ingles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-bulma-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=bulma
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de ComfyUI para pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
