# RedHatAI/Inkling-2-Mini-speculator.dflash2-FP8

## Resumen

Inkling-2-Mini-speculator.dflash2-FP8 es un modelo borrador (*drafter*) para decodificacion especulativa, publicado por RedHatAI como version cuantizada en FP8 por bloques del modelo base RedHatAI/Inkling-2-Mini-speculator.dflash2. Su funcion no es generar respuestas finales, sino proponer tokens candidatos que un modelo verificador de mayor tamano (thinkingmachines/Inkling-2-Mini) acepta o rechaza, acelerando la inferencia sin alterar la distribucion de salida cuando se aplica muestreo de rechazo estandar.

El modelo emplea una arquitectura de tres capas decoder con atencion deslizante de 1.024 tokens y un bloque de borrador de tamano 8 con muestreo de ancla. Captura los estados ocultos del verificador en los indices `[0, 41, 42, 47, 48]` para condicionar las propuestas. La cuantizacion FP8 E4M3 en bloques de 128x128 reduce el fichero de pesos a 497.445.368 bytes, un 35,5 % menos que la version BF16, con escalas de activacion FP8 dinamicas en grupos de 128.

Es relevante ahora porque la decodificacion especulativa se ha consolidado como tecnica estandar para reducir latencia en despliegues de LLM en produccion, y esta version cuantizada mantiene la tasa de aceptacion del borrador BF16 (diferencia inferior al 5 % en la mayoria de benchmarks) mientras reduce el consumo de memoria del drafter. El modelo esta disenado para servirse con vLLM y el metodo dflash, y fue evaluado en NVIDIA H100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 3 capas con atencion deslizante de 1.024 tokens (borrador especulativo DFlash2) |
| Parametros totales | 385.819.392 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como valor propio del drafter; el verificador se evaluo con hasta 1.204.224 tokens en modo experimental y 327.680 en pruebas MRCR |
| Tipos de cuantizacion | FP8 E4M3 en bloques de 128x128 con escalas FP32; activaciones FP8 dinamicas en grupos de 128; componentes en BF16 (selector de candidatos, proyecciones de convolucion y normalizacion) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato `float-quantized` de compressed-tensors) |

## Arquitectura y entrenamiento

El modelo es un borrador especulativo de tipo DFlash2 con tres capas decoder y atencion deslizante de 1.024 tokens. Genera bloques de 8 tokens candidatos mediante muestreo de ancla y se condiciona a los estados ocultos del verificador capturados en los indices `[0, 41, 42, 47, 48]`. Las proyecciones de atencion, MLP y la proyeccion de entrada de estados ocultos del verificador estan cuantizadas en FP8, mientras que el selector de candidatos, las proyecciones de convolucion y las normalizaciones permanecen en BF16.

La cuantizacion se realizo con LLM Compressor 0.15.0 y compressed-tensors 0.20.1, aplicando el esquema `FP8_BLOCK` mediante `QuantizationModifier` sobre 22 matrices seleccionadas, con escalas de bloque en FP32 y escalas de activacion calculadas dinamicamente en inferencia. El manifiesto de cuantizacion incluye checksums de origen y salida. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO; la model card solo documenta el proceso de cuantizacion y la evaluacion.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa en bloques de hasta 8 propuestas por paso.
- Integracion con el verificador Inkling-2-Mini mediante captura de estados ocultos en indices concretos.
- Soporte de muestreo probabilistico de propuestas y muestreo de rechazo estandar.
- Compatible con vLLM mediante el metodo `dflash` y el backend `compressed-tensors`.
- Soporte de contextos largos heredado del verificador: se evaluo con prompts de hasta 1.196.481 tokens en modo experimental.
- Capacidades de razonamiento, codigo, matematicas y multilinguee evaluadas indirectamente a traves de la tasa de aceptacion del verificador en SPEED-Bench.
- No es un modelo de proposito general: no genera respuestas finales por si mismo ni soporta tool calling o uso como agente de forma autonoma.

## Casos de uso

- Aceleracion de inferencia en produccion: el drafter propone hasta 7-8 tokens por paso que el verificador Inkling-2-Mini acepta o rechaza, logrando 2,18x de throughput frente a la ejecucion solo con verificador en H100.
- Despliegue de bajo coste en servidores con memoria limitada: al ocupar un 35,5 % menos que la version BF16 (497 MB frente a ~771 MB), permite reservar mas VRAM para el verificador o para mayor concurrencia.
- Servicio de chat interactivo con latencia reducida: con `num_speculative_tokens` ajustado a 7 y concurrencia de hasta 128 secuencias, reduce el tiempo por token percibido en conversaciones multi-turno.
- Procesamiento de documentos largos: el borrador mantiene tasas de aceptacion superiores a 4,2 en MRCR 8-needle incluso con prompts de 512K-1M tokens, adecuado para RAG sobre corpus extensos.
- Evaluacion de pipelines de decodificacion especulativa: sirve como referencia para medir el impacto de la cuantizacion FP8 en la tasa de aceptacion frente al borrador BF16 en entornos de investigacion.
- Integracion en serving con vLLM: se configura via `--speculative-config` con `method: dflash`, `quantization: compressed-tensors` y `draft_sample_method: probabilistic`, lo que permite activarlo sin cambios en el modelo verificador.
- Generacion de codigo asistida en IDE: los benchmarks de HumanEval y MBPP muestran tasas de aceptacion de 4,322 y 4,516 respectivamente, lo que se traduce en aceleracion efectiva en tareas de autocompletado.

## Benchmarks y rendimiento

Los datos publicados miden la longitud de aceptacion agrupada (uno mas los tokens aceptados dividido por pasos de verificacion) con temperatura 1, esfuerzo de razonamiento maximo, 8 propuestas probabilisticas, rechazo estandar y limite de salida de 4.096 tokens. No son puntuaciones de calidad del modelo, sino metricas de eficiencia del borrador.

| Benchmark | Peticiones emparejadas | BF16 | FP8-block |
|---|---:|---:|---:|
| GSM8K | 80 | 5,425 | 5,240 |
| HumanEval | 80 | 4,361 | 4,322 |
| Math500 | 80 | 4,439 | 4,361 |
| MBPP | 80 | 4,436 | 4,516 |
| MT-Bench | 160 | 3,369 | 3,349 |
| MRCR 8-needle | 100 | 5,019 | 4,803 |

Resultados cualitativos de SPEED-Bench (930 peticiones, concurrencia 32):

| Categoria | Peticiones | BF16 | FP8-block |
|---|---:|---:|---:|
| Coding | 89 | 4,110 | 4,107 |
| Humanities | 16 | 2,821 | 2,852 |
| Math | 36 | 5,115 | 5,060 |
| Multilingual | 80 | 3,398 | 3,356 |
| QA | 80 | 3,367 | 3,352 |
| RAG | 105 | 3,957 | 3,900 |
| Reasoning | 190 | 3,504 | 3,498 |
| Roleplay | 158 | 2,831 | 2,806 |
| STEM | 12 | 2,994 | 2,989 |
| Summarization | 80 | 3,923 | 3,925 |
| Writing | 84 | 2,984 | 2,964 |
| Overall | 930 | 3,388 | 3,373 |

Aceptacion en contexto largo (MRCR 8-needle, 800 peticiones, 4x H100, contexto experimental de 1.204.224 tokens):

| Longitud de prompt | Peticiones | BF16 | FP8-block |
|---|---:|---:|---:|
| 4K-8K | 89 | 4,165 | 4,185 |
| 8K-16K | 89 | 4,259 | 4,211 |
| 16K-32K | 101 | 4,356 | 4,299 |
| 32K-64K | 97 | 4,517 | 4,506 |
| 64K-128K | 109 | 4,756 | 4,818 |
| 128K-256K | 98 | 4,954 | 4,868 |
| 256K-512K | 98 | 4,724 | 4,875 |
| 512K-1M | 92 | 4,516 | 4,536 |
| Mas de 1M | 27 | 4,810 | 4,892 |
| Overall | 800 | 4,558 | 4,568 |

Rendimiento: 2,18x de throughput frente a verificador solo y 1,008x de throughput del drafter frente a BF16, medias geometricas sobre 36 comparaciones emparejadas en una H100, concurrencias 1, 8, 16, 32, 64 y 128 con limite de 128 secuencias y tope de salida de 2.048 tokens.

## Requisitos de hardware

- VRAM estimada para el drafter: aproximadamente 0,5 GB para los pesos FP8 (fichero de 497.445.368 bytes); el repo completo ocupa 1,0 GB. El verificador Inkling-2-Mini requiere VRAM adicional no especificada en la informacion disponible.
- GPU recomendadas: NVIDIA H100 (entorno de evaluacion documentado, con tensor-parallel-size 1 para el servicio y 4 GPUs para las pruebas de contexto extremo).
- Cabe en GPU de consumo: si, el drafter por si solo cabe en cualquier GPU con al menos 1 GB libre; el despliegue completo depende del verificador.
- Opciones de despliegue: vLLM con soporte de Inkling 2 Mini, DFlash2 y FP8 por bloques de compressed-tensors (evaluado con vLLM 0.34.1rc1.dev58+gba4b266df); no hay soporte documentado para llama.cpp, Ollama ni TGI.
- Configuracion de servicio: `--tensor-parallel-size 1`, `--max-model-len 32768`, `--max-num-seqs 128`, `--max-num-batched-tokens 8192`, `--gpu-memory-utilization 0.88`, sin prefix caching, con `--speculative-config` indicando `method: dflash`, `quantization: compressed-tensors`, `num_speculative_tokens: 7` (u 8 para configuracion de aceptacion) y `draft_sample_method: probabilistic`.
- Latencia y throughput: 2,18x de throughput frente a verificador solo en H100; no se proporcionan valores absolutos de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---:|---|---|---|---|
| RedHatAI/Inkling-2-Mini-speculator.dflash2-FP8 | 385,8 M | heredado del verificador | FP8 por bloques 128x128 | no disponible | Objeto de esta ficha; 497 MB |
| RedHatAI/Inkling-2-Mini-speculator.dflash2 | no disponible | heredado del verificador | BF16 | no disponible | Version base; ~771 MB; tasa de aceptacion ligeramente superior |
| thinkingmachines/Inkling-2-Mini | no disponible | hasta 1.204.224 tokens (experimental) | no disponible | no disponible | Verificador; no es un drafter comparable en funcion |

No se dispone de informacion sobre otros drafters especulativos de la misma categoria (por ejemplo, borradores EAGLE o Medusa para otros modelos) en los datos proporcionados, por lo que la comparativa se limita a las variantes del propio Inkling-2-Mini.

## Limitaciones y advertencias

- El modelo no genera respuestas finales: es un componente auxiliar que requiere el verificador thinkingmachines/Inkling-2-Mini y un build de vLLM con soporte especifico de Inkling 2 Mini, DFlash2 y compressed-tensors FP8 por bloques.
- La cuantizacion FP8 reduce ligeramente la tasa de aceptacion en la mayoria de benchmarks (por ejemplo, 5,425 a 5,240 en GSM8K y 5,019 a 4,803 en MRCR), aunque el impacto global es pequeno.
- Los resultados de throughput se midieron con una unica ejecucion por configuracion y con prompts de benchmark que tambien informaron la seleccion de checkpoints, lo que puede introducir sesgo en las cifras.
- El contexto de 1.204.224 tokens es experimental y se evaluo con tensor-parallel-size 4 en cuatro H100; no debe asumirse como limite estable de produccion.
- No se dispone de informacion sobre licencia, idiomas soportados ni sesgos conocidos; antes de uso comercial es imprescindible verificar la licencia del modelo base y del verificador.
- Al ser un borrador especulativo, cualquier fallo en la captura de estados ocultos del verificador o en los indices `[0, 41, 42, 47, 48]` degrada la aceptacion o provoca errores de carga.
- No hay soporte documentado para backends distintos de vLLM, lo que limita su portabilidad a otros entornos de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/Inkling-2-Mini-speculator.dflash2-FP8
- Modelo base BF16: https://huggingface.co/RedHatAI/Inkling-2-Mini-speculator.dflash2
- Verificador Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Manifiesto de cuantizacion: https://huggingface.co/RedHatAI/Inkling-2-Mini-speculator.dflash2-FP8/blob/main/quantization-manifest.json
- Resultados de aceptacion (4096): https://huggingface.co/RedHatAI/Inkling-2-Mini-speculator.dflash2-FP8/blob/main/eval/acceptance-4096.csv
- Resultados SPEED-Bench: https://huggingface.co/RedHatAI/Inkling-2-Mini-speculator.dflash2-FP8/blob/main/eval/speedbench-qualitative-4096.csv
- Resultados MRCR 8-needle: https://huggingface.co/RedHatAI/Inkling-2-Mini-speculator.dflash2-FP8/blob/main/eval/mrcr-8needle-4096.csv
