# Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4

## Resumen

NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4 es una cuantizacion en NVFP4 del modelo Dory2.0-4B de NVIDIA, publicada por Xylolabs para su uso en vLLM. El modelo original es un language model de 4.000 millones de parametros con arquitectura hibrida de Gated Delta Product (GDP) y atencion, entrenado con Elastic Latent Recurrence: un bloque compartido de capas se aplica repetidamente durante la inferencia, de modo que el numero de "loops" por token puede ajustarse en tiempo de ejecucion sin cambiar los pesos.

Esta variante NVFP4 ocupa 3,50 GB y esta disenada para ejecutarse con uno a cuatro loops por token en vLLM. Segun la model card, con el mismo tamano que el archivo NVFP4 de NVIDIA, la divergencia KL media respecto a BF16 es entre un 25 % y un 26 % menor en todos los recuentos de loops (0,0235 / 0,0223 / 0,0214 frente a 0,0317 / 0,0302 / 0,0286) y la coincidencia top-1 a dos loops es del 92,8 % frente al 92,4 %. Es relevante porque permite servir un modelo de razonamiento de 4B en GPUs con poca memoria manteniendo una fidelidad alta respecto al BF16 original.

El modelo esta orientado a generacion de texto y razonamiento en ingles, con soporte de modo thinking, tool calling y contexto declarado de hasta 256K tokens en la variante BF16. La licencia es OpenMDW-1.1 y el modelo original esta declarado apto para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped hybrid gated delta product (GDP) + atencion, con Elastic Latent Recurrence |
| Parametros totales | 3.095.114.048 (aproximadamente 4B segun la model card) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | Hasta 256K tokens en BF16; el ejemplo de despliegue de esta ficha fija `--max-model-len 32768` |
| Tipos de cuantizacion | NVFP4 (pesos), con MXFP8 como formato de escalado/recortes asociado a la etiqueta de cuantizacion; existe tambien una version NVFP4 oficial de NVIDIA |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | OpenMDW-1.1 (`license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | safetensors (libreria vllm) |
| Tamano del repositorio | 3,5 GB |
| Modelo base | nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 |
| Fecha de lanzamiento del original | 22 de diciembre de 2026 |

## Arquitectura y entrenamiento

Dory2.0 combina un bloque hibrido de Gated Delta Product (GDP) y atencion con un mecanismo de "looping": un mismo bloque de capas se reaplica N veces por token. El numero de loops es un hiperparametro de inferencia, no de los pesos, por lo que un unico checkpoint puede atender distintos presupuestos de computo (1, 2 o 4 loops en esta ficha). El entrenamiento emplea Elastic Latent Recurrence, descrito en el paper "One Model to Loop Them All: Elastic Latent Recurrence for Language Models" (arXiv:2610.12582), que permite que el modelo se comporte bien en varios recuentos de loops simultaneamente.

Segun NVIDIA, en sus evaluaciones los loops adicionales mejoran la precision en razonamiento y reducen el numero de tokens generados, lo que permite al modelo competir con modelos sustancialmente mayores. No se indican en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF, DPO u otras fases de alineamiento. Tampoco se detalla el metodo de cuantizacion empleado por Xylolabs (el repositorio asociado es `tensix-bfp-gptq`, lo que apunta a GPTQ, pero no se explicita en la model card).

## Capacidades

- Generacion de texto conversacional y de proposito general en ingles.
- Razonamiento con modo thinking activable (`enable_thinking`), parseable con `--reasoning-parser nemotron_v3`.
- Tool calling y seleccion automatica de herramientas (`--tool-call-parser qwen3_coder`, `--enable-auto-tool-choice`).
- Ajuste del computo por token en tiempo de ejecucion mediante `n_recurrent_loops` (global) o `vllm_xargs.num_loops` (por peticion); NVIDIA recomienda 2 loops.
- Ventana de contexto nominal de hasta 256K tokens en el modelo base (no verificada en esta version cuantizada; el ejemplo de despliegue usa 32K).
- Capacidades multimodales (vision, audio) no disponibles.
- Multilenguaje distinto del ingles no disponible.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno en ingles con ventana ampliada (hasta 32K en el ejemplo, potencialmente 256K en el modelo base) para mantener historial largo sin perder el hilo.
- Agentes de codigo con tool calling: el modelo soporta function calling y razonamiento en modo thinking, integralles en flujos tipo ReAct con herramientas externas.
- Generacion aumentada por recuperacion (RAG) sobre documentacion: 4B parametros en 3,5 GB permiten desplegar el modelo junto con el indice en una sola GPU, con calidad fidelidad alta respecto al BF16 (92,8 % top-1 a dos loops).
- Evaluacion de estrategias de computo: gracias a los loops ajustables, se puede medir el equilibrio calidad/latencia por peticion en un mismo servicio (1 loop para respuestas rapidas, 4 para consultas complejas).
- Cumplimiento y moderacion en produccion: razonamiento de bajo coste con modo thinking y ventana amplia para clasificar y resumir tickets o documentos largos.
- Investigacion sobre modelos recurrentes y "looped": Dory2.0 es un caso practico de Elastic Latent Recurrence reproducible en vLLM con la PR indicada, util para estudios de eficiencia parametro/computo.
- Despliegue en entornos con GPU consumer o mucha vram compartida: el tamano de 3,5 GB permite servir el modelo en tarjetas de 16-24 GB conviviendo con otros procesos.

## Benchmarks y rendimiento

La model card solo publica fidelidad respecto a BF16, no benchmarks clasicos (MMLU, HumanEval, GSM8K). Datos disponibles:

| Cuantizacion | Tamano | KL, 1 loop | KL, 2 loops | KL, 4 loops | Top-1, 2 loops |
|---|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | 3,50 GB | 0,0235 | 0,0223 | 0,0214 | 92,8 % |
| NVIDIA NVFP4 | 3,50 GB | 0,0317 | 0,0302 | 0,0286 | 92,4 % |

Divergencia KL media respecto a BF16 (WikiText-2, chat y texto retenido) medida en H200; menor es mejor. Top-1 = coincidencia de token a dos loops. No se han publicado en la informacion disponible resultados de benchmarks de tarea como MMLU o HumanEval.

## Requisitos de hardware

- VRAM estimada: alrededor de 4-5 GB para pesos NVFP4 (repo 3,5 GB) mas activaciones, cache KV y overhead del motor; el ejemplo oficial usa BF16 para activaciones (`--dtype bfloat16`).
- GPU recomendadas: NVIDIA H200 (medicion oficial), A100, H100 y GPUs Hopper/Blackwell (NVFP4 requiere soporte de hardware de FP4, tipicamente Hopper o posterior).
- GPU consumer: cabe en tarjetas de 16 GB o mas si el backend soporta NVFP4 y el modelo tiene hardware compatible; en tarjetas sin soporte FP4 nativo habria que recurrir al BF16 original o a otra cuantizacion.
- Despliegue: vLLM (unica libreria declarada). Requiere compilar desde la PR 69214 (`VLLM_PRECOMPILED_WHEEL_COMMIT=0b5a44fe08c86883a71223ec2920865ca5c1a227`, rama `dory2-rebase-20261103`); ninguna release estable de vLLM ejecuta todavia este modelo. Llama.cpp, Ollama y TGI no estan soportados segun la informacion disponible.
- Latencia y throughput: no disponible. La model card no publica numeros de throughput ni latencia; el coste escala con el numero de loops y el prompt hasta `--max-model-len`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento (KL vs BF16) | Estado |
|---|---|---|---|---|---|---|
| Xylolabs Dory2.0-4B NVFP4 (esta ficha) | 4B | 32K en ejemplo (256K en BF16) | NVFP4, safetensors vLLM | OpenMDW-1.1 | KL 0,0214-0,0235 segun loops | Publicado, requiere PR de vLLM |
| NVIDIA Dory2.0-4B NVFP4 | 4B | 256K en BF16 | NVFP4 | OpenMDW-1.1 | KL 0,0286-0,0317 segun loops | Oficial |
| NVIDIA Dory2.0-4B BF16 | 4B | 256K | BF16 safetensors | OpenMDW-1.1 | Referencia | Oficial |

La ventaja de esta ficha sobre el NVFP4 oficial de NVIDIA es una fidelidad mayor al mismo tamano (KL entre 25 % y 26 % menor). Frente al BF16 original el coste es aproximadamente el doble de memoria (8 GB frente a 3,5 GB).

## Limitaciones y advertencias

- Solo ingles; no apto para produccion multilingue.
- Requiere compilar vLLM desde la PR 69214; no funciona con las releases actuales, lo que implica mantenimiento y riesgo de romper en actualizaciones.
- NVFP4 necesita hardware Hopper o compatible; en GPUs consumer sin FP4 nativo el rendimiento y la precision pueden degradarse o no estar soportadas.
- El KL medido a 1 loop es mayor que a 2 o 4 loops; usar loops bajos introduce mas deriva respecto a BF16.
- No se ha publicado el numero de tokens de entrenamiento ni la composicion del dataset, por lo que el riesgo de sesgos y la cobertura de dominios no se pueden estimar.
- Riesgo de alucinacion propio de un modelo de 4B con modo thinking; recomendable validacion de salidas en flujos criticos.
- La ventana de 256K es nominal del BF16; no se ha verificado en esta cuantizacion, y el ejemplo de despliegue fija 32K.
- Licencia OpenMDW-1.1: uso comercial permitido segun NVIDIA, pero conviene revisar `LICENSE` y `NOTICE` antes de redistribuir.
- Modelo cuantizado por terceros; NVIDIA no valida esta version, por lo que las garantias oficiales aplican solo al BF16 y al NVFP4 oficiales.

## Enlaces

- [Hugging Face: Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4](https://huggingface.co/Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4)
- [Modelo base: nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16)
- [Version oficial NVFP4 de NVIDIA](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4)
- [Blog de NVIDIA: Dory2.0 4B](https://research.nvidia.com/labs/nemotron/dory2.0/)
- [Paper: One Model to Loop Them All (arXiv:2610.12582)](https://arxiv.org/abs/2610.12582)
- [PR 69214 de vLLM](https://github.com/vllm-project/vllm/pull/69214)
- [Repositorio del metodo de cuantizacion: tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [Licencia OpenMDW-1.1](https://openmdw.ai/license/1-1/)
- [BENCHMARKS.md del repo](https://huggingface.co/Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4/blob/main/BENCHMARKS.md)
