# SimpleTuner/hdit-plus-512px-edit-moe-10e

## Resumen

SimpleTuner/hdit-plus-512px-edit-moe-10e es un modelo de difusion para generacion y edicion de imagenes (text-to-image e image-to-image) entrenado con el framework SimpleTuner. Se trata de un ajuste fino de rango completo (full rank finetune) derivado del modelo base SimpleTuner/hdit-plus-512px-edit, con una arquitectura HDiT Plus (Hierarchical Diffusion Transformer) que incorpora un componente de Mezcla de Expertos (MoE) con dos candidatos por muestra. El modelo opera a una resolucion de 512x512 pixeles y utiliza prediction type de flow matching.

El problema que resuelve es la generacion y edicion de imagenes con control composicional fino: el prompt de validacion principal usa descripciones estructuradas en JSON con high_level_description, style_description y compositional_deconstruction (cajas delimitadoras, paletas de colores por elemento), lo que sugiere que el modelo esta orientado a composiciones de multiples objetos con control espacial explicito. Fue entrenado durante 191.500 pasos sobre un conjunto de once datasets que incluyen fotografia estetica, edicion (scaleedit-edits), poses (OpenPose, DW-pose, Danbooru) y profundidad. Su relevancia es principalmente para la comunidad de investigacion en modelos de difusion con SimpleTuner, dada la ausencia de descargas registradas y de documentacion extendida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HDiT Plus (Hierarchical Diffusion Transformer) con MoE, flow matching |
| Parametros totales | 1.409.299.209 (~1.41 B) |
| Parametros activos | no disponible (MoE con 2 candidatos por muestra; reparto exacto no publicado) |
| Longitud de contexto | no disponible (modelo de difusion; resolucion nativa 512x512) |
| Tipos de cuantizacion | no disponible (entrenado en BF16 puro; se recomienda inferencia en bfloat16) |
| Idiomas soportados | no disponible (los prompts de validacion estan en ingles) |
| Licencia | other (no especificada en detalle; etiqueta not-for-all-audiences) |
| Formato de pesos | safetensors (mas un archivo .pt para continuar el ajuste fino) |

## Arquitectura y entrenamiento

El modelo es un HDiT Plus, una variante de transformer jerarquico para difusion, con un modulo MoE configurado en modo "XM" (candidate count: 2, selection scope: sample), es decir, dos expertos candidatos entre los que se selecciona por muestra durante el entrenamiento, con target de ruido (noise) y block size 0. La prediccion se realiza mediante flow matching y el scheduler de inferencia recomendado es FlowMatchEulerDiscreteScheduler. El ajuste fino es de rango completo: todos los pesos del backbone se actualizaron, mientras que el codificador de texto no fue entrenado y puede reutilizarse el del modelo base.

El entrenamiento consto de 191.500 pasos con learning rate 0.0002 (schedule constant_with_warmup, 100 pasos de warmup), optimizador adamw_bf16 con configuracion muP (mup=true) y epsilon 1e-8, gradient clipping a 2.0, batch size efectivo de 64 (micro-batch 8 en 8 GPUs) y gradient checkpointing activado. La precision de los parametros entrenables es BF16 puro. El caption dropout fue del 0 por ciento. Se entrenaron pesos EMA (Exponential Moving Average), disponibles como safetensors para inferencia y como .pt para continuar el entrenamiento; la model card advierte que el EMA puede parecer menos entrenado al ser un promedio decaido de los pesos. Los datos incluyen once datasets: monet-512, midjourney-v6-512, dalle3-512, scaleedit-edits, e621-2024, photo-aesthetics, photo-anatomy, multigen-depth, dw-pose, open-pose y danbooru-pose, mezclando fotografia, edicion de imagenes, arte estilizado y datos de control espacial (pose y profundidad).

## Capacidades

- Generacion de imagenes text-to-image a 512x512 pixeles mediante flow matching.
- Edicion de imagenes image-to-image, apoyada por el dataset scaleedit-edits.
- Control composicional estructurado: acepta prompts en JSON con descripcion de alto nivel, estilo (estetica, iluminacion, paleta de colores) y deconstruccion compositiva con bounding boxes y paletas por elemento.
- Seguimiento de disposiciones espaciales de objetos (ejemplo de validacion: cubo rojo a la izquierda de una esfera azul).
- Control condicionado por poses humanas (OpenPose, DW-pose, Danbooru-pose) y mapas de profundidad (multigen-depth) segun los datos de entrenamiento.
- Generacion en estilos fotograficos y artisticos (fotografia, estilos tipo Midjourney, DALL-E 3, Monet, e621).
- Compatibilidad con la libreria diffusers mediante el pipeline HDiTPlusPipeline de SimpleTuner.
- No hay soporte documentado de tool calling, agentes, razonamiento textual, vision como entrada de texto ni audio (no aplica, es un modelo generativo de imagen).

## Casos de uso

- Generacion de escenas con multiples objetos y control espacial: el formato de prompt estructurado con bounding boxes y paletas permite especificar que objeto va a la izquierda o derecha y de que color, util para datasets sinteticos de composicion o pruebas de benchmark espacial.
- Edicion dirigida de imagenes: gracias al entrenamiento con scaleedit-edits, puede integrarse en flujos de edicion donde se proporciona una imagen base y una instruccion de cambio.
- Creacion de assets para videojuegos y diseno: la resolucion 512x512 y el control por color/posicion son adecuados para generar props y objetos simples sobre fondos controlados.
- Datos sinteticos para computer vision: el entrenamiento con multigen-depth y poses permite generar pares imagen-control (pose, profundidad) para entrenar o evaluar modelos de estimacion de pose o profundidad.
- Exploracion de estilos visuales: la mezcla de datasets (Midjourney v6, DALL-E 3, Monet, fotografia estetica) permite variar la estetica mediante el campo style_description del prompt.
- Investigacion en arquitecturas MoE para difusion: al ser un checkpoint experimental de SimpleTuner con MoE de 2 candidatos, sirve como base para estudios de mezcla de expertos en transformers de difusion.
- Prototipado de pipelines de difusion con diffusers: el pipeline HDiTPlusPipeline puede cargarse directamente en BF16 para pruebas en CUDA, MPS (Apple Silicon) o CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion documentada es cualitativa, mediante el prompt estructurado de un cubo rojo y una esfera azul sobre mesa de madera, con CFG 3.0, 30 pasos y sampler FlowMatchEulerDiscreteScheduler a 512x512.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con ~1.41 B de parametros en BF16, los pesos ocupan aproximadamente 2.8 GB, a los que hay que sumar el codificador de texto del modelo base y las activaciones, por lo que una GPU con 8 GB o mas deberia ser suficiente en condiciones razonables (estimacion, no dato oficial).
- GPU recomendadas: cualquier GPU moderna con soporte BF16 (RTX 3090/4090 para desarrollo local; A100/H100 para entrenamiento o lotes grandes). El entrenamiento original se realizo en 8 GPUs.
- Consumer GPUs: dado el tamano moderado (~1.4 B parametros), deberia funcionar en GPUs de consumo como la RTX 3060 de 12 GB o superiores.
- Despliegue: via diffusers con el pipeline HDiTPlusPipeline de SimpleTuner (no es un pipeline estandar de diffusers); compatible con CUDA, MPS (Apple Silicon) y CPU. No hay evidencia de soporte en vLLM, llama.cpp, Ollama o TGI (son runtimes orientados a modelos de lenguaje).
- Latencia y throughput: no disponibles; con 30 pasos de muestreo a 512x512, la latencia dependera de la GPU, tipicamente del orden de segundos en una GPU de consumo (estimacion, no dato oficial).

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimpleTuner/hdit-plus-512px-edit-moe-10e | 1.41 B | 512x512 | HDiT Plus MoE, flow matching | other | safetensors en Hugging Face |
| SimpleTuner/hdit-plus-512px-edit (base) | no disponible | 512x512 | HDiT Plus | no disponible | safetensors en Hugging Face |
| Stable Diffusion 2.1 base | ~865 M (UNet) | 512x512 | UNet de difusion latente | CreativeML Open RAIL | amplio soporte diffusers |
| SDXL base (refiner/UNet) | ~2.6 B (UNet) | 1024x1024 | UNet de difusion latente | CreativeML Open RAIL++ | amplio soporte diffusers |

Nota: la comparacion es orientativa; no hay benchmarks publicos que permitan comparar rendimiento de imagen entre estos modelos.

## Limitaciones y advertencias

- Licencia "other" sin terminos detallados en la model card: debe revisarse la licencia concreta antes de cualquier uso comercial; la etiqueta not-for-all-audiences indica contenido potencialmente sensible.
- El dataset e621-2024 y danbooru-pose incluyen contenido de comunidades con material adulto y estilos de anime, lo que puede introducir sesgos de estilo y contenido no apto para todos los publicos.
- Riesgo de alucinacion visual tipico de modelos de difusion: anatomia incorrecta, objetos fusionados o incumplimiento de prompts complejos, especialmente fuera del dominio de los datos de entrenamiento.
- Resolucion nativa limitada a 512x512; no hay documentacion sobre escalado o generacion a mayor resolucion.
- Los prompts de validacion estan en ingles y en formato JSON estructurado; no hay informacion sobre rendimiento con prompts en castellano ni con prompts de texto libre simples.
- No hay benchmarks ni evaluaciones cuantitativas publicadas; el modelo parece un checkpoint experimental (0 descargas registradas) y puede requerir validacion propia antes de uso en produccion.
- Los pesos EMA pueden producir resultados con apariencia de subentrenamiento respecto al modelo completo, segun advierte la propia model card.
- El codificador de texto no fue entrenado: debe reutilizarse el del modelo base, lo que hay que tener en cuenta al cargar el pipeline completo.

## Enlaces

- Model card: https://huggingface.co/SimpleTuner/hdit-plus-512px-edit-moe-10e
- Modelo base: https://huggingface.co/SimpleTuner/hdit-plus-512px-edit
- Framework SimpleTuner: https://github.com/bghira/SimpleTuner
