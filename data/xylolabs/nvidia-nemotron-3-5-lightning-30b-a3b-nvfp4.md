# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4 es una cuantización de precisión mixta (NVFP4 y FP8) del modelo base `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`, publicada por Xylolabs. El modelo original emplea la arquitectura híbrida `nemotron_h`, que combina capas de atención con capas Mamba-2 y usa un diseño de mezcla de expertos (MoE) con 30B parámetros totales y 3B parámetros activos, según indica la nomenclatura del identificador.

La contribución principal de esta versión es la reducción de tamaño: pasa de 65,827 GB en BF16 a 21,546 GB repartidos en 5 shards de safetensors en formato ModelOpt. Los expertos MoE enrutados y compartidos, junto con la mayoría de las proyecciones Mamba-2, se cuantizan a FP4 con grupos de 16, mientras que la atención, los routers, los embeddings, las normalizaciones y el `lm_head` permanecen en BF16/FP32.

Es relevante para desarrolladores que necesitan servir un modelo MoE grande en GPU NVIDIA Blackwell o Hopper con vLLM, manteniendo una fidelidad respecto al modelo BF16 de referencia medida en KL y acuerdo Top-1. La model card reporta un Mean KL de 0,027956 y un acuerdo Top-1 del 93,03 % en la variante W4A16+W8A8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h (híbrida: atención + Mamba-2, MoE) |
| Parametros totales | 30B (según denominación del identificador; recuento sin verificar) |
| Parametros activos | 3B (según denominación A3B; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16) y FP8 (W8A8 / W8A16); cuantización mixta con grupos de 16 en expertos y proyecciones Mamba-2 |
| Idiomas soportados | no disponible |
| Licencia | Other, bajo OpenMDW License Agreement versión 1.1 (OpenMDW-1.1) |
| Formato de pesos | safetensors en formato ModelOpt; 5 shards, 21,546 GB |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `nemotron_h`, una combinación de capas de atención Transformer con capas Mamba-2 (SSM) y un bloque de mezcla de expertos. Según la model card, los expertos MoE enrutados y compartidos, así como la mayoría de las proyecciones Mamba-2, emplean cuantización FP4 con grupos de 16; la atención, los routers, los embeddings, las normalizaciones y el `lm_head` se mantienen en BF16 o FP32. Esta distribución concentra la cuantización agresiva en las matrices más grandes mientras preserva precisión en componentes sensibles.

El proceso de cuantización se realiza con ModelOpt de NVIDIA y se distribuye en safetensors en formato ModelOpt. El modelo se sirve mediante vLLM con el flag `--quantization modelopt`, lo que indica que la cuantización está integrada en el soporte de vLLM. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional, con pipeline `text-generation` y etiqueta `conversational`.
- Razonamiento y generación de código: la model card no detalla capacidades específicas, pero la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Arquitectura MoE con activación dispersa: 30B parámetros totales y 3B activos, según la denominación, lo que reduce el coste computacional por token.
- Combinación de atención y Mamba-2: la model card no especifica la longitud de contexto efectiva, pero la arquitectura híbrida está diseñada para secuencias largas.
- Carga y servicio mediante vLLM en GPU NVIDIA Blackwell y Hopper.
- No se dispone de información sobre capacidades multimodales, tool calling, agentes, thinking mode ni audio.

## Casos de uso

- Servicio de inferencia en producción con vLLM: el modelo está empaquetado en formato ModelOpt y se lanza con `vllm serve ... --quantization modelopt`, lo que permite desplegar un MoE de 30B en GPUs Blackwell o Hopper con 21,546 GB de pesos.
- Generación de texto conversacional: la etiqueta `conversational` y el pipeline `text-generation` indican que puede usarse para asistentes y sistemas de chat multi-turno, aunque no se detallan capacidades específicas.
- Ahorro de memoria frente a BF16: al reducir de 65,827 GB a 21,546 GB, el modelo cabe en configuraciones de GPU que no admitirían la versión BF16, lo que facilita el despliegue local o en nodos con menos VRAM.
- Aplicaciones con razonamiento de código y tareas de texto general: el modelo base pertenece a la familia Nemotron de NVIDIA orientada a modelos de lenguaje de propósito general; no se detallan capacidades específicas.
- Integración en pipelines mediante endpoints compatibles: la etiqueta `endpoints_compatible` permite conectar el modelo a infraestructuras de serving standard.
- Evaluación y comparación de cuantización: la model card incluye tablas deKL y Top-1 frente a Q4_K_M de llama.cpp, útil para equipos que realizan estudios de fidelidad de cuantización.

## Benchmarks y rendimiento

La model card reporta medidas de fidelidad de la cuantización frente al modelo BF16 de referencia (PyTorch BF16) en NVIDIA H200, evaluadas en WikiText-2, chat y texto retenido. No se reportan benchmarks tipo MMLU, HumanEval o GSM8K.

| Quant | Precisión | Tamaño (GB) | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 | 33+7 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Xylolabs NVFP4 | W4A16+W8A8 | 21.546 | 0.031067 | 0.023407 | 0.029395 | 0.027956 | 93.03% | 30/33 + 7/7 |
| Xylolabs NVFP4 | W4A16+W8A16 | 21.546 | 0.027920 | 0.020941 | 0.025566 | 0.024809 | 93.39% | no disponible |
| Stock llama.cpp Q4_K_M | GGUF | 25.431 | 0.026610 | 0.026080 | 0.029790 | 0.027493 | 93.31% | 31/33 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 21,546 GB; la VRAM total necesaria para inferencia no está disponible en la información.
- GPU recomendadas: NVIDIA Blackwell o Hopper, según la model card para vLLM.
- GPU consumer: no disponible; no se confirma compatibilidad con RTX 4090 u otras consumer.
- Despliegue: vLLM con `--quantization modelopt`; la model card enlaza también a vllm-project/vllm y a una guía en modelzoo.xylolabs.com.
- Latencia y throughput: no disponibles.
- Alternativas de despliegue: la model card menciona llama.cpp Q4_K_M como referencia comparativa de tamaño y fidelidad, pero no se confirma que esta versión NVFP4 se ejecute en llama.cpp.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Tamaño | Mean KL | Top-1 | Licencia |
|---|---|---|---|---:|---:|---|
| Xylolabs NVFP4 (W4A16+W8A8) | 30B totales / 3B activos | NVFP4 + FP8 | 21.546 GB | 0.027956 | 93.03% | OpenMDW-1.1 |
| Xylolabs NVFP4 (W4A16+W8A16) | 30B totales / 3B activos | NVFP4 + FP8 | 21.546 GB | 0.024809 | 93.39% | OpenMDW-1.1 |
| llama.cpp Q4_K_M (GGUF) | modelo base | GGUF Q4_K_M | 25.431 GB | 0.027493 | 93.31% | según modelo base |
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B totales / 3B activos | BF16 | 65.827 GB | referencia | referencia | OpenMDW-1.1 |

No se dispone de comparativas con otras familias de modelos en la información proporcionada.

## Limitaciones y advertencias

- Cuantización mixta: la precisión FP4 en expertos y proyecciones Mamba-2 introduce divergencia respecto al BF16 de referencia (Mean KL 0.027956, Top-1 93.03 %), por lo que no es equivalente exacto al modelo original.
- Uso comercial: la licencia es OpenMDW-1.1, con archivo LICENSE, NOTICE y MANIFEST en el repositorio; conviene revisar sus términos antes de uso en producción.
- Idiomas soportados: no disponibles en la información; no se confirma cobertura multilingüe.
- Longitud de contexto: no disponible; no se puede garantizar el rendimiento en secuencias largas.
- Hardware: la model card indica vLLM en Blackwell o Hopper; no se confirma funcionamiento en GPU consumer ni en otros frameworks.
- Sesgos y alucinaciones: no hay información específica en la model card; aplican las limitaciones del modelo base.
- Compatibilidad: esta versión está pensada para vLLM con `--quantization modelopt`; el soporte en otros motores no está confirmado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Guía de ejecución: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3.5-lightning-30b-a3b-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4/blob/main/accuracy-by-size.csv
- LICENSE: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4/blob/main/LICENSE
- Gráfico accuracy-mean-kl-dark.png: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4/resolve/main/accuracy-mean-kl-dark.png
- Gráfico accuracy-top1-dark.png: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4/resolve/main/accuracy-top1-dark.png
