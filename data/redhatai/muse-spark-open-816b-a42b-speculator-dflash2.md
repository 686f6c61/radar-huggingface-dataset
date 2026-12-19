# RedHatAI/Muse-Spark-Open-816B-A42B-speculator.dflash2

## Resumen

Muse-Spark-Open-816B-A42B-speculator.dflash2 es un modelo borrador (draft model) en BF16 diseñado para decodificacion especulativa sobre el verificador meta-models/Muse-Spark-Open-816B-A42B-NVFP4. Lo publica RedHatAI en colaboracion con Inferact, dentro del proyecto Speculators del ecosistema vLLM. No es un modelo generativo autonomo: su funcion es proponer tokens candidatos que el modelo grande verifica, acelerando la inferencia sin alterar la distribucion de salida.

El modelo emplea la arquitectura DFlash2, con cinco capas transformer que consumen estados ocultos extraidos de las capas 42, 46, 50, 54 y 58 del verificador, y propone hasta siete tokens borrador por paso de verificacion. Con 3.377.529.472 parametros (aproximadamente 3,4 mil millones) y un repositorio de 6,8 GB en safetensors, es lo bastante pequeno para ejecutarse en paralelo al modelo principal con un coste de memoria y computo reducido.

Su relevancia actual radica en que la decodificacion especulativa se ha convertido en una tecnica estandar para reducir la latencia de modelos de razonamiento de gran tamano. Este borrador esta calibrado especificamente para un verificador de 816B parametros en NVFP4 y reporta longitudes de aceptacion de hasta 4,6 tokens por paso en tareas de matematicas y codigo, lo que se traduce en un multiplicador efectivo de throughput en despliegues con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 (draft model de 5 capas transformer con extraccion de estados ocultos del verificador) |
| Parametros totales | 3.377.529.472 (aproximadamente 3,4 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible para el borrador; el verificador asociado soporta 1.048.576 tokens |
| Tipos de cuantizacion | BF16 (pesos del borrador); el verificador base usa NVFP4 |
| Idiomas soportados | no disponibles |
| Licencia | muse-model-license (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors (custom_code, libreria speculators) |

## Arquitectura y entrenamiento

El borrador DFlash2 se compone de cinco capas transformer que toman como entrada los estados ocultos del verificador en las capas 42, 46, 50, 54 y 58, junto con un token de mascara con identificador 201818. En cada paso de verificacion propone hasta siete tokens borrador, que el modelo principal valida mediante rechazo por bloques (block rejection sampling) con muestreo probabilistico. La configuracion de entrenamiento documentada incluye secuencias de 8.192 tokens, hasta 4.608 anclas, funcion de perdida de entropia cruzada, optimizador Muon con tasa de aprendizaje 0,003, scheduler coseno con warmup del 1 %, tres epocas, tamano de bloque 8, ponderacion por posicion "dpace" y politica de selector estricta para DFlash2.

El entrenamiento se realiza con la libreria Speculators del proyecto vLLM, que gestiona la preparacion de datos y la extraccion de estados ocultos del verificador. La innovacion principal es el uso de estados ocultos intermedios del modelo grande como senal de condicionamiento: el borrador "ve" representaciones internas del verificador en lugar de solo tokens, lo que mejora la tasa de aceptacion. El despliegue recomendado es vLLM con `speculative-config` apuntando a este modelo, con siete tokens especulativos, muestreo probabilistico, rechazo por bloques y verificacion adaptativa opcional.

## Capacidades

- Decodificacion especulativa: propone hasta siete tokens candidatos por paso de verificacion para el verificador Muse-Spark-Open-816B-A42B-NVFP4.
- Condicionamiento por estados ocultos: consume representaciones de las capas 42, 46, 50, 54 y 58 del verificador.
- Integracion con vLLM: soporta configuracion de verificacion adaptativa (`enable_adaptive_verification`) y metricas por peticion (`--per-request-spec-decode-metrics`).
- Compatibilidad con rechazo por bloques y muestreo probabilistico de borradores.
- No genera respuestas finales por si mismo: requiere siempre el verificador para producir texto valido.
- Capacidades multilingues, de codigo, matematicas o tool calling: no disponibles a nivel de borrador (heredadas del verificador, no documentadas para este modelo).

## Casos de uso

- Aceleracion de inferencia en produccion con vLLM: configurar `--speculative-config` con este borrador y el verificador NVFP4 reduce la latencia por token al aceptar en media 4,2 tokens por paso de verificacion en el conjunto agregado de benchmarks.
- Servicio de razonamiento matematico de alto throughput: en GSM8K y MATH-500 la longitud de aceptacion alcanza 4,558 y 4,613 tokens respectivamente, lo que hace rentable el despliegue con concurrencia de 64 secuencias.
- Generacion de codigo asistida: en HumanEval y MBPP la aceptacion es de 4,477 y 4,474 tokens, adecuado para asistentes de codigo con ventanas de contexto largas.
- Procesamiento de contexto largo: en MRCR con 8 agujas la aceptacion sube a 5,476 tokens, util para tareas de recuperacion de informacion en documentos extensos (hasta 1.048.576 tokens en el verificador).
- Evaluacion comparativa de tecnicas especulativas: el modelo incluye configuraciones documentadas para medir speedup con concurrencias de 1, 4, 8, 16 y 32 y con verificacion adaptativa activada o desactivada.
- Despliegue multi-GPU con tensor parallelism 4 y expert parallelism: el comando de evaluacion documentado usa 4 GPU B200 o B300, con cache KV en FP8 E4M3 y grafo CUDA habilitado.
- Ajuste fino del borrador: la configuracion YAML de entrenamiento permite reentrenar el borrador con Speculators sobre datos propios para dominios especificos.

## Benchmarks y rendimiento

Los datos publicados miden aceptacion de decodificacion especulativa (no precision de respuestas) en 4 GPU NVIDIA B200, con verificacion adaptativa desactivada, 7 tokens propuestos, muestreo probabilistico y rechazo por bloques. La longitud de aceptacion se define como 1 + tokens borrador aceptados / pasos de verificacion.

| Benchmark | Prompts | Longitud de aceptacion | Posicion 1 | Posicion 4 | Posicion 7 |
|---|---:|---:|---:|---:|---:|
| GSM8K | 1.319 | 4,558 | 83,51 % | 47,58 % | 26,30 % |
| HumanEval | 164 | 4,477 | 82,78 % | 45,91 % | 26,08 % |
| MBPP | 500 | 4,474 | 82,84 % | 45,97 % | 25,70 % |
| MATH-500 | 500 | 4,613 | 83,78 % | 48,55 % | 27,17 % |
| MT-Bench | 80 | 3,744 | 77,72 % | 33,48 % | 15,01 % |
| SPEED-Bench qualitative | 880 | 3,762 | 77,68 % | 34,01 % | 14,93 % |
| MRCR, 8 needles | 100 | 5,476 | 91,10 % | 61,94 % | 41,39 % |
| Pooled | 3.543 | 4,215 | 81,02 % | 41,65 % | 21,63 % |

La posicion k indica la fraccion de pasos de verificacion que aceptan al menos k tokens borrador. No se han publicado resultados de benchmarks de precision (MMLU, HumanEval pass@1, etc.) en la informacion disponible, ya que corresponden al verificador y no al borrador.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 6,8 GB en BF16 (tamano del repositorio); el verificador de 816B en NVFP4 requiere cuatro GPU de clase B200/B300 con tensor parallelism 4 y expert parallelism.
- GPU recomendadas: el entorno de evaluacion documentado usa 4 NVIDIA B200 para la suite principal y 4 NVIDIA B300 para MRCR extendido.
- No cabe en GPU de consumo para el sistema completo; el borrador aislado si cabria en una GPU consumer de 8-12 GB, pero carece de utilidad sin el verificador.
- Opciones de despliegue: vLLM con `--speculative-config` (metodo `dflash`, `num_speculative_tokens: 7`, `draft_sample_method: probabilistic`, `rejection_sample_method: block`); no se documentan soportes para llama.cpp, Ollama ni TGI.
- Cache KV: FP8 E4M3 en el verificador; contexto maximo configurado de 1.048.576 tokens, 64 secuencias maximas y 16.384 tokens por lote.
- Latencia y throughput: no se publican cifras absolutas de latencia ni tokens por segundo; solo longitudes de aceptacion y curvas de speedup con concurrencias de 1 a 32.

## Comparativa con modelos similares

No se dispone de informacion sobre otros borradores especulativos comparables en la documentacion proporcionada. Los datos disponibles solo permiten comparar este borrador con la ejecucion sin decodificacion especulativa del mismo verificador, que es la linea base usada en las curvas de speedup del autor.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Spark-Open-816B-A42B-speculator.dflash2 | 3,4 mil millones | no disponible (verificador: 1.048.576) | muse-model-license | Hugging Face, 571 descargas |
| Verificador sin borrador (linea base) | 816B (A42B activos) | 1.048.576 | muse-model-license | Hugging Face |
| Otros borradores especulativos | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo no es autonomo: sin el verificador Muse-Spark-Open-816B-A42B-NVFP4 no produce texto utilizable.
- Los benchmarks publicados miden aceptacion especulativa, no precision de respuestas; no deben interpretarse como calidad del modelo.
- La licencia muse-model-license incluye una politica de uso que debe revisarse antes de cualquier despliegue comercial; no es una licencia permisiva estandar.
- Los idiomas soportados no estan documentados para este modelo.
- La aceptacion cae de forma marcada en posiciones altas (21,63 % en posicion 7 en el agregado), por lo que el speedup real depende del tipo de tarea y de la concurrencia.
- El despliegue documentado exige `--trust-remote-code` y codigo personalizado de la libreria speculators.
- La verificacion adaptativa estaba desactivada en las mediciones de aceptacion reportadas; su efecto solo se documenta en las curvas de speedup.
- No se han publicado cifras de latencia absoluta ni throughput en tokens por segundo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/Muse-Spark-Open-816B-A42B-speculator.dflash2
- Verificador base: https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B-NVFP4
- Repositorio Speculators: https://github.com/vllm-project/speculators
- Documentacion de entrenamiento de Speculators: https://docs.vllm.ai/projects/speculators/en/latest/user_guide/tutorials/train/
- Organizacion Inferact: https://huggingface.co/Inferact
- Licencia muse-model-license: LICENSE.md en el repositorio del modelo
