# Xylolabs/Qwen3-1.7B-NVFP4

## Resumen

Qwen3-1.7B-NVFP4 es una version cuantizada en formato NVFP4 del modelo Qwen/Qwen3-1.7B, publicada por Xylolabs. Se trata de un checkpoint de pesos FP4 de 4 bits generado mediante cuantizacion OBS/GPTQ en grupos de 16 pesos, pensado para acelerar la inferencia en hardware NVIDIA. El modelo base es un transformer de 1.700 millones de parametros con licencia Apache 2.0, orientado a generacion de texto conversacional.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de 1,7B con pesos de 4 bits (2,038 GB en disco) usando kernels de FP4 en GPUs Hopper y, con aceleracion W4A4 nativa, en Blackwell. El autor reporta una degradacion de calidad medida en KL frente al modelo BF16 de referencia, lo que facilita evaluar el compromiso entre ahorro de memoria y fidelidad de las respuestas.

Al estar construido sobre Qwen3-1.7B, hereda las capacidades del modelo original: generacion de texto, razonamiento, codigo y soporte multilingue, aunque la model card no detalla los idiomas soportados ni las capacidades del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3-1.7B) |
| Parametros totales | 1.7B (modelo base; no verificado en el recuento de parametros del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de vLLM usa `--max-model-len 1024` |
| Tipos de cuantizacion | NVFP4 (4 bits, grupos de 16 pesos, OBS/GPTQ); W4A16 y W4A4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del Qwen/Qwen3-1.7B en la revision `70d244cc86cc`. La cuantizacion emplea OBS/GPTQ con grupos de 16 pesos, generando pesos NVFP4 de 4 bits. El autor distingue dos configuraciones: W4A16 (pesos FP4 con activaciones BF16) y W4A4 (activaciones FP4 simuladas con escalas de entrada calibradas). La aceleracion W4A4 nativa requiere NVIDIA Blackwell; en Hopper, vLLM 0.34.0 ejecuto el checkpoint con `HummingNvFp4LinearKernel` para GEMM FP4 weight-only con activaciones BF16.

No se dispone de informacion sobre el entrenamiento del modelo base en la documentacion proporcionada (numero de tokens, composicion del dataset, RLHF/DPO). La model card unicamente remite a la model card upstream de Qwen3-1.7B para esos detalles.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3-1.7B (no detallados en la model card).
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Inferencia cuantizada en FP4 con kernels especificos para Hopper y Blackwell.

## Casos de uso

- Despliegue de bajo consumo de memoria en GPUs NVIDIA: el checkpoint ocupa 2,038 GB en disco, lo que permite servir el modelo en GPUs con poca VRAM usando vLLM con `--quantization modelopt_fp4`.
- Prototipado de aplicaciones conversacionales: el modelo base Qwen3-1.7B esta orientado a generacion de texto conversacional, adecuado para chatbots ligeros y pruebas de concepto.
- Evaluacion de cuantizacion en pipelines de investigacion: el autor publica metricas KL y top-1 frente a BF16, lo que permite comparar el impacto de NVFP4 frente a otros formatos como GGUF Q4_K_M.
- Inferencia en produccion con vLLM: la model card incluye el comando `vllm serve` con `--max-model-len 1024`, util para servicios con contexto corto y requisitos de latencia.
- Experimentacion con aceleracion W4A4 en Blackwell: para equipos con GPUs Blackwell que quieran aprovechar la aceleracion nativa de FP4 en activaciones y pesos.
- Benchmarking de kernels FP4: util para comparar `HummingNvFp4LinearKernel` en Hopper frente a alternativas de cuantizacion.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente al modelo BF16 en tres conjuntos (WikiText-2, chat y texto held-out):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Mean KL | Greedy answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4-W4A16 | 2.038 GB | 0.053752 | 91.24% | 0.057591 | 91.23% | 0.061798 | 89.05% | 0.057714 | 28/33 + 5/7 |
| Xylolabs NVFP4-W4A4 | 2.038 GB | 0.142102 | 84.75% | 0.157808 | 85.74% | 0.178925 | 82.39% | 0.159611 | 26/33 + 4/7 |

Segun la model card, W4A16 obtuvo 33/40 con KL medio de 0,057714, frente a llama.cpp Q4_K_M con 31/40 y KL medio de 0,100385. Las puntuaciones W4A4 usan activaciones FP4 simuladas con escalas de entrada calibradas.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 2,038 GB en disco; no se proporciona una estimacion de VRAM en inferencia.
- GPU recomendadas: NVIDIA Hopper (ejecucion verificada con vLLM 0.34.0 y `HummingNvFp4LinearKernel`) y NVIDIA Blackwell para aceleracion W4A4 nativa.
- Compatibilidad con GPU consumer: no disponible en la informacion proporcionada.
- Opciones de despliegue: vLLM (`--quantization modelopt_fp4 --max-model-len 1024`) y transformers. No se mencionan llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles. La model card indica que el modelo genero texto coherente en dos prompts greedy, con 8 y 0 tokens coincidentes antes de divergir del BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-NVFP4 | 1.7B | no disponible | NVFP4 (W4A16/W4A4) | Apache 2.0 | Hugging Face, vLLM |
| Qwen/Qwen3-1.7B (base) | 1.7B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| GGUF Q4_K_M de Qwen3-1.7B (llama.cpp) | 1.7B | no disponible | Q4_K_M (4 bits) | Apache 2.0 | llama.cpp |

La model card compara directamente W4A16 frente a llama.cpp Q4_K_M (33/40 frente a 31/40 en respuestas greedy; KL medio 0,057714 frente a 0,100385).

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: el KL medio de W4A16 es 0,057714 y el de W4A4 0,159611 frente al BF16 de referencia.
- En las pruebas greedy, el modelo divergio del BF16 tras 8 y 0 tokens en dos prompts, lo que indica riesgo de alucinacion o deriva en generaciones largas.
- La aceleracion W4A4 nativa solo esta disponible en NVIDIA Blackwell; en Hopper se ejecuta como weight-only con activaciones BF16.
- La longitud de contexto no esta especificada en la model card; el ejemplo de despliegue limita a 1024 tokens.
- Los idiomas soportados no estan documentados en la ficha.
- El recuento de descargas (239) y likes (0) es bajo, lo que sugiere poca validacion comunitaria del checkpoint.
- La licencia Apache 2.0 permite uso comercial, pero la model card advierte de que la licencia proviene de la revision upstream fijada y que las noticias incluidas acreditan al modelo upstream y a Xylolabs.
- El recuento de parametros del repo no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Revision upstream fijada: https://huggingface.co/Qwen/Qwen3-1.7B/tree/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e
- Model card upstream: https://huggingface.co/Qwen/Qwen3-1.7B/blob/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e/README.md
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-1.7b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
