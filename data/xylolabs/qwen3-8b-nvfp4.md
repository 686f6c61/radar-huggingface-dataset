# Xylolabs/Qwen3-8B-NVFP4

## Resumen

Xylolabs/Qwen3-8B-NVFP4 es una version cuantizada en formato NVFP4 (FP4 de 4 bits con escalas de grupo) del modelo Qwen/Qwen3-8B, publicada por Xylolabs. El checkpoint reproduce el modelo base fijado en la revision `b968826d9c46dd6066d109eabc6255188de91218` y se ha generado con el formato de pesos ModelOpt NVFP4, cuantizando con OBS/GPTQ en grupos de 16 pesos. El objetivo es reducir el peso del modelo a 6,397 GB manteniendo la fidelidad respecto al BF16 original, medida mediante divergencia KL y coincidencia top-1 en WikiText-2, conversacion y texto reservado (held-out).

El modelo hereda las capacidades de Qwen3-8B: generacion de texto, razonamiento, codigo, matematicas y modo de pensamiento con etiquetas think. La relevancia de esta variante radica en que permite ejecutar un modelo de 8B en GPUs con poca memoria y en que la aceleracion nativa W4A4 solo esta disponible en arquitecturas NVIDIA Blackwell (Hopper ejecuta el checkpoint con kernel de solo pesos, W4A16, con activaciones BF16).

La licencia es Apache 2.0, heredada de la revision fijada del modelo base. El repositorio ocupa 6,4 GB y esta etiquetado como compatible con text-generation-inference y endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-8B, modelo base Qwen/Qwen3-8B) |
| Parametros totales | 8B (segun el nombre del modelo base; recuento de parametros sin verificar en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de vLLM fija `--max-model-len 1024` |
| Tipos de cuantizacion | NVFP4 (FP4 de 4 bits, grupos de 16 pesos, OBS/GPTQ); soporta W4A16 (solo pesos, activaciones BF16) y W4A4 (activaciones FP4 simuladas/calibradas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de la revision fijada del modelo base) |
| Formato de pesos | safetensors (formato ModelOpt NVFP4) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B, un transformer denso de 8.000 millones de parametros. Esta variante no se entrena desde cero: es un proceso de cuantizacion post-entrenamiento (PTQ) aplicado sobre los pesos del modelo base fijado en la revision `b968826d9c46dd6066d109eabc6255188de91218`.

La cuantizacion emplea OBS/GPTQ en grupos de 16 pesos y genera pesos ModelOpt NVFP4. Las proyecciones fusionadas por vLLM comparten sus escalas globales FP4. Segun la model card, el checkpoint se ejecuto con vLLM 0.34.0 en NVIDIA Hopper usando `HummingNvFp4LinearKernel` para GEMM FP4 de solo pesos con activaciones BF16; la aceleracion nativa W4A4 requiere NVIDIA Blackwell. No se detallan datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) porque la cuantizacion no implica reentrenamiento; esa informacion corresponde al modelo base Qwen3-8B y no se reproduce en esta ficha.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y modo de pensamiento heredados de Qwen3-8B (etiquetas think), aunque la model card no detalla su comportamiento tras la cuantizacion.
- Generacion de codigo y matematicas: capacidades del modelo base Qwen3-8B, no verificadas especificamente en esta variante cuantizada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta informado).
- Capacidad especial: cuantizacion NVFP4 con dos modos de ejecucion (W4A16 en Hopper, W4A4 nativo en Blackwell).

## Casos de uso

- Despliegue de un modelo de 8B en GPUs con memoria limitada: el checkpoint ocupa 6,397 GB, por lo que cabe en tarjetas de 8-16 GB y permite servir Qwen3-8B donde el BF16 (aproximadamente 16 GB) no cabria.
- Servicio de generacion de texto con vLLM: la model card proporciona el comando `vllm serve Xylolabs/Qwen3-8B-NVFP4 --quantization modelopt_fp4 --max-model-len 1024`, lo que facilita integrarlo en un endpoint compatible con la API de OpenAI.
- Evaluacion de fidelidad de cuantizacion: los datos de KL y top-1 frente a BF16 permiten usar este checkpoint como referencia para comparar estrategias de cuantizacion (NVFP4 frente a GGUF Q4_K_M).
- Prototipado de asistentes conversacionales: el modelo mantiene coherencia en prompts greedy (31/33 + 7/7 respuestas correctas en W4A16), adecuado para pruebas de chat de un solo turno o contexto corto.
- Inferencia en Hopper con kernel de solo pesos: entornos con H100 que no disponen de aceleracion FP4 nativa pueden ejecutar el checkpoint con activaciones BF16 mediante `HummingNvFp4LinearKernel`.
- Inferencia acelerada en Blackwell: en GPUs Blackwell se puede aprovechar la ruta W4A4 nativa, con la precision documentada (KL medio 0,083454, top-1 medio en torno al 88-91 %).
- Pipeline de CI para validacion de modelos cuantizados: los scripts de evaluacion y las metricas publicadas (WikiText-2, chat, held-out) permiten montar comprobaciones automatizadas de regresion de calidad.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente al modelo BF16 (divergencia KL y coincidencia top-1) en tres conjuntos: WikiText-2, chat y texto reservado. La media pondera los tres por igual.

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Mean KL | Respuestas greedy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4-W4A16 | 6,397 GB | 0,028690 | 93,18 % | 0,029141 | 94,80 % | 0,033022 | 93,20 % | 0,030284 | 31/33 + 7/7 |
| Xylolabs NVFP4-W4A4 | 6,397 GB | 0,079699 | 88,52 % | 0,081698 | 91,04 % | 0,088966 | 88,53 % | 0,083454 | 30/33 + 7/7 |
| llama.cpp Q4_K_M (referencia) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | 0,043833 | 38/40 |

Segun la model card, W4A16 obtuvo 38/40 con KL medio 0,030284, frente a 38/40 y KL medio 0,043833 de llama.cpp Q4_K_M. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 6,397 GB en disco; la VRAM real depende del runtime, la longitud de contexto y el overhead de activaciones y cache KV (no cuantificada en la model card).
- GPUs recomendadas: NVIDIA Hopper (H100) para el modo W4A16 con `HummingNvFp4LinearKernel`; NVIDIA Blackwell para aceleracion nativa W4A4.
- GPU de consumo: no se documenta compatibilidad con GPUs consumer en la model card; el kernel citado es especifico de Hopper y la ruta W4A4 de Blackwell.
- Opciones de despliegue: vLLM 0.34.0 con `--quantization modelopt_fp4`; etiquetado como compatible con text-generation-inference y endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-NVFP4 | 8B | no disponible | NVFP4 (safetensors), 6,397 GB | Apache 2.0 | KL medio 0,030284 (W4A16), 38/40 greedy |
| Qwen/Qwen3-8B (BF16) | 8B | no disponible en esta ficha | BF16 (safetensors) | Apache 2.0 | Referencia de fidelidad; no se publican metricas en esta ficha |
| llama.cpp Q4_K_M de Qwen3-8B | 8B | no disponible | GGUF Q4_K_M | Apache 2.0 | KL medio 0,043833, 38/40 greedy |

La comparativa se limita a las variantes de cuantizacion del mismo modelo base documentadas en la model card; no se dispone de datos de modelos alternativos de otros autores.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: la KL media es 0,030284 en W4A16 y 0,083454 en W4A4; la coincidencia top-1 baja al 88,52-91,04 % en W4A4.
- La aceleracion nativa W4A4 requiere NVIDIA Blackwell; en Hopper solo se ejecuta la ruta W4A16 con activaciones BF16.
- La model card indica que el modelo genero texto coherente en dos prompts greedy, con 8 y 0 tokens coincidentes antes de divergir del BF16; la evaluacion de coherencia es muy limitada.
- El ejemplo de vLLM fija `--max-model-len 1024`; no se documenta la longitud de contexto soportada tras la cuantizacion.
- No se informan los idiomas soportados ni capacidades de tool calling, agentes o vision.
- El recuento de parametros no esta verificado en la model card; no se debe inferir tamano de pesos o VRAM a partir de el.
- Licencia Apache 2.0: permite uso comercial, pero se deben conservar los avisos de atribucion al modelo upstream y a Xylolabs incluidos en el repositorio.
- Riesgo de alucinacion y sesgos: no documentados especificamente para esta variante; heredados del modelo base Qwen3-8B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Revision fijada del modelo base: https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
- Model card upstream: https://huggingface.co/Qwen/Qwen3-8B/blob/b968826d9c46dd6066d109eabc6255188de91218/README.md
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-8b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
