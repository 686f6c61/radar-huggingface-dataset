# Xylolabs/KV1-1.2B-NVFP4

## Resumen

KV1-1.2B-NVFP4 es una cuantizacion en formato NVFP4 (FP4 de NVIDIA con escalas por grupo) del modelo base klein-ml/KV1-1.2B, publicada por Xylolabs. No se trata de un modelo entrenado desde cero, sino de un checkpoint derivado cuyo proposito es reducir el peso de los parametros a 4 bits para abaratar la inferencia en GPUs NVIDIA, manteniendo la coherencia del modelo original. El repositorio ocupa 0,9 GB y los pesos resultantes pesan 0,851 GB.

El modelo base emplea la arquitectura LFM2 (segun la etiqueta `lfm2` del repositorio), un transformer de aproximadamente 1.200 millones de parametros orientado a generacion de texto y conversacion. La cuantizacion se ha realizado con ModelOpt combinando OBS/GPTQ en grupos de 16 pesos, y las proyecciones que vLLM fusiona comparten escalas FP4 globales. La licencia es "other", heredada de la revision upstream fijada.

Su relevancia es practica: demuestra que un modelo de ~1,2B puede servirse en FP4 con una degradacion medible y acotada (KL medio de 0,0327 en W4A16 y 0,0962 en W4A4 sobre tres conjuntos de evaluacion), lo que lo hace interesante para despliegues con VRAM muy limitada. La aceleracion nativa W4A4 requiere hardware Blackwell; en Hopper se ejecuta como GEMM FP4 solo de pesos con activaciones BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (transformer), segun etiqueta del repositorio |
| Parametros totales | ~1,2B (denominacion del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible en la model card; el ejemplo de servicio usa `--max-model-len 1024` |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4 simulada), grupos de 16 pesos, OBS/GPTQ |
| Idiomas soportados | no disponible |
| Licencia | other (heredada de la revision upstream fijada) |
| Formato de pesos | safetensors (ModelOpt), libreria transformers, `custom_code` |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo klein-ml/KV1-1.2B en la revision `56695c436711`. La arquitectura subyacente es LFM2, un transformer decoder-only de unos 1,2B parametros; no hay informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. Esta ficha no puede confirmar esos datos.

La innovacion tecnica del checkpoint es el esquema de cuantizacion: pesos en FP4 con escalas por grupo de 16 elementos, calibradas mediante OBS/GPTQ, y escalas globales compartidas entre proyecciones que vLLM fusiona. Se ofrecen dos variantes: W4A16 (pesos FP4, activaciones BF16) y W4A4 (activaciones FP4 simuladas con escalas de entrada calibradas). La primera funciona en Hopper mediante `HummingNvFp4LinearKernel`; la segunda solo obtiene aceleracion nativa en Blackwell.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Inferencia compatible con endpoints de Hugging Face (`endpoints_compatible`).
- Ejecucion en vLLM con el backend de cuantizacion `modelopt_fp4`.
- Capacidad de razonamiento, codigo o matematicas: no documentada en la informacion disponible.
- Tool calling / function calling: no documentado.
- Soporte de agentes o razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas (idiomas no disponibles).
- Capacidades especiales (modo thinking, vision, audio): no documentadas.

## Casos de uso

- Servicio de chat con VRAM muy limitada: al pesar 0,851 GB, el checkpoint permite desplegar un modelo conversacional de ~1,2B en GPUs de gama baja o en instancias compartidas, usando vLLM con `--quantization modelopt_fp4`.
- Prototipado rapido de asistentes conversacionales: la compatibilidad con endpoints y con transformers permite integrarlo en demos y pruebas de concepto sin infraestructura dedicada.
- Generacion de texto en lote con presupuesto de memoria ajustado: la reduccion a FP4 multiplica el numero de instancias servibles por GPU en comparacion con pesos BF16.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio incluye metricas de KL y top-1 frente a BF16 y frente a llama.cpp Q4_K_M, lo que lo convierte en una referencia util para estudiar el impacto de NVFP4 en modelos pequenos.
- Despliegue en Blackwell con aceleracion W4A4: en hardware Blackwell puede aprovechar la GEMM FP4 nativa para reducir latencia en inferencia interactiva.
- Filtrado o clasificacion de texto ligera: para tareas de generacion corta donde la coherencia en las primeras decenas de tokens es suficiente, el checkpoint mantiene una tasa de respuestas codiciosas correctas de 20/33 (W4A16).

## Benchmarks y rendimiento

Datos publicados en la model card (KL respecto a BF16 y acuerdo top-1):

| Variante | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | KL medio | Respuestas codiciosas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| NVFP4-W4A16 | 0,851 GB | 0,032148 | 90,55% | 0,030247 | 91,93% | 0,035745 | 90,17% | 0,032713 | 20/33 |
| NVFP4-W4A4 | 0,851 GB | 0,104894 | 83,11% | 0,076077 | 86,94% | 0,107665 | 83,61% | 0,096212 | 21/33 |

Comparacion indicada por el autor: W4A16 obtuvo 20/33 con KL medio 0,032713, frente a llama.cpp Q4_K_M con 21/33 y KL medio 0,041715. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 0,851 GB; con overhead de runtime y cache KV para contexto de 1024 tokens, cabe holgadamente en GPUs de 4-8 GB.
- GPU recomendadas: NVIDIA Hopper (H100) para la ruta W4A16 con `HummingNvFp4LinearKernel`; NVIDIA Blackwell para aceleracion nativa W4A4.
- GPU de consumo: el tamano permite ejecucion en RTX 4090 y previsiblemente en GPUs consumer con 8 GB o mas, aunque la model card solo documenta pruebas en Hopper.
- Opciones de despliegue: vLLM 0.34.0 con `--quantization modelopt_fp4`; transformers con `custom_code`. No se documenta soporte de llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles. La model card solo indica que genero texto coherente en dos prompts codiciosos, con 8 y 0 tokens coincidentes antes de divergir de BF16 respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs KV1-1.2B-NVFP4 | ~1,2B | no disponible | NVFP4 W4A16/W4A4 | other | 0,851 GB, KL medio 0,0327 (W4A16) |
| klein-ml/KV1-1.2B (base) | ~1,2B | no disponible | BF16 | other | Referencia de calidad; pesos completos |
| llama.cpp Q4_K_M del mismo base | ~1,2B | no disponible | Q4_K_M | other | 21/33 codiciosas, KL medio 0,041715 |

No se dispone de datos suficientes para comparar con otros modelos de ~1,2B de terceros (por ejemplo, variantes de la familia LFM2 o Qwen de tamano similar) en rendimiento o contexto.

## Limitaciones y advertencias

- Degradacion medible frente a BF16: KL medio de 0,0327 (W4A16) y 0,0962 (W4A4); la divergencia en generacion codiciosa es notable (solo 8 y 0 tokens coincidentes en los dos prompts de prueba).
- La aceleracion nativa W4A4 solo esta disponible en Blackwell; en Hopper se ejecuta como GEMM FP4 solo de pesos, sin la ganancia completa.
- Contexto no documentado; el ejemplo oficial limita a 1024 tokens, por lo que no se debe asumir una ventana larga.
- Idiomas soportados no disponibles: riesgo de comportamiento deficiente fuera del idioma o idiomas del modelo base.
- Licencia "other" heredada del upstream: es imprescindible revisar los terminos de klein-ml/KV1-1.2B antes de uso comercial.
- Riesgo de alucinacion inherente a un modelo de ~1,2B; no se han publicado evaluaciones de sesgo ni de seguridad.
- El recuento de parametros no esta verificado y no debe inferirse de los pesos cuantizados.
- El checkpoint depende de `custom_code` y de una version concreta de vLLM (0.34.0); la compatibilidad con otras versiones no esta garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/KV1-1.2B-NVFP4
- Modelo base: https://huggingface.co/klein-ml/KV1-1.2B
- Revision upstream fijada: https://huggingface.co/klein-ml/KV1-1.2B/tree/56695c436711cd6af059b84aa9d63cf0cc80866c
- Model card upstream: https://huggingface.co/klein-ml/KV1-1.2B/blob/56695c436711cd6af059b84aa9d63cf0cc80866c/README.md
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/KV1-1.2B-NVFP4/blob/main/BENCHMARKS.md
