# ThakiCloud/Qwen3-30B-A3B-NVFP4-RTN

## Resumen

Qwen3-30B-A3B-NVFP4-RTN es una version cuantizada a NVFP4 (4 bits en pesos y activaciones) del modelo MoE Qwen/Qwen3-30B-A3B, publicada por ThakiCloud. La cuantizacion se ha realizado con la libreria llm-compressor mediante el metodo round-to-nearest (RTN) en modo oneshot sobre 1.024 muestras de calibracion. El resultado ocupa 18,11 GB en disco frente a los 56,89 GB del original en bf16, una reduccion de 3,14x.

El checkpoint forma parte de un par deliberado: existe un hermano identico en anchura de bits y tamano de fichero, ThakiCloud/Qwen3-30B-A3B-NVFP4-GPTQ, construido con GPTQ en lugar de RTN, de modo que el compromiso entre coste de cuantizacion y calidad quede expuesto y no solo afirmado. El modelo esta pensado para servir en GPUs Blackwell (SM100) con vLLM, donde existe soporte nativo de NVFP4 mediante el backend FLASHINFER_TRTLLM para el MoE. En Hopper (H200/H100) vLLM cae a emulacion Marlin, con un rendimiento medido de aproximadamente 0,85x respecto a bf16.

La relevancia practica es doble: reduce el peso del modelo lo suficiente para despliegues con memoria ajustada y, en Blackwell, mejora la eficiencia energetica por token (46,8 tok/J frente a 27,4 tok/J en bf16, medido en un B200 con carga no saturada). La licencia es Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 MoE (qwen3_moe), transformer con mezcla de expertos |
| Parametros totales | 30B (denominacion del modelo base Qwen3-30B-A3B) |
| Parametros activos | 3B (denominacion A3B del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de despliegue usa --max-model-len 8192) |
| Tipos de cuantizacion | NVFP4 (4 bits en pesos y activaciones), formato compressed-tensors; calibracion RTN oneshot sobre 1.024 muestras |
| Idiomas soportados | Ingles (en) y coreano (ko) segun los metadatos de la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), 18,11 GB en disco |

## Arquitectura y entrenamiento

El modelo base es Qwen3-30B-A3B, un transformer con arquitectura de mezcla de expertos (MoE) de 30B parametros totales y 3B activos por token. Esta ficha no dispone de datos sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO), por lo que no se detallan aqui.

La innovacion tecnica de esta publicacion es exclusivamente la cuantizacion: pesos y activaciones en NVFP4 generados con llm-compressor mediante round-to-nearest en un unico paso (oneshot) sobre 1.024 muestras de calibracion. El proceso de cuantizacion tardo 5.271 segundos, frente a los 23.730 segundos de la variante GPTQ (4,5x mas lenta). El repositorio incluye quantize_meta.json con los tiempos de cuantizacion. La model card verifica explicitamente la ruta de kernel: en un B200 con vLLM 0.27.1 el backend usado es FLASHINFER_TRTLLM para el MoE NVFP4, sin aviso de fallback; en Hopper la ejecucion pasa por emulacion Marlin.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento y matematicas: evaluado en GSM8K-CoT (8-shot, generativo).
- Conocimiento general: evaluado en MMLU (loglikelihood, 14.042 preguntas).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: la model card declara ingles y coreano; el resto de idiomas no esta evaluado ni declarado.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada; el codigo, el multilingue y el contexto largo se declaran explicitamente no evaluados.

## Casos de uso

- Despliegue de inferencia en GPUs Blackwell con vLLM: el caso principal. El checkpoint esta construido para SM100 y usa el backend nativo FLASHINFER_TRTLLM, por lo que se sirve con `vllm serve ThakiCloud/Qwen3-30B-A3B-NVFP4-RTN --max-model-len 8192` y reduce la huella de memoria a 18,11 GB frente a 56,89 GB en bf16.
- Servicio con restricciones de memoria: en entornos donde el original bf16 no cabe, la reduccion de 3,14x permite alojar el modelo en GPUs de menor capacidad, aceptando una perdida de aproximadamente 1 punto porcentual en MMLU medida en H200.
- Evaluacion comparativa de metodos de cuantizacion: el par RTN/GPTQ permite medir en propio hardware el compromiso entre 5.271 s y 23.730 s de cuantizacion y la diferencia de calidad (en H200, -1,03pp frente a -0,36pp en MMLU).
- Razonamiento matematico en produccion: GSM8K-CoT strict se mantiene en 0,8999 en H200 y 0,8438 en B200, sin degradacion medible en H200; adecuado para tareas de resolucion de problemas aritmeticos donde el modelo base ya rinde bien.
- Eficiencia energetica en inferencia decode-dominant: en B200 se midieron 46,8 tok/J frente a 27,4 tok/J en bf16, lo que resulta relevante para despliegues con coste electrico o termico dominante (con la cautela de que la ejecucion no estaba saturada).
- Clasificacion y respuesta a preguntas de conocimiento general: MMLU de 0,7676 en H200 y 0,7619 en B200, util para tareas de QA y evaluacion de conocimiento donde se acepta la perdida de aproximadamente 1pp respecto a bf16.
- Base para fine-tuning o destilacion sobre checkpoint cuantizado: no recomendado como caso de uso principal, ya que la model card no documenta soporte de entrenamiento sobre esta variante.

## Benchmarks y rendimiento

Resultados medidos en un H200 (Hopper), vLLM 0.27.1, lm-eval 0.4.12, conjuntos completos sin --limit, una ejecucion por build. MMLU n=14.042 (loglikelihood); GSM8K-CoT n=1.319, 8-shot (generativo, strict).

| Build | Receta | Tiempo de cuantizacion | MMLU | GSM8K (strict) |
|---|---|---|---|---|
| Qwen/Qwen3-30B-A3B (bf16) | — | — | 0,7779 | 0,8741 |
| Este modelo (NVFP4-RTN) | llm-compressor, RTN | 5.271 s | 0,7676 (-1,03pp) | 0,8999 |
| Qwen3-30B-A3B-NVFP4-GPTQ | llm-compressor, GPTQ | 23.730 s | 0,7743 (-0,36pp) | 0,8878 |
| RedHatAI/Qwen3-30B-A3B-NVFP4 | RTN | — | 0,7675 (-1,04pp) | 0,8939 |

Resultados re-medidos en un B200 (sm100, backend FLASHINFER_TRTLLM NVFP4 MoE, vllm/vllm-openai:v0.27.1, lm-eval 0.4.12, mismas tareas y conjuntos completos, 2 ejecuciones por build; MMLU identico entre ejecuciones; error estandar del harness +-0,0034):

| Build | MMLU | GSM8K-CoT (strict) |
|---|---|---|
| bf16 | 0,7779 | 0,8757 |
| GPTQ | 0,7643 | 0,8946 / 0,8961 |
| Este modelo (RTN) | 0,7619 | 0,8438 |
| RedHatAI/Qwen3-30B-A3B-NVFP4 | 0,7611 | 0,8954 |

En B200, el build RTN queda 1,36pp por debajo de bf16 en MMLU y 0,24pp por debajo del GPTQ; en GSM8K strict queda 3,19pp por debajo de bf16. En H200 el build RTN pierde aproximadamente 1pp de MMLU (z = -2,2) y reproduce a RedHatAI/Qwen3-30B-A3B-NVFP4 con una diferencia de 0,01pp. La model card aclara que no se afirma que la cuantizacion mejore las matematicas: la afirmacion defendible es que no hay degradacion medible en GSM8K en las ejecuciones de H200. No se han publicado resultados de benchmarks de codigo, multilingue ni contexto largo.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 18,11 GB en disco; la VRAM necesaria incluye pesos mas cache KV y activaciones, no cuantificada en la informacion proporcionada.
- GPU recomendadas: B200 (SM100, Blackwell) para la ruta nativa NVFP4 con backend FLASHINFER_TRTLLM; H200/H100 (Hopper) funcionan pero mediante emulacion Marlin.
- Cabe en consumer GPU: no disponible en la informacion proporcionada.
- Opciones de despliegue: vLLM 0.27.1 (comando de ejemplo `vllm serve ThakiCloud/Qwen3-30B-A3B-NVFP4-RTN --max-model-len 8192`). La model card no documenta otros motores.
- Latencia y throughput estimados: no disponible; la model card retira expresamente su afirmacion de throughput porque la ejecucion no estaba saturada (utilizacion de GPU 54-85% con prompts de 29 tokens). En Hopper, vLLM con emulacion Marlin se midio a aproximadamente 0,85x respecto a bf16.
- Eficiencia energetica: 46,8 tok/J en B200 frente a 27,4 tok/J en bf16, con la cautela de carga no saturada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU (H200 / B200) | GSM8K strict (H200 / B200) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-30B-A3B (bf16) | 30B totales, 3B activos | no disponible | 0,7779 / 0,7779 | 0,8741 / 0,8757 | Apache 2.0 | Hugging Face |
| Este modelo (NVFP4-RTN) | 30B totales, 3B activos | no disponible | 0,7676 / 0,7619 | 0,8999 / 0,8438 | Apache 2.0 | Hugging Face |
| ThakiCloud/Qwen3-30B-A3B-NVFP4-GPTQ | 30B totales, 3B activos | no disponible | 0,7743 / 0,7643 | 0,8878 / 0,8946-0,8961 | Apache 2.0 | Hugging Face |
| RedHatAI/Qwen3-30B-A3B-NVFP4 | 30B totales, 3B activos | no disponible | 0,7675 / 0,7611 | 0,8939 / 0,8954 | no disponible | Hugging Face, 1,23 GB mas pequeno |

El hermano GPTQ cuesta 4,5x mas tiempo de cuantizacion y gana 0,67pp en MMLU en H200 y 0,24pp en B200 respecto a este build. Frente a RedHatAI/Qwen3-30B-A3B-NVFP4, las diferencias en MMLU son de 0,01pp en H200 y 0,08pp en B200, dentro del error del harness; el checkpoint de RedHatAI es 1,23 GB mas pequeno.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada.
- Limitaciones de contexto o idioma: el comportamiento en contexto largo y en idiomas distintos del ingles y el coreano no esta evaluado ni declarado; la model card lo indica explicitamente ("code, multilingual and long-context behaviour are unevaluated and unclaimed").
- Restricciones de licencia: Apache 2.0; no se documentan restricciones adicionales para uso comercial.
- Solo Blackwell: en Hopper (H200/H100) vLLM cae a emulacion Marlin y el rendimiento medido es aproximadamente 0,85x respecto a bf16; NVFP4 no es una ganancia de velocidad en SM90, donde FP8 es el formato que gana.
- Perdida de calidad: 1,03pp en MMLU en H200 y 1,36pp en B200 respecto a bf16; en B200, 3,19pp en GSM8K strict respecto a bf16. Las afirmaciones de "estadisticamente indistinguible" y de coincidencia de 0,01pp con RedHatAI corresponden solo a las ejecuciones en H200.
- La model card no afirma que la cuantizacion mejore las matematicas; la variacion observada en GSM8K no es separable del ruido de muestreo (z entre 1,1 y 2,1 sobre 1.319 muestras generativas).
- La medicion de eficiencia energetica se hizo con carga no saturada; el dato de throughput queda retirado por el autor.
- Verificar en el log de servicio la linea de backend: un aviso de MARLIN o de soporte nativo de FP4 indica emulacion, no ejecucion FP4 real.
- Alcance de la evaluacion: un modelo, una receta, una version de motor y una generacion de GPU para la afirmacion de kernel; calidad medida solo en MMLU y GSM8K.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/Qwen3-30B-A3B-NVFP4-RTN
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Hermano GPTQ: https://huggingface.co/ThakiCloud/Qwen3-30B-A3B-NVFP4-GPTQ
- Checkpoint NVFP4 de RedHatAI: https://huggingface.co/RedHatAI/Qwen3-30B-A3B-NVFP4
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios de codigo ni demos adicionales.
