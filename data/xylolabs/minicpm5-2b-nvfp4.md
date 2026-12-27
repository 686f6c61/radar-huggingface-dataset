# Xylolabs/MiniCPM5-2B-NVFP4

## Resumen

MiniCPM5-2B-NVFP4 es una version cuantizada en NVFP4 (W4A16) del modelo openbmb/MiniCPM5-2B, publicada por Xylolabs. Se trata de pesos generados con ModelOpt mediante cuantizacion OBS/GPTQ en grupos de 16 pesos, pensados para servir el modelo en vLLM con el backend `modelopt_fp4`. El resultado es un repositorio de 2,2 GB (2,18 GB segun la model card) frente al modelo base en BF16.

El modelo conserva la arquitectura y el comportamiento del MiniCPM5-2B original, pero reduce el espacio de almacenamiento y los requisitos de memoria hasta el punto de poder ejecutarse en un unico NVIDIA DGX Spark o en GPUs con memoria propietaria. La model card ofrece metricas de fidelidad frente a BF16 (divergencia KL y acuerdo top-1) sobre WikiText-2, bloques de chat y bloques held-out, lo que permite valorar la perdida de precision de forma cuantitativa antes de adoptarlo.

Es relevante ahora porque la cuantizacion NVFP4 es el formato nativo de las nuevas GPU Blackwell y DGX Spark, y este repositorio proporciona una receta concreta y reproducible (`vllm serve ... --quantization modelopt_fp4`) para desplegar un modelo de 2B con contexto configurable de hasta 32.768 tokens en hardware de baja memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (segun tag `llama`); detalles finos no disponibles |
| Parametros totales | No disponibles (el recuento de parametros del repo figura como no verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | Hasta 32.768 tokens (`--max-model-len 32768` en el ejemplo de despliegue) |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos FP4, activaciones FP16) con ModelOpt; grupos de 16 pesos; tag adicional `8-bit`; cuantizacion W4A4 tambien mencionada en la model card |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (biblioteca `transformers`, compatible con vLLM `modelopt_fp4`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint openbmb/MiniCPM5-2B en la revision `42433e90dad9`. La arquitectura subyacente es la del MiniCPM5-2B original, etiquetada como `llama` en el repositorio, con pesos cuantizados a NVFP4 mediante OBS/GPTQ en grupos de 16 pesos. Las proyecciones que vLLM fusiona comparten escalas globales FP4, un detalle importante para que el particionado y la fusion de capas en el motor de inferencia no introduzcan errores de escala.

Los pesos se han generado con las utilidades de cuantizacion de ModelOpt integradas en vLLM. La model card distingue entre servir los pesos solo (el archivo tal cual, W4A16) y servir con activaciones de 4 bits (W4A4): esta ultima opcion empeora la perplejidad en DGX Spark de 21,6 a 23,4 en WikiText-2 y de 24,5 a 27,4 en held-out. No se documenta el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional (tag `conversational`, pipeline `text-generation`).
- Razonamiento y respuesta a instrucciones heredados del modelo base MiniCPM5-2B.
- Uso en modo servidor TGI y endpoints compatibles (`text-generation-inference`, `endpoints_compatible`).
- Cuantizacion NVFP4 compatible con vLLM mediante `--quantization modelopt_fp4`.
- Contexto ampliado hasta 32.768 tokens en el ejemplo de despliegue propuesto.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Servicio de chat de baja memoria: desplegar el modelo con `vllm serve` en un DGX Spark o en una GPU consumer con 8 GB o mas, usando la cuantizacion NVFP4 para reducir el footprint a aproximadamente 2,2 GB de pesos.
- Inferencia en el borde y dispositivos con memoria compartida CPU-GPU: la model card indica que en DGX Spark la GPU comparte memoria con la CPU, y el flag `--gpu-memory-utilization 0.8` reserva espacio para el resto del sistema; este patron encaja en entornos tipo estacion de trabajo.
- Prototipos de agentes conversacionales: el modelo expone la interfaz estandar de `transformers` y TGI, por lo que puede conectarse a frameworks que consumen API compatible con OpenAI.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye `BENCHMARKS.md`, `accuracy-by-size.csv` y graficas de KL por tamano de archivo, utiles como referencia para comparar recetas NVFP4 frente a BF16.
- Inferencia con contexto medio (hasta 32.768 tokens): adecuado para resumen de documentos o conversaciones multi-turno moderadas sin salir de una ventana de memoria pequena.
- Despliegue en pipelines de CI/CD que validen calidad de cuantizacion: la reproducibilidad de la receta vLLM + ModelOpt permite integrar comprobaciones de KL y top-1 agreement frente a BF16 como test de regresion.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad frente a BF16 (divergencia KL y acuerdo top-1) sobre 80 bloques de WikiText-2, 40 bloques de chat y 40 bloques held-out de 512 tokens, evaluando posiciones 256 a 510 de cada bloque.

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 2,18 GB | 0,03607 | 0,05870 | 0,05425 | 0,04967 | 89,89 % |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA H200 | solo pesos | 21,6 | 24,5 |
| BF16, NVIDIA H200 | - | 21,2 | 23,9 |
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 21,6 | 24,5 |
| BF16, NVIDIA DGX Spark | - | 21,2 | 23,9 |

Con activaciones de 4 bits en DGX Spark, la perplejidad sube a 23,4 y 27,4 respectivamente. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 2,18 GB en NVFP4 W4A16; con overhead de KV cache y activaciones para 32.768 tokens, se recomienda reservar entre 4 y 8 GB segun longitud de contexto y batch.
- GPU recomendadas: NVIDIA H200 y NVIDIA DGX Spark estan validadas en la model card; tambien deberia funcionar en GPUs Blackwell con soporte NVFP4.
- GPU consumer: cabe en GPUs con 8 GB o mas si el backend soporta `modelopt_fp4`; en GPUs sin soporte nativo de NVFP4 el formato de pesos puede no ser interpretable sin de-cuantizacion.
- Opciones de despliegue: vLLM (receta oficial: `vllm serve Xylolabs/MiniCPM5-2B-NVFP4 --quantization modelopt_fp4 --max-model-len 32768 --gpu-memory-utilization 0.8`), TGI y `transformers`. El comando se ha validado en vLLM `0.35.0rc1.dev499`.
- En DGX Spark se recomienda `--gpu-memory-utilization 0.8` porque la GPU comparte memoria con la CPU; en GPU con memoria dedicada puede omitirse.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B-NVFP4 (Xylolabs) | no disponible (base: MiniCPM5-2B) | hasta 32.768 tokens | NVFP4 W4A16 (2,18 GB) | Apache 2.0 | Hugging Face + vLLM |
| openbmb/MiniCPM5-2B (BF16) | no disponible | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de MiniCPM5-2B | no disponibles | no disponibles | no disponibles | Apache 2.0 | no disponibles |

## Limitaciones y advertencias

- La cuantizacion intoduce perdida de fidelidad medida: KL medio de 0,04967 y acuerdo top-1 del 89,89 % frente a BF16 sobre los bloques evaluados; no es equivalente bit a bit al modelo original.
- El uso con activaciones de 4 bits (W4A4) degrada la perplejidad de 21,6 a 23,4 en WikiText-2 y de 24,5 a 27,4 en held-out; la model card recomienda el modo solo-pesos para mantener calidad.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de esa cifra. El tamano fiable es 2,18 GB de archivo.
- Requiere un runtime que soporte `modelopt_fp4` (vLLM con la version indicada o superior); backends sin soporte NVFP4 no podran cargar los pesos directamente.
- Riesgo de alucinacion y sesgos no documentados en la informacion disponible; el modelo base MiniCPM5-2B hereda sus limitaciones y no se publican analisis especificos.
- Idiomas soportados no disponibles; no debe asumirse cobertura multilingue sin verificar el modelo base.
- No se documentan capacidades de tool calling, agentes ni vision, por lo que no deben planificarse integraciones que dependan de ellas.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo `NOTICE` y la model card original de openbmb/MiniCPM5-2B en el commit `42433e90dad9`.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-2B-NVFP4
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B (revision `42433e90dad9`)
- Guia de despliegue: https://modelzoo.xylolabs.com/m/minicpm5-2b-nvfp4/
- Motor de inferencia: https://github.com/vllm-project/vllm
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks y graficas: `BENCHMARKS.md`, `accuracy-by-size.csv`, `accuracy-mean-kl-dark.png` y `accuracy-top1-dark.png` en el propio repositorio de Hugging Face
