# Zaytron40k/amara-real-krea2-lora

## Resumen

amara-real-krea2-lora es un LoRA de personaje (character LoRA) para el modelo de generación de imágenes Krea 2, desarrollado por el usuario Zaytron40k. Se trata de un adaptador de bajo rango entrenado sobre Krea-2-Raw (un modelo DiT de 12B parámetros) y pensado para inferencia sobre Krea-2-Turbo. Su función es incorporar un personaje concreto, activado mediante la cadena de disparo `4mr7 woman`, en lugar de generar retratos genéricos.

El adaptador se entrenó con Musubi Tuner usando el módulo `networks.lora_krea2`, con rango y alpha de 24, optimizador adamw8bit y precisión bf16. El dataset de la versión 1 consta de 50 fotogramas de 1 MP seleccionados aleatoriamente de conjuntos de revisión de renders de la serie AmaraRealistic, con subtítulos en prosa natural que describen emoción, ropa y joyería. El entrenamiento se completó en 12 épocas (1200 pasos) con semilla 42.

Es relevante para quienes trabajan con pipelines de text-to-image sobre Krea 2 y necesitan consistencia de personaje entre generaciones. El repositorio ocupa 2,1 GB y no presenta descargas ni likes en el momento de la consulta, lo que indica un modelo recién publicado y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre DiT (Krea-2-Raw, 12B parámetros) |
| Parametros totales | no disponible (adaptador LoRA de rango 24; el modelo base tiene 12B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible (entrenado en bf16) |
| Idiomas soportados | no disponible (los prompts de entrenamiento están en inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (según el modelo base `raw.safetensors` y el repo de 2,1 GB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 24 y alpha 24 aplicado sobre Krea-2-Raw, un transformer de difusión (DiT) de 12B parámetros. El entrenamiento se realizó con Musubi Tuner mediante el módulo `networks.lora_krea2`, con optimizador adamw8bit, learning rate 1e-4, precisión bf16 y atención SDPA. El muestreo de timesteps usó `krea2_shift` con `weighting_scheme none`, y se ejecutó sin `--gradient_checkpointing` con `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` para reducir el consumo de memoria.

El dataset v1 se compone de 50 fotogramas de 1 MP extraídos aleatoriamente de los conjuntos de revisión de la serie AmaraRealistic (renders de dos pasadas con referencias de cara y cuerpo). Los subtítulos son prosa natural: la emoción proviene del prompt del render y el resto de la imagen, con ropa y joyería (excepto pendientes y gafas, que están integrados en el personaje) descritos explícitamente. Se usó batch 1, buckets de 1024 y `num_repeats 2`. El entrenamiento cubrió 12 épocas (1200 pasos) con guardado cada 2 épocas y semilla 42. La pérdida media (`avr_loss`) se mantuvo prácticamente plana (0,0524–0,0607), algo esperable en flow-matching, por lo que el autor recomienda elegir el checkpoint por inspección visual.

## Capacidades

- Generación de imágenes text-to-image con un personaje consistente mediante el trigger `4mr7 woman`.
- Control de emoción, ropa y joyería a través de prompts en prosa natural.
- Compatible con apilamiento sobre un LoRA de estilo de la casa (house style LoRA).
- Entrenado para inferencia sobre Krea-2-Turbo, aunque el entrenamiento se hizo sobre Krea-2-Raw.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un adaptador de imagen).
- Capacidades multilingües no documentadas; los subtítulos de entrenamiento están en inglés.

## Casos de uso

- Producción de retratos consistentes de un personaje: usar el trigger `4mr7 woman` junto con descripciones de escena para mantener el mismo rostro y cuerpo en una serie de imágenes.
- Ilustración de narrativa serializada: generar viñetas de un personaje recurrente con variaciones de emoción y vestuario, apoyándose en los subtítulos de prosa natural con los que se entrenó.
- Pruebas de concepto para estudios de personaje: evaluar distintos checkpoints intermedios (cada 2 épocas) para escoger el que mejor preserve la identidad antes de fijar un pipeline.
- Integración en flujos de trabajo con Musubi Tuner: reutilizar la configuración de entrenamiento (rango 24, alpha 24, adamw8bit) como plantilla para otros LoRA de personaje sobre Krea 2.
- Generación de material promocional de bajo coste: apilar el LoRA sobre un estilo de la casa para obtener imágenes coherentes con una marca y un personaje fijo.
- Investigación sobre adaptadores de bajo rango en modelos DiT: comparar el efecto del rango y del esquema de timesteps en la fidelidad del personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base Krea-2-Turbo (12B parámetros) y de la cuantización empleada.
- GPU recomendadas: no disponible; el entrenamiento se hizo en bf16 con SDPA, lo que sugiere GPUs de gama alta, pero el autor no especifica modelo.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: no disponible; el autor menciona Musubi Tuner para entrenamiento e inferencia sobre Krea 2 Turbo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros LoRA de personaje comparables ni métricas que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La licencia no está especificada, por lo que no se puede confirmar el uso comercial; hay que consultar la licencia del modelo base Krea-2-Raw.
- El dataset es reducido (50 imágenes) y proviene de renders sintéticos, lo que puede limitar la variedad de poses, iluminación y expresiones.
- La pérdida es prácticamente plana entre checkpoints; la elección del mejor checkpoint requiere inspección visual y no puede guiarse solo por `avr_loss`.
- El trigger `4mr7 woman` es obligatorio; sin él, el personaje no se activa de forma fiable.
- Pendientes y gafas están integrados en el personaje y no se describen en los subtítulos, lo que puede dificultar eliminarlos en la generación.
- No hay información sobre sesgos, riesgo de alucinación visual ni comportamiento multilingüe.
- Modelo recién publicado, sin descargas ni validación de la comunidad; su robustez en producción no está contrastada.

## Enlaces

- Hugging Face: https://huggingface.co/Zaytron40k/amara-real-krea2-lora
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Musubi Tuner (herramienta de entrenamiento mencionada): no disponible en la información proporcionada.
