# SJTU-DAI-Sys/Qwen4-35B-A3B-DFlux

## Resumen

Qwen4-35B-A3B-DFlux es un modelo borrador (draft model) de decodificación especulativa desarrollado por SJTU-DAI-Sys para acelerar la inferencia de Qwen/Qwen4-35B-A3B. No es un modelo generativo autonomo: su funcion es proponer bloques de tokens candidatos que el modelo objetivo verifica en paralelo, reduciendo la latencia de generacion sin alterar la distribucion de salida gracias al muestreo por rechazo.

La arquitectura DFlux combina un backbone hibrido SWA-GQA con convolucion local por bloques y un corrector residual (R-Corrector) que recalcula correcciones sobre los 16 candidatos mas probables manteniendo los logits completos del vocabulario base. Se entreno con el framework LEGOSpec sobre 1,45 millones de muestras, con respuestas regeneradas por el modelo objetivo a temperatura 1 y esfuerzo de razonamiento alto.

Su relevancia practica radica en las longitudes de aceptacion reportadas: con tamano de bloque 8 alcanza un tau de 6,18 en GSM8K, 4,89 en HumanEval y 3,97 en SWE-bench, frente a 2,87, 2,64 y 2,43 del baseline MTP con la misma configuracion, lo que se traduce en una reduccion directa del numero de pasos de verificacion por token generado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone hibrido SWA-GQA (4 capas de sliding-window attention por cada capa densa de GQA full-attention) con convolucion agrupada local por bloques, mas R-Corrector |
| Parametros totales | 452.831.744 (~453 M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (evaluado con entradas de 32K-64K tokens en benchmarks de contexto largo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo objetivo | Qwen/Qwen4-35B-A3B |
| Tamano del repositorio | 1,8 GB |
| Framework de carga | LEGOSpec |

## Arquitectura y entrenamiento

DFlux es un borrador de decodificacion especulativa disenado para equilibrar coste computacional y tasa de aceptacion. El backbone alterna 4 capas de sliding-window attention con 1 capa densa de GQA full-attention, y cada capa incorpora una convolucion agrupada local por bloques que preserva dependencias dentro del bloque tanto en contextos cortos como largos mientras acota el crecimiento del KV cache historico. El R-Corrector calcula correcciones residuales paralelas predecesor-sucesor sobre los 16 candidatos principales y conserva los logits base de vocabulario completo, lo que garantiza la distribucion exacta del modelo objetivo bajo muestreo por rechazo. El entrenamiento es jerarquico: el backbone se optimiza con KL directa para cobertura de candidatos y la salida final con perdida D-PAL para optimizar directamente la longitud de aceptacion a nivel de bloque.

El conjunto de entrenamiento suma 1,45 millones de muestras: 900K de Open-PerfectBlend, 300K de Nemotron-Post-Training-Dataset-v2, 200K de WildChat, 150K de LLaVA-Instruct-150K y 20K de EST-VQA. Las respuestas se regeneraron con Qwen/Qwen4-35B-A3B a T=1 con reasoning effort high. El entrenamiento se ejecuto en 16 GPU NVIDIA H800 con batch global de 128, usando Adam (lr 6e-4) y Muon (lr 0,01). Este checkpoint es la version original entrenada solo con texto, antes del ajuste multimodal posterior.

## Capacidades

- Generacion de borradores de tokens para decodificacion especulativa sobre Qwen/Qwen4-35B-A3B; no genera texto de forma autonoma.
- Verificacion exacta de la distribucion mediante muestreo por rechazo con el modelo objetivo.
- Cobertura de dominios de razonamiento, matematicas, codigo y contexto largo, segun los benchmarks evaluados (GSM8K, MATH-500, HumanEval, MBPP, LCB, MD-QA, SD-QA, L-ICL, SWE-bench).
- Soporte de contexto largo: evaluado con entradas de 32K-64K tokens en LongBench-v2 y SWE-bench.
- Capacidad multimodal prevista en el entrenamiento (LLaVA-Instruct-150K, EST-VQA, MMBench en evaluacion), aunque este checkpoint es la version solo texto.
- Integracion con SGLang a traves del repositorio LEGOSpec para serving y evaluacion.
- Requiere compartir embeddings, cabeza de salida y verificacion con el modelo objetivo; no dispone de vocabulario ni cabeza propios independientes.

## Casos de uso

- Serving de alta concurrencia con Qwen4-35B-A3B: desplegar DFlux como borrador en SGLang para reducir pasos de verificacion por token; con tau de 3,2-6,2 segun tarea, el ahorro de latencia es sustancial en cargas interactivas.
- Generacion de codigo asistida en IDE: el tau de 4,89 en HumanEval y 4,59 en MBPP indica que los bloques propuestos se aceptan con frecuencia en completado de codigo, donde la distribucion es predecible.
- Razonamiento matematico en pipelines de evaluacion: el tau de 6,18 en GSM8K y 5,45 en MATH-500 hace que la aceleracion sea maxima en cadenas de razonamiento estructuradas.
- Agentes de resolucion de incidencias sobre repositorios: el tau de 3,97 en SWE-bench con entradas de 32K-64K tokens permite acelerar tareas de edicion de codigo con contexto de repositorio largo.
- Consulta sobre documentos extensos (LongBench-v2 MD-QA, SD-QA, L-ICL): el backbone con SWA y KV cache acotado mantiene tau de 3,2-3,8 en entradas de decenas de miles de tokens.
- Investigacion en decodificacion especulativa: punto de partida reproducible para comparar arquitecturas de borrador (SWA-GQA hibrido, R-Corrector) frente a baselines MTP bajo el framework LEGOSpec.
- Despliegue con presupuesto de memoria ajustado: con ~453 M de parametros, el borrador anade poca VRAM sobre el modelo objetivo y puede residir en la misma GPU que el verificador.

## Benchmarks y rendimiento

Longitud de aceptacion media (tau) con tamano de bloque 8, longitud maxima de generacion 4096 tokens, reasoning_effort=high y muestreo por rechazo:

| Metodo | Alpaca | MT-Bench | GSM8K | MATH-500 | HumanEval | MBPP | LCB | MD-QA | SD-QA | L-ICL | SWE | MMBench(en) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MTP 314 | 2,13 | 2,21 | 2,87 | 2,74 | 2,64 | 2,52 | 2,34 | 2,33 | 2,32 | 2,45 | 2,43 | 2,34 |
| MTP 718 | 2,15 | 2,23 | 3,05 | 2,84 | 2,73 | 2,63 | 2,38 | 2,36 | 2,37 | 2,57 | 2,49 | 2,35 |
| DFlux | 2,89 | 3,17 | 6,18 | 5,45 | 4,89 | 4,59 | 3,88 | 3,22 | 3,21 | 3,79 | 3,97 | 3,31 |

DFlux supera a MTP en todos los benchmarks bajo la configuracion 3-1-4 y logra longitudes de aceptacion mayores en todos ellos bajo la configuracion 7-1-8 con el mismo presupuesto de tokens de borrador. Los benchmarks de contexto largo (MD-QA, L-ICL, SD-QA, SWE-bench) usan entradas de 32K-64K tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,9 GB en bfloat16 para los ~453 M de parametros del borrador, mas el KV cache del propio borrador; el modelo objetivo Qwen4-35B-A3B domina el consumo total.
- GPU recomendadas: el entrenamiento se realizo en 16 NVIDIA H800; para inferencia se recomienda A100, H100 o H800 para el modelo objetivo, con el borrador co-residente.
- Cabe en GPU de consumo: el borrador por si solo si, pero el sistema completo depende del modelo objetivo de 35B, que no cabe en una GPU de consumo sin cuantizacion.
- Opciones de despliegue: SGLang mediante el repositorio LEGOSpec; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el beneficio se expresa como longitud de aceptacion (tau) y no como metricas absolutas de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tau (media aproximada) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFlux (este) | ~453 M | no disponible (evaluado a 32K-64K) | 2,89-6,18 | no disponible | Hugging Face, carga via LEGOSpec |
| MTP 314 | no disponible | no disponible | 2,13-2,87 | no disponible | baseline del paper LEGOSpec |
| MTP 718 | no disponible | no disponible | 2,15-3,05 | no disponible | baseline del paper LEGOSpec |

Los unicos comparables documentados en la informacion disponible son los baselines MTP del propio framework LEGOSpec; no se han publicado comparativas con borradores de otros frameworks (EAGLE, Medusa, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin Qwen/Qwen4-35B-A3B como verificador no puede generar texto; depende de sus embeddings y cabeza de salida.
- Es un checkpoint solo texto; el ajuste multimodal posterior no esta incluido en esta version.
- Sesgos conocidos: no disponible; al heredar la distribucion del modelo objetivo, cualquier sesgo del verificador se traslada a la salida.
- Riesgo de alucinacion: no aplica de forma directa al borrador, ya que el muestreo por rechazo preserva la distribucion exacta del modelo objetivo.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Idiomas soportados no disponibles; la cobertura linguistica dependera del modelo objetivo y de los datos de entrenamiento (predominantemente ingles).
- Dependencia de la libreria LEGOSpec para carga y serving; el ecosistema de despliegue es limitado frente a vLLM o llama.cpp.
- Los benchmarks reportados son longitudes de aceptacion, no calidad de generacion; no deben interpretarse como mejoras de capacidad del modelo objetivo.
- El repositorio tiene 194 descargas y 0 likes en el momento de la consulta, lo que indica adopcion muy baja y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/SJTU-DAI-Sys/Qwen4-35B-A3B-DFlux
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio LEGOSpec: https://github.com/SJTU-DAI-Sys/LEGOSpec
- Paper LEGOSpec: https://arxiv.org/abs/2611.33004
- Dataset Open-PerfectBlend: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Dataset Nemotron-Post-Training-Dataset-v2: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
- Dataset WildChat: https://huggingface.co/datasets/allenai/WildChat
- Dataset LLaVA-Instruct-150K: https://huggingface.co/datasets/liuhaotian/LLaVA-Instruct-150K
- Dataset EST-VQA: https://github.com/xinke-wang/EST-VQA
