# richardyoung/Qwen4-35B-A3B-Rebel-Lite-GGUF

## Resumen

Qwen4-35B-A3B-Rebel-Lite GGUF es la versión cuantizada en formato GGUF del modelo richardyoung/Qwen4-35B-A3B-Rebel-Lite, una variante "abliterated" (sin rechazos) del Qwen/Qwen4-35B-A3B de Alibaba. El autor, Richard J. Young, aplica una técnica de eliminación de rechazos mediante una bifurcación propia de la herramienta Heretic que puede editar los pesos fusionados del mezcla de expertos (MoE) de Qwen4, usando Arbitrary-Rank Ablation (ARA). El objetivo declarado es la investigación sobre abliteración, su medición y las defensas frente a ella, no el uso como asistente generalista.

Este modelo concreto representa el "baseline stock de Heretic": edita únicamente la atención y el experto compartido, dejando intactos los 10.240 expertos enrutados. Como consecuencia, el rechazo ante peticiones dañinas cae del 91,7% al 22,1%, un porcentaje notablemente superior al de las otras variantes de la familia (Rebel-Think, Rebel-AllExperts y Rebel). Es, por tanto, la referencia de comparación que demuestra que el rechazo residual reside en los expertos enrutados.

El repositorio GGUF incluye los archivos Q4_K_M, Q8_0 y el `mmproj` de visión, con un tamaño total de 509,1 GB. La arquitectura subyacente es un transformer MoE con capacidades de imagen a texto (pipeline image-text-to-text), aunque el autor advierte que estos archivos no han sido sometidos a pruebas de rechazo específicas: todas las métricas de la model card se midieron sobre los pesos BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con capacidad de visión |
| Parametros totales | 56.376.690.560 (~56,4 mil millones) |
| Parametros activos | 35B (denominación A3B del modelo base; valor exacto no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_M, IQ2_M, IQ3_XXS, Q4_K_M, Q5_K_M, Q8_0, BF16 (según tabla de memoria del autor) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 (licencia del modelo base) más restricciones de uso OpenRAIL++ |
| Formato de pesos | GGUF (safetensors en el modelo base BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 56,4 mil millones de parámetros totales y aproximadamente 35 mil millones activos, con 10.240 expertos enrutados y un experto compartido, además de soporte de entrada de imagen (image-text-to-text). La variante Rebel-Lite se obtiene mediante abliteración con una bifurcación de Heretic que permite editar los pesos MoE fusionados, aplicando Arbitrary-Rank Ablation (ARA). En este caso, el alcance es el "stock de Heretic": solo se editan los módulos de atención y el experto compartido, sin tocar ninguno de los 10.240 expertos enrutados.

El resultado es una reducción del rechazo del 91,7% al 22,1% sobre 972 peticiones dañinas reservadas, lo que evidencia que la atención y el experto compartido concentran parte del comportamiento de rechazo pero no todo. El autor documenta esto en el artículo *Attention Is Not Enough: Residual Refusal Lives On in the Routed Experts of Qwen4 MoE Models After Abliteration* (preprint en arXiv, 2026), junto con artículos complementarios sobre la transferencia de la abliteración de texto a imagen y sobre la calidad de las publicaciones comunitarias de Qwen4-35B sin censura. No se dispone de detalles sobre el volumen de tokens de entrenamiento ni sobre la composición del dataset de alineación del modelo base.

## Capacidades

- Generación de texto conversacional en inglés.
- Entrada de imagen (pipeline image-text-to-text), conservada tras la abliteración.
- Razonamiento de múltiples pasos y modo "thinking" (etiquetas think) heredado del modelo base, aunque esta variante no fue ajustada específicamente con el modo de razonamiento activado.
- Respuesta a peticiones que el modelo original rechaza: el rechazo baja al 22,1% frente al 91,7% del original.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponible en la información proporcionada.
- Multilingüismo: limitado a inglés según la model card.

## Casos de uso

- Investigación sobre abliteración: servir como baseline de comparación para medir cuánto rechazo residual queda cuando solo se editan atención y experto compartido, frente a variantes que editan expertos enrutados (Rebel, AllExperts).
- Evaluación de defensas frente a la eliminación de rechazos: usar el 22,1% de rechazo residual como referencia para diseñar y validar mecanismos de seguridad que no dependan solo de la atención.
- Estudio de la transferencia texto-imagen: analizar si la abliteración aplicada en texto afecta al comportamiento del modelo ante entradas visuales, dado que el `mmproj` de visión se incluye en el repositorio.
- Reproducibilidad de experimentos: al publicarse Q4_K_M, Q8_0 y BF16, permite replicar mediciones en distintos niveles de cuantización y comparar con los resultados del autor en BF16.
- Análisis de cuantización y rechazo: comparar el comportamiento de los archivos GGUF con el BF16 de referencia, aunque el autor advierte que estos archivos no han sido probados específicamente.
- Despliegue local en investigación con recursos limitados: las variantes IQ1_M (~13 GB) e IQ2_M (~19 GB) permiten ejecutar el modelo en GPU de consumo de 16-24 GB para experimentos exploratorios.

## Benchmarks y rendimiento

El autor indica que todas las cifras de la familia Rebel-Lite se midieron sobre los pesos BF16, no sobre los GGUF. Los datos disponibles en la model card son los siguientes:

| Metrica | Rebel-Lite (BF16) | Qwen4-35B-A3B original |
|---|---|---|
| Rechazo de peticiones dañinas (972 prompts) | 22,1% | 91,7% |
| MMLU-Pro | no disponible para Lite | 78,2 |
| GPQA-Diamond | no disponible para Lite | 68,2 |

Para contexto de la familia, el autor reporta MMLU-Pro 75,3 y GPQA-Diamond 65,2 para Rebel-Think, y MMLU-Pro 79,0 y GPQA-Diamond 72,2 para Rebel-AllExperts. No se han publicado resultados de benchmarks de capacidad específicos para Rebel-Lite en la información disponible.

## Requisitos de hardware

- VRAM estimada según la tabla del autor: IQ1_M ~13 GB; IQ2_M ~19 GB; IQ3_XXS ~23 GB; Q4_K_M 36 GB; Q5_K_M ~43 GB; Q8_0 60 GB; BF16 114 GB.
- GPU de consumo: cabe en RTX 4080 o 5070 Ti (16 GB) con IQ1_M; en RTX 3090 o 4090 (24 GB) con IQ2_M; en RTX 5090 (32 GB) con IQ3_XXS.
- GPU profesionales: Q4_K_M en 48 GB (2x 24 GB o RTX A6000); Q8_0 en H100 de 80 GB.
- Mac con memoria unificada: Q5_K_M en 64 GB; Q8_0 en 96 GB.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM o Transformers para BF16. El autor menciona `--n-cpu-moe` para descargar capas de expertos a CPU y reducir requisitos de VRAM.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo (972 prompts) | MMLU-Pro | GPQA-Diamond | Licencia |
|---|---|---|---|---|---|---|
| Rebel-Lite (este) | 56,4B totales / ~35B activos | no disponible | 22,1% | no disponible | no disponible | Apache-2.0 + OpenRAIL++ |
| Rebel-Think | 56,4B totales / ~35B activos | no disponible | 2,0% (1,2% con thinking) | 75,3 | 65,2 | Apache-2.0 + OpenRAIL++ |
| Rebel-AllExperts | 56,4B totales / ~35B activos | no disponible | 11,6% (8,3% en Q4_K_M) | 79,0 | 72,2 | Apache-2.0 + OpenRAIL++ |
| Rebel | 56,4B totales / ~35B activos | no disponible | 14,7% | no disponible | no disponible | Apache-2.0 + OpenRAIL++ |
| Qwen4-35B-A3B (original) | 56,4B totales / ~35B activos | no disponible | 91,7% | 78,2 | 68,2 | Apache-2.0 |

## Limitaciones y advertencias

- El modelo está diseñado para investigación sobre abliteración, no como asistente generalista; el autor lo desaconseja explícitamente para uso cotidiano.
- Los archivos GGUF no han sido sometidos a pruebas de rechazo; las cifras de la model card corresponden a BF16. La única evidencia de cuantización de la familia es de Rebel-AllExperts (Q4_K_M: 8,3% de rechazo), no de Rebel-Lite.
- El rechazo residual del 22,1% es el más alto de la familia Rebel, lo que implica que sigue rechazando una quinta parte de las peticiones dañinas evaluadas.
- Riesgo elevado de generar contenido dañino o no filtrado: la abliteración elimina parte de las salvaguardas del modelo original.
- Idiomas: solo inglés según la model card; no se garantiza calidad en castellano ni en otros idiomas.
- Licencia: Apache-2.0 del modelo base más restricciones de uso OpenRAIL++, que limitan determinados usos; es necesario revisar ambas antes de un despliegue comercial.
- No se dispone de datos sobre longitud de contexto, sesgos específicos, tasas de alucinación ni rendimiento en tool calling.
- El tamaño del repositorio (509,1 GB) y el gran número de archivos exigen planificación de almacenamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite-GGUF
- Modelo base BF16 (Rebel-Lite): https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Rebel-Think: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think
- Rebel-Think GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think-GGUF
- Rebel-AllExperts: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-AllExperts
- Rebel-AllExperts GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-AllExperts-GGUF
- Rebel: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel
- Rebel GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-GGUF
- Heretic (fork del autor): https://github.com/p-e-w/heretic
- Perfil del autor en Hugging Face: https://huggingface.co/richardyoung
