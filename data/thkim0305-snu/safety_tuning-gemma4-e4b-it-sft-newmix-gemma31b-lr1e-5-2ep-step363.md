# thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step363

## Resumen

Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step363 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre el modelo base google/gemma-4-E4B-it, publicado por el usuario thkim0305-SNU. Se trata de un ajuste orientado a seguridad y razonamiento, entrenado sobre un conjunto de datos denominado "newmix" con trayectorias generadas por el modelo profesor Gemma-4-31B-it (61.863 ejemplos), con una tasa de aprendizaje de 1e-5 durante 2 épocas.

El checkpoint corresponde al paso 363 de 968 (iteración Megatron 362, época 0,75 de 2) de un entrenamiento realizado con el framework slime sobre Megatron, con entrenamiento de los parámetros PLE (per-layer embeddings). Es un artefacto de investigación, no un modelo final: existe un checkpoint posterior (...-2ep-step968) del mismo entrenamiento.

Los pesos ocupan 16,0 GB en formato safetensors y suman 7.996.156.490 parámetros según los metadatos del Hub. Los tensores no producidos por el entrenamiento (torres de visión y audio, claves/valores de las capas con KV compartida) se conservan sin cambios respecto al modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, con capas de KV compartida y PLE); detalles completos no disponibles |
| Parámetros totales | 7.996.156.490 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors (formato Hugging Face transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint google/gemma-4-E4B-it (revisión 4ecc2ba6), un transformer de la familia Gemma 4 con aproximadamente 8.000 millones de parámetros. La model card menciona capas con KV compartida y parámetros PLE (per-layer embeddings), lo que indica una arquitectura con mecanismos de eficiencia de memoria y embeddings por capa. No se proporcionan detalles sobre el número de capas, dimensión oculta, número de cabezas de atención ni longitud de contexto nativa.

El entrenamiento consistió en SFT sobre un conjunto de datos de seguridad y razonamiento ("newmix") con 61.863 ejemplos que incluyen trayectorias del modelo profesor Gemma-4-31B-it. Se usó el framework slime sobre Megatron, con tasa de aprendizaje 1e-5 y 2 épocas planificadas; este checkpoint es el paso 363 de 968 (época 0,75). No se indica si hubo RLHF, DPO ni otras etapas posteriores. Los tensores de visión, audio y las claves/valores de las capas con KV compartida no fueron actualizados durante el entrenamiento y permanecen iguales a los del modelo base.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Gemma-4-E4B-it y reforzados con trayectorias de razonamiento del profesor de 31B.
- Ajuste específico en seguridad, orientado a respuestas más seguras y alineadas.
- Capacidades multimodales (visión y audio) presentes en el modelo base, aunque las torres correspondientes no fueron entrenadas en este ajuste.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento (etiquetas think): el tag "reasoning" sugiere soporte, pero no se detalla en la model card.

## Casos de uso

- Evaluación de investigación en alineación y seguridad: el checkpoint permite estudiar la evolución de las métricas de seguridad a lo largo del entrenamiento (paso 363 frente al paso 968 final) en un entorno controlado.
- Generación de respuestas seguras en asistentes conversacionales: el ajuste SFT sobre datos de seguridad busca reducir respuestas dañinas en dominios sensibles, aprovechando el modelo base de 8B parámetros.
- Destilación de razonamiento desde un profesor de 31B: las trayectorias del profesor Gemma-4-31B-it incorporadas en el entrenamiento permiten reproducir cadenas de razonamiento de mayor calidad en un modelo más pequeño.
- Análisis comparativo de checkpoints intermedios: al existir un checkpoint final del mismo run, este paso intermedio sirve para estudiar dinámicas de convergencia y posibles regresiones durante el SFT.
- Prototipado de pipelines de moderación: el modelo puede integrarse en flujos de clasificación y reescritura de contenido sensible, aunque requiere validación adicional por ser un checkpoint de investigación.
- Experimentación con arquitecturas Gemma 4 eficientes: las capas con KV compartida y los PLE permiten evaluar el impacto de estos mecanismos en tareas de razonamiento y seguridad con presupuesto de memoria reducido.
- Base para ajustes posteriores (continual SFT o DPO): al ser un checkpoint intermedio con licencia Gemma, puede servir como punto de partida para experimentos adicionales de alineación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 16 GB solo para pesos, más memoria para el contexto y activaciones; se recomienda al menos 20-24 GB de VRAM.
- En cuantización de 8 bits: alrededor de 8-10 GB de VRAM; en 4 bits: alrededor de 5-6 GB (estimaciones basadas en el tamaño de parámetros, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100 para entrenamiento o inferencia de alto throughput; RTX 4090 (24 GB) suficiente para inferencia en BF16 con contexto moderado.
- Compatibilidad con GPU de consumo: sí, en GPUs de 24 GB (RTX 3090/4090) en BF16, o en GPUs de 8-12 GB con cuantización de 4-8 bits.
- Opciones de despliegue: transformers (formato nativo Hugging Face); vLLM, TGI, llama.cpp u Ollama no están confirmados para esta arquitectura en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Safety_Tuning-Gemma4-E4B-it-SFT-...-step363 | 7.996.156.490 | no disponible | gemma | Hugging Face (0 descargas, 0 likes) |
| google/gemma-4-E4B-it (base) | ~8B (según metadatos del ajuste) | no disponible | gemma | Hugging Face (modelo oficial) |
| Checkpoint final del mismo run (...-2ep-step968) | ~8B | no disponible | gemma | Hugging Face (mismo autor) |

No se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigación (paso 363 de 968), no el modelo final; su calidad puede ser inferior a la del checkpoint ...-2ep-step968.
- No se han publicado benchmarks ni evaluaciones de seguridad cuantitativas; el efecto real del ajuste en seguridad no está verificado.
- Las torres de visión y audio y las claves/valores de las capas con KV compartida no fueron entrenadas, por lo que las capacidades multimodales no se han adaptado al ajuste.
- Riesgo de alucinación inherente a modelos de ~8B, no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: licencia "gemma", sujeta a los términos de uso de Google para la familia Gemma; es necesario revisar las condiciones de uso comercial antes de desplegar en producción.
- El modelo tiene 0 descargas y 0 likes, sin validación comunitaria; se recomienda evaluarlo en el caso de uso concreto antes de adoptarlo.
- Idiomas soportados no documentados; el comportamiento multilingüe no está garantizado más allá de lo heredado del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-SFT-Newmix-Gemma31B-lr1e-5-2ep-step363
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Checkpoint final del mismo run: no disponible (referenciado en la model card como ...-2ep-step968, sin URL explícita)
- Paper, blog, repositorio o demo: no disponibles en la información proporcionada.
