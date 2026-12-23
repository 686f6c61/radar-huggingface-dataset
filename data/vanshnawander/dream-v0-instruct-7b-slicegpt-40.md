# vanshnawander/Dream-v0-Instruct-7B-SliceGPT-40

## Resumen

Dream-v0-Instruct-7B-SliceGPT-40 es una versión podada estructuralmente al 40 % del modelo Dream-org/Dream-v0-Instruct-7B, un modelo de difusión para generación de texto de 7 000 millones de parámetros desarrollado originalmente por Dream-org. La poda se ha realizado con la técnica SliceGPT, que elimina dimensiones de las matrices de pesos en lugar de neuronas individuales, aplicando un patrón de dimensiones sobre un objetivo del 40 %. El checkpoint ha sido publicado por el usuario vanshnawander y se distribuye con el código personalizado necesario para cargar la arquitectura recortada.

El modelo resuelve el problema de reducir el coste de inferencia y el tamaño en disco de un modelo de difusión de 7B manteniendo, según el autor, la funcionalidad tras la poda: los pesos y el tokenizador se guardaron y verificaron con una pasada forward después de recargar. La calibración se realizó con WikiText-2 (128 secuencias de 2048 tokens, semilla 42), la misma configuración empleada para los checkpoints LLaDA y Dream Base de la misma colección.

Es relevante ahora porque los modelos de difusión para texto (no autoregresivos) están ganando tracción como alternativa a los transformers clásicos, y esta ficha documenta una aproximación práctica de compresión que reduce el repositorio a 10,1 GB. Además, existe un checkpoint complementario con adaptadores LoRA entrenados en orden WikiText-2 → C4 → Alpaca.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para texto (Dream), transformer con atención completa; checkpoint podado con SliceGPT (patrón de dimensiones, objetivo 40 %) |
| Parametros totales | 7B en el modelo base; tamaño efectivo tras poda del 40 % no disponible explícitamente |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (la calibración usó secuencias de 2048 tokens) |
| Tipos de cuantizacion | No disponible (el repo contiene pesos en precisión original; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Pesos del repositorio (10,1 GB) con código personalizado (`custom_code`) y loader incluido (`load_checkpoint.py`); safetensors no confirmado explícitamente |

## Arquitectura y entrenamiento

El modelo base Dream-v0-Instruct-7B es un modelo de difusión para generación de texto: en lugar de predecir el siguiente token de forma autoregresiva, genera texto mediante un proceso de denoising iterativo sobre tokens enmascarados. Sobre ese modelo se ha aplicado SliceGPT, una técnica de poda estructurada que proyecta las representaciones en un subespacio de menor dimensión y recorta las matrices de pesos correspondientes, con un patrón de poda por dimensiones y un objetivo del 40 %. La calibración de la poda se hizo con WikiText-2 (128 × 2048 tokens, semilla 42), la misma configuración que el autor usó para los checkpoints LLaDA y Dream Base de su colección.

El checkpoint se guardó y se verificó con una pasada forward tras recargar los pesos y el tokenizador. El autor indica que el modelo tiene un checkpoint complementario con adaptadores LoRA entrenados en el orden WikiText-2 → C4 → Alpaca, lo que sugiere un proceso de recuperación de calidad tras la poda. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto mediante difusión (denoising iterativo), no autoregresiva.
- Instrucciones: el modelo base es la variante Instruct, por lo que está orientado a seguir instrucciones en lenguaje natural.
- Razonamiento y generación de código: capacidades heredadas del modelo base Dream-v0-Instruct-7B; no se detallan en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento (etiquetas think): no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Despliegue en entornos con VRAM limitada: al reducir el tamaño del modelo en un 40 % respecto al Dream-v0-Instruct-7B original, permite ejecutar un modelo de difusión de 7B en GPUs con menos memoria que las necesarias para el checkpoint completo.
- Experimentación en investigación sobre modelos de difusión para texto: sirve como punto de partida para estudiar el impacto de la poda estructurada en la calidad de generación no autoregresiva frente al modelo base sin podar.
- Generación de texto con presupuesto de cómputo reducido: el menor número de parámetros efectivos reduce el coste por paso de denoising, útil en prototipos y pruebas de concepto.
- Fine-tuning ligero con LoRA: el autor publica adaptadores LoRA asociados (WikiText-2 → C4 → Alpaca), lo que facilita experimentar con recuperación de calidad tras la poda en tareas de instrucciones.
- Evaluación comparativa de técnicas de compresión: permite comparar SliceGPT al 40 % frente a otros métodos de poda o cuantización sobre el mismo modelo base.
- Integración en pipelines de generación por lotes: al ser un modelo de difusión, puede generar secuencias completas en paralelo en cada paso de denoising, lo que resulta adecuado para escenarios de throughput por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente indica que las métricas medidas de la poda están en `pruning_statistics.json` y que los pesos se verificaron con una pasada forward tras recargar, sin publicar valores de perplejidad, MMLU, HumanEval ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 10,1 GB en disco. Como referencia orientativa, un modelo de 7B en FP16 requiere aproximadamente 14 GB de VRAM solo para los pesos, y algo menos tras la poda del 40 %; no se confirma la precisión de los pesos almacenados.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU consumer: no confirmado; depende de la precisión de los pesos y de si se aplica cuantización adicional, datos no disponibles.
- Opciones de despliegue: carga mediante el loader incluido (`load_checkpoint.py`) con `huggingface_hub.snapshot_download`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el uso de código personalizado (`custom_code`) puede limitar la compatibilidad con servidores de inferencia estándar.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dream-v0-Instruct-7B-SliceGPT-40 | 7B base, podado al 40 % | No disponible | Sin benchmarks publicados | No disponible | Hugging Face (39 descargas) |
| Dream-org/Dream-v0-Instruct-7B | 7B | No disponible | No disponible en esta ficha | No disponible | Hugging Face (modelo base) |
| Dream-v0-Instruct-7B-SliceGPT-40-LoRA | 7B base + LoRA | No disponible | Sin benchmarks publicados | No disponible | Hugging Face (checkpoint complementario) |

No se dispone de datos suficientes para comparar con alternativas de otros autores (por ejemplo, modelos de difusión para texto como LLaDA, mencionado en la model card como parte de la misma colección de poda).

## Limitaciones y advertencias

- La poda del 40 % puede degradar la calidad de generación respecto al modelo base; no se publican métricas que cuantifiquen la pérdida.
- No se especifica la licencia del checkpoint ni la del modelo base, por lo que el uso comercial no está confirmado.
- No se documentan los idiomas soportados; el modelo base podría estar orientado principalmente al inglés, pero no se confirma.
- Requiere código personalizado (`custom_code`) y un loader específico (`load_checkpoint.py`), lo que complica la integración con herramientas estándar de inferencia.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad para esta versión podada.
- Sesgos conocidos: no disponibles.
- El número de descargas (39) y likes (0) es bajo, lo que sugiere poca validación por parte de la comunidad.
- La fecha de creación del repositorio (2026-12-19) es posterior a la fecha actual; conviene verificar la integridad y procedencia del checkpoint antes de usarlo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vanshnawander/Dream-v0-Instruct-7B-SliceGPT-40
- Modelo base: https://huggingface.co/Dream-org/Dream-v0-Instruct-7B
- Checkpoint con LoRA complementario: https://huggingface.co/vanshnawander/Dream-v0-Instruct-7B-SliceGPT-40-LoRA
