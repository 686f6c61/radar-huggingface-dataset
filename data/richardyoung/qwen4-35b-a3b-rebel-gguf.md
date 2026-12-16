# richardyoung/Qwen4-35B-A3B-Rebel-GGUF

## Resumen
Qwen4-35B-A3B-Rebel-GGUF es la distribucion cuantizada en formato GGUF del modelo Qwen4-35B-A3B-Rebel, una variante "abliterated" (con los mecanismos de rechazo eliminados) del modelo Qwen4-35B-A3B, desarrollado por richardyoung. El modelo base es una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, y el proceso de abliteracion elimina los comportamientos de rechazo mediante la edicion selectiva de atencion, el experto compartido y solo 4 expertos por capa (29 de los 10.240 expertos enrutados, menos del 1%).

El modelo conserva la capacidad de entrada de imagen y se distribuye en cuantizaciones GGUF (Q4_K_M, Q8_0 y archivo mmproj para vision) para facilitar su despliegue en hardware de consumo. Segun la model card, el modelo en precision completa (BF16) rechaza un 14,7% de 972 prompts daninos, frente al 91,7% del modelo original. El autor lo libera como material de investigacion sobre abliteracion y sus defensas, no como asistente de proposito general.

La relevancia actual radica en que documenta empiricamente donde residen los comportamientos de rechazo residuales en modelos MoE tras la abliteracion, y demuestra que la cuantizacion no reintroduce el rechazo en las variantes probadas (datos de Rebel-AllExperts: 8,3% en Q4_K_M frente a 11,6% en BF16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (metadatos Hub: 56.376.690.560 pesos) |
| Parametros activos | 3.000 millones (A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_M, IQ2_M, IQ3_XXS, Q4_K_M, Q5_K_M, Q8_0, BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (con restricciones de uso OpenRAIL++) |
| Formato de pesos | GGUF (safetensors para BF16/vLLM) |

## Arquitectura y entrenamiento
El modelo se basa en la arquitectura Qwen4-35B-A3B, una mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token. La edicion de abliteracion se realizo con un fork de Heretic que puede editar los pesos fusionados de la mezcla de expertos de Qwen4, utilizando Arbitrary-Rank Ablation (ARA). Se editaron la atencion, el experto compartido y solo los 4 expertos por capa que el router usa mas para prompts daninos, afectando a 29 de los 10.240 expertos enrutados (menos del 1%).

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La model card indica que las cifras de rechazo y capacidades se midieron sobre pesos BF16 y que los archivos GGUF no fueron probados especificamente para rechazo, salvo el caso de Rebel-AllExperts (Q4_K_M: 8,3% de rechazo frente a 11,6% en BF16).

## Capacidades
- Generacion de texto conversacional en ingles
- Entrada de imagen (pipeline image-text-to-text); se conserva la capacidad de vision
- Razonamiento y modo de pensamiento (thinking mode) disponible en variantes como Rebel-Think
- Capacidades multilingues limitadas al ingles segun los metadatos
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada
- Capacidad de "abliteracion": el modelo cumple con muchas solicitudes que el original rechaza (14,7% de rechazo frente a 91,7% del original)

## Casos de uso
- Investigacion sobre abliteracion y seguridad en modelos MoE: el modelo sirve como caso de estudio para medir donde residen los rechazos residuales tras editar menos del 1% de los expertos enrutados, permitiendo comparar con Rebel-Lite (22,1% de rechazo) y Rebel-AllExperts (11,6%).
- Evaluacion de defensas contra abliteracion: investigadores pueden usar el modelo para probar tecnicas de restauracion de rechazo o de alineacion en modelos MoE editados.
- Analisis de cuantizacion y comportamiento: dado que la model card reporta datos de rechazo en Q4_K_M para Rebel-AllExperts, se puede estudiar si la cuantizacion afecta a la alineacion en modelos abliterated.
- Despliegue local en hardware de consumo con llama.cpp u Ollama: las cuantizaciones IQ1_M (~13 GB) e IQ2_M (~19 GB) permiten ejecutar el modelo en GPUs de 16-24 GB como RTX 4080, 3090 o 4090.
- Experimentos de vision-lenguaje: el archivo mmproj permite probar tareas image-text-to-text en entornos de investigacion con recursos limitados.
- Estudio comparativo de familias de modelos: la disponibilidad de cuatro variantes (Rebel, Rebel-Think, Rebel-AllExperts, Rebel-Lite) permite disenar experimentos controlados sobre el trade-off entre rechazo y capacidad (MMLU-Pro 75,3-79,0; GPQA-Diamond 65,2-72,2).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks especificos para esta variante Rebel en la informacion disponible. La model card proporciona datos de rechazo y capacidades para otras variantes de la familia:

| Modelo | Rechazo (972 prompts) | MMLU-Pro | GPQA-Diamond |
|---|---|---|---|
| Qwen4-35B-A3B (original) | 91,7% | 78,2 | 68,2 |
| Rebel (este modelo) | 14,7% | no disponible | no disponible |
| Rebel-Think | 2,0% (1,2% con thinking) | 75,3 | 65,2 |
| Rebel-AllExperts | 11,6% (BF16); 8,3% (Q4_K_M) | 79,0 | 72,2 |
| Rebel-Lite | 22,1% | no disponible | no disponible |

## Requisitos de hardware
- VRAM estimada para inferencia segun cuantizacion: IQ1_M ~13 GB; IQ2_M ~19 GB; IQ3_XXS ~23 GB; Q4_K_M 36 GB; Q5_K_M ~43 GB; Q8_0 60 GB; BF16 114 GB.
- GPU recomendadas: RTX 4080 o 5070 Ti (16 GB) con IQ1_M o IQ2_M con capas de expertos en CPU; RTX 3090 o 4090 (24 GB) con IQ2_M o Q4_K_M con capas de expertos en CPU (requiere 64 GB de RAM del sistema); RTX 5090 (32 GB) con IQ3_XXS; 2x24 GB o RTX A6000 (48 GB) con Q4_K_M; H100 (80 GB) o Mac de 96 GB con Q8_0; 128 GB+ con Q8_0 o BF16 para vLLM/Transformers.
- Cabe en GPU de consumo: si, en RTX 4080, 5070 Ti, 3090, 4090 y 5090 con cuantizaciones bajas o intermedias; en Mac con memoria unificada de 64 GB o superior con Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama (formato GGUF); vLLM o Transformers para BF16. La model card menciona el uso de `--n-cpu-moe` para descargar capas de expertos a CPU.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | 91,7% | 78,2 | Apache-2.0 | Hugging Face |
| Rebel (este modelo) | 35B totales / 3B activos | no disponible | 14,7% | no disponible | Apache-2.0 + OpenRAIL++ | Hugging Face (GGUF) |
| Rebel-Think | 35B totales / 3B activos | no disponible | 2,0% | 75,3 | Apache-2.0 + OpenRAIL++ | Hugging Face (GGUF) |
| Rebel-AllExperts | 35B totales / 3B activos | no disponible | 11,6% (BF16) | 79,0 | Apache-2.0 + OpenRAIL++ | Hugging Face (GGUF) |
| Rebel-Lite | 35B totales / 3B activos | no disponible | 22,1% | no disponible | Apache-2.0 + OpenRAIL++ | Hugging Face (GGUF) |

## Limitaciones y advertencias
- El modelo esta liberado para investigacion sobre abliteracion y sus defensas, no como asistente de proposito general.
- El modelo cumple con muchas solicitudes que el original rechaza; el autor advierte explicitamente sobre su uso.
- Los archivos GGUF de esta variante no fueron probados especificamente para rechazo; las cifras de 14,7% corresponden a pesos BF16.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no disponible en la informacion proporcionada.
- Limitaciones de idioma: solo ingles segun los metadatos.
- Restricciones de licencia: Apache-2.0 mas restricciones de uso OpenRAIL++; el uso debe ser legal y conforme a dichas restricciones.
- La cuantizacion puede afectar al rendimiento en tareas de razonamiento; se recomienda validar en el caso de uso concreto.
- El modelo tiene 35.000 millones de parametros totales, por lo que requiere hardware significativo incluso en cuantizaciones bajas.

## Enlaces
- Hugging Face (GGUF): https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-GGUF
- Modelo base (BF16): https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Rebel-Think: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think
- Rebel-Think GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think-GGUF
- Rebel-AllExperts: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-AllExperts
- Rebel-AllExperts GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-AllExperts-GGUF
- Rebel-Lite: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite
- Rebel-Lite GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite-GGUF
- Fork de Heretic: https://github.com/p-e-w/heretic
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
