# sandeep123/stride-qwen3-4b-stabilized-2048-token_uniform-20260916

## Resumen

STRIDE Qwen3-4B Stabilized es un adaptador LoRA de investigación publicado por el usuario sandeep123 sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. No es un modelo completo, sino un conjunto de adaptadores PEFT (uno por cada actualización del optimizador) resultantes de un experimento de aprendizaje por refuerzo con GRPO orientado a mejorar el razonamiento matemático en modo no-thinking. El nombre del repositorio indica el uso de la técnica STRIDE, que distribuye un bonus de diversidad por respuesta de forma uniforme entre sus tokens elegibles.

El experimento se centra en la estabilidad del entrenamiento: aplica un learning rate máximo de 2e-5 con 10 actualizaciones de warmup lineal, una penalización KL de 0.01 frente a la política base congelada y un batch global de 64 preguntas con 8 rollouts cada una (512 respuestas por actualización). El entrenamiento planificado es de 4 épocas sobre 2.048 preguntas, lo que da 128 actualizaciones, con contexto limitado a 8.192 tokens y semilla 42.

Su relevancia es metodológica más que de producto: documenta de forma exhaustiva la procedencia de cada checkpoint, las condiciones del contrato científico y los mecanismos de reanudación exacta, lo que lo convierte en un artefacto útil para quienes investigan estabilidad en RL aplicado a modelos pequeños de razonamiento. No se publican evaluaciones ni se reclama superioridad sobre otras variantes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3-4B-Instruct-2507) con adaptador LoRA |
| Parámetros totales | 4B en el modelo base; el adaptador LoRA añade un conjunto reducido de parámetros (rango 16) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (límite de prompt más respuesta durante el entrenamiento) |
| Tipos de cuantización | no disponible (los pesos se publican en safetensors; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT), con tokenizer y chat template incluidos por checkpoint |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 4.000 millones de parámetros (Qwen3-4B-Instruct-2507), sobre el que se aplica un adaptador LoRA de rango 16, alpha 32, dropout 0 y sin bias, aplicado a los módulos de proyección q/k/v/o y gate/up/down. El adaptador se inicializa desde cero sobre el modelo base fijado en el commit cdbee75f17c01a7cc42f958dc650907174af0554, y no continúa ningún adaptador previamente entrenado.

El entrenamiento usa GRPO con un bonus de diversidad STRIDE (alpha 1, independiente del alpha 32 de LoRA), learning rate máximo de 2e-5, 10 actualizaciones de warmup lineal seguidas de learning rate constante, y una penalización KL de 0.01 frente a la política base congelada usando el estimador k3 original de GRPO (sin corrección por ratio de importancia). El batch global es de 64 preguntas con 8 rollouts cada una (512 respuestas por actualización), 32 actualizaciones por época y 128 actualizaciones planificadas en 4 épocas. El entrenamiento renderiza explícitamente `enable_thinking=False`, de modo que todos los checkpoints tienen procedencia no-thinking. Cada checkpoint se publica como commit inmutable con manifiesto SHA256, metadatos de entrenamiento y un índice (`checkpoint_index.json`) que registra el paso del optimizador y la fracción de época completada.

## Capacidades

- Generación de texto y razonamiento matemático en modo no-thinking, orientado a la resolución de problemas matemáticos.
- Razonamiento multi-paso sin cadena de pensamiento explícita (el template se renderiza con thinking desactivado).
- Entrenamiento con aprendizaje por refuerzo (GRPO) para mejorar la precisión de respuestas finales en matemáticas.
- Adaptador portable para inferencia con PEFT sobre el modelo base Qwen3-4B-Instruct-2507.
- Posibilidad de continuar el entrenamiento del adaptador con `is_trainable=True` y un optimizador nuevo.
- Soporte de reanudación exacta del entrenamiento original mediante los archivos de estado del optimizador y RNG en `latest-resume/`.
- Capacidades multilingües: no disponibles (heredadas del modelo base, no documentadas en el repositorio).
- Tool calling y function calling: no documentados en el repositorio (dependen del modelo base).

## Casos de uso

- Investigación en estabilidad de RL: el repositorio permite reproducir y analizar el efecto del warmup, el learning rate y la penalización KL sobre la estabilidad del entrenamiento GRPO con modelos de 4B, gracias a los metadatos por checkpoint y al contrato científico documentado.
- Estudio de la técnica STRIDE: sirve para comparar la distribución uniforme del bonus de diversidad frente a otras variantes de reparto sobre los tokens elegibles, usando los checkpoints publicados como referencia.
- Evaluación de razonamiento matemático sin thinking: el adaptador está entrenado explícitamente para responder sin cadena de pensamiento, lo que permite medir la calidad de respuestas directas en tareas de matemáticas.
- Reproducibilidad de experimentos: cada checkpoint es un commit inmutable con manifiesto SHA256, lo que facilita auditorías y comparaciones entre pasos del optimizador.
- Reanudación exacta de entrenamiento: los archivos de `latest-resume/` (estado de Adam, RNG por rango, adaptador y contrato) permiten continuar el run con la misma topología de cuatro learners y el mismo entorno.
- Fine-tuning posterior sobre el adaptador: con `is_trainable=True` se puede partir de un checkpoint concreto para experimentos adicionales con un optimizador nuevo.
- Docencia y formación en RL aplicado: el repositorio documenta de forma detallada el pipeline (rollouts, batch global, warmup, KL) y puede usarse como material de estudio de GRPO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se realiza ninguna evaluación ni se reclama superioridad, y que las respuestas finales correctas no verifican cada paso intermedio de la demostración.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4B en bfloat16 requiere aproximadamente 8-10 GB de VRAM; con cuantización de 4 bits podría situarse en torno a 3-4 GB, aunque el repositorio no documenta cuantizaciones del adaptador.
- GPU recomendadas: A100, H100 o L40S para inferencia en bfloat16 sin cuantizar; RTX 4090 o RTX 3090 para bfloat16 en una sola GPU.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y tarjetas con al menos 10-12 GB de VRAM para el modelo base en bfloat16; con cuantización podría caber en GPUs de 6-8 GB.
- Opciones de despliegue: transformers con PEFT (procedimiento documentado en la model card), vLLM con soporte de adaptadores LoRA, TGI con adaptadores, y llama.cpp/Ollama solo si se convierte el modelo base y se fusiona el adaptador (no documentado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STRIDE Qwen3-4B Stabilized (este) | 4B + LoRA rango 16 | 8.192 tokens (entrenamiento) | Adaptador PEFT sobre Qwen3-4B-Instruct-2507 | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | no disponible en esta ficha | Modelo completo | no disponible en esta ficha | Hugging Face, ampliamente disponible |
| Otras variantes STRIDE del mismo autor | 4B + LoRA | 8.192 tokens | Adaptadores PEFT | no disponible | Hugging Face (runs previos mencionados en la model card) |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado evaluaciones ni benchmarks; el autor no reclama superioridad sobre otras variantes ni sobre el modelo base.
- Las respuestas finales correctas no garantizan la validez de los pasos intermedios de la demostración.
- El adaptador está entrenado exclusivamente en modo no-thinking; usarlo con el template por defecto (thinking activado) puede degradar el comportamiento esperado, especialmente en Qwen3-1.7B, cuyo template activa thinking por defecto.
- La licencia no está disponible, lo que impide confirmar si se permite uso comercial; debe verificarse antes de cualquier despliegue en producción.
- Los idiomas soportados no están documentados; las capacidades multilingües dependen del modelo base y no han sido evaluadas tras el ajuste.
- El repositorio contiene únicamente adaptadores LoRA; el modelo base debe descargarse por separado desde su commit fijado.
- La reanudación exacta del entrenamiento requiere los archivos de estado del optimizador y RNG, la topología de cuatro learners y el mismo entorno; no es posible continuar el run original solo con los adaptadores públicos.
- Riesgo de alucinación y sesgos: no documentados en el repositorio; se heredan del modelo base y del dataset de entrenamiento (2.048 preguntas matemáticas).
- El entrenamiento planificado es de 4 épocas y 128 actualizaciones; la finalización real debe verificarse en `checkpoint_index.json`, no se deduce de las épocas planificadas.
- El código de entrenamiento no está publicado en el repositorio, lo que limita la reproducción completa del pipeline.
- El tamaño del repositorio (28 GB) se debe a la retención de todos los adaptadores por actualización del optimizador, lo que puede dificultar la descarga completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sandeep123/stride-qwen3-4b-stabilized-2048-token_uniform-20260916
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Commit fijado del modelo base: cdbee75f17c01a7cc42f958dc650907174af0554
- Índice de checkpoints: `checkpoint_index.json` dentro del repositorio
- Instrucciones de reanudación: `latest-resume/RESUME.md` dentro del repositorio
- Papers, blogs, repos y demos adicionales: no disponibles en la información proporcionada.
