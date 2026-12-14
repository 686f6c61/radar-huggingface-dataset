# thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-SFT-Newmix-Small4-lr1e-5-2ep-step605

## Resumen

Safety_Tuning-Ministral3-8B-Reasoning-SFT-Newmix-Small4-lr1e-5-2ep-step605 es un checkpoint intermedio de ajuste supervisado (SFT) sobre el modelo Ministral-3-8B-Reasoning-2512 de Mistral AI, desarrollado por el usuario thkim0305-SNU. El objetivo del entrenamiento es el alineamiento de seguridad ("safety tuning") combinado con preservacion de capacidades de razonamiento, utilizando trayectorias generadas por un modelo profesor de mayor tamano (Mistral-Small-4) sobre un conjunto de datos de seguridad y razonamiento denominado "newmix".

Se trata de un checkpoint de investigacion, no de un modelo final: corresponde al paso 605 de 968 (iteracion Megatron 604, epoca 1,25 de 2) de un entrenamiento con learning rate 1e-5 y longitud maxima de secuencia de 16.000 tokens. El modelo conserva la arquitectura multimodal Mistral3ForConditionalGeneration del modelo base, incluido el torre de vision y el proyector, que permanecen como tensores originales sin modificar.

Por su naturaleza de checkpoint intermedio y su nulo historial de descargas, es relevante principalmente para investigadores que estudien tecnicas de safety tuning sobre modelos de razonamiento, y no como un modelo listo para produccion. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Mistral3ForConditionalGeneration (hereda la del modelo base) |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.000 tokens en entrenamiento (contexto nativo del modelo base: no disponible) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (consolidated.safetensors, model-base-extra.safetensors, EXPORT.json) |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-8B-Reasoning-2512 (revision f92c85ca) y mantiene su arquitectura Mistral3ForConditionalGeneration, que incluye un torre de vision y un proyector multimodal. Estos componentes visuales no se han entrenado: se conservan como tensores del modelo base en model-base-extra.safetensors. El ajuste se realizo con SFT sobre el conjunto "newmix" de datos de seguridad y razonamiento, utilizando trayectorias generadas por Mistral-Small-4 como modelo profesor, un esquema de destilacion de datos.

El entrenamiento empleo el framework slime sobre Megatron, con learning rate 1e-5, longitud maxima de secuencia de 16.000 tokens y 2 epocas planificadas; este checkpoint corresponde al paso 605 (epoca 1,25). Se utilizo el system prompt de "thinking" indicado en la model card del modelo base (SYSTEM_PROMPT.txt). El checkpoint se exporta en formato Hugging Face transformers y se evalua servido en formato nativo de Mistral tras convertir consolidated.safetensors. No se detalla la composicion exacta del dataset ni el numero total de tokens de entrenamiento.

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredados del modelo base de razonamiento.
- Capacidades multimodales (vision) preservadas a traves del torre de vision y el proyector sin modificar, aunque no se documenta su calidad tras el ajuste.
- Alineamiento de seguridad: el objetivo declarado del entrenamiento es mejorar el comportamiento seguro del modelo.
- Modo de razonamiento con etiquetas think, segun el system prompt de entrenamiento del modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en safety tuning: permite estudiar como evoluciona el comportamiento seguro de un modelo de razonamiento a lo largo de las epocas de entrenamiento, comparando este checkpoint intermedio con el final (...-2ep-step968).
- Destilacion de datos con modelo profesor: sirve como referencia para reproducir el esquema de entrenamiento con trayectorias de Mistral-Small-4 sobre datos de seguridad.
- Evaluacion de preservacion de capacidades: al ser un checkpoint de razonamiento ajustado, es util para medir si el SFT de seguridad degrada las habilidades de razonamiento del modelo base.
- Analisis de checkpoints intermedios: permite trazar curvas de aprendizaje y detectar puntos de sobreajuste o de colapso de seguridad entre el paso 605 y el 968.
- Experimentos de alineamiento con contexto largo: el entrenamiento con secuencias de hasta 16.000 tokens facilita estudiar el efecto del contexto extendido en tareas de seguridad y razonamiento.
- Base para comparativas de metodologia: util como punto de comparacion frente a otros enfoques de safety tuning (RLHF, DPO) aplicados sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (FP16/BF16): aproximadamente 18 GB solo para pesos, mas memoria para el torre de vision, el proyector y el KV cache; en la practica se recomienda al menos 24 GB.
- Cuantizacion: no se publican pesos cuantizados; seria necesario generarlos (por ejemplo, con llama.cpp o GPTQ/AWQ) para reducir requisitos.
- GPU recomendadas: A100 40/80 GB o H100 para servicio en BF16 con contexto largo; RTX 4090 (24 GB) puede alojar el modelo en BF16 con contexto reducido.
- GPU de consumo: posible en RTX 4090 y, con cuantizacion a 8 o 4 bits, en GPUs de 16 GB o menos.
- Opciones de despliegue: vLLM, TGI o transformers para el formato Mistral nativo; llama.cpp/Ollama requeririan conversion a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Safety_Tuning-Ministral3-8B-Reasoning-SFT-Newmix-Small4-lr1e-5-2ep-step605 | 8,9 B | 16.000 (entrenamiento) | Apache 2.0 | Checkpoint de investigacion, 0 descargas |
| mistralai/Ministral-3-8B-Reasoning-2512 (modelo base) | 8,9 B | no disponible | Apache 2.0 | Modelo oficial de Mistral AI |
| Checkpoint final ...-2ep-step968 (misma ejecucion) | 8,9 B | 16.000 (entrenamiento) | Apache 2.0 | Checkpoint de investigacion |

No se dispone de datos de rendimiento para comparar numericamente con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 605 de 968), no el modelo final; su calidad y su alineamiento de seguridad pueden ser inferiores a los del checkpoint final de la misma ejecucion.
- Modelo de investigacion sin evaluaciones publicadas: no hay benchmarks que respalden su rendimiento ni su seguridad efectiva.
- Riesgo de alucinacion inherente a los modelos de razonamiento, no cuantificado en esta ficha.
- Sesgos conocidos: no documentados; se heredan los del modelo base y los del dataset "newmix".
- Idiomas soportados no declarados; el comportamiento multilingue no esta verificado.
- La licencia Apache 2.0 permite uso comercial, pero al ser un checkpoint de investigacion sin validacion, no se recomienda su despliegue en produccion sin una evaluacion propia.
- El torre de vision y el proyector no se han reentrenado; el rendimiento multimodal tras el ajuste no esta documentado.
- Requiere el system prompt de "thinking" del modelo base para reproducir el comportamiento de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-SFT-Newmix-Small4-lr1e-5-2ep-step605
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
- Checkpoint final de la misma ejecucion: https://huggingface.co/thkim0305-SNU (referencia ...-2ep-step968, enlace exacto no disponible)
