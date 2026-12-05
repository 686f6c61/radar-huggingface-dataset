# SJTU-DAI-Sys/gemma-4-12B-it-DFlux

## Resumen

gemma-4-12B-it-DFlux es un modelo borrador (draft model) para decodificación especulativa, diseñado para acelerar la inferencia de google/gemma-4-12B-it. Lo desarrolla el grupo SJTU-DAI-Sys y se entrena con el framework LEGOSpec, presentado en el artículo "LEGOSpec: A Composable and Efficient Framework for Speculative Draft Design and Training" (arXiv:2611.33004). No es un modelo generativo autónomo: requiere el modelo objetivo gemma-4-12B-it para compartir embeddings y cabeza de salida, y para verificar las propuestas mediante rejection sampling.

La arquitectura DFlux combina un backbone híbrido SWA-GQA (5 capas de sliding-window attention seguidas de 1 capa densa de GQA full-attention, cada una con convolución agrupada a nivel de bloque) con un R-Corrector que calcula correcciones residuales predecesor-sucesor sobre los 16 candidatos principales. El resultado es un borrador de 1.366 millones de parámetros que, pese a su tamaño reducido frente a los 12B del objetivo, alcanza longitudes medias de aceptación de hasta 6,65 tokens por paso en tareas de matemáticas.

La relevancia actual es práctica: la decodificación especulativa es una de las técnicas más eficaces para reducir latencia en producción sin degradar la distribución de salida del modelo objetivo, y DFlux mejora los borradores previos (DFlash, DFlash2, DSpark) tanto en aceptación como en throughput bajo alta concurrencia con SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlux: backbone híbrido SWA-GQA (5 capas sliding-window attention + 1 capa densa GQA full-attention, con convolución agrupada a nivel de bloque) + Residual Corrector (R-Corrector) sobre top-16 candidatos |
| Parametros totales | 1.366.660.608 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenado con longitud máxima 4096; evaluado con entradas de 32K-64K tokens en benchmarks de contexto largo |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Modelo base | google/gemma-4-12B-it |
| Tamaño del repositorio | 2,7 GB |
| Framework de entrenamiento | LEGOSpec |
| Block size (decodificación especulativa) | 8 |
| Descargas / likes | 121 / 0 |

## Arquitectura y entrenamiento

DFlux es un borrador de decodificación especulativa, no un transformer denso convencional. Su backbone alterna 5 capas de sliding-window attention con 1 capa de GQA full-attention; cada capa incorpora además una convolución agrupada a nivel de bloque que preserva dependencias dentro del bloque tanto en contexto corto como largo, limitando el crecimiento del KV cache histórico. Sobre la salida del backbone, el R-Corrector aplica correcciones residuales paralelas predecesor-sucesor sobre los 16 candidatos principales, manteniendo los logits base de vocabulario completo para que el rejection sampling preserve exactamente la distribución del modelo objetivo.

El entrenamiento usa supervisión jerárquica: el backbone se entrena con KL forward para cobertura de candidatos y la salida final con la pérdida D-PAL para optimizar directamente la longitud de aceptación a nivel de bloque. El dataset suma 1,4 millones de muestras: 900K de Open-PerfectBlend, 300K de Nemotron-Post-Training-Dataset-v2 y 200K de WildChat. Los prompts se conservan y las respuestas se regeneran con gemma-4-12B-it a temperatura 1. La optimización se realizó en 16 GPU NVIDIA H800, con batch global de 128, Adam (lr = 6e-4) y Muon (lr = 0.01), y longitud máxima de 4096 tokens.

## Capacidades

- Aceleración de inferencia mediante decodificación especulativa con block size 8 sobre gemma-4-12B-it.
- Generación de propuestas de tokens con preservación exacta de la distribución del modelo objetivo bajo rejection sampling.
- Aceptación alta en tareas de matemáticas y código (longitud media de aceptación de 6,65 en GSM8K y 5,77 en MBPP).
- Soporte de contexto largo: mantiene aceptación de 4,02 en MD-QA, 4,09 en L-ICL y 3,85 en SD-QA con entradas de 32K-64K tokens.
- Integración con SGLang para serving de alta concurrencia (batch sizes 1, 8, 32 y 64).
- No soporta tool calling, agentes, visión ni audio por sí mismo: hereda las capacidades del modelo objetivo a través de la verificación.
- Capacidades multilingües: no disponibles (dependen del modelo objetivo).

## Casos de uso

- Serving de gemma-4-12B-it con baja latencia: desplegar DFlux como borrador junto al objetivo en SGLang permite multiplicar por 2,9 el throughput en batch size 1 (137 TPS frente a 47 TPS del modelo autorregresivo) en tareas generales tipo Alpaca.
- Razonamiento matemático en producción: en GSM8K el borrador alcanza una longitud media de aceptación de 6,56 y un speedup de 5,42× a batch size 1, lo que reduce de forma notable el coste por consulta en asistentes matemáticos.
- Generación de código asistida: en MBPP logra 4,44× de speedup a batch size 1 y 2,34× a batch size 64, adecuado para autocompletado o generación de tests en IDE y pipelines de CI/CD.
- Procesamiento de documentos largos: con entradas de 32K-64K tokens mantiene aceptaciones de 3,85-4,09 en tareas de LongBench-v2, útil para resumen y QA sobre corpus extensos.
- Agentes con SWE-bench: la aceptación de 4,52 en SWE-bench lo hace viable para tareas de reparación de código con contexto de repositorio amplio.
- Despliegue en clústeres con alta concurrencia: a batch size 32 ofrece 3.833 TPS en Alpaca (2,59× sobre autorregresivo), lo que permite atender picos de tráfico sin escalar horizontalmente el número de GPU.
- Evaluación comparativa de técnicas de decodificación especulativa: sirve como referencia reproducible frente a DFlash, DFlash2 y DSpark con los mismos datasets y protocolo.

## Benchmarks y rendimiento

Longitud media de aceptación (τ) a T = 1, block size 8, longitud máxima de generación 1.024 tokens, rejection sampling, media de 5 semillas.

| Metodo | Alpaca | MT-Bench | GSM8K | MATH-500 | MBPP | LCB | MD-QA | L-ICL | SD-QA | SWE |
|---|---|---|---|---|---|---|---|---|---|---|
| DFlash | 3,36 | 3,69 | 5,94 | 5,54 | 4,80 | 4,14 | 2,72 | 2,78 | 2,65 | 3,39 |
| DFlash2 | 3,72 | 4,05 | 6,33 | 6,01 | 5,28 | 4,65 | 2,60 | 2,81 | 2,58 | 3,44 |
| DSpark | 3,60 | 3,97 | 6,21 | 5,92 | 5,19 | 4,50 | 3,00 | 3,05 | 3,01 | 4,00 |
| DFlux | 4,12 | 4,43 | 6,65 | 6,42 | 5,77 | 5,14 | 4,02 | 4,09 | 3,85 | 4,52 |

Throughput con SGLang (T = 0), TPS / speedup sobre autorregresivo (AR):

| Tarea | Metodo | BS = 1 | BS = 8 | BS = 32 | BS = 64 | Avg. τ |
|---|---|---|---|---|---|---|
| Alpaca | AR | 47 / 1,00× | 381 / 1,00× | 1480 / 1,00× | 3168 / 1,00× | — |
| Alpaca | DFlash2 | 109 / 2,32× | 943 / 2,48× | 3195 / 2,16× | 4122 / 1,30× | 3,02 |
| Alpaca | DSpark | 123 / 2,61× | 1011 / 2,65× | 3408 / 2,30× | 4393 / 1,39× | 3,41 |
| Alpaca | DFlux | 137 / 2,91× | 1151 / 3,02× | 3833 / 2,59× | 4963 / 1,57× | 3,61 |
| GSM8K | AR | 47 / 1,00× | 382 / 1,00× | 1492 / 1,00× | 3253 / 1,00× | — |
| GSM8K | DFlash2 | 212 / 4,50× | 1838 / 4,81× | 6394 / 4,29× | 8399 / 2,58× | 5,72 |
| GSM8K | DSpark | 236 / 5,02× | 1950 / 5,10× | 6741 / 4,52× | 8856 / 2,72× | 6,29 |
| GSM8K | DFlux | 256 / 5,42× | 2149 / 5,62× | 7362 / 4,93× | 9719 / 2,99× | 6,56 |
| MBPP | AR | 47 / 1,00× | 378 / 1,00× | 1465 / 1,00× | 3114 / 1,00× | — |
| MBPP | DFlash2 | 160 / 3,43× | 1379 / 3,65× | 4614 / 3,15× | 5876 / 1,89× | 4,51 |
| MBPP | DSpark | 190 / 4,06× | 1555 / 4,12× | 5159 / 3,52× | 6561 / 2,11× | 5,25 |
| MBPP | DFlux | 207 / 4,44× | 1739 / 4,60× | 5689 / 3,88× | 7288 / 2,34× | 5,55 |

## Requisitos de hardware

- El checkpoint ocupa 2,7 GB en safetensors, por lo que el borrador cabe holgadamente en cualquier GPU consumer con al menos 4-6 GB de VRAM libre; el requisito dominante es la VRAM del modelo objetivo gemma-4-12B-it.
- Entrenado en 16 NVIDIA H800; la evaluación de throughput se realizó con SGLang, presumiblemente sobre GPU de datacenter (A100/H100/H800).
- GPU recomendadas para producción: A100, H100 o H800 para servir el objetivo a concurrencia alta; RTX 4090 (24 GB) puede alojar el objetivo cuantizado junto al borrador.
- Opciones de despliegue: SGLang (soportado explícitamente por LEGOSpec); llama.cpp, Ollama y TGI no están documentados para este checkpoint.
- Latencia y throughput: 137 TPS a batch size 1 en Alpaca (2,91× sobre autorregresivo) y 256 TPS en GSM8K (5,42×); a batch size 64 alcanza 4.963 TPS en Alpaca y 9.719 TPS en GSM8K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Avg. τ (Alpaca) | Speedup BS=1 (GSM8K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| gemma-4-12B-it-DFlux | 1.366 M | 4K entrenamiento / 32K-64K evaluado | 4,12 | 5,42× | No disponible | Hugging Face (121 descargas) |
| DFlash | No disponible | No disponible | 3,36 | No disponible | No disponible | Referenciado en el paper |
| DFlash2 | No disponible | No disponible | 3,72 | 4,50× | No disponible | Referenciado en el paper |
| DSpark | No disponible | No disponible | 3,60 | 5,02× | No disponible | Referenciado en el paper |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere gemma-4-12B-it para embeddings compartidos, cabeza de salida y verificación; no puede desplegarse solo.
- Dependencia estricta del framework LEGOSpec y de SGLang para el serving; no hay soporte documentado en llama.cpp, Ollama o TGI.
- Licencia no especificada: no se puede confirmar el uso comercial; además hereda las restricciones de la licencia de gemma-4-12B-it.
- Idiomas soportados no documentados; el comportamiento multilingüe dependerá del modelo objetivo.
- Riesgo de alucinación heredado del objetivo: el borrador no corrige errores semánticos, solo acelera la generación verificada.
- Entrenado con longitud máxima de 4096 tokens; el rendimiento en contextos de 32K-64K se ha evaluado, pero la ventana de entrenamiento es menor.
- Sin datos publicados de sesgos; al entrenar sobre WildChat y Open-PerfectBlend puede reproducir sesgos presentes en conversaciones reales.
- El repositorio tiene un volumen muy bajo de descargas (121) y ningún like, lo que limita la validación comunitaria.
- Los resultados de throughput dependen de la implementación de SGLang y del hardware; no se garantizan en otros stacks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SJTU-DAI-Sys/gemma-4-12B-it-DFlux
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorio LEGOSpec: https://github.com/SJTU-DAI-Sys/LEGOSpec
- Paper LEGOSpec: https://arxiv.org/abs/2611.33004
- Dataset Open-PerfectBlend: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Dataset Nemotron-Post-Training-Dataset-v2: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
- Dataset WildChat: https://huggingface.co/datasets/allenai/WildChat
