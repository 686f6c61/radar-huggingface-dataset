# roman220220/Qwen4-35B-A3B-gptq-mlx-jang

## Resumen

Qwen4-35B-A3B-gptq-mlx-jang es una cuantización de 4 bits del modelo Qwen4-35B-A3B de Alibaba Qwen, preparada por el usuario roman220220 para su ejecución en MLX, el framework de Apple para Apple Silicon. El modelo base es un transformer de mezcla de expertos (MoE) con 256 expertos enrutados (8 activos por token, unos 3 000 millones de parámetros por token), atención híbrida entre atención lineal y atención dispersa, hiperconexiones, embeddings n-gram por capa y un codificador de visión. Esta versión emplea GPTQ con una receta de bits por componente (atención a 8 bits, atención lineal a 6, experto compartido a 6 y expertos enrutados a 4) para reducir el peso de 114 GB en bf16 a 33,4 GB (34,3 GB con la cabeza MTP).

El objetivo es hacer viable en hardware de consumo (Mac con Apple Silicon) un modelo que en precisión completa requiere varios aceleradores. La cuantización mantiene el codificador de visión a 8 bits y la cabeza de predicción multi-token (MTP) para decodificación especulativa, lo que permite acelerar la generación entre 1,2 y 1,6 veces con dos borradores por paso. El coste en calidad es modesto: un aumento de perplejidad del 1,0 % en texto y del 1,8 % en código respecto al modelo en bf16.

El resultado es relevante para desarrolladores que quieran desplegar localmente un modelo multimodal con capacidades de razonamiento, código y visión, con una API compatible con OpenAI a través de la aplicación LLMTray, sin enviar datos fuera del equipo. La licencia Apache 2.0 del modelo base facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (atención completa + atención lineal Gated DeltaNet), hiperconexiones, embeddings n-gram por capa y codificador de visión |
| Parametros totales | 55 964 571 376 (≈56 000 millones) |
| Parametros activos | ≈3 000 millones por token (8 de 256 expertos enrutados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ 4 bits (expertos enrutados y embeddings n-gram), 6 bits (atención lineal y experto compartido), 8 bits (atención completa, embeddings, cabeza de salida, codificador de visión y cabeza MTP); bf16 en mezcladores de hiperconexión, router y puertas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), cuantización GPTQ; existe una variante GGUF del mismo autor |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina 40 capas: 10 con atención completa (con un indexador QSA) y 30 con atención lineal Gated DeltaNet. Emplea 256 expertos enrutados por capa con 8 activos, un experto compartido y un router, además de hiperconexiones para la mezcla de flujos residuales y embeddings n-gram por capa. Incluye un codificador de visión y una cabeza de predicción multi-token (MTP) destinada a decodificación especulativa. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no se detallan en la información disponible.

Esta cuantización se calibró con GPTQ sobre 128 fragmentos de 512 tokens, mitad de wikitext-2 de entrenamiento y mitad de código Python, capa a capa (cada capa sobre las salidas de las ya cuantizadas) en una A100. Cada experto enrutado vio unas mil tokens de media. Los archivos MLX conservan los códigos, escalas y sesgos propios de GPTQ, evitando la re-derivación de la rejilla que MLX aplicaría por defecto (que habría alterado el 17,7 % de las palabras de código empaquetadas). La cabeza MTP se calibró del mismo modo sobre las salidas de las capas cuantizadas de esta propia build.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) heredado del modelo base.
- Generación y comprensión de código, incluyendo calibración específica sobre Python.
- Capacidades matemáticas y de razonamiento lógico (no verificadas en esta cuantización).
- Visión: pipeline image-text-to-text con codificador de visión a 8 bits; describe imágenes correctamente (las características del codificador MLX coinciden con las de HF transformers a coseno 0,992).
- Decodificación especulativa mediante la cabeza MTP, con 66 % de aceptación del primer borrador en texto inglés y 83 % en Python.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling y function calling: no confirmado en la información disponible.

## Casos de uso

- Asistencia de código en local: el modelo puede generar y revisar código Python en un Mac sin conexión, con una perplejidad en código solo un 1,8 % superior a la del modelo en bf16 y aceleración por decodificación especulativa (hasta 30,3 tokens/s en A100 con dos borradores).
- Análisis de imágenes en el dispositivo: gracias al codificador de visión a 8 bits, puede describir y razonar sobre capturas, diagramas o fotografías sin subir datos a la nube, útil en entornos con requisitos de privacidad.
- Agentes de programación locales: integrable en LLMTray con API compatible con OpenAI, permite conectar asistentes de código que operan completamente en el equipo.
- Documentación técnica y resúmenes: con capacidad de contexto largo (longitud exacta no disponible), adecuado para resumir repositorios o manuales extensos.
- Prototipado de investigación en MoE: al ser una build MLX con GPTQ por componente, sirve para estudiar el impacto de recetas de bits mixtas en calidad y velocidad.
- Despliegue en estaciones de trabajo Apple Silicon: con las tablas de embeddings n-gram mapeadas en disco (unos 22 GB de pesos en memoria), permite ejecutar un modelo de 56 000 millones de parámetros totales en un solo equipo.
- Evaluación comparativa de cuantizaciones: útil para medir la degradación de perplejidad y la tasa de aceptación especulativa frente a bf16 en tareas de texto y código.

## Benchmarks y rendimiento

Perplejidad medida por el autor (40 × 512 tokens):

| Modelo | Tamano | PPL texto | vs bf16 | PPL codigo | vs bf16 |
|---|---|---|---|---|---|
| bf16 (HF transformers) | 114 GB | 9,036 | — | 2,408 | — |
| Esta build (MLX) | 33,4 GB | 9,130 | +1,0 % | 2,450 | +1,8 % |

Velocidad de generación (tokens/s, 256 tokens tras el prompt, mediana de dos ejecuciones, A100 con mlx[cuda]):

| Borradores por paso | Codigo | Prosa | Razonamiento |
|---|---|---|---|
| Ninguno | 21,3 | 21,2 | 20,7 |
| 1 | 28,2 | 24,7 | 28,0 |
| 2 | 30,3 | 26,3 | 33,3 |
| 3 | 24,9 | 23,4 | 29,5 |
| Adaptativo hasta 3 | 28,5 | 26,9 | 30,9 |

Tasa de aceptación del primer borrador (greedy, texto reservado): 66 % en inglés (wikitext-2), 83 % en Python. Los benchmarks del modelo base (MMLU, HumanEval, GSM8K, etc.) son los publicados por Qwen para la versión bf16 y no se han re-ejecutado sobre esta cuantización; no se dispone de sus cifras en la información proporcionada.

## Requisitos de hardware

- VRAM/peso en memoria: 33,4 GB de pesos (34,3 GB con la cabeza MTP). Con las tablas de embeddings n-gram mapeadas en disco mediante `--mmap-lookup-tables` del fork ipsupport-llc/mlx-lm, quedan unos 22 GB de pesos en memoria.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada suficiente; el autor midió en una NVIDIA A100 con el backend CUDA de MLX, aunque advierte que un Mac diferirá.
- GPU de consumo: cabe en Mac con 32 GB o más de memoria unificada si se usa el mapeo en disco; sin él, requiere al menos 34 GB.
- Opciones de despliegue: MLX (librería mlx), aplicación LLMTray para macOS con API compatible con OpenAI, y el fork ipsupport-llc/mlx-lm (soporte de la cabeza Qwen4 MTP en `mlx_lm.generate` y `mlx_lm.server`). Para Windows o llama.cpp existe la variante GGUF del mismo autor.
- Latencia y throughput: 20,7–21,3 tokens/s sin borradores y hasta 33,3 tokens/s con dos borradores en A100; no se han medido velocidad ni memoria en Mac para esta build.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (bf16) | ≈56 000 M (≈3 000 M activos) | no disponible | Apache 2.0 | Hugging Face | Referencia de calidad; 114 GB, requiere hardware de datacenter |
| Esta build (GPTQ MLX) | ≈56 000 M (≈3 000 M activos) | no disponible | Apache 2.0 | Hugging Face | 33,4 GB, +1,0 % PPL texto, +1,8 % PPL código, decodificación especulativa |
| Qwen4-35B-A3B-GGUF-jang-imatrix | ≈56 000 M (≈3 000 M activos) | no disponible | Apache 2.0 | Hugging Face | Variante GGUF del mismo autor para llama.cpp y Windows |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce una degradación medible: +1,0 % de perplejidad en texto y +1,8 % en código respecto a bf16; los benchmarks del modelo base no se han re-ejecutado sobre esta build.
- Los sesgos del modelo base no se documentan en la información disponible; al ser un modelo entrenado por Qwen, cabe esperar los sesgos habituales de los corpus web, no evaluados aquí.
- Riesgo de alucinación inherente al modelo base; no se han realizado evaluaciones específicas de fidelidad sobre esta cuantización.
- La longitud de contexto y los idiomas soportados no se especifican; conviene verificarlos contra la model card del modelo base antes de usarlo en producción.
- El rendimiento y el consumo de memoria en Mac no se han medido para esta build; las cifras de velocidad proceden de una A100 con backend CUDA de MLX.
- La decodificación especulativa requiere el fork ipsupport-llc/mlx-lm con soporte de la cabeza Qwen4; versiones anteriores cargan el modelo sin ella y pierden la aceleración.
- El mapeo en disco de las tablas n-gram depende de dicho fork; sin él, el modelo necesita los 34,3 GB completos en memoria.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo cuantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roman220220/Qwen4-35B-A3B-gptq-mlx-jang
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GGUF: https://huggingface.co/roman220220/Qwen4-35B-A3B-GGUF-jang-imatrix
- Fork MLX con soporte Qwen4 MTP: https://github.com/ipsupport-llc/mlx-lm
- Pull request del soporte MTP: https://github.com/ipsupport-llc/mlx-lm/pull/71
- LLMTray para macOS: https://www.ipsupport.us/llmtray/
- LLMTray para Windows: https://github.com/ipsupport-llc/llmtray-windows
- Descarga de LLMTray: https://github.com/ipsupport-llc/llmtray/releases/latest/download/LLMTray-Full.dmg
