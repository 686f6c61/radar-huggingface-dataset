# patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.3500.5234

## Resumen

El modelo `alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.3500.5234` es un fine-tuning del modelo base `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario `patrickamadeus`. Se trata de un checkpoint intermedio de un entrenamiento experimental orientado al entorno ALFWorld, un benchmark de tareas de agente en mundos textuales (TextWorld) que requieren planificación, manipulación de objetos y razonamiento multi-paso. El nombre del repositorio codifica los hiperparámetros del run: batch size 16, un horizonte de warm-up de 5.299 pasos, un horizonte de interacción de 3.500 pasos y un total de 5.234 pasos de schedule.

El checkpoint publicado corresponde al paso 3.500 de un schedule de 5.234 pasos, es decir, un modelo parcialmente entrenado y no el resultado final del run. Según la model card, el entrenamiento se realizó en la rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`, con el brazo experimental `IWM` (probablemente "Imagined World Model") y el identificador de run `NR_RUN=srralfiwm`. El autor indica explícitamente que solo se suben los pesos, mientras que el estado del optimizador permanece en la máquina de entrenamiento.

Por su naturaleza, no es un modelo de propósito general listo para producción, sino un artefacto de investigación reproducible. Su interés radica en documentar un experimento concreto de fine-tuning sobre un modelo pequeño (3.6B parámetros) para tareas de agente, y en la trazabilidad que ofrece el directorio `resume/` con la configuración exacta, hashes de dataset y commit de git. No hay información publicada sobre benchmarks, idiomas o rendimiento final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Llama 3.2 3B Instruct soporta 128k tokens, pero el fine-tuning no especifica cambios) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no hay GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA), RoPE y normalización RMSNorm, con aproximadamente 3.6 mil millones de parámetros. El fine-tuning se realizó sobre este modelo base con un schedule de 5.234 pasos y batch size 16, en el contexto del proyecto `imagined-experience`, que por el nombre del brazo (`IWM`) sugiere el uso de un world model imaginado como señal auxiliar de entrenamiento. El checkpoint publicado corresponde al paso 3.500, por lo que el modelo no ha completado el schedule.

La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens vistos, ni si se aplicaron técnicas de RLHF, DPO o preference optimization. La model card solo indica que el directorio `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git, lo que permite reproducir el experimento pero no describe su contenido en la propia ficha. No se documentan innovaciones técnicas adicionales más allá del uso del entorno ALFWorld como tarea objetivo.

## Capacidades

- Generación de texto y razonamiento en lenguaje natural, heredadas del modelo base Llama 3.2 3B Instruct.
- Razonamiento multi-paso orientado a tareas de agente en entornos textuales, presumiblemente entrenado sobre ALFWorld.
- Manipulación de objetos y planificación de acciones en mundos TextWorld (capacidad inferida del nombre del modelo y del benchmark objetivo, no verificada en la model card).
- Soporte de tool calling y function calling: no disponible de forma explícita en la información proporcionada; el modelo base Llama 3.2 Instruct soporta function calling, pero el fine-tuning no lo documenta.
- Capacidades multilingües: no disponibles; el modelo base es multilingüe pero el fine-tuning no especifica composición lingüística.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación reproducible en agentes textuales: el checkpoint permite reproducir el estado del entrenamiento en el paso 3.500 y comparar curvas de aprendizaje frente al modelo final, gracias al directorio `resume/` con configuración y hashes.
- Evaluación de fine-tuning sobre ALFWorld: útil para medir la degradación o mejora de un modelo pequeño en tareas de planificación cuando se entrena con un world model imaginado como señal auxiliar.
- Baseline en experimentos de "imagined experience": sirve como punto de comparación para otros brazos del mismo run (`IWM` frente a alternativas) y para estudiar la influencia del horizonte de warm-up y de interacción.
- Estudio de checkpoints intermedios: al ser un paso 3.500 de 5.234, permite analizar si el modelo ya ha adquirido capacidades de agente antes de completar el schedule, lo que es relevante para decidir cuándo parar entrenamientos.
- Reproducción de pipelines de entrenamiento: el repositorio `imagined-experience` y la rama `repro/srreal` permiten replicar el setup completo en otra máquina, incluyendo el estado del optimizador que no se publica aquí.
- Docencia y divulgación: ejemplo concreto de cómo se nombran y publican checkpoints de investigación en Hugging Face, con codificación de hiperparámetros en el nombre del repo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos (3.606.752.256 parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica se recomienda al menos 10-12 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB para pesos, más overhead; en 4 bits, alrededor de 2,5 GB.
- GPU recomendadas: A100, H100 o L40S para entrenamiento e inferencia en fp16; RTX 4090, RTX 3090 o RTX 4080 para inferencia en consumer.
- Cabe en GPU consumer: sí, en tarjetas con 12 GB o más en fp16, y en tarjetas con 8 GB en cuantización de 8 bits o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles con arquitecturas Llama 3.2, aunque no hay conversiones GGUF publicadas en este repositorio; habría que generarlas a partir de los safetensors.
- Latencia y throughput estimados: no disponibles; dependen fuertemente del hardware, la cuantización y el backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (alfworld_Llama-3.2-3B_IWMreal...) | 3,6B | no disponible | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio de investigación |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | llama3.2 | Hugging Face, ampliamente usado | Modelo base, propósito general |
| Qwen2.5-3B-Instruct | 3,1B | 32k | Apache 2.0 | Hugging Face | Alternativa de propósito general con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8B | 128k | MIT | Hugging Face | Alternativa de propósito general con licencia permisiva |

La comparación es limitada porque este modelo es un artefacto de investigación sin benchmarks publicados; las alternativas son modelos de propósito general con evaluaciones estándar. No se dispone de datos para comparar rendimiento en ALFWorld.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 3.500 de un schedule de 5.234, por lo que no representa el resultado final del entrenamiento y su rendimiento puede ser inferior al del modelo completado.
- Sin benchmarks publicados: no hay métricas de MMLU, HumanEval, GSM8K ni de tareas ALFWorld, lo que impide evaluar su calidad de forma objetiva.
- Sin información sobre el dataset: se desconoce la composición, el número de tokens y si hubo filtrado o deduplicación, lo que dificulta evaluar sesgos y riesgos de alucinación.
- Riesgo de alucinación: inherente a los modelos de lenguaje de 3B parámetros, especialmente en tareas de razonamiento multi-paso y manipulación de objetos.
- Licencia llama3.2: impone restricciones de uso comercial y requiere cumplir la Llama 3.2 Community License, incluida la política de uso aceptable y la atribución "Built with Llama".
- Idiomas no documentados: no se especifica qué idiomas cubre el fine-tuning; el modelo base es multilingüe, pero el entrenamiento específico puede haber reducido esa cobertura.
- Sin cuantizaciones publicadas: no hay GGUF ni versiones de 4 bits en el repositorio, por lo que el despliegue en consumer requiere convertir los safetensors manualmente.
- Estado del optimizador no publicado: impide reanudar el entrenamiento exactamente desde este checkpoint; solo se puede reanudar desde el estado guardado en la máquina original.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso por parte de la comunidad ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.3500.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Licencia Llama 3.2: https://llama.meta.com/llama3_2/license/
- ALFWorld (benchmark): https://alfworld.github.io/
