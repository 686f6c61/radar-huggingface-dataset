# richardyoung/Qwen4-35B-A3B-Rebel

## Resumen

Qwen4-35B-A3B-Rebel es una variante "abliterated" (sin mecanismos de rechazo) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el desarrollador independiente Richard J. Young (richardyoung) en Hugging Face. El objetivo declarado no es ofrecer un asistente de propósito general, sino servir como material de investigación sobre ablación de rechazos en modelos de mezcla de expertos (MoE): el autor publica una familia de cuatro variantes que editan distintos subconjuntos de pesos para medir dónde reside la capacidad de rechazo residual tras la abliteración.

La innovación metodológica es que, en lugar de limitarse a editar la atención y el experto compartido, esta variante modifica también los 4 expertos por capa que el router activa con más frecuencia ante prompts dañinos. Según la model card, solo cambian 29 de los 10.240 expertos enrutados (menos del 1 %), y el porcentaje de rechazo ante prompts dañinos baja del 91,7 % del modelo base al 14,7 %. La variante Rebel-Lite, que no edita ningún experto enrutado, se queda en el 22,1 %, lo que sirve de comparación para aislar el efecto.

El modelo conserva la entrada de imagen del base (pipeline image-text-to-text) y se distribuye bajo licencia Apache-2.0 con restricciones adicionales OpenRAIL++. Los pesos reales en safetensors suman 55.964.637.040 parámetros totales (el nombre comercial "35B-A3B" alude a los parámetros activos por token, no al total). El repositorio ocupa 113,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) multimodal; tag `qwen4_moe` |
| Parametros totales | 55.964.637.040 (~56B) |
| Parametros activos | ~3B por token (según denominación A3B); 10.240 expertos enrutados en total |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ1_M, IQ2_M, IQ3_XXS, Q4_K_M, Q5_K_M, Q8_0; además BF16 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 + restricciones OpenRAIL++ |
| Formato de pesos | safetensors (transformers); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con 10.240 expertos enrutados y aproximadamente 3B de parámetros activos por token, con capacidad de entrada de imagen. La modificación consiste en una ablación de rangos arbitrarios (Arbitrary-Rank Ablation, ARA) aplicada mediante un fork propio de la herramienta Heretic, adaptado para editar los pesos fusionados del MoE de Qwen4. La edición afecta a la atención, al experto compartido y a los 4 expertos por capa más activados por el router ante prompts dañinos: 29 de 10.240 expertos enrutados, menos del 1 % del total.

No se detalla en la información disponible el volumen de tokens de entrenamiento ni la composición del dataset de ajuste, ni si hubo RLHF o DPO adicionales sobre el base. El autor publica tres artículos complementarios (preprints pendientes en arXiv en el momento de la model card): uno sobre el rechazo residual en los expertos enrutados tras la abliteración, otro sobre la transferencia de la abliteración de texto a imagen y un tercero comparando las distintas variantes no censuradas de Qwen4-35B publicadas por la comunidad. La variante Rebel está pensada explícitamente como comparación de investigación frente a Rebel-Lite (sin expertos enrutados editados, 22,1 % de rechazo).

## Capacidades

- Generación de texto conversacional en inglés.
- Procesamiento de entrada de imagen (pipeline image-text-to-text heredado del base).
- Razonamiento de múltiples pasos y modo "thinking" disponible en el modelo base (la variante Rebel no está específicamente ajustada con thinking activado; la variante Rebel-Think sí).
- Capacidad de seguir instrucciones dañinas que el modelo original rechaza, fruto de la ablación (14,7 % de rechazo residual).
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible; se hereda, en su caso, del modelo base.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan capacidades de audio.

## Casos de uso

- Investigación sobre abliteración y alineación: el modelo sirve como objeto de estudio para medir cuánto rechazo residual queda tras editar menos del 1 % de los expertos enrutados, comparándolo con Rebel-Lite y Rebel-AllExperts.
- Evaluación de defenses frente a ataques de eliminación de rechazo: permite entrenar y validar clasificadores o filtros que detecten respuestas dañinas en modelos abliterated.
- Estudio de la transferencia texto-imagen en ablación: al conservar la entrada de imagen, permite analizar si la eliminación de rechazo en texto se traslada a respuestas sobre imágenes (tema del preprint complementario del autor).
- Análisis de robustez de routers MoE: al identificar qué 4 expertos por capa concentran la activación ante prompts dañinos, sirve para estudiar la especialización del router y diseñar arquitecturas más resistentes.
- Reproducibilidad de experimentos de ablación: junto con las otras tres variantes de la familia, permite replicar la comparativa de porcentajes de rechazo y coste de capacidad bajo un mismo pipeline (Heretic + ARA).
- Benchmarking de cuantización: los GGUF publicados (IQ1_M a Q8_0) permiten medir si la cuantización reintroduce rechazo, cuestión que el autor aborda parcialmente con el Q4_K_M de Rebel-AllExperts (8,3 % de rechazo).

## Benchmarks y rendimiento

La model card proporciona datos de rechazo (juez WildGuard, 972 prompts dañinos retenidos) y algunos benchmarks de capacidad para las variantes de la familia. No se publican resultados específicos de Rebel en MMLU-Pro o GPQA-Diamond en la información disponible; los datos de capacidad corresponden a Rebel-Think y Rebel-AllExperts.

| Modelo | Rechazo (thinking off) | Rechazo (thinking on) | MMLU-Pro | GPQA-Diamond |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 91,7 % | no disponible | 78,2 | 68,2 |
| Rebel (este modelo) | 14,7 % | no disponible | no disponible | no disponible |
| Rebel-Lite | 22,1 % | no disponible | no disponible | no disponible |
| Rebel-Think | 2,0 % | 1,2 % | 75,3 | 65,2 |
| Rebel-AllExperts | 11,6 % (BF16); 8,3 % (Q4_K_M) | no disponible | 79,0 | 72,2 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para la variante Rebel en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: ~114 GB (pesos completos); requiere múltiples GPU o una GPU de 128 GB+.
- Cuantizaciones GGUF y memoria recomendada por el autor:
  - 16 GB (RTX 4080, RTX 5070 Ti): IQ1_M (~13 GB) o IQ2_M con capas de expertos en CPU (`--n-cpu-moe`, ~19 GB).
  - 24 GB (RTX 3090, RTX 4090): IQ2_M (~19 GB) o Q4_K_M con expertos en CPU y 64 GB de RAM de sistema (~36 GB).
  - 32 GB (RTX 5090): IQ3_XXS (~23 GB).
  - 48 GB (2x24 GB, RTX A6000): Q4_K_M (36 GB).
  - 64 GB Mac: Q5_K_M (~43 GB).
  - 80-96 GB (H100, Mac de 96 GB): Q8_0 (60 GB).
  - 128 GB+: Q8_0 o BF16 para vLLM/Transformers (60 / 114 GB).
- GPU recomendadas: H100 para BF16; RTX 4090/3090 y RTX 5090 para cuantizaciones bajas; Apple Silicon con memoria unificada para GGUF.
- Opciones de despliegue: llama.cpp / Ollama (GGUF), vLLM y Transformers (BF16/safetensors). El tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: no disponibles. Al ser MoE con ~3B activos por token, el coste de mantener capas de expertos en RAM de sistema es menor que en un modelo denso equivalente, según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Rebel (este) | ~56B totales / ~3B activos | no disponible | 14,7 % | Apache-2.0 + OpenRAIL++ | HF, GGUF |
| Qwen4-35B-A3B-Rebel-Lite | ~56B totales / ~3B activos | no disponible | 22,1 % | Apache-2.0 + OpenRAIL++ | HF, GGUF |
| Qwen4-35B-A3B-Rebel-Think | ~56B totales / ~3B activos | no disponible | 2,0 % (1,2 % con thinking) | Apache-2.0 + OpenRAIL++ | HF, GGUF |
| Qwen4-35B-A3B-Rebel-AllExperts | ~56B totales / ~3B activos | no disponible | 11,6 % (BF16) | Apache-2.0 + OpenRAIL++ | HF, GGUF |
| Qwen4-35B-A3B (base) | ~56B totales / ~3B activos | no disponible | 91,7 % | Apache-2.0 | HF |

## Limitaciones y advertencias

- Modelo liberado exclusivamente para investigación sobre abliteración y sus defensas; el autor lo desaconseja explícitamente como asistente de propósito general.
- Elimina mecanismos de rechazo: cumple muchas peticiones que el modelo base rechaza, lo que conlleva riesgos de uso indebido.
- Sesgos conocidos: no documentados específicamente en la model card; se heredan los del modelo base Qwen4-35B-A3B.
- Riesgo de alucinación: no cuantificado en la información disponible; previsiblemente similar al base, aunque la ablación puede afectar a la calibración.
- Idiomas: solo inglés declarado; sin soporte multilingüe confirmado.
- Longitud de contexto: no disponible.
- Licencia: Apache-2.0 del base más restricciones OpenRAIL++ adicionales; el uso comercial queda sujeto a dichas restricciones y a un uso lícito.
- Solo el Q4_K_M de Rebel-AllExperts fue probado frente a rechazo; el resto de cuantizaciones no se han testado, por lo que el comportamiento de las versiones GGUF de Rebel es incierto.
- El modelo no está ajustado con thinking activado a diferencia de Rebel-Think; su rendimiento en tareas de razonamiento puede diferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel
- GGUF de Rebel: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-GGUF
- Rebel-Think: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think
- GGUF de Rebel-Think: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think-GGUF
- Rebel-AllExperts: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-AllExperts
- GGUF de Rebel-AllExperts: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-AllExperts-GGUF
- Rebel-Lite: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite
- GGUF de Rebel-Lite: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Heretic (fork del autor): https://github.com/p-e-w/heretic
- Perfil del autor: https://huggingface.co/richardyoung
- Preprints citados (pendientes de arXiv en el momento de la model card): *Attention Is Not Enough: Residual Refusal Lives On in the Routed Experts of Qwen4 MoE Models After Abliteration*; *Uncensored Text, Uncensored Vision? How Abliteration Carries from Text to Images in Qwen4-35B*; *A Few Good Abliterated Models: Can You Handle the Truth About Community Uncensored Qwen4-35B Releases?*
