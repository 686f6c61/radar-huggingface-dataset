# wesjos/Muse-Glimmer-1.5-30B-HappyGuy-LoRA

## Resumen

Muse-Glimmer-1.5-30B-HappyGuy-LoRA es un adaptador LoRA publicado por el usuario wesjos sobre el modelo base unsloth/Muse-Glimmer-1.5-30B, una variante multimodal de 30.000 millones de parametros del modelo Muse-Glimmer 1.5 distribuida por Unsloth en cuantizacion bnb NF4. El adaptador no busca mejorar capacidades tecnicas sino modificar el estilo de respuesta: el autor lo describe como un ajuste que hace al modelo "mas feliz en el trabajo", con un tono mas calido y un uso notablemente mayor de emojis en sesiones de agente.

El entrenamiento se realizo con QLoRA sobre GPU de consumo (una unica RTX 4090), lo que lo convierte en un ejemplo practico de personalizacion de un modelo de 30B en hardware asequible. Se distribuye como adaptador PEFT independiente de 588 MB en fp32, con 147,1 millones de parametros LoRA de los cuales 117,5 millones son efectivos sobre el modelo de lenguaje; el resto corresponde a entradas q/k/v del modulo de vision que PEFT guarda pero que el LM de texto no utiliza.

Su relevancia es acotada pero ilustrativa: muestra el flujo completo de ajuste ligero con Unsloth y PEFT sobre un modelo multimodal, y ofrece una via de despliegue tanto con Transformers (cargando el adaptador sobre la base 4-bit) como con llama.cpp mediante un repositorio hermano en formato GGUF. La licencia Apache-2.0 facilita su reutilizacion, aunque el modelo base incluye una USAGE_POLICY propia que conviene revisar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base multimodal Muse-Glimmer 1.5; el adaptador contiene capas LoRA A/B y entradas q/k/v del vision_tower |
| Parametros totales | 30B en el modelo base; 147,1M en el adaptador (117,5M efectivos sobre el LM de texto) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base pre-cuantizada en bnb NF4 (repo unsloth-bnb-4bit, 22,2 GB); adaptador en fp32; version GGUF disponible en repositorio hermano |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 (sujeta a la USAGE_POLICY del modelo base) |
| Formato de pesos | safetensors (adapter_model.safetensors, 588 MB); GGUF en el repositorio hermano |

## Arquitectura y entrenamiento

El adaptador se entrena mediante QLoRA sobre la build bnb-NF4 de Unsloth del modelo Muse-Glimmer 1.5 de 30B. La model card emplea la clase `MuseGlimmerForConditionalGeneration`, lo que indica que la base es un modelo multimodal con un `vision_tower` y un modelo de lenguaje de texto. El adaptador almacena matrices LoRA A/B en fp32 con 147,1 millones de parametros totales, de los cuales 117,5 millones afectan al LM de texto y el resto son entradas q/k/v del vision_tower que PEFT persiste pero que el LM no usa.

El autor indica que el entrenamiento cupo en una unica RTX 4090, lo que situa el coste de personalizacion de un 30B multimodal al alcance de un equipo de consumo. No se detallan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. El objetivo declarado es estilistico: incrementar el uso de emojis y el tono calido durante las sesiones de agente, con ejemplos de demo en opencode en tareas de thinking, escritura y shell.

La distribucion incluye un `chat_template.jinja` de 837 bytes que corresponde a la plantilla de entrenamiento, en su variante **nosys** (bloque de sistema por defecto eliminado), y un tokenizer propio que embebe esa plantilla.

## Capacidades

- Generacion de texto conversacional en chino e ingles.
- Razonamiento y ejecucion de tareas de agente multi-paso (la demo utiliza opencode en modos thinking, write y shell).
- Generacion de codigo y de artefactos web (se muestra una pagina web completa y una animacion SVG).
- Consulta de estado del sistema en sesiones de agente (demo en chino sobre estado del equipo).
- Estilo conversacional modificado: mayor densidad de emojis y tono notablemente mas amable.
- Capacidad multimodal heredada del modelo base (existe `vision_tower` en la arquitectura), aunque el adaptador no entrena de forma efectiva esas entradas.
- Uso de etiquetas think heredado del modelo base para modos de razonamiento.

## Casos de uso

- Asistentes conversacionales con tono calido: el adaptador modifica el registro de las respuestas manteniendo las capacidades del base, util en productos de atencion al usuario donde se busca un trato mas cercano; el coste de adopcion es minimo porque solo se carga un adaptador de 588 MB sobre la base 4-bit.
- Sesiones de agente en CLI (opencode u similares): el autor valida el modelo en tareas de thinking, escritura y shell; el adaptador no altera el protocolo de herramientas y se puede usar como sustituto directo del base en el mismo pipeline.
- Generacion de paginas web y artefactos visuales: la demo muestra una webui completa y una animacion SVG, casos adecuados porque el adaptador no penaliza la generacion de codigo mientras anade un estilo expresivo a las respuestas.
- Prototipado de personalidad de modelo sin reentrenar la base: equipos que quieran experimentar con estilos de respuesta pueden entrenar adaptadores similares en una RTX 4090 y cargarlos dinamicamente, comparando variantes sin duplicar el modelo de 22,2 GB.
- Despliegue en llama.cpp con adaptador dinamico: el repositorio hermano GGUF permite cargar el LoRA con `llama-server --lora` y ajustar la escala en tiempo de ejecucion sin fusionar pesos, ideal para probar intensidades de estilo.
- Investigacion sobre QLoRA en modelos multimodales de 30B: sirve como referencia practica de cuantizacion NF4 con Unsloth, gestion de entradas de vision en adaptadores PEFT y publicacion de artefactos reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la base en bnb NF4 ocupa 22,2 GB, por lo que se necesita una GPU con al menos 24 GB para cargarla completa con `device_map="cuda:0"`; el adaptador en fp32 anade 588 MB.
- GPU recomendadas: RTX 4090 (24 GB) es la referencia del autor tanto para entrenamiento QLoRA como para inferencia; A100 40/80 GB y H100 son opciones de servidor si se quiere margen de contexto o batching.
- Cabe en GPU de consumo: si, en RTX 4090 y en GPUs con 24 GB o mas (RTX 3090, 4090, 5090). No cabe en GPUs de 16 GB con la base en NF4 completa.
- Opciones de despliegue: Transformers con PEFT (`PeftModel.from_pretrained`) sobre la base `unsloth/Muse-Glimmer-1.5-30B-unsloth-bnb-4bit`; llama.cpp mediante el repositorio hermano GGUF con `llama-server --lora` y escala ajustable en tiempo de ejecucion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| wesjos/Muse-Glimmer-1.5-30B-HappyGuy-LoRA | 30B base + 147,1M adaptador | no disponible | Apache-2.0 | safetensors (PEFT), GGUF | Adaptador estilistico sobre Muse-Glimmer 1.5; demo con agente opencode |
| unsloth/Muse-Glimmer-1.5-30B-unsloth-bnb-4bit | 30B | no disponible | Apache-2.0 (USAGE_POLICY) | safetensors bnb NF4 (22,2 GB) | Modelo base sin ajuste de estilo |
| wesjos/Muse-Glimmer-1.5-30B-HappyGuy-LoRA-GGUF | 30B base + adaptador | no disponible | Apache-2.0 | GGUF | Mismo adaptador para llama.cpp, sin fusionar |
| Otros modelos de 30B comparables | no disponible | no disponible | no disponible | no disponible | No hay informacion de benchmarks que permita comparar rendimiento |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el autor no documenta evaluaciones de sesgo.
- Riesgo de alucinacion: no se han publicado mediciones; al tratarse de un adaptador estilistico sobre un modelo 30B en 4-bit, el riesgo de alucinacion es el heredado del base y de la cuantizacion NF4.
- Limitaciones de idioma: cobertura declarada solo en chino e ingles; no hay evaluacion en castellano.
- Limitaciones de contexto: la longitud de contexto no se documenta, por lo que no se puede garantizar el comportamiento en ventanas largas.
- Restricciones de licencia: el adaptador es Apache-2.0, pero el uso comercial de la base queda sujeto a la USAGE_POLICY de Muse-Glimmer 1.5, que debe revisarse antes de produccion.
- El adaptador modifica el estilo de forma deliberada (mas emojis, tono mas calido); en productos con requisitos de tono estricto o en dominios tecnicos puede resultar inadecuado.
- `chat_template.jinja` corresponde a la variante **nosys** (sin bloque de sistema por defecto); si se usa con otra plantilla los resultados pueden diferir del entrenamiento.
- El adapter_config apunta a la base original en su campo `base_model_name_or_path`, aunque el adaptador se entreno y se aplica sobre `unsloth/Muse-Glimmer-1.5-30B-unsloth-bnb-4bit`; hay que cargarlo explicitamente sobre la build 4-bit.
- Los 29,6 millones de parametros del vision_tower presentes en el adaptador no son efectivos sobre el LM de texto; no debe esperarse una mejora en capacidad visual derivada del ajuste.
- Modelo con 0 likes y 79 descargas en el momento de la consulta: no existe validacion comunitaria significativa ni evaluacion independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wesjos/Muse-Glimmer-1.5-30B-HappyGuy-LoRA
- Repositorio GGUF para llama.cpp: https://huggingface.co/wesjos/Muse-Glimmer-1.5-30B-HappyGuy-LoRA-GGUF
- Modelo base (bnb 4-bit): https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-unsloth-bnb-4bit
- Modelo base original: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B
- Demo 1 (animacion SVG): https://huggingface.co/wesjos/Muse-Glimmer-1.5-30B-HappyGuy-LoRA/resolve/main/demo/pelican-svg.png
- Demo 2 (pagina web): https://huggingface.co/wesjos/Muse-Glimmer-1.5-30B-HappyGuy-LoRA/resolve/main/demo/glimmer-webui.png
- Demo 3 (estado del sistema, en chino): https://huggingface.co/wesjos/Muse-Glimmer-1.5-30B-HappyGuy-LoRA/resolve/main/demo/system-status-zh.png
