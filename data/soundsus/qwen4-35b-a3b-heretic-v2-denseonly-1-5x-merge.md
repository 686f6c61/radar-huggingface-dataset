# Soundsus/Qwen4-35B-A3B-Heretic-V2-DenseOnly-1.5x-merge

## Resumen
Este repositorio es un merge de pesos, no un finetune nuevo, construido por el usuario Soundsus a partir del checkpoint `synthetic0x/Qwen4-35B-A3B-Heretic` (V1 en BF16) y del adaptador LoRA `Qwen4-35B-A3B-Heretic-V2-DenseOnly`. El merge se aplica con una escala de 1,5 sobre 52 tensores densos de las capas 8 a 33, lo que produce una desviación relativa medida de aproximadamente el 5,9% en esos tensores y deja el resto de pesos copiados bit a bit. El resultado se carga como un modelo Transformers convencional, sin necesidad de runtime de adaptadores.

El modelo subyacente es un MoE de la familia Qwen4 con 35B de parámetros totales y 3B activos (según la nomenclatura A3B), aunque el recuento real de safetensors asciende a 55.964.637.040 parámetros, probablemente porque incluye la cabeza MTP y posiblemente tensores de visión. La arquitectura se etiqueta como `qwen4_moe` y el pipeline es `image-text-to-text`, por lo que admite entrada multimodal de imagen y texto. La abliteración aplicada por synthetic0x busca reducir las tasas de rechazo eliminando direcciones asociadas a negativas en las vías densas (atención, expertos compartidos y normalizaciones).

La relevancia de este checkpoint es doble: por un lado, demuestra un flujo de trabajo reproducible de merge de LoRA con preservación de norma y sin reentrenamiento; por otro, repara la omisión de los 31 tensores `mtp.*` que el release Heretic no incluía pese a declarar `num_mtp_layers: 1`, copiándolos exactamente del modelo original `Qwen/Qwen4-35B-A3B` para habilitar decodificación especulativa. Es un artefacto experimental de comunidad, con cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4_moe`), con cabeza MTP y torre de visión para image-text-to-text |
| Parametros totales | 55.964.637.040 (recuento real de safetensors); nominal 35B-A3B según nomenclatura |
| Parametros activos | 3B (según nomenclatura A3B; no verificado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo; existe quant EXL3 de 5,13 bpw (h6, ng8) en repo companion; no se documentan GGUF ni otras |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, 17 shards, ~106 GB) + `mtp.safetensors` (1,72 GB) |

## Arquitectura y entrenamiento
El modelo es un transformer con mezcla de expertos (MoE) de la familia Qwen4, con 35B de parámetros nominales y 3B activos, más una cabeza de predicción multi-token (MTP) destinada a decodificación especulativa. El pipeline declarado es `image-text-to-text`, lo que implica un codificador visual y un proyector multimodal, aunque la model card no detalla su configuración. No se ha realizado entrenamiento alguno en este repositorio: se trata de un merge de pesos ejecutado localmente con un script de parcheo que preserva reflinks.

La operación de merge consiste en plegar el LoRA V2 DenseOnly (1,30 MiB, α = r = 3) sobre el checkpoint V1 BF16 con un multiplicador efectivo de 1,5 × α/r = 1,5. Solo se modifican 52 tensores en las capas 8 a 33, correspondientes a vías densas, y el resto se copia sin cambios. Los 31 tensores `mtp.*` que faltaban en el release Heretic se injertan exactamente desde `Qwen/Qwen4-35B-A3B`, ya que la abliteración no los toca según el README upstream. La precisión se mantiene en BF16 sin conversión a FP16. No hay información sobre el dataset de entrenamiento original, número de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades
- Generación de texto conversacional en inglés, con modo conversacional declarado en los tags.
- Entrada multimodal image-text-to-text: acepta imágenes junto con texto y genera respuestas textuales.
- Razonamiento de múltiples pasos y soporte de agentes, heredado del modelo base Qwen4 (no verificado explícitamente en la información disponible).
- Tool calling y function calling: no documentado explícitamente en la model card; presumiblemente heredado del base Qwen4, pero no confirmado.
- Decodificación especulativa mediante la cabeza MTP restaurada, que funciona de forma nativa.
- Capacidades multilingües limitadas al inglés según el campo `language`.
- Comportamiento abliterado: menor tasa de rechazo ante peticiones que el modelo base rechazaría, a costa de cierta deriva de capacidades.

## Casos de uso
- Investigación sobre abliteración y alineación: este checkpoint permite comparar el comportamiento del modelo base Qwen4 frente a la versión Heretic V1 y frente al merge V2 a escala 1,5, midiendo tasas de rechazo y deriva de capacidades en un mismo entorno de inferencia.
- Evaluación de merges de LoRA: al ser una reproducción comunitaria de un merge con escala documentada y métricas de desviación (5,9% en tensores tocados), sirve como caso de estudio reproducible para validar metodologías de plegado de adaptadores.
- Despliegue conversacional multimodal en inglés: el pipeline image-text-to-text permite construir asistentes que describan imágenes o respondan preguntas sobre ellas, cargando el modelo con `AutoModelForImageTextToText` y `device_map="auto"`.
- Inferencia de alto rendimiento con EXL3: el repo companion cuantizado a 5,13 bpw (h6, ng8) está pensado para exllamav3 y TabbyAPI, lo que facilita servir el modelo en GPUs con menos VRAM que el BF16 completo.
- Pruebas de decodificación especulativa: la restauración de los 31 tensores MTP permite medir la ganancia de throughput de la decodificación especulativa frente a la generación autoregresiva estándar en el mismo hardware.
- Base para experimentos de quantización: al estar en BF16 limpio y con índice completo de 1.466 entradas, es un punto de partida adecuado para generar GGUF, AWQ o GPTQ y comparar calidades.
- Docencia y divulgación técnica: ilustra de forma concreta qué es un merge de pesos, cómo se calcula el multiplicador efectivo α/r y por qué la preservación de norma importa en abliteración.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: aproximadamente 112 GB solo para pesos (55,96B parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica requiere múltiples GPUs o una GPU de 141 GB como la H200.
- VRAM estimada en EXL3 5,13 bpw: alrededor de 36 GB para pesos, más caché KV; cabe en una A100 80 GB o en dos RTX 4090 de 24 GB con tensor parallelism.
- GPU recomendadas: H100 80 GB (no cabe en BF16 en una sola unidad), H200 141 GB, A100 80 GB para la versión EXL3; RTX 4090 24 GB solo para cuantizaciones agresivas no documentadas.
- Cabe en consumer GPU: en BF16 no; en EXL3 5,13 bpw tampoco en una sola RTX 4090, pero sí en configuraciones multi-GPU de consumo.
- Opciones de despliegue: Transformers con `AutoModelForImageTextToText` y `device_map="auto"`; exllamav3 y TabbyAPI para el repo quantizado; vLLM, llama.cpp, Ollama y TGI no están documentados para este checkpoint concreto.
- Latencia y throughput: no disponibles; la decodificación especulativa vía MTP debería mejorar el throughput respecto a generación estándar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Soundsus/Qwen4-35B-A3B-Heretic-V2-DenseOnly-1.5x-merge | 55,96B totales (3B activos nominales) | no disponible | Apache-2.0 | HF, 0 descargas | Merge comunitario con MTP restaurado |
| synthetic0x/Qwen4-35B-A3B-Heretic | 35B-A3B nominales | no disponible | Apache-2.0 | HF | Base V1 BF16; sin tensores MTP |
| Qwen/Qwen4-35B-A3B | 35B-A3B nominales | no disponible | Apache-2.0 | HF | Modelo original de Alibaba, no abliterado |
| Soundsus/Qwen4-35B-A3B-Heretic-V2-DenseOnly-1.5x-exl3-5.13bpw-H6-NG8 | 35B-A3B nominales | no disponible | Apache-2.0 | HF | Versión EXL3 del mismo merge |

## Limitaciones y advertencias
- Modelo abliterado: puede producir contenido inseguro, sesgado o inexacto con mayor frecuencia que el base; el propio autor lo advierte en el disclaimer.
- Deriva de capacidades: el merge a escala 1,5 sobrepasa deliberadamente la fuerza de abliteración de V2, lo que intercambia más deriva por menores tasas de rechazo; para el comportamiento V2 puro hay que mergear a 1,0.
- Solo inglés: el campo `language` declara únicamente `en`; no hay evidencia de soporte multilingüe.
- Riesgo de alucinación: inherente a los modelos generativos y potencialmente agravado por la abliteración; no se aportan evaluaciones de fidelidad.
- Reproducción comunitaria: no es un release oficial de synthetic0x ni de Qwen; el mantenimiento y la validación corren a cargo de un único autor.
- Sin benchmarks publicados: no hay métricas de MMLU, HumanEval, GSM8K ni de tasa de rechazo en la información disponible, lo que impide evaluar la magnitud real de la deriva.
- Contexto no documentado: se desconoce la longitud máxima de contexto, lo que limita la planificación de despliegues con ventanas largas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero las herramientas de abliteración subyacentes (Heretic de p-e-w) están bajo AGPL-3.0; conviene revisar la compatibilidad si se redistribuye el pipeline de generación del checkpoint.
- Artefacto experimental: cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación por terceros.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Soundsus/Qwen4-35B-A3B-Heretic-V2-DenseOnly-1.5x-merge
- Modelo base Heretic: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- Modelo original Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo quantizado EXL3 companion: https://huggingface.co/Soundsus/Qwen4-35B-A3B-Heretic-V2-DenseOnly-1.5x-exl3-5.13bpw-H6-NG8
- Repositorio de synthetic0x con la suite de evaluación: https://github.com/synthetic0x/heretic-qwen4
- Framework Heretic de p-e-w: https://github.com/p-e-w/heretic
- exllamav3: https://github.com/turboderp-org/exllamav3
