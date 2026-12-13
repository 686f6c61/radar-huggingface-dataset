# sathwikreddy0400/SPIRO-Gemma-4-12B

## Resumen

SPIRO-Gemma-4-12B es un adaptador LoRA sobre el modelo vision-lenguaje `google/gemma-4-12B-it`, desarrollado por Sathwik Reddy y colaboradores. El adaptador se entrena con SPIRO (Probe-Guided Reinforcement Learning for Vision-Language Models), un método de aprendizaje por refuerzo diseñado para reducir las alucinaciones en descripciones detalladas de imágenes. La relevancia del trabajo radica en que la señal de recompensa del RL proviene exclusivamente de pequeñas sondas (probes) entrenadas sobre los estados ocultos del modelo base congelado, sin emplear un modelo juez, un detector de objetos ni anotaciones de referencia durante el proceso de RL.

El adaptador modifica únicamente las proyecciones query, key, value y output del modelo de lenguaje mediante LoRA de rango 16 y alpha 32; el codificador visual permanece intacto. El repositorio incluye además el checkpoint de recompensa (`reward_probe.pt`) con las sondas de afirmación, objeto y alucinación, junto con su calibración y los parámetros de recompensa.

El modelo está pensado para tareas de image-text-to-text en inglés, concretamente para generar descripciones de imágenes con menor tasa de objetos y atributos inventados. La licencia declarada es apache-2.0, aunque el uso queda sujeto a la licencia Gemma 4 por ser un derivado del modelo base de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer vision-lenguaje (Gemma 4 12B instruct) |
| Parametros totales | 12B en el modelo base; el adaptador LoRA es de rango 16 sobre las proyecciones q, k, v y o |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el modelo base admite las cuantizaciones habituales) |
| Idiomas soportados | en |
| Licencia | apache-2.0 declarada, sujeta a la licencia Gemma 4 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) y `reward_probe.pt` (checkpoint de sondas) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-12B-it`, un transformer vision-lenguaje, mediante PEFT. El LoRA tiene rango 16, alpha 32 y actúa sobre las proyecciones query, key, value y output del modelo de lenguaje; el codificador visual no se modifica. El entrenamiento utiliza GRPO con TRL 0.29 durante 300 pasos, con 4 imágenes por paso y 8 captions muestreados por imagen (temperatura 1.0, top-p 0.95), un presupuesto de 180 tokens por completion, learning rate de 2e-5 y coeficiente KL de 0.04. Cada ejecución ve 1.200 imágenes no etiquetadas de COCO train2014 y se usa la semilla 44.

La innovación principal es la función de recompensa guiada por sondas. Cada caption se divide en tramos de cinco tokens y cada tramo se representa por la media de sus estados ocultos en la capa 36 del modelo base congelado. Tres cabezas MLP se entrenan offline sobre 8.000 captions muestreados del modelo base para 1.000 imágenes de COCO train2014: una sonda de afirmación (si el tramo nombra por primera vez una categoría de objeto COCO), una sonda de objeto (si ese objeto está ausente en la imagen, con etiquetas de las anotaciones COCO) y una sonda de alucinación (si un juez GPT-5.1 marcó el tramo como alucinado). La recompensa combina estas señales con los parámetros tau=0.2, theta=0.4, lambda=0.1 y tau_r=0.25, y cada caption se compara solo con los demás captions muestreados para la misma imagen, todos recortados a la misma longitud.

## Capacidades

- Generación de descripciones detalladas de imágenes en inglés con menor tasa de alucinación que el modelo base.
- Razonamiento visual-lenguaje heredado de Gemma 4 12B instruct.
- Procesamiento de entradas image-text-to-text mediante `AutoModelForImageTextToText` y `AutoProcessor`.
- Entrenamiento y evaluación con el prompt fijo "Describe this image in detail.".
- No se documenta soporte de tool calling ni de function calling en la información disponible.
- No se documenta soporte de agentes ni de razonamiento multi-paso en la información disponible.
- Capacidad multilingüe limitada al inglés según la model card.
- No se documentan modos especiales (thinking, audio, vídeo) en la información disponible.

## Casos de uso

- Descripción automática de imágenes para accesibilidad: el adaptador genera descripciones detalladas en inglés con menos objetos inventados, lo que reduce el riesgo de transmitir información falsa a usuarios con discapacidad visual.
- Etiquetado y catalogación de imágenes en pipelines de datos: puede usarse para generar captions de imágenes no etiquetadas minimizando la aparición de categorías ausentes, útil en la curación de datasets.
- Moderación y verificación de contenido visual: la reducción de alucinaciones facilita que las descripciones automáticas sean auditables y fiables en flujos de revisión.
- Investigación en reducción de alucinaciones: el repositorio incluye las sondas y el código de recompensa, lo que permite reproducir y extender el método SPIRO en otros modelos vision-lenguaje.
- Generación de metadatos para motores de búsqueda de imágenes: descripciones más fieles al contenido mejoran la relevancia de los índices sin introducir objetos inexistentes.
- Evaluación comparativa de modelos VLM: sirve como referencia de adaptador LoRA entrenado con RL guiado por sondas para medir la tasa de alucinación frente al modelo base.
- Prototipado en investigación académica: al ser un adaptador ligero sobre un modelo de 12B, permite experimentar con ajuste fino eficiente en entornos con recursos limitados de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper de SPIRO para la evaluación y sus limitaciones, pero no incluye cifras concretas en el repositorio.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB; el modelo base Gemma 4 12B requiere cargarse en bfloat16, lo que implica aproximadamente 24 GB de VRAM solo para los pesos, más memoria para activaciones y caché KV.
- GPU recomendadas: A100 40 GB, H100 80 GB o GPUs con al menos 24-48 GB de VRAM para inferencia en bfloat16.
- En GPUs de consumo: posible en RTX 4090 (24 GB) con cuantización del modelo base, aunque la información disponible no detalla cuantizaciones validadas para este adaptador.
- Opciones de despliegue: `transformers` (versión probada 5.20.2) junto con `peft` 0.18.1; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SPIRO-Gemma-4-12B | 12B (base) + LoRA r16 | no disponible | Reducción de alucinación en captioning mediante RL con sondas | apache-2.0 sujeta a Gemma 4 | Hugging Face, 32 descargas |
| google/gemma-4-12B-it | 12B | no disponible | Modelo vision-lenguaje instruct generalista | Licencia Gemma 4 | Hugging Face (modelo base) |
| Alternativas de captioning con reducción de alucinación | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El adaptador reduce las alucinaciones en descripciones detalladas de imágenes, pero no las elimina por completo.
- Entrenado y evaluado únicamente en inglés y para la tarea de descripción de imágenes.
- El prompt de entrenamiento y evaluación es fijo ("Describe this image in detail."); su comportamiento con otros prompts no está documentado.
- El uso comercial está sujeto a la licencia Gemma 4, a pesar de que la model card declare apache-2.0.
- Riesgo de sesgos heredados de Gemma 4 y de los datos COCO utilizados en el entrenamiento de las sondas.
- Las sondas se entrenaron con etiquetas de COCO y juicios de un modelo GPT-5.1, lo que puede introducir sesgos específicos del dominio COCO.
- No se documentan garantías de robustez fuera de las 1.200 imágenes de COCO train2014 vistas durante el entrenamiento.
- El repositorio tiene un número muy bajo de descargas (32) y ningún like, lo que limita la evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sathwikreddy0400/SPIRO-Gemma-4-12B
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Código de SPIRO: https://github.com/vishnusathwikreddy/SPIRO
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Paper (referencia en la model card): Reddy, Sathwik et al., "Probe-Guided Reinforcement Learning for Vision-Language Models", arXiv preprint, 2026 (sin enlace directo disponible)
