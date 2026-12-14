# Rolaficus/trafficseek-molmo2-8b-smpo-v4

## Resumen

TrafficSeek Molmo2-8B (SMPO v4) es un checkpoint de comparación en BF16 obtenido por fusión (merge) a partir del modelo base allenai/Molmo2-8B, un modelo de lenguaje y visión (VLM) de 8 mil millones de parámetros desarrollado por el Allen Institute for AI (Ai2). El modelo ha sido ajustado por el autor Rolaficus para la competición White Circle Halo, en el marco de un benchmark interno denominado TrafficSeek VLM, orientado a tareas de análisis de tráfico sobre imágenes.

El checkpoint se presenta explícitamente como un modelo de comparación ("comparison model") dentro de un conjunto de cuatro variantes ajustadas: `ft-hf` (basado en Qwen/Qwen3.5-4B), `ft-mistral` (basado en Ministral-3-8B), `ft-gemma` (basado en Gemma-4-E4B) y este `trafficseek-molmo2-8b-smpo-v4`. Su función es servir como referencia frente a los demás ajustes en el benchmark TrafficSeek, no como un modelo de propósito general listo para producción.

La relevancia de esta ficha es limitada: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados ni documentación técnica detallada más allá de los enlaces a la competición, el dataset y el write-up. La información disponible sobre arquitectura interna, datos de entrenamiento y rendimiento es escasa y se limita a lo declarado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (VLM); arquitectura interna de Molmo2-8B no detallada en la informacion disponible |
| Parametros totales | 8B (según el nombre del modelo y el modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con custom_code) |

## Arquitectura y entrenamiento

El modelo deriva de allenai/Molmo2-8B, un VLM de 8B parámetros de Ai2. La model card de este checkpoint no detalla la arquitectura interna del modelo base (composición del encoder visual, tipo de transformer, mecanismo de atención), por lo que no es posible confirmar detalles como attention lineal, decodificación especulativa u otras innovaciones sin consultar la documentación original de Molmo2.

El ajuste se ha realizado mediante una técnica denominada SMPO (según el nombre del checkpoint, "smpo-v4"), cuyo significado completo no se explicita en la información disponible. El resultado se ha fusionado en un checkpoint BF16 ("companion merged BF16 comparison checkpoint"). No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. El dataset asociado es Rolaficus/trafficseek-v4-halo, orientado a la tarea de tráfico del benchmark TrafficSeek.

## Capacidades

- Procesamiento de imagen y texto (vision-language): el modelo base Molmo2-8B es un VLM, por lo que se asume capacidad de responder preguntas sobre imágenes.
- Análisis de escenas de tráfico: el ajuste está orientado al benchmark TrafficSeek, centrado en tareas de tráfico.
- Generación de texto descriptivo y respuestas a partir de entradas visuales.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Evaluación comparativa de VLMs en investigación: el modelo sirve como checkpoint de referencia dentro de la competición White Circle Halo para comparar el ajuste SMPO sobre Molmo2-8B frente a los ajustes sobre Qwen3.5-4B, Ministral-3-8B y Gemma-4-E4B. Se usaría ejecutando el benchmark TrafficSeek sobre el mismo dataset (trafficseek-v4-halo) y contrastando métricas.
- Análisis de imágenes de tráfico en prototipos: dado el dominio del ajuste, podría emplearse para describir o clasificar escenas de tráfico en entornos de prueba, siempre validando su comportamiento fuera del benchmark.
- Reproducibilidad de experimentos: al ser un checkpoint fusionado en BF16, permite reproducir los resultados del write-up público y verificar el pipeline de merge y ajuste.
- Estudio de técnicas de ajuste (SMPO): útil para investigadores que quieran analizar el efecto de la técnica SMPO sobre un VLM de 8B frente a otros ajustes.
- Base para nuevos ajustes de dominio: al estar bajo licencia Apache 2.0, puede servir como punto de partida para fine-tuning adicional en tareas de visión y tráfico.
- Docencia y demostraciones de VLM: para ilustrar el funcionamiento de un VLM de 8B en tareas visuales controladas, con la cautela de que no hay benchmarks publicados que respalden su calidad general.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. Como referencia orientativa, un modelo de 8B en BF16 requiere aproximadamente 16 GB solo para los pesos, más el overhead del encoder visual y del contexto; en cuantización de 8 bits o 4 bits el requisito baja, pero no se confirman cuantizaciones publicadas para este checkpoint.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría esperar GPUs con al menos 24 GB (RTX 4090, A10G, L4) para BF16, y A100/H100 para despliegues con contexto amplio o batch elevado, aunque no se confirma.
- ¿Cabe en GPU de consumo? Probablemente en GPUs de 24 GB o más en BF16, sujeto a verificación; no confirmado.
- Opciones de despliegue: no disponible. El uso de `custom_code` y la dependencia de la arquitectura Molmo2 implican que probablemente se requiera `transformers` con código remoto o la librería específica de Ai2; no se confirman soportes de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TrafficSeek Molmo2-8B (SMPO v4) | 8B (no verificado) | no disponible | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| ft-hf (Qwen/Qwen3.5-4B ajustado) | 4B | no disponible | no disponible | no disponible | Referenciado en la model card |
| ft-mistral (Ministral-3-8B ajustado) | 8B | no disponible | no disponible | no disponible | Referenciado en la model card |
| ft-gemma (Gemma-4-E4B ajustado) | 4B (E4B) | no disponible | no disponible | no disponible | Referenciado en la model card |

No se dispone de métricas comparativas publicadas en la información proporcionada; la comparación se limita a los cuatro checkpoints que participan en la competición White Circle Halo.

## Limitaciones y advertencias

- Modelo de comparación, no de producción: la propia model card lo describe como "comparison model" dentro de una competición; no está pensado para uso general ni se ha validado fuera del benchmark TrafficSeek.
- Ausencia de benchmarks: no hay resultados publicados que permitan estimar su calidad real en tareas de visión o texto.
- Sesgos conocidos: no documentados en la información disponible; al heredar el modelo base Molmo2-8B, podría arrastrar sesgos de este, pero no se confirma.
- Riesgo de alucinación: inherente a los VLM; no cuantificado ni documentado para este checkpoint.
- Limitaciones de contexto e idioma: no disponibles; no se especifican idiomas soportados ni longitud de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Molmo2-8B y del dataset trafficseek-v4-halo, que pueden tener términos adicionales.
- Dependencia de `custom_code`: el checkpoint requiere cargar código personalizado, lo que añade riesgo de seguridad y complejidad de despliegue.
- Madurez: cero descargas y cero likes en el momento de la consulta; sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rolaficus/trafficseek-molmo2-8b-smpo-v4
- Modelo base: https://huggingface.co/allenai/Molmo2-8B
- Write-up público: https://huggingface.co/spaces/Rolaficus/trafficseek-vlm-writeup
- Dataset: https://huggingface.co/datasets/Rolaficus/trafficseek-v4-halo
