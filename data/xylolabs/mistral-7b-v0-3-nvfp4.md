# Xylolabs/Mistral-7B-v0.3-NVFP4

## Resumen

Mistral-7B-v0.3-NVFP4 es una version cuantizada a NVFP4 (formato de punto flotante de 4 bits de NVIDIA) del modelo base mistralai/Mistral-7B-v0.3, publicada por Xylolabs. El modelo original de Mistral AI es un transformer decoder-only de 7.000 millones de parametros con una ventana de contexto de 32.768 tokens y un vocabulario ampliado a 32.768 tokens respecto a la version 0.2. Esta variante reduce el peso del repositorio a 4,5 GB frente a los aproximadamente 14,5 GB del original en BF16.

La cuantizacion NVFP4 esta pensada para acelerar la inferencia en GPUs NVIDIA con soporte de FP4 (arquitecturas Blackwell y posteriores), manteniendo una fidelidad alta respecto al modelo en BF16: la model card reporta una divergencia KL media de 0,01533 y un 93,92 % de acuerdo top-1 en configuracion W4A16, y 0,04097 con 90,30 % en W4A4. Es relevante porque permite desplegar un modelo de 7B con contexto largo en hardware con memoria limitada o compartida (la propia model card cita un NVIDIA DGX Spark) sin renunciar a la licencia Apache-2.0 del modelo base.

El modelo es de generacion de texto, sin fine-tuning instruct adicional: es un modelo base con pesos cuantizados, por lo que no incorpora alineamiento conversacional ni moderacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: Mistral-7B-v0.3) |
| Parametros totales | 7B (modelo base); el recuento de la cuantizada no esta verificado en el repo |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4), etiquetado tambien como 8-bit y modelopt |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (cuantizacion modelopt_fp4 compatible con vLLM) |

## Arquitectura y entrenamiento

El modelo subyacente es Mistral-7B-v0.3, un transformer decoder-only de 7.000 millones de parametros con vocabulario de 32.768 tokens, heredero de Mistral-7B-v0.2 con el vocabulario extendido. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si se aplico RLHF o DPO; es un modelo base, no instruct.

La intervencion de Xylolabs es exclusivamente de cuantizacion: conversion de los pesos a NVFP4 mediante modelopt, con dos modos de ejecucion en precision de activaciones (W4A16: pesos 4 bits, activaciones 16 bits; W4A4: ambos 4 bits). Se reemplazaron los pesos el 22 de diciembre de 2026 para que las capas que vLLM fusiona compartan una unica escala. La model card recomienda servir con vLLM usando `--quantization modelopt_fp4` y `--gpu-memory-utilization 0.8`; la version indicada de referencia es vLLM 0.35.0rc1.dev1031.

## Capacidades

- Generacion de texto autoregresiva en ingles (idiomas adicionales no declarados en la model card).
- Modelo base sin alineamiento: no es un asistente conversacional y no tiene mecanismos de moderacion.
- Soporte de tool calling / function calling: no disponible (no es instruct ni esta entrenado para ello de forma nativa).
- Agentes y razonamiento multi-paso: no disponible como capacidad entrenada; depende de prompts y fine-tuning externo.
- Capacidades multilingues: no disponible en la informacion.
- Capacidades especiales (vision, audio, thinking mode): no aplica; solo texto.

## Casos de uso

- Despliegue de un 7B con ventana de 32.768 tokens en memoria limitada: la reduccion a 4,5 GB permite cargar el modelo en hardware compartido o GPUs de poca VRAM, manteniendo KL bajo frente a BF16.
- Generacion de texto offline y prototipado rapido: integrable con transformers y `AutoModelForCausalLM` para estudios de prompting y evaluacion de tecnicas de cuantizacion.
- Fine-tuning posterior sobre el modelo cuantizado o como referencia de comparacion: util para medir el impacto de NVFP4 en tareas especificas antes de desplegar en produccion.
- Servicio de alta concurrencia en vLLM: la reduccion de pesos permite mayor batch o menor uso de memoria en un servidor con GPU Blackwell o DGX Spark.
- Investigacion en tecnicas de cuantizacion: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv` con numeros crudos de KL y top-1, utiles para validar metodologia frente a otros formatos (INT8, FP8, AWQ, GPTQ).
- Evaluacion de calidad de modelos base con contexto largo: la ventana de 32K sirve para tareas de completado de texto, resumen no supervisado y perplejidad sobre documentos largos.

## Benchmarks y rendimiento

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 4,46 GB | 0,01576 | 0,01345 | 0,01678 | 0,01533 | 93,92 % |
| Xylolabs NVFP4 (W4A4) | 4,46 GB | 0,03962 | 0,03704 | 0,04623 | 0,04097 | 90,30 % |

| Servido en vLLM | Redondeo | WikiText-2 perplejidad | Held-out perplejidad |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA DGX Spark | pesos y activaciones | 9,3 | 5,1 |
| BF16, NVIDIA DGX Spark | - | 9,1 | 5,0 |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). Las mediciones anteriores son de divergencia KL y acuerdo top-1 frente a BF16 en ventanas de 512 tokens.

## Requisitos de hardware

- VRAM estimada: 4,5 GB de pesos; con overhead de KV cache y activaciones, en torno a 5-6 GB para un lote pequeno. No hay cifras oficiales de VRAM max.
- GPUs recomendadas: NVIDIA con soporte nativo de FP4 (Blackwell, p. ej. DGX Spark, B200); la model card cita NVIDIA DGX Spark como plataforma validada.
- Cabe en GPU consumer solo si la GPU soporta NVFP4; en arquitecturas anteriores (Ampere, Ada) la ejecucion NVFP4 nativa no esta garantizada.
- Despliegue: vLLM con `--quantization modelopt_fp4` (version de referencia 0.35.0rc1.dev1031); compatible con transformers; no se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---:|---:|---|---|---|
| Xylolabs/Mistral-7B-v0.3-NVFP4 | 7B | 32.768 | NVFP4 | Apache-2.0 | Este modelo; 4,5 GB |
| mistralai/Mistral-7B-v0.3 (BF16) | 7B | 32.768 | BF16 | Apache-2.0 | Modelo base, ~14,5 GB |
| Mistral-7B-v0.2 | 7B | 32.768 | BF16 | Apache-2.0 | Vocabulario de 32.000 tokens |
| Otras cuantizaciones 4-bit del 7B (AWQ/GPTQ/INT8) | 7B | 32.768 | 4-bit/8-bit | Apache-2.0 | No hay datos en el repo para comparar KL/rendimiento |

## Limitaciones y advertencias

- Modelo base: no esta alineado para conversacion, no tiene moderacion y puede generar contenido inapropiado; la model card original lo advierte explicitamente.
- Riesgo de alucinacion inherente a un 7B sin fine-tuning instruct.
- El modelo esta entrenado principalmente en ingles; idiomas adicionales no estan declarados.
- NVFP4 requiere hardware NVIDIA con soporte FP4 para ejecucion nativa; en otras GPU puede no ser utilizable.
- La cuantizacion introduce una perdida medible (KL medio 0,015 en W4A16 y 0,041 en W4A4); para tareas sensibles puede ser preferible BF16.
- Los pesos se reemplazaron el 22 de diciembre de 2026; versiones descargadas antes de esa fecha pueden producir resultados distintos.
- Licencia Apache-2.0: uso comercial permitido con las obligaciones de atribucion habituales, igual que el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-NVFP4
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Modelo base v0.2: https://huggingface.co/mistralai/Mistral-7B-v0.2
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- mistral-inference: https://github.com/mistralai/mistral-inference
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-NVFP4/blob/main/accuracy-by-size.csv
