# Zaytron40k/fahira-real-krea2-lora

## Resumen

fahira-real-krea2-lora es un LoRA de personaje (character LoRA) para el modelo de generación de imágenes Krea 2, desarrollado por el usuario Zaytron40k. Su función es fijar la identidad visual de un personaje concreto, activado mediante la cadena de disparo `f7hira woman`, sobre el modelo base krea/Krea-2-Raw, un transformer de difusión (DiT) de 12.000 millones de parámetros. El adaptador se entrenó con Musubi Tuner y está pensado para inferencia sobre Krea 2 Turbo, apilado sobre un LoRA de estilo (house style).

El interés de esta ficha es acotado: se trata de un adaptador de nicho, sin descargas ni valoraciones en el momento de la consulta, orientado a quien ya trabaja con la familia Krea 2 y necesita reproducir un personaje de forma consistente. No es un modelo autónomo, sino un complemento que depende enteramente del modelo base para generar imagen.

El repositorio ocupa 2,1 GB y contiene los pesos del LoRA en formato safetensors. La información pública disponible es escasa: no hay licencia declarada, no se especifican idiomas y no se han publicado benchmarks. La model card documenta con detalle el proceso de entrenamiento (dataset, hiperparámetros, pérdida por checkpoint), lo que permite evaluar la reproducibilidad del adaptador aunque no su calidad objetiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre un DiT (transformer de difusión) de Krea 2; el adaptador usa la red `networks.lora_krea2` de Musubi Tuner |
| Parametros totales | No disponible para el LoRA; el modelo base Krea-2-Raw tiene 12B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image) |
| Tipos de cuantizacion | No disponible; entrenado en bf16, el adaptador se distribuye en safetensors |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (repo de 2,1 GB) |
| Rango / alpha del LoRA | rank 24 / alpha 24 |
| Modelo base | krea/Krea-2-Raw (`raw.safetensors`) |
| Trigger | `f7hira woman` |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 24 y alpha 24 aplicado sobre Krea-2-Raw, un transformer de difusión de 12B parámetros. El entrenamiento se realizó con Musubi Tuner mediante el módulo `networks.lora_krea2`, en precisión bf16 con atención SDPA, optimizador adamw8bit y tasa de aprendizaje 1e-4. El muestreo de timesteps usó `krea2_shift` con `weighting_scheme` desactivado (none). Se ejecutó sin `--gradient_checkpointing` y con `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` para reducir el consumo de memoria.

El dataset v1 consta de 50 fotogramas seleccionados al azar entre los aprobados de los conjuntos de revisión de FahiraRealistic, correspondientes a renders de dos pasadas con seedream-v5.5 usando referencias de cara y cuerpo del personaje, a 1 megapíxel. Las leyendas se redactaron en prosa natural: la emoción se tomó del prompt del render y el resto se describió a partir de la imagen, incluyendo ropa y joyería (excepto pendientes y gafas, que quedaron "horneados" en el personaje). Se usaron buckets de 1024, `num_repeats` 2 y batch 1. El plan fue de 12 épocas (1200 pasos) con guardado cada 2 épocas y semilla 42. La pérdida media (`avr_loss`) se mantuvo prácticamente plana (entre 0,0491 y 0,058), algo esperable en flow-matching, por lo que el autor recomienda elegir el checkpoint por inspección visual y no por la métrica.

## Capacidades

- Generación de imágenes text-to-image condicionada por el modelo base Krea 2, con fijación de la identidad del personaje mediante el trigger `f7hira woman`.
- Reproducción consistente de un personaje concreto (cara y cuerpo) a través de distintos prompts y escenas, gracias al entrenamiento sobre referencias del mismo sujeto.
- Control de atributos secundarios (ropa, joyería) mediante leyendas en prosa natural, lo que permite variar vestuario sin perder la identidad.
- Compatibilidad con apilado de LoRAs: el autor recomienda combinarlo con un LoRA de estilo (house style) sobre Krea 2 Turbo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de audio o vídeo: es exclusivamente un adaptador de imagen.
- Capacidades multilingües: no disponibles; depende de la tokenización de texto del modelo base.

## Casos de uso

- Producción de ilustración de personaje consistente: usar `f7hira woman` junto con descripciones de escena para generar un mismo personaje en múltiples encuadres, útil en cómic, storyboard o narrativa visual serializada.
- Prototipado de personajes para videojuego o animación: generar hojas de personaje (turnarounds, expresiones) manteniendo rasgos faciales y corporales estables entre iteraciones.
- Contenido para redes sociales o marca personal: crear imágenes de un personaje ficticio con vestuario variable (el LoRA captura ropa y joyería en las leyendas) sin reentrenar.
- Pruebas de concepto de estilo combinado: apilar este LoRA de personaje sobre un LoRA de estilo sobre Krea 2 Turbo para explorar variaciones estéticas manteniendo la identidad.
- Investigación sobre LoRAs de personaje: el repositorio documenta hiperparámetros, dataset y curva de pérdida, lo que lo hace útil como referencia reproducible para estudiar el efecto de rango, épocas y sampling de timesteps en flow-matching.
- Generación de material de referencia para pipelines de img2img o controlnet: producir imágenes base del personaje que luego se refinan con otras herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta la pérdida media por checkpoint (avr_loss entre 0,0491 y 0,058), que el propio autor advierte que es poco informativa en flow-matching y que debe interpretarse mediante inspección visual.

## Requisitos de hardware

- El LoRA en sí ocupa 2,1 GB en disco, pero la inferencia requiere cargar el modelo base Krea-2-Raw (12B) o Krea 2 Turbo, cuyo consumo de VRAM no se detalla en la información disponible.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del base (12B en bf16), se necesitan GPUs de gama alta (A100, H100 o similares) o cuantización agresiva para GPUs de consumo.
- Compatibilidad con GPU de consumo: no confirmada; el entrenamiento se hizo sin gradient checkpointing, lo que sugiere un entorno de memoria amplia, pero no se especifica la GPU usada.
- Opciones de despliegue: Musubi Tuner para entrenamiento e inferencia según la model card; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a difusión en este contexto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada adaptadores de personaje comparables para Krea 2 ni datos de rendimiento que permitan una comparación rigurosa con otros LoRAs de la misma categoría.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial del adaptador; además, el uso queda sujeto a la licencia del modelo base krea/Krea-2-Raw, que debe verificarse por separado.
- Dataset muy pequeño (50 imágenes) y generado sintéticamente con seedream-v5.5: el LoRA puede heredar sesgos y artefactos del generador usado para crear las referencias.
- Riesgo de sobreajuste al personaje y a las condiciones de las imágenes de entrenamiento (1 MP, buckets de 1024); la generalización a otros encuadres o resoluciones no está validada.
- La pérdida plana impide seleccionar el mejor checkpoint de forma objetiva; la calidad depende de inspección visual y puede variar entre checkpoints.
- Sin descargas ni valoraciones: no hay evidencia de uso en producción ni validación por parte de la comunidad.
- Dependencia total del modelo base: no funciona de forma autónoma y requiere Krea 2 (Turbo para inferencia, según el autor).
- Idiomas no especificados: el comportamiento con prompts en castellano u otros idiomas no está documentado.
- Posible rigidez en atributos "horneados" (pendientes y gafas) que el LoRA no permite variar mediante prompt.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Zaytron40k/fahira-real-krea2-lora
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Musubi Tuner (herramienta de entrenamiento citada): no se proporciona enlace en la información disponible.
