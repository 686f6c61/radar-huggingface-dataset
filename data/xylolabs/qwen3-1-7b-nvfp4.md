# Xylolabs/Qwen3-1.7B-NVFP4

## Resumen

Xylolabs/Qwen3-1.7B-NVFP4 es una version cuantizada del modelo Qwen3-1.7B de Alibaba (revision 70d244cc86cc) en formato NVFP4, generada por Xylolabs. Se trata de una cuantizacion de 4 bits con escalas de peso en bloques de 16 y activaciones en 16 bits (W4A16), pensada para su despliegue en vLLM con el backend `modelopt_fp4`. El modelo resuelve el problema de ejecutar un modelo de 1.700 millones de parametros de la familia Qwen3 en hardware NVIDIA moderno (H200, DGX Spark) con una huella de aproximadamente 2,04 GB en lugar de los ~3,4 GB de las versiones BF16.

Es relevante ahora porque la cuantizacion NVFP4 con GPTQ/OBS introduce perdidas muy contenidas respecto a BF16: la divergencia KL media es de 0,06597 y la concordancia top-1 es del 89,61% sobre ventanas de 512 tokens. La perplejidad en WikiText-2 pasa de 24,28 (BF16) a 24,51 (NVFP4) en H200, lo que permite desplegar el modelo en entornos con memoria reducida sin renunciar a la calidad conversacional. Mantiene la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3-1.7B) |
| Parametros totales | 1.700 millones (1.7B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 (pesos NVFP4 4 bits, activaciones 16 bits), escalas en grupos de 16 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ModelOpt NVFP4, cuantizacion GPTQ/OBS) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-1.7B base: un transformer denso de 1.700 millones de parametros desarrollado por Qwen (Alibaba), sin informacion adicional sobre capas, atencion o datos de entrenamiento en la ficha proporcionada. La cuantizacion la aplica Xylolabs mediante ModelOpt con GPTQ/OBS (OBS-GPTQ) en grupos de 16 pesos, generando pesos de 4 bits NVFP4 y escalas de activacion que vLLM aplica durante la inferencia.

La innovacion principal es la propia cuantizacion NVFP4 W4A16 servida en vLLM con `--quantization modelopt_fp4`: los pesos ocupan 2,04 GB y la divergencia KL frente a BF16 se mantiene baja (0,06597 de media). No se ha proporcionado informacion sobre fases de RLHF, DPO o dataset de entrenamiento del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno (el tag `conversational` esta presente).
- Razonamiento y matematicas moderadas propias de la familia Qwen3-1.7B.
- Generacion de codigo y tareas de programacion basicas.
- Compatible con text-generation-inference y endpoints compatibles (tag `endpoints_compatible`).
- Cuantizacion de 4 bits que reduce el uso de memoria manteniendo la calidad respecto a BF16.
- Idiomas: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con un coste de memoria de ~2 GB, adecuado para desplegar varias instancias en una sola GPU H200 o DGX Spark.
- Generacion de codigo en produccion: al ser un modelo denso de 1,7B con cuantizacion ligera, puede integrarse en pipelines de autocompletado o revision de codigo con baja latencia.
- Clasificacion y enrutamiento de textos en entornos con memoria limitada: la cuantizacion NVFP4 permite servir el modelo junto a otros procesos en el mismo equipo.
- Asistentes en dispositivos perifericos (edge AI) sobre NVIDIA DGX Spark: los datos de perplejidad (24,49 frente a 24,27 en BF16) muestran que la calidad se mantiene en este hardware.
- Prototipado rapido con vLLM: el comando `vllm serve` con `--quantization modelopt_fp4` permite levantar el modelo en un solo paso, ideal para entornos de desarrollo e investigacion.
- Experimentos de evaluacion de cuantizacion: el modelo incluye metricas KL, top-1 y perplejidad que facilitan comparar NVFP4 frente a BF16 en distintos equipos.

## Benchmarks y rendimiento

Datos de divergencia KL y concordancia frente a BF16 (80 ventanas WikiText-2, 39 de chat y 40 held-out de 512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | Respuestas correctas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 2,04 GB | 0,06006 | 0,06523 | 0,07262 | 0,06597 | 89,61% | 6/7 (BF16 6/7) |

Perplejidad servida en vLLM:

| Modelo | Hardware | Redondeo | WikiText-2 perplexity | Held-out perplexity |
|---|---|---:|---:|---:|
| Xylolabs NVFP4 | NVIDIA H200 | solo pesos | 24,51 | 17,76 |
| BF16 | NVIDIA H200 | - | 24,28 | 17,30 |
| Xylolabs NVFP4 | NVIDIA DGX Spark | solo pesos | 24,49 | 17,75 |
| BF16 | NVIDIA DGX Spark | - | 24,27 | 17,30 |

Con activaciones de 4 bits ademas de los pesos, la perplejidad en DGX Spark sube a 25,9 y 18,9 frente a 24,5 y 17,7. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,04 GB en pesos (W4A16) mas overhead de activaciones y KV cache; no disponible el desglose exacto.
- GPU recomendadas: NVIDIA H200 y NVIDIA DGX Spark son los hardware verificados en la ficha (vLLM 0.35.0). Se requiere soporte de NVFP4 (arquitectura Hopper o posterior).
- GPU consumer: no disponible; NVFP4 no esta soportado en la mayoria de GPUs consumer previas a Blackwell.
- Despliegue: vLLM (recomendado, con `--quantization modelopt_fp4`); compatible con libreria `transformers` y text-generation-inference.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-NVFP4 | 1.7B | no disponible | NVFP4 W4A16, 2,04 GB | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (BF16) | 1.7B | no disponible | BF16 (~3,4 GB) | Apache 2.0 | Hugging Face |
| Qwen3-1.7B cuantizado GGUF (no verificado) | 1.7B | no disponible | 4-8 bits | Apache 2.0 | no disponible |

Las cifras de perplejidad muestran que la version NVFP4 de Xylolabs es practicamente equivalente a BF16 (diferencia de 0,23 en WikiText-2 en H200) con un ahorro de aproximadamente un 40% en memoria de pesos.

## Limitaciones y advertencias

- La cuantizacion introduce una ligera degradacion: KL medio de 0,06597 y concordancia top-1 del 89,61% frente a BF16.
- Con activaciones de 4 bits (ademas de pesos), la perplejidad empeora de forma notable (25,9 y 18,9 en DGX Spark); esta ficha solo garantiza la calidad de W4A16 con redondeo de pesos.
- Depende de hardware NVIDIA con soporte NVFP4; no es portable a GPUs consumer sin esa capacidad.
- Los archivos `model.safetensors` se reemplazaron el 2026-12-22; descargas anteriores pueden diferir en escalas.
- Riesgo de alucinacion inherente a modelos de 1,7B, no cuantificado en la informacion disponible.
- Idiomas soportados y contexto maximo no disponibles; se deben verificar en la model card del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse los avisos de atribucion al modelo base Qwen y a Xylolabs.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-NVFP4
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Revision fijada del modelo base: https://huggingface.co/Qwen/Qwen3-1.7B/tree/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e
- Model card del modelo base: https://huggingface.co/Qwen/Qwen3-1.7B/blob/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e/README.md
- Guia del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen3-1.7b-nvfp4/
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Qwen3-1.7B-NVFP4/blob/main/BENCHMARKS.md
- Accuracy por tamano: https://huggingface.co/Xylolabs/Qwen3-1.7B-NVFP4/blob/main/accuracy-by-size.csv
