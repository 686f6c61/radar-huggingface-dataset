# ThalisAI/solstice-ciri-lora

## Resumen

Solstice Ciri LoRA es un adaptador LoRA para generacion de imagenes de pixel art en resolucion 32×32, entrenado por ThalisAI sobre el modelo base Solstice 62M (ThalisAI/solstice-62m-pixel-art). Su proposito es incorporar el personaje de Ciri (cabello blanco, espada y capa de invierno) en el modelo de difusion, permitiendo generar sprites de cuerpo completo y retratos en seis aturaciones distintas y en proporciones de videojuego o de pelicula.

El adaptador es relevante para la comunidad de pixel art generativo porque demuestra que un LoRA de rango 16 puede transferir un personaje concreto a un modelo de difusion de solo 62 millones de parametros, compatible con variantes Regular y Turbo del modelo base y con tres codificadores de texto distintos (Prism 60M, Prism 140M y T5Gemma 2B). El repo ocupa 0,1 GB y los pesos se distribuyen en safetensors, con licencia Apache 2.0. El modelo no dispone de datos de idiomas ni de benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion de pixel art; rank y alpha 16 en capas de atencion y MLP |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 62M de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image) |
| Tipos de cuantizacion | Pesos publicados en fp32 y bf16 |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`ciri.safetensors` en fp32 y `ciri.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador sigue la tecnica LoRA con rango y alpha 16 aplicada a las capas de atencion y MLP del modelo base Solstice 62M. El repo contiene dos ficheros de pesos: `ciri.safetensors` en fp32 y `ciri.bf16.safetensors` en bf16 (la mitad de tamano). Segun la model card, el adaptador funciona tanto con la variante Regular (normal) como con la Turbo del modelo base, asi como con los codificadores de texto Prism 60M, Prism 140M y T5Gemma 2B.

El entrenamiento de la version 1.0 (identificador d62-1224) uso sprites sinteticos generados con Krea 2, tanto de cuerpo completo como retratos, reservando aproximadamente un octavo del conjunto para validacion. Se empleo preservacion de conocimiento previo al 50% (sprites ordinarios generados por el modelo base sin el nombre del personaje), AdamW con learning rate 2e-4 (100 pasos de warmup y luego constante), batch 16 y mirroring activado. Cada pie de imagen de entrenamiento se codifico con uno de tres codificadores de texto elegidos al azar: T5Gemma 2B para la mitad de las filas, Prism 60M para un cuarto y Prism 140M para un cuarto. El entrenamiento alcanzo el paso 5.000 de 5.000 y se publico con el rango completo entrenado.

## Capacidades

- Generacion de sprites de pixel art 32×32 de cuerpo completo y retratos del personaje Ciri, con seis aturaciones distintas (armadura de cuero oscuro, capa de invierno con ribete de piel, vestido esmeralda, vestido negro con hombros descubiertos, top marfil y blusa crema).
- Control de proporciones: etiquetas `game proportions` (cabeza mas grande y cuerpo mas corto) y `film proportions` (figura mas alta), utiles para sprites de videojuego frente a retratos.
- Vistas del personaje: frontal, trasera, de perfil y retrato de tres cuartos, con control de direccion de la vista.
- Compatibilidad con multiples codificadores de texto (Prism 60M, Prism 140M, T5Gemma 2B) y con las variantes Regular y Turbo del modelo base.
- Integracion con el nodo LoRA de Pixel Art Nodes para ComfyUI y con el script `generate.py` del modelo base.
- Preservacion de rasgos en distintos seeds: el cabello blanco, las correas marrones y el vestido esmeralda se mantienen entre semillas.
- No dispone de capacidades de tool calling, agentes, vision, audio ni texto generativo: es exclusivamente text-to-image.

## Casos de uso

- Produccion de sprites para videojuegos indie: el adaptador permite generar al personaje en 32×32 con vistas frontal, trasera y de perfil y con proporciones de videojuego (`game proportions`), listo para integrar en hojas de sprites mediante seeds reproducibles y los ficheros de prompts de referencia.
- Generacion de retratos para dialogue boxes o avatares: encadenar el prompt de retrato a tres cuartos con el de cuerpo completo de la misma aturacion produce coherencia de vestuario entre sprite y retrato, util para RPG con sistema de conversacion.
- Ilustracion de aturaciones alternativas en un pipeline de personajes: las seis aturaciones documentadas (armadura, capa de invierno, vestido esmeralda, etc.) permiten generar variantes de un mismo personaje sin reentrenar, cambiando solo la descripcion textual.
- Prototipado rapido de direccion de arte: al entrenar sobre un modelo base de solo 62M de parametros, la inferencia es ligera y permite iterar sobre paletas y vestuario en minutos antes de comprometerse a un diseño final.
- Integracion en ComfyUI mediante Pixel Art Nodes: los ficheros `ciri.safetensors` y `ciri.bf16.safetensors` se cargan directamente en el nodo LoRA, permitiendo construir grafos de generacion por lotes con distintos seeds y aturaciones.
- Investigacion sobre adaptadores de bajo rango: el repo publica configuracion de entrenamiento (`train-config.json`), prompts y comparativas con el modelo base, siendo util para estudiar transferencia de personajes con rango 16 y preservacion de conocimiento previo al 50%.
- Pruebas de coherencia entre codificadores de texto: el mismo LoRA se puede evaluar con Prism 60M, Prism 140M y T5Gemma 2B, lo que permite comparar la calidad de la condicion textual en un caso real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye imagenes comparativas cualitativas (showcase, base-model y untriggered) con prompts y seeds concretos, pero no cifras de FID, CLIP score ni metricas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Dado que el modelo base tiene 62M de parametros y el adaptador LoRA es de rango 16, la huella deberia ser muy reducida y compatible con GPU consumer; se recomienda consultar la ficha del modelo base para cifras exactas.
- GPU recomendadas: no especificadas en la informacion disponible. El modelo base es lo bastante pequeno para ejecutarse en GPUs consumer (RTX 4090 y gama inferior), segun el tamano de 62M de parametros.
- Opciones de despliegue: script `generate.py` del modelo base (con soporte de `--lora` y `--text-encoder`), nodo LoRA de Pixel Art Nodes para ComfyUI. No se mencionan vLLM, llama.cpp ni Ollama, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles. La model card menciona que la variante Turbo con 20 pasos y codificador Prism 60M es la configuracion por defecto y mas rapida, frente a Regular con T5Gemma 2B que es mas lento.
- Almacenamiento: el repo del adaptador ocupa 0,1 GB; el modelo base debe descargarse por separado y T5Gemma 2B es una descarga con gating.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria en el catalogo de ThalisAI ni referencias a otros LoRA de pixel art para comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El adaptador esta entrenado para un personaje concreto (Ciri de The Witcher); la calidad fuera de ese dominio depende del modelo base y de la preservacion de conocimiento previo al 50%, que puede filtrar rasgos del personaje en prompts no relacionados (la model card muestra que la blusa crema se transforma en Ciri, incluso con el cabello blanco).
- El pelo blanco marca correctamente al personaje, pero la cicatriz solo se aprecia en retratos y es demasiado pequena en sprites de cuerpo completo.
- En el vestido esmeralda el cabello puede adquirir una tonalidad verdosa, segun advierte la model card.
- Resolucion fija 32×32: no apto para generacion de mayor resolucion sin modelos complementarios.
- La calidad del resultado depende del codificador de texto; T5Gemma 2B es gated y mas lento, mientras que el por defecto (Prism 60M con Turbo 20 pasos) es una aproximacion de menor fidelidad.
- La licencia Apache 2.0 permite uso comercial, pero el personaje Ciri esta asociado a una franquicia de terceros; el uso del personaje puede estar sujeto a restricciones ajenas a la licencia del adaptador.
- El modelo no tiene benchmarks numericos publicados, por lo que la evaluacion debe hacerse de forma cualitativa con los prompts de referencia.
- Riesgo de alucinacion visual: como todo modelo text-to-image, puede generar detalles de vestuario o anatomia incorrectos; se recomienda revision manual antes de publicar.
- No disponible informacion sobre sesgos demograficos o de idioma.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-ciri-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=ciri
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
