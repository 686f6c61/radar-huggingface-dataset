# Zaytron40k/lisa-real-krea2-lora

## Resumen

lisa-real-krea2-lora es un LoRA de personaje (character LoRA) entrenado sobre el modelo de difusion Krea 2 RAW, un transformer de difusion (DiT) de 12.000 millones de parametros orientado a generacion texto-a-imagen. Lo desarrolla el usuario Zaytron40k y su proposito es fijar la identidad visual de un personaje concreto, activado mediante el token de disparo `l7sa woman`, para su uso en inferencia sobre Krea 2 Turbo.

El adaptador se entrena sobre los pesos RAW del modelo base y se recomienda aplicarlo en la variante Turbo en produccion, apilado sobre el LoRA de estilo "house style". El entrenamiento se realizo con Musubi Tuner mediante el modulo `networks.lora_krea2`, con rango y alpha de 24, optimizador adamw8bit y precision bf16. Se trata de un artefacto muy especifico y de nicho: un adaptador de personaje, no un modelo fundacional.

La relevancia es acotada: el repositorio tiene 0 descargas y 1 like en el momento de la consulta, y no se publican datos de benchmarks ni de licencia. Su interes practico esta en servir como ejemplo reproducible de un pipeline de entrenamiento LoRA para DiT de imagen con Musubi Tuner (muestreo de timesteps krea2_shift, buckets de 1024, captions en prosa natural) y en el uso concreto del personaje para generacion de imagenes consistentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre DiT (Krea 2 RAW, 12B parametros) |
| Parametros totales | no disponible (LoRA de rango 24; el modelo base tiene 12B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen) |
| Tipos de cuantizacion | no disponible; entrenado en bf16 |
| Idiomas soportados | no disponibles (prompts en lenguaje natural; captions en prosa natural) |
| Licencia | no disponible |
| Formato de pesos | no disponible explicitamente; repo de 2,1 GB (pesos LoRA; el base usa `raw.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 24 y alpha 24 aplicado sobre Krea 2 RAW, un transformer de difusion de 12.000 millones de parametros. El entrenamiento se llevo a cabo con Musubi Tuner usando el modulo `networks.lora_krea2`, optimizador adamw8bit con learning rate 1e-4, precision bf16 y atencion SDPA. El muestreo de timesteps emplea el esquema `krea2_shift` con `weighting_scheme` en `none`.

El dataset v1 consta de 50 fotogramas seleccionados al azar entre los fotogramas aprobados del conjunto de revision LisaRealistic_s8 (renders de dos pasadas con seedream-v5.5 usando referencias de cara y cuerpo), a 1 megapixel. Las captions estan en prosa natural: la emocion se toma del prompt del render y el resto de la imagen; se describen ropa, joyeria (excepto pendientes y gafas, que estan "baked" en el personaje) y cualquier transparencia de tejido. Se uso batch 1, buckets de 1024 y `num_repeats` 2. El schedule fue de 12 epocas (1200 pasos), guardando cada 2 epocas, con semilla 42. La ejecucion economica se hizo sin `--gradient_checkpointing` y con `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`.

## Capacidades

- Generacion texto-a-imagen condicionada a un personaje concreto mediante el token `l7sa woman`.
- Mantenimiento de identidad facial y corporal consistente entre generaciones, al estar entrenado con referencias de cara y cuerpo.
- Control de atributos de vestuario, joyeria y transparencias de tejido mediante captions en prosa natural.
- Transferencia de emociones descritas en el prompt al personaje.
- Compatibilidad con apilado de LoRAs (se recomienda combinarlo con el LoRA de estilo "house style").
- Inferencia prevista sobre Krea 2 Turbo (entrenado sobre Krea 2 RAW).
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades de audio o video.

## Casos de uso

- Generacion de retratos consistentes de personaje: usar `l7sa woman` al inicio del prompt para producir variaciones de la misma identidad en distintas poses y escenas, gracias al entrenamiento con referencias de cara y cuerpo.
- Ilustracion de ficcion seriada: mantener la apariencia del personaje entre capitulos o escenas generando un lote de imagenes con el mismo token de disparo y variando solo el contexto del prompt.
- Prototipado de vestuario y estilismo: describir ropa, joyeria y transparencias en el prompt para explorar combinaciones sobre una identidad fija, util en preproduccion de moda o narrativa visual.
- Creacion de avatares y material de marca personal: generar un set coherente de imagenes del personaje para perfiles, portadas o material promocional.
- Integracion en pipelines de generacion por lotes: el adaptador puede cargarse junto al base Krea 2 Turbo y el LoRA de estilo en herramientas compatibles con LoRAs de DiT para producir imagenes a escala.
- Base reproducible para entrenamiento de LoRAs de personaje: el repositorio documenta hiperparametros, dataset, captions y schedule, sirviendo como referencia para entrenar adaptadores similares con Musubi Tuner.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta la loss media por checkpoint:

| Checkpoint | Epoca | avr_loss |
|---|---|---|
| -000002 | 2 | 0.0573 |
| -000004 | 4 | 0.0572 |
| -000006 | 6 | 0.0527 |
| -000008 | 8 | 0.0483 |
| -000010 | 10 | 0.0544 |
| final | 12 | 0.0507 |

El autor advierte que `avr_loss` es una media movil y permanece practicamente plana en flow-matching, por lo que la seleccion del checkpoint debe hacerse visualmente.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El adaptador LoRA ocupa 2,1 GB en el repositorio; la inferencia requiere cargar ademas el modelo base Krea 2 (12B parametros en DiT), cuyo consumo depende de la precision y del backend.
- GPU recomendadas: no disponibles en la informacion proporcionada. El entrenamiento se realizo en bf16 con SDPA y sin gradient checkpointing, lo que sugiere el uso de una GPU con suficiente VRAM para un DiT de 12B en bf16.
- Cabe en GPU de consumo: no disponible; depende del modelo base y del backend de inferencia.
- Opciones de despliegue: el adaptador se entrena con Musubi Tuner; no se documentan backends de inferencia concretos (vLLM, llama.cpp, Ollama, TGI no aplican a un modelo de difusion de imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (LoRAs de personaje sobre Krea 2) ni datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el dataset procede de renders sinteticos de un unico personaje, lo que puede limitar la diversidad de la identidad generada.
- Riesgo de alucinacion: no aplica en el sentido de texto, pero el modelo puede generar atributos no deseados del personaje o inconsistencias si el prompt no respeta el token de disparo.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; las captions de entrenamiento estan en prosa natural, presumiblemente en ingles, sin confirmacion.
- Restricciones de licencia: la licencia no esta disponible, por lo que no puede confirmarse el uso comercial del adaptador ni del modelo base Krea 2 RAW.
- La seleccion del checkpoint debe hacerse visualmente, ya que la loss es practicamente plana y no discrimina calidad.
- El adaptador esta pensado para inferencia sobre Krea 2 Turbo, no sobre el base RAW con el que fue entrenado; usarlo sobre RAW puede dar resultados distintos.
- El token de disparo `l7sa woman` debe anteponerse al prompt; su omision reduce la fidelidad al personaje.
- Repositorio con 0 descargas y 1 like: no hay validacion comunitaria ni evidencia de calidad mas alla de la model card.
- Uso responsable: al tratarse de un personaje con identidad facial y corporal derivada de referencias, conviene verificar que no reproduzca la imagen de una persona real sin consentimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Zaytron40k/lisa-real-krea2-lora
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Musubi Tuner (herramienta de entrenamiento): no disponible en la informacion proporcionada.
