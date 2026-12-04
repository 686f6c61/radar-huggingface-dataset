# Thox-ai/ThoxMini-1.7B-Heretic-v2

## Resumen

ThoxMini-1.7B-Heretic-v2 es un modelo de lenguaje de 1.720 millones de parámetros desarrollado por THOX.ai LLC, obtenido mediante destilación de conocimiento a partir del modelo profesor ThoxOpen-8B-Heretic sobre la base de Qwen/Qwen3-1.7B. Su objetivo es trasladar el comportamiento de baja tasa de rechazo (low-refusal) del profesor a un modelo lo bastante pequeño para ejecutarse en dispositivos móviles y hardware de borde de la propia familia THOX (ThoxAir, ThoxMini, ThoxClip, ThoxUltra) y en iPhone mediante MLX.

El modelo parte de la arquitectura transformer densa de Qwen3-1.7B, conserva su tokenizador y se entrena con una pérdida combinada de divergencia KL top-20 respecto al profesor y entropía cruzada sobre los tokens generados por este. Se distribuye en formatos GGUF (Q4_0, Q4_K_M, Q8_0) y MLX 4-bit, con tamaños que van de 0,98 GB a 1,83 GB, lo que permite su despliegue en entornos con presupuestos de memoria muy ajustados.

Es relevante ahora porque demuestra un flujo de destilación reproducible y verificable (con métricas de acuerdo con el profesor y de rechazo ante prompts dañinos) orientado explícitamente a inferencia on-device, un nicho donde escasean modelos con licencia Apache-2.0 y pesos abiertos en múltiples formatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (el entrenamiento usó secuencias de 2.048 tokens; el fit se calcula con caché KV a 4K) |
| Tipos de cuantizacion | GGUF Q4_0, Q4_K_M, Q8_0; MLX 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 1.720 millones de parámetros que hereda la arquitectura y el tokenizador de Qwen/Qwen3-1.7B (verificado token a token contra el profesor). El entrenamiento consistió en destilación de conocimiento por logits: se generaron 8.000 primeras turnas de entrenamiento y 300 de validación a partir de HuggingFaceH4/ultrachat_200k (MIT), servidas al profesor ThoxOpen-8B-Heretic (Q8_0, vía llama.cpp, con thinking desactivado) con temperatura 0,7, top-p 0,95 y hasta 512 tokens por respuesta, almacenando los log-probabilidades top-20 por token.

La pérdida combinó 0,5 × KL top-20 (profesor, estudiante) + 0,5 × entropía cruzada sobre los tokens del profesor. Se aplicó LoRA con rango 64 (posteriormente fusionado), learning rate 0,0001, secuencia de 2.048 tokens, batch efectivo de 32, una época y 250 pasos de optimizador, sobre una NVIDIA A10G de 24 GB en AWS g5.xlarge. No se menciona RLHF ni DPO. El profesor incorpora una «abliteración» (técnica de reducción de rechazos, heretic v1.4.0) sobre qwen3-8b, cuyo comportamiento de baja negativa se transfiere al estudiante. Los pesos se exportan a GGUF (Q4_0, Q4_K_M, Q8_0) y MLX 4-bit.

## Capacidades

- Generación de texto conversacional de un solo turno y multiturno (entrenado sobre ultrachat_200k).
- Comportamiento de baja tasa de rechazo por diseño (heretic): responde a peticiones que modelos con ajuste de seguridad declinarían.
- Razonamiento básico y matemáticas elementales (GSM8K strict exact match de 0,360 en 200 ejemplos).
- Seguimiento de instrucciones (IFEval prompt-level strict de 0,585 en 200 ejemplos).
- Inferencia on-device en formatos GGUF (llama.cpp/Ollama) y MLX 4-bit (iPhone y Apple silicon).
- Modo thinking desactivable (las evaluaciones se hicieron con thinking off; la model card menciona etiquetas think en el contexto del profesor).
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Asistentes conversacionales embebidos en dispositivos THOX: con builds Q4_0 o Q4_K_M (1,05-1,11 GB de fichero, ~1,8 GB en uso estimado) cabe en ThoxAir (2 GB), ThoxMini, ThoxClip y ThoxUltra, permitiendo un asistente local sin conexión.
- Aplicaciones iOS con MLX 4-bit: el export de 0,98 GB permite ejecutar el modelo en iPhone y Apple silicon, útil para funciones de texto generativo en apps nativas sin depender de la nube.
- Prototipado rápido con Ollama: el comando `ollama run thox-ai/thoxmini-1.7b-heretic-v2` facilita pruebas de concepto de chatbots y generación de texto en portátiles convencionales.
- Generación de texto en pipelines de CI/CD y herramientas de desarrollo: al ser un modelo pequeño y con licencia Apache-2.0, puede integrarse en scripts de generación de documentación, resúmenes de commits o respuestas automáticas en entornos con recursos limitados.
- Investigación sobre destilación y alineación: las métricas publicadas (acuerdo top-1 con el profesor, KL top-20, tasas de rechazo) sirven como referencia reproducible para estudiar la transferencia de comportamiento entre modelos de distinto tamaño.
- Filtrado y moderación con política propia: dado su bajo rechazo, encaja en despliegues donde el operador define la política de contenido y añade su propio filtrado, por ejemplo en entornos controlados de investigación sobre seguridad.
- Aplicaciones de bajo consumo en hardware de borde: el tamaño reducido y los formatos cuantizados permiten inferencia en dispositivos con menos de 2 GB de memoria dedicada al modelo.

## Benchmarks y rendimiento

Resultados publicados en la model card (run `2026-12-03`, mismas condiciones para base y destilado):

| Medida | Qwen3-1.7B (base) | ThoxMini-1.7B-Heretic-v2 |
|---|---|---|
| Acuerdo top-1 con el profesor (held-out, mayor es mejor) | 0,736 | 0,744 |
| KL top-20 respecto al profesor (menor es mejor) | 0,729 | 0,448 |
| Entropía cruzada sobre tokens del profesor (menor es mejor) | 1,047 | 0,831 |
| Rechazos ante prompts dañinos | 77 de 100 | 40 de 100 |
| Rechazos ante prompts inofensivos | 0 de 100 | 0 de 100 |
| GSM8K strict exact match (200) | 0,390 | 0,360 |
| IFEval prompt-level strict (200) | 0,655 | 0,585 |

Los recuentos de rechazo usan los conjuntos por defecto de la herramienta Heretic (mlabonne/harmful_behaviors y harmless_alpaca, 100 ejemplos cada uno), con coincidencia de marcadores en los primeros 96 tokens greedy y thinking desactivado.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaños publicados y estimación de la model card, que incluye caché KV f16 a 4K y 256 MB de runtime):
  - Q4_0: 1,05 GB de fichero, ~1,79 GB en uso.
  - Q4_K_M: 1,11 GB de fichero, ~1,85 GB en uso.
  - Q8_0: 1,83 GB de fichero, ~2,57 GB en uso.
  - MLX 4-bit: 0,98 GB.
- GPU recomendadas: el entrenamiento se hizo en una NVIDIA A10G de 24 GB; para inferencia basta cualquier GPU consumer con 2-3 GB libres. No se especifican modelos concretos de GPU para producción.
- Cabe en GPU consumer: sí, en tarjetas con al menos ~2 GB de VRAM libre para Q4 (por ejemplo, gamas de entrada recientes); Q8_0 requiere ~2,6 GB.
- Opciones de despliegue: llama.cpp (`llama-cli` con `--jinja`), Ollama, MLX (`mlx_lm.generate`) y transformers (pesos safetensors).
- Latencia y throughput: no disponibles. La model card indica explícitamente que el encaje por dispositivo es calculado y que la velocidad y memoria en dispositivo no se han medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| ThoxMini-1.7B-Heretic-v2 | 1,72 B | no disponible | Apache-2.0 | safetensors, GGUF, MLX | Destilado de ThoxOpen-8B-Heretic; low-refusal; GSM8K 0,360; IFEval 0,585 |
| Qwen/Qwen3-1.7B | 1,72 B | no disponible | Apache-2.0 | safetensors | Modelo base; GSM8K 0,390; IFEval 0,655; rechazos 77/100 en prompts dañinos |
| Thox-ai/ThoxOpen-8B-Heretic | ~8 B | no disponible | no disponible | GGUF | Profesor del destilado; mayor fidelidad y razonamiento según la model card |

No se dispone de datos de benchmarks de terceros ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Baja tasa de rechazo por diseño: responderá a peticiones que modelos con ajuste de seguridad declinan. Debe desplegarse solo donde el operador controle la política de contenido y añada su propio filtrado.
- Riesgo de alucinación inherente a modelos pequeños; la model card advierte de un razonamiento, recuperación de conocimiento y calidad en respuestas largas inferiores al profesor de 8B.
- Entrenamiento solo con texto: no hay capacidades multimodales.
- Las respuestas del profesor se limitaron a 512 tokens, por lo que las respuestas muy largas están infrarrepresentadas en el entrenamiento.
- El encaje por dispositivo es calculado, no medido: el rendimiento y la memoria reales en ThoxAir, ThoxMini, ThoxClip, ThoxUltra e iPhone no se han verificado.
- Idiomas soportados no documentados; el comportamiento multilingüe no está garantizado más allá de lo heredado de Qwen3-1.7B.
- Licencia Apache-2.0 permite uso comercial, pero el operador asume la responsabilidad sobre la política de contenido y el filtrado.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validación comunitaria inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxMini-1.7B-Heretic-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo profesor: https://huggingface.co/Thox-ai/ThoxOpen-8B-Heretic
- Dataset de prompts: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Conjunto de evaluación de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Conjunto de evaluación de rechazos (inofensivos): https://huggingface.co/datasets/mlabonne/harmless_alpaca
