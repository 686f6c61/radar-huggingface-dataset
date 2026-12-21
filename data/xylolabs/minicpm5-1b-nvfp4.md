# Xylolabs/MiniCPM5-1B-NVFP4

## Resumen

MiniCPM5-1B-NVFP4 es una version cuantizada en formato NVFP4 del modelo openbmb/MiniCPM5-1B, publicada por Xylolabs sobre la revision fijada `ac83f813ba7d` del modelo base. Se trata de un checkpoint de generacion de texto de aproximadamente 1B de parametros, cuantizado con OBS/GPTQ en grupos de 16 pesos y con escalas FP4 globales compartidas entre proyecciones fusionadas por vLLM. El objetivo es reducir el peso del modelo a 1,185 GB manteniendo la coherencia del modelo original en BF16.

La relevancia de esta publicacion radica en que ofrece pesos NVFP4 listos para usar con vLLM (cuantizacion `modelopt_fp4`), con dos variantes de activacion: W4A16 (activaciones BF16) y W4A4 (activaciones FP4 simuladas). La aceleracion nativa W4A4 requiere NVIDIA Blackwell, mientras que W4A16 puede ejecutarse en Hopper con `HummingNvFp4LinearKernel`. El modelo hereda la licencia Apache 2.0 del modelo base.

Al ser una cuantizacion, no introduce arquitectura nueva: hereda la del MiniCPM5-1B original, cuyos detalles completos de entrenamiento y arquitectura deben consultarse en la model card upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de openbmb/MiniCPM5-1B; detalles no disponibles en esta ficha) |
| Parametros totales | ~1B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 1024 tokens en el ejemplo de despliegue con vLLM (`--max-model-len 1024`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | NVFP4 (ModelOpt), W4A16 y W4A4, grupos de 16 pesos, escalas FP4 globales compartidas en proyecciones fusionadas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,2 GB; checkpoint de 1,185 GB) |

## Arquitectura y entrenamiento

Esta ficha corresponde a una cuantizacion, no a un entrenamiento desde cero. El checkpoint parte de `openbmb/MiniCPM5-1B` en la revision `ac83f813ba7da263c51a9f3ec37c2072597e54af` y aplica cuantizacion NVFP4 con OBS/GPTQ en grupos de 16 pesos. Las proyecciones fusionadas por vLLM comparten sus escalas FP4 globales. El formato es ModelOpt NVFP4, compatible con vLLM mediante `--quantization modelopt_fp4`.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento del modelo base, composicion del dataset ni si hubo RLHF o DPO. La model card de esta cuantizacion remite a la model card upstream para esos detalles. La innovacion tecnica destacable es la propia cuantizacion: W4A16 mantiene activaciones BF16 y funciona en Hopper con `HummingNvFp4LinearKernel`; W4A4 usa activaciones FP4 simuladas con escalas de entrada calibradas y requiere Blackwell para aceleracion nativa.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de texto coherente: la model card reporta texto coherente en dos prompts greedy con vLLM 0.34.0 en Hopper.
- Compatibilidad con vLLM y text-generation-inference (`endpoints_compatible`).
- Cuantizacion NVFP4 con dos modos de activacion (W4A16 y W4A4).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de bajo consumo en produccion: el checkpoint ocupa 1,185 GB, lo que permite servir un modelo de ~1B en GPUs con poca VRAM usando vLLM con `--quantization modelopt_fp4`, reduciendo el coste por instancia frente a BF16.
- Inferencia en NVIDIA Hopper con W4A16: usar `HummingNvFp4LinearKernel` para GEMM FP4 weight-only con activaciones BF16, adecuado para entornos que ya tienen H100/H200 y quieren reducir memoria de pesos sin cambiar el pipeline de activaciones.
- Inferencia acelerada en NVIDIA Blackwell con W4A4: aprovechar la aceleracion nativa W4A4 en GPUs Blackwell para maximizar throughput en tareas de generacion de texto conversacional.
- Evaluacion comparativa de cuantizaciones: el checkpoint incluye metricas de KL y top-1 frente a BF16 en WikiText-2, chat y texto held-out, util para decidir entre NVFP4 y GGUF Q4_K_M en un pipeline concreto.
- Prototipado de asistentes conversacionales ligeros: con contexto de 1024 tokens en el ejemplo de despliegue, encaja en chatbots de turnos cortos o tareas de generacion acotada donde no se necesita ventana larga.
- Integracion en endpoints compatibles con TGI: el tag `endpoints_compatible` permite exponer el modelo mediante una API compatible con text-generation-inference para pruebas internas.
- Validacion de calidad de cuantizacion en CI: usar las metricas de KL y coincidencia top-1 publicadas (mean KL 0,051818 en W4A16) como referencia para detectar regresiones al re-cuantizar o actualizar el modelo base.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente a BF16 (KL y top-1) en tres conjuntos: WikiText-2, chat y texto held-out. La media pondera los tres por igual. Los scores W4A4 usan activaciones FP4 simuladas con escalas de entrada calibradas.

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Mean KL | Greedy answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4-W4A16 | 1,185 GB | 0,049090 | 87,37% | 0,056729 | 88,88% | 0,049635 | 87,65% | 0,051818 | 20/33 + 4/7 |
| Xylolabs NVFP4-W4A4 | 1,185 GB | 0,178348 | 76,44% | 0,187053 | 79,51% | 0,172801 | 77,13% | 0,179400 | 19/33 + 4/7 |

Comparativa reportada con llama.cpp: W4A16 obtuvo 24/40 con mean KL 0,051818, frente a llama.cpp Q4_K_M con 22/40 y mean KL 0,099265. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 1,185 GB en disco; la VRAM necesaria depende de la longitud de contexto y del overhead de vLLM, pero con 1024 tokens de contexto deberia caber en GPUs consumer de gama media-alta. No se proporciona una cifra exacta de VRAM.
- GPU recomendadas: NVIDIA Hopper (H100/H200) para W4A16 con `HummingNvFp4LinearKernel`; NVIDIA Blackwell para aceleracion nativa W4A4.
- GPU consumer: no se confirma compatibilidad en la informacion disponible; el tag `nvfp4` y la dependencia de kernels Hopper/Blackwell sugieren que no es un formato pensado para GPUs consumer.
- Opciones de despliegue: vLLM 0.34.0 con `vllm serve Xylolabs/MiniCPM5-1B-NVFP4 --quantization modelopt_fp4 --max-model-len 1024`; compatible con text-generation-inference segun tags. No se menciona soporte en llama.cpp, Ollama ni TGI en la model card.
- Latencia y throughput: no disponibles. La model card solo reporta que el modelo genero texto coherente en dos prompts greedy y que coincidio con BF16 durante 8 y 9 tokens antes de divergir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs MiniCPM5-1B-NVFP4 (W4A16) | ~1B | 1024 en ejemplo vLLM | NVFP4 ModelOpt | Mean KL 0,051818; 24/40 greedy | Apache 2.0 | Hugging Face, vLLM |
| Xylolabs MiniCPM5-1B-NVFP4 (W4A4) | ~1B | 1024 en ejemplo vLLM | NVFP4 ModelOpt | Mean KL 0,179400; 19/33 + 4/7 greedy | Apache 2.0 | Hugging Face, vLLM (Blackwell) |
| llama.cpp Q4_K_M (sobre el mismo base) | ~1B | no disponible | GGUF Q4_K_M | Mean KL 0,099265; 22/40 greedy | Apache 2.0 | llama.cpp |
| openbmb/MiniCPM5-1B (BF16) | ~1B | no disponible | safetensors BF16 | Referencia de fidelidad | Apache 2.0 | Hugging Face |

No se dispone de comparativas con otros modelos de ~1B (por ejemplo, familias Qwen, Llama o Gemma de tamano similar) en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion: la fidelidad frente a BF16 no es perfecta. W4A16 reporta mean KL 0,051818 y W4A4 0,179400, con divergencia de los prompts greedy a los 8 y 9 tokens respectivamente.
- W4A4 degrada notablemente la calidad (top-1 entre 76% y 79,5%) frente a W4A16 (top-1 entre 87% y 89%); usar W4A4 solo si la aceleracion en Blackwell compensa la perdida.
- La aceleracion nativa W4A4 requiere NVIDIA Blackwell; en Hopper solo esta disponible W4A16 con `HummingNvFp4LinearKernel`.
- El contexto usado en el ejemplo de despliegue es de 1024 tokens; no se confirma el contexto nativo del modelo base.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico de esta cuantizacion.
- La licencia Apache 2.0 proviene de la revision upstream fijada; las notices incluidas acreditan al modelo upstream y a Xylolabs. Verificar las obligaciones de atribucion antes de uso comercial.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el; el dato fiable es el tamano del checkpoint (1,185 GB).
- El modelo tiene 286 descargas y 0 likes en el momento de la consulta; es una publicacion reciente y poco validada por la comunidad.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-1B-NVFP4
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Revision fijada del modelo base: https://huggingface.co/openbmb/MiniCPM5-1B/tree/ac83f813ba7da263c51a9f3ec37c2072597e54af
- Model card upstream: https://huggingface.co/openbmb/MiniCPM5-1B/blob/ac83f813ba7da263c51a9f3ec37c2072597e54af/README.md
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/minicpm5-1b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
