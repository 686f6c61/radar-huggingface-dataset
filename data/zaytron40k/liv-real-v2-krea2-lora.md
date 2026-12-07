# Zaytron40k/liv-real-v2-krea2-lora

## Resumen

liv-real-v2-krea2-lora es un LoRA de personaje para el modelo de generación de imágenes Krea 2, desarrollado por el usuario Zaytron40k. Se trata de un adaptador de bajo rango entrenado sobre el checkpoint RAW de Krea 2 (un transformer de difusión de 12B parámetros) y pensado para su uso en inferencia sobre la variante Turbo del mismo modelo. Su función es fijar la identidad visual de un personaje concreto, activado mediante la cadena de disparo `l1v woman`, que se antepone al prompt de generación.

El adaptador se entrenó con Musubi Tuner usando la implementación `networks.lora_krea2`, con rango 24 y alpha 24, sobre un conjunto de 50 fotogramas de 1 megapíxel seleccionados de renders aprobados de la serie LivRealistic. El estado del proyecto es "entrenamiento en progreso": solo se han publicado dos checkpoints intermedios (épocas 2 y 4 de un total de 12), por lo que no debe considerarse una versión final.

Es relevante ahora como ejemplo de flujo de trabajo de ajuste fino ligero sobre modelos de difusión de gran tamaño: un LoRA de 0,7 GB permite personalizar un modelo base de 12B sin reentrenar ni redistribuir los pesos completos. No obstante, su utilidad práctica es limitada fuera del ecosistema Krea 2 y su licencia no está declarada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer de difusión (DiT) Krea 2; adaptador de bajo rango (rank 24) |
| Parámetros totales | No disponible (el modelo base es de 12B; el adaptador LoRA no declara recuento) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image; no aplica ventana de contexto de texto) |
| Tipos de cuantización | No disponible; entrenado en bf16, SDPA |
| Idiomas soportados | No disponible (los prompts de entrenamiento están en inglés, en prosa natural) |
| Licencia | No disponible |
| Formato de pesos | safetensors (repo de 0,7 GB; el modelo base referencia `raw.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Krea 2, un transformer de difusión (DiT) de 12B parámetros. El LoRA tiene rango y dimensión 24 con alpha 24, y se entrenó con Musubi Tuner mediante la red `networks.lora_krea2`. La optimización usó AdamW de 8 bits con learning rate 1e-4, precisión bf16 y atención SDPA. El muestreo de timesteps emplea `krea2_shift` con `weighting_scheme none`.

El dataset de la versión 1 consta de 50 fotogramas de 1 MP escogidos al azar entre los fotogramas aprobados de los conjuntos de revisión de LivRealistic, generados con renders de dos pasadas (seedream-v5.5) a partir de referencias de cara y cuerpo del personaje. Las leyendas se redactaron en prosa natural: la emoción se tomó del prompt del render y el resto de la imagen; se describen ropa y joyería (excepto pendientes y gafas, que quedaron integrados en el modelo). El entrenamiento usó batch 1, buckets de 1024, `num_repeats` 2, semilla 42 y una programación de 12 épocas (1200 pasos) con guardado cada 2 épocas. Se ejecutó sin `--gradient_checkpointing` y con `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`.

## Capacidades

- Generación de imágenes de personaje condicionada por texto, fijando la identidad de un sujeto concreto mediante el trigger `l1v woman`.
- Control de atributos secundarios vía prompt: emoción, ropa y joyería están descritos en las leyendas de entrenamiento y por tanto son modulables.
- Composición con otros LoRA: la model card recomienda apilarlo sobre el LoRA de estilo de la "casa".
- Inferencia prevista sobre Krea 2 Turbo (entrenado sobre Krea 2 RAW), lo que sugiere compatibilidad con el modo de pocos pasos de la variante Turbo.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni multilingüismo.

## Casos de uso

- Creación de personajes consistentes para cómic o narrativa visual: el LoRA mantiene la identidad facial y corporal del sujeto entre viñetas, ya que se entrenó con referencias de cara y cuerpo.
- Previsualización de vestuario y estilismo: al estar la ropa y la joyería descritas en las leyendas, se pueden generar variaciones de atuendo sobre el mismo personaje.
- Ilustración de marca o mascota virtual: permite producir un personaje recurrente para campañas sin reentrenar el modelo base en cada iteración.
- Prototipado de arte conceptual en estudios pequeños: un adaptador de 0,7 GB se puede cargar y descargar rápido sobre el modelo base en máquinas con una sola GPU.
- Generación de retratos expresivos: la emoción se incorporó al entrenamiento desde el prompt del render, por lo que el prompt puede dirigir la expresión del personaje.
- Integración en pipelines de generación por lotes: al ser un LoRA estándar en safetensors, se puede encadenar con otros adaptadores (por ejemplo, el LoRA de estilo recomendado) en flujos automatizados de text-to-image.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta la pérdida media móvil por checkpoint (`avr_loss` 0,0599 en la época 2 y 0,0597 en la época 4) y advierte de que, al tratarse de flow-matching, esa métrica es casi plana y la selección del checkpoint debe hacerse visualmente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del modelo base Krea 2 (12B DiT) y de la precisión de carga. El adaptador en sí ocupa 0,7 GB.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del modelo base se intuye necesidad de GPU de datacenter o de gama alta con suficiente VRAM, pero no hay cifras confirmadas.
- ¿Cabe en GPU de consumo? No confirmado. El entrenamiento se ejecutó sin gradient checkpointing y con `expandable_segments`, lo que sugiere un ajuste de memoria agresivo, pero no se indica la GPU empleada.
- Opciones de despliegue: no se documentan (no se mencionan vLLM, llama.cpp, Ollama ni TGI; son herramientas de texto y no aplican a un modelo de difusión). El ecosistema declarado es Musubi Tuner para entrenamiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros LoRA de personaje para Krea 2 ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Estado "entrenamiento en progreso": solo hay checkpoints de las épocas 2 y 4 de 12; el resultado puede ser inestable o incompleto.
- La licencia no está declarada, lo que impide confirmar si se permite uso comercial del adaptador.
- El modelo base Krea 2 tiene su propia licencia, que condiciona cualquier uso derivado; no se detalla en la información disponible.
- La selección de checkpoint debe hacerse visualmente porque la pérdida es casi plana; no hay una métrica objetiva de calidad.
- Dataset muy pequeño (50 imágenes), lo que aumenta el riesgo de sobreajuste a poses, fondos o iluminación presentes en los renders originales.
- Riesgo de alucinación visual: como todo modelo generativo de imágenes, puede producir anatomía, manos o accesorios incoherentes.
- Idiomas no declarados; las leyendas de entrenamiento están en inglés, por lo que los prompts en otros idiomas pueden funcionar peor.
- Dependencia del trigger exacto `l1v woman`: sin él, el personaje probablemente no se active.
- No hay información sobre sesgos demográficos ni sobre el contenido de los renders de origen.

## Enlaces

- Hugging Face: https://huggingface.co/Zaytron40k/liv-real-v2-krea2-lora
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Musubi Tuner (herramienta de entrenamiento citada): no disponible en la información proporcionada.
