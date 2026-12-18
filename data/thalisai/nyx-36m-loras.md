# ThalisAI/nyx-36m-loras

## Resumen

Nyx-36M LoRAs es una coleccion de seis adaptadores LoRA publicados por ThalisAI sobre el modelo base Nyx-36M de Bhoidy, un modelo de texto a imagen de 36 millones de parametros especializado en generar sprites de pixel art nativos de 32x32 RGBA. Los adaptadores anaden estilos o identidades concretas (textura fantasmal, monocromo, ciberpunk, caballero, slime y princesa) sin necesidad de reentrenar el modelo base, que permanece congelado durante el entrenamiento.

El interes de esta publicacion es doble: por un lado, demuestra un flujo de trabajo completo y reproducible para entrenar LoRAs sobre un modelo de difusion pequeno basado en rectified flow y arquitectura DiT (Diffusion Transformer) de 12 bloques; por otro, documenta con detalle las decisiones de diseno de los captions y la preservacion del prior, incluyendo que combinaciones de trigger y descripcion funcionan mejor segun el tokenizador SigLIP del modelo base, que lee 32 tokens.

Cada LoRA tiene rango 16, alpha 16 y 1,6 millones de parametros entrenables sobre las capas lineales de atencion y MLP de los 12 bloques DiT. El entrenamiento completo lleva unos 4 minutos en una RTX A6000 o una RTX PRO 5000 Blackwell, lo que lo hace accesible para experimentacion rapida en pixel art y generacion de sprites para videojuegos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Diffusion Transformer (DiT) de 12 bloques con rectified flow; modelo base Nyx-36M |
| Parametros totales | 36M en el modelo base; 1,6M entrenables por LoRA (rango 16, alpha 16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 tokens de texto (tokenizador SigLIP, incluyendo plantilla) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores LoRA); modelo base en nyx-image-36m.safetensors |

## Arquitectura y entrenamiento

El modelo base Nyx-36M es un modelo de difusion de 36 millones de parametros con arquitectura DiT de 12 bloques y formulacion rectified flow, disenado para dibujar sprites de pixel art nativos de 32x32 RGBA. Los LoRA se aplican sobre las capas lineales de atencion y MLP de los 12 bloques (96 capas en total), con rango 16 y alpha 16, dejando congelados tanto Nyx-36M como el codificador de texto SigLIP. La fusion se realiza antes del muestreo mediante W += strength * alpha / rank * B @ A.

El entrenamiento usa AdamW con learning rate 3e-4, batch 16, 2000 pasos y 100 pasos de warmup, con perdida rectified flow y el esquema de ponderacion de contornos alpha-aware propio de Nyx. Se incluye un 10% de prompts vacios para que CFG siga funcionando, aumento por espejo intercambiando izquierda y derecha en los captions, y preservacion del prior: la mitad de cada batch son 400 sprites generados por el propio Nyx-36M sin trigger, de modo que los prompts sin trigger se mantienen cerca del modelo base. Cada LoRA se entreno con 250 sprites (246 en el caso de princess).

La version del 8 de diciembre de 2026 reintento ghost, monochrome, cyberpunk y knight con una formula de captions distinta: triggers que el modelo base ya comprende (por ejemplo, "cyberpunk neon glow style" en lugar de "neon city style"), captions que describen el sujeto y no el estilo, y captions ajustados al limite de 32 tokens de SigLIP. Slime y princess mantienen la version del 3 de diciembre.

## Capacidades

- Generacion de sprites de pixel art de 32x32 RGBA a partir de prompts de texto en ingles.
- Aplicacion de estilos mediante triggers especificos: `spectral style` (ghost), `monochrome`, `cyberpunk neon glow style`, `slime style` y `princess style`.
- Aplicacion de identidad de personaje mediante el trigger `plumed knight in a blue tabard`, que a fuerza 1.0 convierte cualquier prompt activado en el caballero.
- Control de intensidad del estilo mediante el parametro `--strength` (1.0 corresponde a la fuerza de entrenamiento).
- Escalado de LoRA mediante fusion en pesos antes del muestreo, sin coste adicional en inferencia.
- Preservacion del comportamiento del modelo base en prompts sin trigger gracias al entrenamiento con prior preservation.
- Muestreo con el sampler propio de Nyx: 30 pasos Heun y CFG 4 para t <= 0.75.
- No soporta tool calling, agentes, vision ni audio: es un modelo text-to-image puro.

## Casos de uso

- Generacion de assets para videojuegos 2D: los sprites de 32x32 RGBA encajan directamente en tilesets y atlas de motores como Godot, Unity o GameMaker, y los LoRA permiten fijar un estilo visual coherente para toda una familia de enemigos u objetos.
- Prototipado rapido de estilos artisticos: con 4 minutos de entrenamiento en una RTX A6000 se puede entrenar un LoRA nuevo sobre un lote de 250 sprites propios y evaluar su hoja de comparacion antes de comprometerse con un pipeline de produccion.
- Variantes tematicas de un mismo catalogo: aplicar el LoRA cyberpunk a prompts existentes (manzanas, cofres, dragones, torres) produce variantes neon del mismo set sin reescribir los prompts base.
- Generacion de personajes consistentes: el LoRA knight, entrenado como LoRA de personaje, mantiene la pluma y el tabardo azul en cualquier sujeto activado, util para sprites de un protagonista en distintas poses y vistas.
- Creacion de packs de assets para tiendas o mods: la licencia Apache 2.0 del modelo base y de los adaptadores permite distribuir los sprites generados en packs comerciales sin restricciones de atribucion no comercial.
- Experimentacion academica con adaptadores de bajo rango: el repositorio incluye `train_nyx_lora.py` y `solstice_metadata.py`, lo que permite reproducir el recipe, estudiar el efecto de la preservacion del prior o comparar formulas de captions en un modelo de difusion pequeno y entrenable en una sola GPU.
- Generacion de iconos y elementos de interfaz retro: prompts como "round apple with a brown stem, front view" con un trigger de estilo producen iconos de 32x32 listos para HUD o inventarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye hojas de comparacion visuales (sheet.png) que muestran el modelo base frente al LoRA a fuerza 0.5 y 1.0 con dos semillas por prompt, sin metricas cuantitativas (FID, CLIP score, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 36M de parametros, por lo que la inferencia cabe holgadamente en cualquier GPU consumer moderna (el peso en fp32 ronda los 144 MB, y menos en fp16/bf16).
- GPU recomendadas para entrenamiento: RTX A6000 o RTX PRO 5000 Blackwell, con un tiempo de entrenamiento de unos 4 minutos por LoRA (2000 pasos, batch 16).
- Cabe en GPU consumer: si, dado el tamano reducido del modelo base y de los adaptadores (1,6M parametros entrenables), aunque no se especifican tiempos en GPUs consumer.
- Opciones de despliegue: el flujo documentado usa el paquete `nyx_v2` y los pesos `nyx-image-36m.safetensors` de un clon local del repositorio de Bhoidy, con `torch`, `transformers`, `safetensors`, `numpy` y `pillow`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo).
- Latencia y throughput: no disponibles; el muestreo usa 30 pasos Heun con CFG 4 en t <= 0.75.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de texto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nyx-36M LoRAs (ThalisAI) | 36M base + 1,6M por LoRA | 32 tokens (SigLIP) | Apache 2.0 | Hugging Face | Sprites 32x32 RGBA, rectified flow, DiT de 12 bloques |
| Solstice 62M LoRAs (ThalisAI) | 62M base | No disponible | No disponible en la informacion | Hugging Face | Mismos sprites de entrenamiento; recipe equivalente con lr 1e-4; algunos LoRA (verdigris, forest mimic, isometric) no transfieren a Nyx |
| Nyx-36M (Bhoidy) | 36M | 32 tokens (SigLIP) | Apache 2.0 | Hugging Face | Modelo base sin adaptadores; los LoRA de esta ficha se entrenan sobre el |

## Limitaciones y advertencias

- Los prompts deben escribirse en ingles y con la plantilla que Nyx comprende (`<trigger> pixel art icon of a <description>`); el script de generacion aplica la plantilla automaticamente.
- El limite de 32 tokens del tokenizador SigLIP obliga a captions muy cortos; descripciones largas se truncan y pueden degradar el resultado.
- El LoRA knight es un LoRA de identidad: a fuerza 1.0, cualquier prompt activado se convierte en el caballero, lo que impide usarlo como estilo generico.
- Tres conjuntos que funcionan en Solstice (verdigris, forest mimic e isometric) no transfirieron a Nyx y no se incluyen: en Nyx, `verdigris style` ya pinta patina en el modelo base y el LoRA la revierte hacia bronce plano.
- Los LoRA ghost, monochrome, cyberpunk y knight fueron reentrenados el 8 de diciembre de 2026; slime y princess siguen en la version del 3 de diciembre, por lo que la formula de captions no es homogenea en todo el conjunto.
- El modelo base y los adaptadores se distribuyen bajo Apache 2.0, lo que permite uso comercial, pero la model card no detalla restricciones adicionales sobre los datos de entrenamiento (250 sprites por LoRA) ni sobre los sprites generados.
- Al ser un modelo de 36M de parametros con contexto de 32 tokens, la fidelidad semantica a prompts complejos es limitada; la propia model card recomienda prompts de sujeto, vista y orientacion.
- No se han publicado metricas cuantitativas de calidad ni evaluaciones de sesgo; la unica evidencia son hojas de comparacion visuales.
- El repositorio ocupa 0.0 GB segun los metadatos de Hugging Face, por lo que el codigo de entrenamiento y los pesos del modelo base deben obtenerse del repositorio de Bhoidy.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/nyx-36m-loras
- Modelo base Nyx-36M (Bhoidy): https://huggingface.co/Bhoidy/nyx-image-36m
- LoRAs de Solstice 62M (ThalisAI): https://huggingface.co/ThalisAI/solstice-62m-pixel-art#loras
