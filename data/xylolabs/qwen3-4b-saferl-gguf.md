# Xylolabs/Qwen3-4B-SafeRL-GGUF

## Resumen

Xylolabs/Qwen3-4B-SafeRL-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen/Qwen3-4B-SafeRL, un modelo de lenguaje de 4.022 millones de parametros (~4B) de la familia Qwen3, afinado mediante SafeRL, publicada por el usuario Xylolabs para su uso con llama.cpp. El repositorio incluye variantes desde IQ1_S (1,06 GB) hasta Q8_0 (4,28 GB), calibradas con imatrix (importancia de pesos por matriz) para minimizar la perdida de precision en cuantizaciones agresivas.

El problema que resuelve es practico: ofrecer una version ejecutable en hardware modesto (GPU consumer de 8 GB o Apple Silicon) de un modelo de 4B con licencia permisiva Apache 2.0, manteniendo una calidad medida frente a la referencia BF16 mediante divergencia KL y acuerdo top-1. La cuantizacion Q8_0 alcanza un 98,18 % de acuerdo top-1 en WikiText-2 y un KL de 0,001609, lo que la hace practicamente indistinguible de la referencia; incluso Q4_K_M (2,50 GB) conserva un 91,75 % de acuerdo top-1.

Es relevante ahora porque el repositorio acumula mas de 18.100 descargas y ofrece una ruta sencilla de despliegue local con `llama-cli -hf`, ademas de variantes lo suficientemente pequenas para entornos con menos de 2 GB de VRAM (IQ2_M, Q2_K).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3; familia transformer segun nomenclatura) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 32K contexto en configuracion recomendada (Q8_0, GPU de 8 GB+) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible (la model card no especifica idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ejecutable con llama.cpp) |

## Arquitectura y entrenamiento

El repositorio es una derivacion cuantizada de Qwen/Qwen3-4B-SafeRL (revision `1b95ccb8`), un modelo de la familia Qwen3 con 4.022.468.096 parametros. La model card no detalla la arquitectura interna del modelo base, el numero de tokens de entrenamiento, la composicion del dataset ni el procedimiento exacto de SafeRL; solo consta que el modelo base ha sido afinado con SafeRL por el desarrollador original, Qwen.

La innovacion tecnica principal de este repositorio es el proceso de cuantizacion: las variantes GGUF estan calibradas con imatrix (matrices de importancia calculadas sobre datos de calibracion) para efiquiar la asignacion de bits a las matrices de pesos mas sensibles. El autor publica mediciones de divergencia KL media y acuerdo top-1 frente a la referencia BF16 tanto en WikiText-2 como en prosa no vista (held-out prose), lo que permite elegir el nivel de cuantizacion en funcion del presupuesto de memoria y la tolerancia a perdida de calidad. Las cuantizaciones IQ1 e IQ2 son las agresivas: IQ2_M (1,51 GB) retiene un 70,52 % de acuerdo top-1 en WikiText-2, mientras que Q5_K_M (2,89 GB) alcanza un 94,67 %.

## Capacidades

- Generacion de texto conversacional: el modelo esta etiquetado como `text-generation` y `conversational`.
- Razonamiento y tareas generales de lenguaje derivadas del modelo base Qwen3-4B-SafeRL (no se detallan capacidades especificas en la model card).
- Compatible con endpoints y con llama.cpp (`endpoints_compatible` en las etiquetas del Hub).
- Soporte de cuantizacion de bajo bit (hasta IQ1_S de 1,06 GB) para escenarios con VRAM muy limitada.
- Ejecucion en CPU y Apple Silicon mediante llama.cpp, ademas de GPU.
- No se documenta tool calling, function calling, capacidades de vision o audio, modo thinking, ni capacidades multilingues especificas mas alla de lo que herede del modelo base.

## Casos de uso

- Despliegue local en portatil con GPU de 8 GB: usar Q8_0 (4,28 GB) permite mantener un contexto de hasta 32K segun la model card, suficiente para asistentes conversacionales de uso personal con historial largo.
- Aplicaciones edge en Apple Silicon: las variantes Q4_K_M (2,50 GB) o Q5_K_M (2,89 GB) encajan en Macs con memoria unificada moderada y ofrecen un acuerdo top-1 del 91-94 % frente a la referencia BF16, adecuado para tareas de generacion de texto y resumen.
- Prototipado con presupuesto minimo de memoria: IQ2_M (1,51 GB) o Q2_K (1,67 GB) permiten ejecutar el modelo en entornos con menos de 2 GB de VRAM, a cambio de un acuerdo top-1 del 70-74 %, aceptable para clasificacion, etiquetado o pruebas de concepto.
- Servicio de generacion de texto con llama.cpp como backend: la compatibilidad con endpoints y el soporte nativo de `llama-cli` facilitan montar una API HTTP local para integrar en pipelines de procesamiento de texto por lotes.
- Evaluacion comparativa de cuantizaciones: el repositorio publica KL y acuerdo top-1 por variante, lo que lo hace util como banco de pruebas para estudiar el efecto de la cuantizacion imatrix en modelos de 4B.
- Fine-tuning y trabajo derivado: la licencia Apache 2.0 y el acceso al modelo base permiten modificaciones y redistribucion en entornos comerciales, incluida la conversion a otras cuantizaciones o formatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica unicamente metricas de fidelidad de la cuantizacion frente a la referencia BF16 (divergencia KL media y acuerdo top-1 en WikiText-2 y prosa held-out):

| Quant | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| IQ1_S | 1,06 GB | 3,765380 | 24,10 % | 4,410475 | 14,97 % |
| IQ1_M | 1,13 GB | 2,353876 | 40,74 % | 2,593967 | 32,42 % |
| IQ2_XXS | 1,25 GB | 1,368741 | 54,40 % | 1,489227 | 50,60 % |
| IQ2_XS | 1,35 GB | 0,846842 | 64,58 % | 0,907136 | 61,88 % |
| IQ2_S | 1,42 GB | 0,715388 | 67,15 % | 0,776633 | 64,58 % |
| IQ2_M | 1,51 GB | 0,559070 | 70,52 % | 0,576838 | 69,90 % |
| Q2_K | 1,67 GB | 0,435808 | 74,65 % | 0,465768 | 72,79 % |
| IQ3_XXS | 1,67 GB | 0,316589 | 78,16 % | 0,310687 | 77,64 % |
| IQ3_S | 1,90 GB | 0,167408 | 84,22 % | 0,161384 | 83,98 % |
| IQ3_M | 1,96 GB | 0,161624 | 84,22 % | 0,157055 | 84,12 % |
| Q3_K_M | 2,08 GB | 0,149285 | 84,81 % | 0,157652 | 84,25 % |
| IQ4_XS | 2,27 GB | 0,058376 | 90,56 % | 0,056032 | 90,75 % |
| IQ4_NL | 2,38 GB | 0,056921 | 90,70 % | 0,054298 | 91,12 % |
| Q4_K_S | 2,38 GB | 0,052518 | 91,17 % | 0,053659 | 90,61 % |
| Q4_K_M | 2,50 GB | 0,046543 | 91,75 % | 0,046023 | 90,77 % |
| Q5_K_M | 2,89 GB | 0,015944 | 94,67 % | 0,017414 | 94,78 % |
| Q6_K | 3,31 GB | 0,005922 | 96,77 % | 0,007880 | 96,28 % |
| Q8_0 | 4,28 GB | 0,001609 | 98,18 % | 0,001653 | 98,11 % |

## Requisitos de hardware

- VRAM estimada: desde aproximadamente 1,06 GB (IQ1_S) hasta 4,28 GB (Q8_0) solo para los pesos; hay que anadir la memoria para la cache KV segun el contexto (la model card indica que Q8_0 cabe en GPU de 8 GB o Apple Silicon con hasta 32K de contexto).
- GPU recomendadas: la model card no lista GPUs concretas; el limite indicado es "8 GB+ GPUs and Apple Silicon Macs". Cualquier GPU consumer con 8 GB o mas (por ejemplo, RTX 3060/4060/4070) puede alojar las variantes Q4-Q8 con contexto moderado.
- Cabe en GPU consumer: si. Las variantes IQ2/Q3/Q4 caben en GPUs de 6-8 GB con contextos cortos; las IQ1/IQ2 caben incluso en GPUs de 4 GB y en configuraciones CPU.
- Opciones de despliegue: llama.cpp (soporte nativo GPUF y comando `llama-cli -hf Xylolabs/Qwen3-4B-SafeRL-GGUF:Q4_K_M`); no se documentan otras herramientas como vLLM, TGI, Ollama o LM Studio en la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-SafeRL-GGUF | ~4B | hasta 32K (segun model card) | Apache 2.0 | GGUF para llama.cpp | 18 variantes de cuantizacion; metricas KL y top-1 publicadas |
| Qwen/Qwen3-4B-SafeRL (modelo base) | ~4B | no disponible | Apache 2.0 | pesos originales en Hub; probablemente safetensors | Referencia BF16 de estas cuantizaciones |
| Otros modelos GGUF de 4B de la familia Qwen3 | ~4B | no disponible | Apache 2.0 (segun Qwen3) | multiples repositorios | no disponible en detalle |
| Alternativas de 4B fuera de la familia Qwen3 | no disponible | no disponible | no disponible | no disponible | no se dispone de datos para comparar en la informacion dada |

## Limitaciones y advertencias

- Riesgo de alucinacion: no documentado en la model card; los modelos causales de 4B entrenados con RLHF/safety suelen presentar alucinaciones recurrentes, por lo que conviene validar en produccion.
- Perdida de calidad en cuantizaciones agresivas: IQ1_S retiene solo un 24,10 % de acuerdo top-1 en WikiText-2 y un 14,97 % en prosa held-out; no es recomendable para tareas que requieran fidelidad al modelo base.
- Idiomas: la model card no especifica cobertura linguistica; no se puede asumir soporte multilingue sin verificar el modelo base.
- Restricciones de licencia: Apache 2.0, con atribucion y avisos legales; no se documentan restricciones adicionales por parte de Xylolabs, pero el cumplimiento de la licencia del modelo base (Qwen3) hay que verificarlo en su propia ficha.
- Dependencia de llama.cpp y del proceso de cuantizacion imatrix: el comportamiento real puede variar respecto a la referencia BF16, especialmente en generacion larga y contexto muy extendido.
- No se documentan capacidades de tool calling, agentes ni funciones avanzadas; no asumir su disponibilidad.
- No se han publicado benchmarks de tareas (MMLU, HumanEval, GSM8K), por lo que la evaluacion de calidad se limita a metricas de fidelidad de cuantizacion.
- El repositorio ocupa 37,0 GB porque aloja 18 variantes; descargar solo la variante necesaria para evitar consumo de disco innecesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-saferl-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de assets/Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
