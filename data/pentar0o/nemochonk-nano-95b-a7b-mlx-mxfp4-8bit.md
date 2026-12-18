# Pentar0o/NemoChonk-Nano-95B-A7B-MLX-MXFP4-8bit

## Resumen

NemoChonk Nano 95B-A7B MLX MXFP4 8bit es una conversión al formato MLX del modelo Mistral 5 Nano Preview de Mistral AI, orientada a ejecución local en Apple Silicon. El modelo original es un Mixture-of-Experts de 95,2 mil millones de parámetros totales con 6,7 mil millones activos por token, y esta variante conserva los bytes MXFP4 nativos de los expertos enrutados sin recuantizarlos, mientras que el tronco denso (capas lineales y embeddings) se cuantiza en 8 bits con grupos de 64.

La conversión es solo de texto: descarta el codificador de imágenes y la cabeza de predicción multi-token del repositorio original. El repositorio pesa 53,3 GB y ocupa unos 50 GB en memoria tras la carga, con picos de 64 GB, por lo que el autor recomienda un mínimo razonable de 96 GB de memoria unificada.

Su relevancia radica en que permite ejecutar un modelo MoE de casi 100 mil millones de parámetros en hardware Apple Silicon con un rendimiento medido de 48,7 tokens por segundo en generación y 94,5 % en HumanEval, manteniendo la fidelidad de los pesos de los expertos respecto al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (28 bloques × 512 expertos enrutados) |
| Parametros totales | 95,2 mil millones |
| Parametros activos | 6,7 mil millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados en MXFP4 nativo (E2M1 de 4 bits, escala E8M0 por grupo de 32); tronco denso en cuantización afín MLX de 8 bits con grupos de 64; pesos de lectura, escritura y retención de residuo en F32 |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts con 28 bloques y 512 expertos enrutados por bloque, con 6,7 mil millones de parámetros activos por token sobre un total de 95,2 mil millones. Esta conversión conserva los bytes MXFP4 originales de los expertos enrutados bit a bit, sin recuantificación: valores E2M1 en 4 bits con una escala E8M0 por cada grupo de 32, apilados por bloque. El tronco denso, que incluye las capas lineales y los embeddings, se cuantiza en 8 bits con grupos de 64 a partir del BF16 original. Los pesos de lectura, escritura y retención de residuo amplio se precalculan en F32.

La conversión descarta el codificador de imágenes y la cabeza de predicción multi-token del repositorio original, por lo que el resultado es un modelo solo de texto. El tokenizador (`tokenizer.json`) tiene un vocabulario verificado idéntico a `tekken.json` v15, con 1.000 tokens especiales y 261.144 tokens ordinarios. La plantilla de chat (`chat_template.jinja`) sigue el formato de instrucción v15 de `mistral-common` e incluye el parámetro `reasoning_effort` con los niveles low, high y max. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables mediante `reasoning_effort` (low, high, max).
- Generación de código: 155 de 164 problemas resueltos en HumanEval (94,5 %) a temperatura 0 y esfuerzo low.
- Soporte de llamadas a herramientas: 89 de 96 en 32 casos jugados tres veces.
- Razonamiento multi-paso y uso de agentes, derivado del soporte de llamadas a herramientas y del modo de deliberación.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión y audio: no disponibles; el codificador de imágenes fue descartado en esta conversión.
- Compatibilidad con la API de OpenAI y Anthropic a través de Tohru AI Engine (portage Swift no publicado).

## Casos de uso

- Generación de código en local sobre Apple Silicon: con 94,5 % en HumanEval y 48,7 tokens por segundo, el modelo es adecuado para asistentes de programación ejecutados íntegramente en un Mac Studio, sin depender de servicios en la nube.
- Automatización de agentes con llamadas a herramientas: el soporte medido de tool calling (89/96) permite integrar el modelo en flujos de agente que consultan APIs, ejecutan comandos o encadenan pasos de razonamiento.
- Procesamiento de documentos largos: la lectura de prompts de 16.000 tokens a 2.100-2.200 tokens por segundo hace viable el análisis de documentos extensos en local, siempre que se confirme la ventana de contexto completa.
- Asistencia de razonamiento con esfuerzo configurable: los niveles low, high y max permiten ajustar la profundidad de deliberación según la tarea, útil para problemas matemáticos o de planificación donde se requiere más cómputo de razonamiento.
- Desarrollo y depuración de pipelines MLX: al ser una conversión verificada con la propuesta de integración a mlx-lm, sirve como referencia para probar arquitecturas MoE en el ecosistema MLX.
- Investigación sobre cuantización MXFP4: la preservación bit a bit de los expertos permite estudiar el impacto de la cuantización del tronco denso frente a los expertos enrutados sin alterar estos últimos.
- Despliegue privado con requisitos de soberanía de datos: la ejecución local en hardware propio evita el envío de datos a terceros, relevante en entornos con restricciones de confidencialidad.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| HumanEval | 155/164 (94,5 %) | 164 problemas, temperatura 0, esfuerzo de reflexión low |
| Llamadas a herramientas | 89/96 | 32 casos jugados 3 veces |
| Generación | 48,7 tokens/s | Mac Studio M5 Ultra 96 GB, Tohru AI Engine, 18/12/2026 |
| Lectura de prompt de 16.000 tokens | ~2.100-2.200 tokens/s | Mac Studio M5 Ultra 96 GB |

El autor indica que el rendimiento es idéntico en las tres variantes (BF16, 6 bits y 8 bits) porque depende del número de pesos activos por token y no de la precisión del tronco. No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- Memoria: 50 GB ocupados tras la carga, con pico de 64 GB; el autor recomienda un mínimo razonable de 96 GB de memoria unificada.
- Hardware objetivo: Apple Silicon; las mediciones se realizaron en un Mac Studio M5 Ultra de 96 GB.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el formato MLX está orientado a Apple Silicon y no se proporcionan datos para GPUs NVIDIA.
- Opciones de despliegue: MLX mediante la propuesta de integración a mlx-lm (PR #2203, revisión `2c56535`), con `mlx_lm.load("<carpeta>")`; portage Swift para mlx-swift-lm usado por Tohru AI Engine (API compatible con OpenAI y Anthropic), no publicado.
- Latencia y throughput: 48,7 tokens/s en generación y ~2.100-2.200 tokens/s en lectura de prompts de 16.000 tokens en el hardware citado.
- Nota de compatibilidad: la arquitectura `nemochonk` no está en una versión publicada de mlx-lm; los nombres de tensores siguen la propuesta #2203 y no se garantiza compatibilidad con su versión final.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk Nano 95B-A7B MLX MXFP4 8bit (esta variante) | 95,2 B / 6,7 B | no disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face, formato MLX |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (original) | 95,2 B / 6,7 B | no disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face; incluye codificador de imágenes y cabeza de predicción multi-token |
| NemoChonk-Nano-95B-A7B-MLX-MXFP4-BF16 | 95,2 B / 6,7 B | no disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face; tronco en BF16, ~6 GB más de memoria |
| NemoChonk-Nano-95B-A7B-MLX-MXFP4-6bit | 95,2 B / 6,7 B | no disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face; tronco en 6 bits, ~6 GB menos de memoria |

Las tres variantes MLX comparten los expertos MXFP4 y el mismo rendimiento; difieren únicamente en la precisión del tronco denso y, por tanto, en el consumo de memoria. No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Solo texto: el codificador de imágenes y la cabeza de predicción multi-token del repositorio original fueron descartados en esta conversión.
- Compatibilidad no garantizada: la arquitectura `nemochonk` no está en una versión publicada de mlx-lm y los nombres de tensores siguen una propuesta abierta (PR #2203); la compatibilidad con su versión final no está asegurada.
- Comportamiento con temperatura 0: a temperatura 0 y esfuerzo high, el modelo puede deliberar durante mucho tiempo en tareas de programación; Mistral recomienda `temperature` 1.0, `top_p` 1.0 y `min_p` 0.005.
- Restricciones de licencia: los pesos están bajo la Mistral 5 Ecosystem Open-Weight License; el archivo `LICENSE.md` debe conservarse en toda copia y las condiciones de uso comercial deben consultarse en dicho documento.
- Riesgo de alucinación y sesgos: no se proporcionan datos específicos en la información disponible.
- Idiomas soportados y longitud de contexto: no disponibles; deben verificarse antes de usar el modelo en producción con requisitos concretos.
- Requisito de memoria elevado: 96 GB de memoria unificada como mínimo razonable, lo que restringe su despliegue a equipos Apple Silicon de gama alta.
- El recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pentar0o/NemoChonk-Nano-95B-A7B-MLX-MXFP4-8bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante BF16: https://huggingface.co/Pentar0o/NemoChonk-Nano-95B-A7B-MLX-MXFP4-BF16
- Variante 6 bits: https://huggingface.co/Pentar0o/NemoChonk-Nano-95B-A7B-MLX-MXFP4-6bit
- Propuesta de integración en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2203
