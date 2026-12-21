# Xylolabs/Hy-MT3-7B-NVFP4

## Resumen

Hy-MT3-7B-NVFP4 es una cuantizacion en formato NVFP4 del modelo tencent/Hy-MT3-7B, publicada por Xylolabs. Se trata de un checkpoint cuantizado a 4 bits (W4A16 y W4A4 simulada) generado con ModelOpt y GPTQ con observacion (OBS) en grupos de 16 pesos, pensado para reducir el espacio en disco y acelerar la inferencia en GPUs NVIDIA Hopper y Blackwell.

El modelo base pertenece a la familia Hunyuan v1 dense y esta orientado a generacion de texto conversacional. La version cuantizada ocupa 4,976 GB en disco (frente a los 5,0 GB del repositorio completo) y mantiene una fidelidad alta respecto al modelo en BF16: 28 de 33 respuestas greedy coinciden, con una KL media de 0,057683 en W4A16.

Su relevancia radica en que permite desplegar un modelo de 7B en hardware con VRAM limitada usando kernels FP4 nativos de Hopper (weight-only) o aceleracion W4A4 en Blackwell, integrándose directamente con vLLM mediante `--quantization modelopt_fp4`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hunyuan v1 dense (transformer decoder-only) |
| Parametros totales | 7B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de vLLM usa `--max-model-len 1024`) |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4 simulada), grupos de 16 pesos, GPTQ/OBS con ModelOpt |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 5,0 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Hunyuan v1 (tag `hunyuan_v1_dense`), orientado a generacion de texto conversacional. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original, ya que la ficha remite a la model card de tencent/Hy-MT3-7B para esos detalles.

La cuantizacion se realizo con ModelOpt NVFP4 y GPTQ con observacion (OBS) en grupos de 16 pesos. El checkpoint se ejecuto en vLLM 0.34.0 sobre NVIDIA Hopper usando el kernel `HummingNvFp4LinearKernel` para GEMM FP4 weight-only con activaciones en BF16. La aceleracion W4A4 nativa requiere NVIDIA Blackwell. En las pruebas de generacion greedy, los dos primeros token IDs coincidieron con el modelo en BF16 en ambos prompts de test.

## Capacidades

- Generacion de texto conversacional en un solo turno y multiturno.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base, no detalladas en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Despliegue en produccion con vLLM: el checkpoint se sirve directamente con `vllm serve Xylolabs/Hy-MT3-7B-NVFP4 --quantization modelopt_fp4`, lo que permite integrarlo en infraestructura existente de vLLM sin cambios de codigo.
- Inferencia en GPUs Hopper con VRAM ajustada: al ocupar 4,976 GB en disco, el modelo cabe en GPUs de 16-24 GB (RTX 4090, L4, A10) con margen para el KV cache, facilitando despliegues en nodos modestos.
- Aceleracion en Blackwell: en GPUs Blackwell se puede aprovechar la ruta W4A4 nativa, reduciendo el coste computacional del GEMM respecto a BF16.
- Servicio de chat conversacional de bajo coste: el modelo base esta orientado a conversacion y la cuantizacion mantiene un 95,06% de top-1 en el conjunto de chat, adecuado para asistentes de texto en produccion.
- Evaluacion comparativa de cuantizaciones: el checkpoint incluye metricas de KL y top-1 frente a BF16 y frente a llama.cpp Q4_K_M, util para equipos que necesitan elegir formato de cuantizacion con datos objetivos.
- Prototipado rapido en investigacion: el tamano reducido y la compatibilidad con transformers permiten cargar el modelo en entornos de desarrollo con recursos limitados para experimentos de prompting y evaluacion.

## Benchmarks y rendimiento

Metricas de fidelidad respecto al modelo en BF16 publicadas por el autor:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Mean KL | Respuestas greedy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4-W4A16 | 4,976 GB | 0,055471 | 91,75% | 0,018960 | 95,06% | 0,098618 | 90,76% | 0,057683 | 28/33 |
| Xylolabs NVFP4-W4A4 | 4,976 GB | 0,187537 | 85,62% | 0,055345 | 91,68% | 0,223572 | 85,56% | 0,155485 | 28/33 |
| llama.cpp Q4_K_M (referencia) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | 0,073611 | 29/33 |

La metrica Mean KL pondera por igual WikiText-2, chat y texto held-out. Los resultados W4A4 usan activaciones FP4 simuladas con escalas de entrada calibradas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5 GB para los pesos en NVFP4, mas el KV cache y overhead de runtime (depende de la longitud de contexto configurada).
- GPUs recomendadas: NVIDIA Hopper (H100, H200) para la ruta W4A16 con `HummingNvFp4LinearKernel`; NVIDIA Blackwell para aceleracion W4A4 nativa.
- Compatibilidad con consumer GPU: si, el checkpoint cabe en RTX 4090 (24 GB) y en GPUs de 16 GB con contexto moderado; no se ha verificado en GPUs de 8 GB.
- Opciones de despliegue: vLLM 0.34.0 con `--quantization modelopt_fp4`; compatible con transformers. No se indica soporte para llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Hy-MT3-7B-NVFP4 | 7B | no disponible | NVFP4 (safetensors) | Apache 2.0 | 4,976 GB, Mean KL 0,057683, 28/33 greedy |
| tencent/Hy-MT3-7B (BF16) | 7B | no disponible | safetensors | Apache 2.0 | Modelo base sin cuantizar |
| llama.cpp Q4_K_M del mismo base | 7B | no disponible | GGUF | Apache 2.0 | Mean KL 0,073611, 29/33 greedy |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce perdida de fidelidad: el top-1 en WikiText-2 baja al 91,75% en W4A16 y al 85,62% en W4A4, con una KL media de 0,057683 y 0,155485 respectivamente.
- La ruta W4A4 solo se ha validado con activaciones FP4 simuladas; la aceleracion real requiere hardware Blackwell y no se han publicado mediciones en produccion.
- La aceleracion W4A16 depende del kernel `HummingNvFp4LinearKernel` de vLLM 0.34.0 sobre Hopper; otras versiones o backends pueden no soportar el formato.
- El ejemplo de despliegue limita el contexto a 1024 tokens; no se especifica la longitud de contexto maxima soportada por el modelo base.
- No hay informacion sobre sesgos, riesgo de alucinacion ni idiomas soportados en la ficha del checkpoint.
- La licencia Apache 2.0 proviene de la revision upstream fijada (commit 769b1a2c00af); conviene verificar los avisos incluidos en el repositorio antes de uso comercial.
- El recuento de parametros (7B) no esta verificado y no debe usarse para inferir el tamano real de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-7B-NVFP4
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Revision upstream fijada: https://huggingface.co/tencent/Hy-MT3-7B/tree/769b1a2c00af445807aa1b623a43f21549b9feae
- Model card upstream: https://huggingface.co/tencent/Hy-MT3-7B/blob/769b1a2c00af445807aa1b623a43f21549b9feae/README.md
- Guia de despliegue Model Zoo: https://modelzoo.xylolabs.com/m/hy-mt3-7b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
