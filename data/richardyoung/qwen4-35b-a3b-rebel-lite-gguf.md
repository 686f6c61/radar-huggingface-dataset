# richardyoung/Qwen4-35B-A3B-Rebel-Lite-GGUF

## Resumen

Qwen4-35B-A3B-Rebel-Lite-GGUF es la version cuantizada en formato GGUF de Rebel-Lite, un derivado abliterado (sin mecanismos de rechazo) del modelo MoE Qwen4-35B-A3B de Qwen. Lo publica el investigador richardyoung como parte de una familia de cuatro variantes (Rebel-Think, Rebel-AllExperts, Rebel y Rebel-Lite) orientadas a estudiar la abliteracion en modelos de mezcla de expertos. Rebel-Lite representa el alcance "stock Heretic": edita unicamente la atencion y el experto compartido, dejando intactos los 10.240 expertos enrutados del modelo base.

El modelo resuelve un problema de investigacion concreto: medir cuanto rechazo residual permanece tras la abliteracion y demostrar que dicho rechazo vive en los expertos enrutados. La tasa de rechazo ante 972 prompts daninos retenidos baja del 91,7% del original al 22,1% de Rebel-Lite. Por su naturaleza experimental, se libera como material de investigacion sobre abliteracion y defensas, no como asistente de proposito general.

El repositorio GGUF incluye cuantizaciones Q4_K_M, Q8_0 y el proyector de vision (`mmproj`), con un tamano total de 509,1 GB y 5.073 descargas. Los pesos completos declarados en los metadatos del Hub suman 56.376.690.560 parametros, coherente con un MoE de 35B activos sobre un total mayor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de Qwen4-35B-A3B; atencion y experto compartido editados mediante abliteracion |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | 35B (segun denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0 (GGUF); repositorio con proyector de vision `mmproj`; referencias a IQ1_M, IQ2_M, IQ3_XXS, Q5_K_M y BF16 en la guia de memoria |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0, con restricciones de uso OpenRAIL++ segun la model card |
| Formato de pesos | GGUF (safetensors en el modelo base BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 56,4B parametros totales y 35B activos, y 10.240 expertos enrutados. Rebel-Lite aplica una abliteracion con alcance Heretic estandar usando un fork de Heretic que permite editar los pesos fusionados de MoE de Qwen4 mediante Arbitrary-Rank Ablation (ARA). La edicion se limita a la atencion y al experto compartido; los expertos enrutados no se tocan. La entrada de imagen se conserva, de ahi el pipeline `image-text-to-text`.

No se dispone de datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada; el proceso es de edicion de pesos sobre un modelo preentrenado, no de reentrenamiento. La innovacion tecnica destacable es el fork de Heretic con soporte para editar pesos MoE fusionados y la metodologia ARA. La model card advierte que los numeros de Rebel-Lite se midieron sobre los pesos BF16 y que los ficheros GGUF no se probaron por separado frente a rechazos; la unica evidencia cuantizada de la familia corresponde a Rebel-AllExperts (Q4_K_M: 8,3% de rechazo frente a 11,6% en BF16).

## Capacidades

- Generacion de texto conversacional y razonamiento en ingles.
- Capacidad multimodal de entrada imagen-texto (pipeline `image-text-to-text`, con `mmproj` incluido).
- Cumplimiento de numerosas solicitudes que el modelo original rechaza (tasa de rechazo reducida del 91,7% al 22,1%).
- Compatible con endpoints (`endpoints_compatible`).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Modo de pensamiento: la familia menciona variantes con thinking on/off (Rebel-Think), pero para Rebel-Lite no se detalla.

## Casos de uso

- Investigacion sobre abliteracion: servir como linea base "stock Heretic" para comparar con Rebel y Rebel-AllExperts y localizar el rechazo residual en los expertos enrutados.
- Evaluacion de defensas frente a abliteracion: medir tasas de rechazo (22,1% sobre 972 prompts) para disenar contramedidas en modelos MoE.
- Estudio de transferencia texto-imagen: al conservar la entrada de imagen, permite analizar si la abliteracion de texto afecta al comportamiento multimodal (tema de un paper companion).
- Experimentos de cuantizacion: comparar Q4_K_M y Q8_0 frente a BF16 en un MoE de 56B para estudiar el efecto de la cuantizacion en el rechazo.
- Despliegue local en hardware limitado: con Q4_K_M (36 GB) o IQ2_M (~19 GB) cabe en GPUs de 24-48 GB o Mac de 64 GB, util para reproducir experimentos sin clúster.
- Analisis de seguridad y red-teaming: generar respuestas no filtradas en un entorno controlado para estudiar riesgos de modelos sin rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de Rebel-Lite en la informacion disponible. La model card solo aporta la tasa de rechazo (22,1% sobre 972 prompts daninos retenidos, medida en BF16) y datos comparativos de otras variantes de la familia:

| Modelo | MMLU-Pro | GPQA-Diamond | Rechazo (BF16) |
|---|---|---|---|
| Qwen4-35B-A3B original | 78,2 | 68,2 | 91,7% |
| Rebel-Think | 75,3 | 65,2 | 2,0% (1,2% con thinking) |
| Rebel-AllExperts | 79,0 | 72,2 | 11,6% (8,3% en Q4_K_M) |
| Rebel | no disponible | no disponible | 14,7% |
| Rebel-Lite | no disponible | no disponible | 22,1% |

## Requisitos de hardware

- VRAM estimada segun la guia de la model card: IQ1_M ~13 GB, IQ2_M ~19 GB, IQ3_XXS ~23 GB, Q4_K_M 36 GB, Q5_K_M ~43 GB, Q8_0 60 GB, BF16 114 GB.
- GPU recomendadas: RTX 4080/5070 Ti (16 GB) con IQ1_M o IQ2_M con capas de expertos en CPU (`--n-cpu-moe`); RTX 3090/4090 (24 GB) con IQ2_M o Q4_K_M con expertos en CPU (requiere 64 GB de RAM); RTX 5090 (32 GB) con IQ3_XXS; 2x24 GB o RTX A6000 (48 GB) con Q4_K_M; H100 o Mac de 96 GB con Q8_0; 128 GB+ para Q8_0 o BF16 en vLLM/Transformers.
- Cabe en GPU de consumo con cuantizaciones bajas (IQ1_M, IQ2_M, IQ3_XXS) o descargando expertos a CPU.
- Opciones de despliegue: llama.cpp (formato GGUF, con `--n-cpu-moe`), endpoints compatibles; vLLM/Transformers para BF16.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rebel-Lite (este) | 56,4B totales / 35B activos | no disponible | 22,1% | Apache-2.0 + OpenRAIL++ | GGUF en HF |
| Rebel-AllExperts | 56,4B / 35B activos | no disponible | 11,6% | Apache-2.0 + OpenRAIL++ | BF16 y GGUF |
| Rebel-Think | 56,4B / 35B activos | no disponible | 2,0% | Apache-2.0 + OpenRAIL++ | BF16 y GGUF |
| Qwen4-35B-A3B original | 56,4B / 35B activos | no disponible | 91,7% | Apache-2.0 | BF16 en HF |

## Limitaciones y advertencias

- Modelo de investigacion, no un asistente de proposito general; la model card lo restringe explicitamente a estudiar abliteracion y defensas.
- Cumple muchas solicitudes que el original rechaza, con implicaciones de seguridad en produccion.
- Los ficheros GGUF no se probaron frente a rechazos; la evidencia cuantizada de la familia es de Rebel-AllExperts, no de Rebel-Lite.
- Solo ingles declarado.
- Longitud de contexto no disponible.
- Licencia Apache-2.0 con restricciones OpenRAIL++ adicionales; el uso debe ser licito.
- Riesgo de alucinacion y sesgos: no disponibles datos especificos en la informacion proporcionada.
- La cuantizacion de baja precision (IQ1_M, IQ2_M) puede degradar la calidad; la model card recomienda dejar varios GB libres para contexto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite-GGUF
- Modelo base BF16: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Rebel-Think: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think
- Rebel-AllExperts: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-AllExperts
- Rebel: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel
- Fork de Heretic: https://github.com/p-e-w/heretic
- Licencia base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
