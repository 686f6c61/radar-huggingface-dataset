# thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-SFT-Newmix-Small4-lr1e-5-2ep-step242

## Resumen

Safety_Tuning-Ministral3-8B-Reasoning-SFT-Newmix-Small4-lr1e-5-2ep-step242 es un checkpoint intermedio de ajuste supervisado (SFT) sobre el modelo mistralai/Ministral-3-8B-Reasoning-2512. Lo publica el usuario thkim0305-SNU y su objetivo es el entrenamiento en seguridad y razonamiento (safety-reasoning) utilizando trayectorias generadas por un modelo profesor, Mistral-Small-4. Se trata de un checkpoint de investigación, no de un modelo final: corresponde al paso 242 de un total de 968 (iteración 241 de Megatron, época 0,50 de 2), por lo que representa una fase temprana del entrenamiento.

El modelo parte de la arquitectura Mistral 3 multimodal de 8B (Mistral3ForConditionalGeneration), con un total de 8.918.026.240 parámetros según los metadatos del Hub, y hereda la licencia Apache 2.0 del modelo base. El ajuste se realizó con el prompt de sistema de "thinking" propio del modelo base y una longitud máxima de secuencia de 16.000 tokens, empleando el framework slime sobre Megatron.

Su relevancia es acotada: al ser un checkpoint intermedio con cero descargas y sin model card extensa, su interés principal es como material de estudio para quienes investigan técnicas de safety tuning sobre modelos de razonamiento, o para reproducir el pipeline de entrenamiento. No está pensado como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Mistral 3 (Mistral3ForConditionalGeneration) |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenado con secuencias de hasta 16.000 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); incluye model-base-extra.safetensors y consolidated.safetensors para servir en formato nativo Mistral |

## Arquitectura y entrenamiento

El modelo base es Ministral-3-8B-Reasoning-2512, un transformer multimodal de la familia Mistral 3 con torre de visión y proyector. En este checkpoint, la torre de visión y el proyector son los tensores originales sin modificar (almacenados en model-base-extra.safetensors), de modo que el ajuste afecta únicamente al componente de lenguaje. El entrenamiento se realizó mediante SFT con el framework slime sobre Megatron, con un learning rate de 1e-5, una longitud máxima de secuencia de 16.000 tokens y un total de 2 épocas (968 pasos); este checkpoint corresponde al paso 242 (época 0,50).

Los datos de entrenamiento son un mix de seguridad y razonamiento ("newmix") con trayectorias generadas por el profesor Mistral-Small-4, y se empleó el prompt de sistema de "thinking" del modelo base (SYSTEM_PROMPT.txt). No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO posteriores. El checkpoint se exporta en formato Hugging Face transformers y se evaluó sirviéndolo en formato nativo Mistral (consolidated.safetensors convertido desde esta exportación).

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del modelo base Ministral-3-8B-Reasoning, incluyendo modo de razonamiento con etiquetas think.
- Procesamiento multimodal: conserva la torre de visión y el proyector del modelo base, por lo que mantiene capacidad de entrada de imágenes (no modificada por el SFT).
- Seguridad: el ajuste está orientado a mejorar el comportamiento en escenarios sensibles mediante trayectorias de seguridad generadas por el profesor.
- Soporte de tool calling / function calling: no disponible en la información proporcionada (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada (depende del modelo base).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en safety tuning: sirve como punto de comparación intermedio (paso 242 de 968) para estudiar la evolución del comportamiento de seguridad a lo largo del entrenamiento frente al checkpoint final.
- Reproducción de pipelines de SFT: permite validar la configuración de slime sobre Megatron (lr 1e-5, secuencias de 16.000 tokens, 2 épocas) y el uso de trayectorias de un profesor Mistral-Small-4.
- Estudio de destilación de razonamiento: al entrenarse con trayectorias del profesor, es útil para analizar cómo se transfieren patrones de razonamiento y seguridad a un modelo de 8B.
- Evaluación de robustez en seguridad: se puede emplear como sujeto de pruebas en benchmarks de seguridad y alineación para medir el efecto del SFT temprano.
- Comparación de checkpoints intermedios: junto con el checkpoint final (...-2ep-step968) del mismo run, permite trazar curvas de aprendizaje de seguridad y razonamiento.
- Desarrollo de sistemas multimodales de investigación: al conservar la torre de visión intacta, puede usarse para estudiar la interacción entre ajuste de lenguaje y capacidades visuales heredadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 8.918 millones de parámetros, en FP16 se requieren aproximadamente 18 GB solo para los pesos, más overhead de activaciones y caché KV; en cuantización de 8 bits rondaría los 9-10 GB y en 4 bits unos 5-6 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 (40/80 GB) o H100 para FP16 sin cuantizar con contexto largo; RTX 4090 (24 GB) para FP16 ajustado o cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en cuantización de 4-8 bits en GPUs con 12-24 GB de VRAM, aunque la información sobre cuantizaciones disponibles para este checkpoint concreto no está publicada.
- Opciones de despliegue: se evaluó servido en formato nativo Mistral (consolidated.safetensors); para transformers se usa Mistral3ForConditionalGeneration. No se confirman soportes de vLLM, llama.cpp, Ollama o TGI para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (Safety_Tuning-Ministral3-8B-Reasoning-SFT) | 8,9B | no disponible | Apache 2.0 | Hugging Face (checkpoint de investigación) |
| mistralai/Ministral-3-8B-Reasoning-2512 (base) | ~8B | no disponible | Apache 2.0 | Hugging Face (modelo oficial) |
| Mistral-Small-4 (profesor) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio de investigación: corresponde al paso 242 de 968 (época 0,50 de 2), por lo que no representa el estado final del entrenamiento y su calidad puede ser inferior a la del checkpoint completo.
- Sin model card detallada: no se documentan datos de entrenamiento, composición del dataset, idiomas ni evaluaciones; la reproducibilidad es limitada.
- Sesgos conocidos: no documentados; al derivar de un modelo base y de trayectorias de un profesor, puede heredar sesgos de ambos.
- Riesgo de alucinación: no evaluado en la información disponible.
- Limitaciones de contexto e idioma: el entrenamiento usó secuencias de hasta 16.000 tokens y no se especifican los idiomas cubiertos.
- Licencia: Apache 2.0 permite uso comercial, pero al tratarse de un checkpoint de investigación sin evaluación de seguridad publicada, no se recomienda su uso en producción sin auditoría previa.
- Cero adopción: sin descargas ni likes, no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-SFT-Newmix-Small4-lr1e-5-2ep-step242
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
- Checkpoint final del mismo run: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-SFT-Newmix-Small4-lr1e-5-2ep-step968 (referenciado en la model card)
