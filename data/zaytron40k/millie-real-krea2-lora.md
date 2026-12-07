# Zaytron40k/millie-real-krea2-lora

## Resumen

millie-real-krea2-lora es un LoRA de personaje (character LoRA) para el modelo de generacion de imagenes Krea 2, desarrollado por el usuario Zaytron40k. El adaptador se entrena sobre Krea-2-Raw, un modelo de difusion de tipo DiT (Diffusion Transformer) de 12.000 millones de parametros, y esta pensado para usarse en inferencia sobre la variante Krea 2 Turbo. Su proposito es fijar la identidad visual de un personaje concreto (denominado Millie) mediante una palabra de activacion, de modo que el modelo base genere imagenes coherentes de ese personaje en distintas poses, emociones y vestimentas.

El LoRA se entrena con Musubi Tuner usando el modulo `networks.lora_krea2`, con rango y alpha de 24, optimizador adamw8bit y precision bf16. La palabra de activacion es `m7llie woman` y debe anteponerse al prompt. Segun la model card, el entrenamiento esta en curso en el momento de publicacion, y el repositorio ocupa 1,8 GB, lo que es coherente con un adaptador de rango moderado sobre un modelo base de gran tamano.

La relevancia de esta ficha es limitada pero concreta: se trata de un adaptador de nicho, sin descargas ni likes, cuya utilidad depende por completo del modelo base Krea 2 y de la calidad del dataset de personaje. No es un modelo fundacional ni compite en benchmarks generales; es una pieza de personalizacion para pipelines de text-to-image.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre DiT (Diffusion Transformer) de Krea-2-Raw |
| Parametros totales | no disponible (el modelo base tiene 12B; el LoRA, rango 24) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en bf16 durante entrenamiento) |
| Idiomas soportados | no disponible (prompts en lenguaje natural; la model card usa ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 1,8 GB; el base usa `raw.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 24 y alpha 24 aplicado sobre Krea-2-Raw, un modelo de difusion con arquitectura transformer (DiT) de 12.000 millones de parametros. El entrenamiento se realizo con Musubi Tuner y el modulo especifico `networks.lora_krea2`, con optimizador adamw8bit, learning rate 1e-4, precision bf16 y atencion SDPA. El muestreo de timesteps usa `krea2_shift` con `weighting_scheme none`, propio del entrenamiento de modelos de flow matching.

El dataset de la version 1 consta de 50 fotogramas seleccionados al azar entre los fotogramas aprobados de los conjuntos de revision de MillieRealistic, generados con renders de dos pasadas de seedream-v5.5 a partir de referencias de cara y cuerpo del personaje, a 1 megapixel. Las leyendas son en prosa natural: la emocion se toma del prompt del render y el resto de la imagen, incluyendo ropa y joyeria (salvo pendientes y gafas, que quedan integrados en el personaje). Se uso batch 1, buckets de 1024 y `num_repeats 2`. El plan de entrenamiento es de 12 epocas (1200 pasos), con guardado cada 2 epocas y semilla 42. La model card indica que se ejecuto sin `--gradient_checkpointing` y con `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`. Las perdidas medias por checkpoint son casi planas (entre 0,051 y 0,0603), lo que el autor atribuye al comportamiento del flow matching y recomienda elegir el checkpoint por inspeccion visual.

## Capacidades

- Generacion de imagenes text-to-image de un personaje concreto mediante la palabra de activacion `m7llie woman`.
- Control de identidad facial y corporal del personaje a partir de las referencias usadas en el dataset.
- Variacion de emociones, ropa y joyeria mediante descripciones en prosa natural en el prompt.
- Composicion con otros LoRA: la model card recomienda apilarlo sobre un LoRA de estilo de la casa.
- Inferencia prevista sobre Krea 2 Turbo, aunque el entrenamiento se hizo sobre Krea-2-Raw.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de texto; es exclusivamente un adaptador de generacion de imagen.
- Capacidades multilingues: no documentadas; los prompts de entrenamiento estan en ingles.

## Casos de uso

- Ilustracion de personaje consistente: usar `m7llie woman` al inicio del prompt para generar variaciones del mismo personaje en escenas distintas, manteniendo rasgos faciales y corporales gracias al ajuste de identidad del LoRA.
- Creacion de contenido narrativo seriado: generar paneles o ilustraciones de un mismo personaje para comics, storyboards o ficcion visual, donde la coherencia entre imagenes es critica.
- Prototipado de moda o vestuario sobre un personaje fijo: describir prendas y joyeria en el prompt para explorar combinaciones sin perder la identidad del sujeto.
- Pruebas de pipelines de generacion con Krea 2 Turbo: validar la integracion de LoRA de personaje con el sampler Turbo y medir estabilidad visual entre checkpoints.
- Generacion de avatares o retratos de perfil: producir imagenes del personaje con emociones controladas mediante descripciones de expresion en el prompt.
- Experimentacion con apilado de LoRA: combinar este adaptador de personaje con un LoRA de estilo para estudiar como interactuan ambos en la estetica final.
- Investigacion sobre entrenamiento de LoRA en DiT de gran tamano: el repo documenta hiperparametros, dataset y curva de perdida, lo que sirve como referencia reproducible para otros adaptadores sobre Krea 2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye la perdida media por checkpoint (avr_loss entre 0,051 y 0,0603), que el propio autor califica de poco informativa para flow matching.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Depende del modelo base Krea-2-Raw (12B) y de la variante Turbo; un DiT de 12B en bf16 requiere del orden de decenas de GB, aunque no se confirma en la ficha.
- GPU recomendadas: no disponible. El entrenamiento se hizo en bf16 con SDPA y sin gradient checkpointing, lo que sugiere GPU de datacenter (A100/H100) o consumer de gama alta con suficiente VRAM; no se especifica el modelo.
- Compatibilidad con GPU consumer: no confirmada; el repo del LoRA pesa 1,8 GB, pero el modelo base es el que determina el requisito real de VRAM.
- Opciones de despliegue: Musubi Tuner para entrenamiento e inferencia segun la model card; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de imagen en este formato).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros base | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| millie-real-krea2-lora | LoRA de personaje sobre DiT | 12B (Krea-2-Raw) | no aplica | no disponible | Hugging Face, 0 descargas |
| LoRA de personaje sobre Flux | LoRA sobre DiT | variable (Flux.1) | no aplica | depende del base | amplia comunidad |
| LoRA de personaje sobre SDXL | LoRA sobre UNet | 2,6B | no aplica | depende del base | amplia comunidad |

No se dispone de datos de rendimiento comparables para este adaptador concreto; la comparativa se limita a categoria y disponibilidad.

## Limitaciones y advertencias

- Entrenamiento en curso: la model card indica explicitamente "training in progress", por lo que la calidad del adaptador puede cambiar y los checkpoints no son definitivos.
- Dataset pequeno y sintetico: 50 fotogramas derivados de renders de seedream-v5.5, no de fotografias reales, lo que puede introducir artefactos o un sesgo estetico hacia ese generador.
- Perdida poco informativa: el autor advierte que avr_loss es casi plano y que el checkpoint debe elegirse visualmente, lo que complica la reproducibilidad.
- Dependencia total del modelo base: sin Krea-2-Raw/Turbo el LoRA no es utilizable; cualquier restriccion del base afecta al adaptador.
- Licencia no disponible: no se puede confirmar el uso comercial del adaptador ni del modelo base; verificar antes de produccion.
- Idiomas no documentados: los prompts de entrenamiento estan en ingles; el comportamiento con prompts en castellano no esta validado.
- Riesgo de sobreajuste al personaje: con 50 imagenes y 1200 pasos, puede reproducir poses o encuadres del dataset y reducir la diversidad.
- Sin datos de benchmarks ni de sesgos: no hay evaluacion cuantitativa de fidelidad de identidad ni de diversidad demografica.
- Cero descargas y cero likes: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zaytron40k/millie-real-krea2-lora
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Musubi Tuner (herramienta de entrenamiento citada): no disponible en la informacion proporcionada.
