# thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-SFT-ThinkSafe-Newmix-ArgmaxScore1-lr1e-5-2ep-step343

## Resumen

Safety_Tuning-Ministral3-8B-Reasoning-SFT-ThinkSafe-Newmix-ArgmaxScore1-lr1e-5-2ep-step343 es un checkpoint de investigación derivado de mistralai/Ministral-3-8B-Reasoning-2512, un modelo de 8.000 millones de parámetros con modo de razonamiento explícito. Lo desarrolla el usuario thkim0305-SNU (Universidad Nacional de Seúl) como línea base de ajuste supervisado (SFT) orientado a seguridad, siguiendo el enfoque ThinkSafe descrito en el preprint arXiv 2601.23143: el modelo genera sus propias trayectorias sobre un conjunto de prompts mixto ("newmix", con casos benignos, 4 trayectorias por prompt) y solo se conservan aquellas que un juez argmax basado en Mistral Small 4 puntúa con score 1.

El entrenamiento se realizó con el framework slime sobre Megatron, con tasa de aprendizaje 1e-5 y decaimiento coseno, batch global de 128, 2 épocas planificadas (686 actualizaciones) y pérdida calculada sobre el razonamiento y la respuesta. El checkpoint publicado corresponde a la actualización 343 (época 1, iteración 342 de Megatron). Su relevancia radica en que documenta una receta reproducible de autoentrenamiento para alinear el razonamiento de un modelo abierto de 8B en seguridad sin depender de anotación humana masiva, y en que mantiene la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la de Ministral-3-8B-Reasoning-2512; no se detalla en la model card) |
| Parametros totales | 8B (según el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible en la model card (los del modelo base, no confirmados aquí) |
| Licencia | apache-2.0 |
| Formato de pesos | Mistral nativo: params.json + consolidated.safetensors + tekken.json |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer Ministral-3-8B-Reasoning-2512 de Mistral AI, con tokenizador Tekken (tekken.json) y pesos en formato nativo de Mistral (params.json y consolidated.safetensors). La model card no describe cambios estructurales respecto al modelo base: la intervención es exclusivamente de ajuste fino supervisado sobre trayectorias de razonamiento.

El procedimiento de entrenamiento es una variante de ThinkSafe (arXiv 2601.23143). Se parte de un conjunto de prompts "newmix" que incluye casos benignos y se generan 4 trayectorias por prompt con el propio modelo. Cada trayectoria se filtra con un juez argmax basado en Mistral Small 4: solo se conservan las que obtienen score 1. El SFT se ejecuta con slime sobre Megatron, tasa de aprendizaje 1e-5 con decaimiento coseno, batch global de 128, 2 épocas (686 actualizaciones) y pérdida sobre los tokens de razonamiento y de respuesta. El checkpoint publicado es la actualización 343 (época 1, iteración 342 de Megatron), es decir, un punto intermedio del plan de entrenamiento, no el modelo final.

## Capacidades

- Generación de texto con modo de razonamiento explícito (hereda el comportamiento del modelo base Ministral-3-8B-Reasoning; la model card menciona etiquetas think en el formato de razonamiento).
- Razonamiento multi-paso y respuestas con cadena de pensamiento, entrenado específicamente con pérdida sobre el razonamiento y la respuesta.
- Alineación de seguridad: el filtrado con juez argmax busca reforzar trayectorias consideradas seguras según el criterio de Mistral Small 4.
- Capacidades de código, matemáticas y tool calling: no confirmadas en la model card de este checkpoint; deben verificarse contra el modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación en alineación de seguridad: el checkpoint sirve como línea base reproducible para comparar recetas de autoentrenamiento (ThinkSafe con filtrado por juez) frente a SFT con datos anotados por humanos, gracias a que toda la receta (lr, batch, épocas, criterio de filtrado) está documentada.
- Evaluación de razonamiento seguro en modelos de 8B: permite medir cómo evoluciona la tasa de respuestas seguras a lo largo del entrenamiento comparando este step 343 con checkpoints posteriores del mismo run.
- Servido en producción con vLLM: el formato nativo de Mistral se carga con `--tokenizer-mode mistral --config-format mistral --load-format mistral`, lo que facilita integrarlo en pipelines existentes de despliegue de modelos Mistral sin conversión previa.
- Estudio de degradación por SFT intermedio: al ser un checkpoint de época 1 sobre un plan de 2 épocas, es útil para analizar si el filtrado por juez argmax introduce sobreajuste o pérdida de capacidades generales antes de completar el entrenamiento.
- Generación de datos sintéticos de razonamiento seguro: las trayectorias que el modelo produce con etiquetas think pueden reutilizarse como datos de entrenamiento para modelos más pequeños tras pasar un filtro de seguridad.
- Análisis de jueces automáticos: el pipeline permite estudiar la concordancia entre el juez Mistral Small 4 (score argmax) y evaluaciones humanas de seguridad en respuestas con razonamiento explícito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 16 GB de pesos más overhead de KV cache y activaciones; en la práctica, 18-24 GB según longitud de contexto.
- Cuantización a 8 bits (INT8/FP8): alrededor de 8-9 GB de pesos; a 4 bits (GPTQ/AWQ/GGUF Q4): alrededor de 4,5-5 GB de pesos.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con contexto moderado; GPUs de 12-16 GB solo con cuantización de 4-8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 (BF16 con contexto moderado) y en GPUs de 12-16 GB con cuantización (aunque no se publican pesos GGUF en este repo).
- Opciones de despliegue: vLLM con los flags de formato Mistral indicados en la model card (`--tokenizer-mode mistral --config-format mistral --load-format mistral`). Otras opciones (llama.cpp, Ollama, TGI) no están confirmadas en la información disponible y requerirían conversión de pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este checkpoint (Safety_Tuning-Ministral3-8B-Reasoning-SFT-ThinkSafe-...-step343) | 8B | no disponible | Apache 2.0 | SFT de seguridad sobre trayectorias autogeneradas, checkpoint intermedio (época 1) |
| mistralai/Ministral-3-8B-Reasoning-2512 | 8B | no disponible | Apache 2.0 (según el repo derivado) | Modelo base oficial de Mistral AI con modo de razonamiento |
| Otros modelos de 8B con razonamiento (p. ej. familia Qwen3-8B) | 8B | no disponible | variable | Alternativas de la misma categoría; datos no verificados en esta ficha |

## Limitaciones y advertencias

- Es un checkpoint de investigación y un punto intermedio del entrenamiento (step 343 de 686 actualizaciones planificadas), no un modelo final validado.
- No se han publicado evaluaciones de seguridad, benchmarks ni análisis de regresión de capacidades; no hay evidencia en la model card de que el filtrado por juez argmax mejore la seguridad sin degradar otras habilidades.
- El filtrado depende de un juez automático (Mistral Small 4); los sesgos y errores del juez se transmiten al modelo entrenado.
- Riesgo de alucinación inherente a los modelos de razonamiento de 8B; no cuantificado en la información disponible.
- Idiomas soportados y longitud de contexto no documentados en la model card de este checkpoint.
- Licencia Apache 2.0 permite uso comercial, pero el autor lo etiqueta explícitamente como "Research checkpoint"; conviene verificar el cumplimiento de la licencia del modelo base antes de desplegarlo.
- Solo se publican pesos en formato nativo de Mistral; no hay GGUF ni cuantizaciones listas para usar, lo que limita el despliegue en entornos de consumo sin conversión previa.
- El repositorio ocupa 17,9 GB y tiene 0 descargas y 1 like en el momento de la consulta: no hay validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-SFT-ThinkSafe-Newmix-ArgmaxScore1-lr1e-5-2ep-step343
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
- Preprint citado (ThinkSafe): arXiv 2601.23143 (referenciado en la model card; sin URL directa en la información disponible)
