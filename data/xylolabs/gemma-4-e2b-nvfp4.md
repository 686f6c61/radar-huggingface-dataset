# Xylolabs/gemma-4-E2B-NVFP4

## Resumen

`Xylolabs/gemma-4-E2B-NVFP4` es una cuantizacion en formato NVFP4 (4 bits) del modelo multimodal `google/gemma-4-E2B`, publicada por Xylolabs. El checkpoint emplea pesos ModelOpt NVFP4 generados mediante cuantizacion OBS/GPTQ en grupos de 16 pesos, manteniendo en precision BF16 las proyecciones de atencion, los pesos de vision y el proyector. El resultado es un artefacto de 7,969 GB orientado a inferencia de bajo coste en GPUs NVIDIA.

El modelo conserva la naturaleza image-text-to-text del modelo base (entrada de imagen y texto, salida de texto) y se distribuye bajo licencia Apache 2.0, heredada de la revision fijada del modelo original. Su relevancia actual radica en que permite ejecutar un modelo multimodal de la familia Gemma 4 en precision FP4 con aceleracion nativa en arquitecturas Blackwell (W4A4) y mediante kernels de solo peso en Hopper (W4A16).

La ficha se centra en las caracteristicas del checkpoint cuantizado; los detalles de arquitectura y entrenamiento del modelo original no se documentan en la informacion disponible y se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text de la familia Gemma 4) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `--max-model-len 1024`) |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4 simulada); pesos en grupos de 16; atencion, vision y proyector en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ModelOpt NVFP4), libreria transformers |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base `google/gemma-4-E2B` (tipo de transformer, numero de capas, dimensiones, datos de entrenamiento o uso de RLHF/DPO). Lo que si se detalla es el proceso de cuantizacion aplicado por Xylolabs: pesos NVFP4 obtenidos con OBS/GPTQ en grupos de 16, con las proyecciones de atencion, los pesos de vision y el proyector mantenidos en BF16 para preservar precision en las partes mas sensibles.

El checkpoint esta pensado para dos modos de ejecucion: W4A16 (solo pesos en FP4, activaciones en BF16) mediante `HummingNvFp4LinearKernel` en NVIDIA Hopper, y W4A4 (pesos y activaciones en FP4) con aceleracion nativa en NVIDIA Blackwell. La generacion greedy reproduce los dos primeros token IDs del modelo BF16 en las dos prompts de prueba reportadas.

## Capacidades

- Generacion de texto a partir de texto e imagen (pipeline image-text-to-text / text-generation).
- Procesamiento multimodal: entrada de imagen combinada con instrucciones textuales.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base, no detalladas en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue multimodal de bajo coste en produccion: servir el modelo con vLLM (`--quantization modelopt_fp4`) reduce el peso del checkpoint a 7,969 GB, lo que permite alojarlo en GPUs con menos memoria que la version BF16.
- Clasificacion y descripcion de imagenes a escala: el modelo acepta pares imagen-texto, por lo que puede usarse para generar descripciones, etiquetas o resumenes de imagenes en pipelines por lotes.
- Asistente visual integrado en aplicaciones: con una ventana de contexto configurable (el ejemplo usa 1024 tokens) puede gestionar consultas sobre imagenes en entornos interactivos.
- Evaluacion comparativa de cuantizacion: el checkpoint incluye metricas KL y top-1 frente al modelo BF16, lo que lo hace util como referencia para estudios de compresion en modelos multimodales.
- Inferencia en NVIDIA Hopper con W4A16: mediante `HummingNvFp4LinearKernel` se obtiene una reduccion de memoria manteniendo activaciones en BF16, adecuada para entornos donde no hay Blackwell.
- Aceleracion nativa en Blackwell con W4A4: en GPUs Blackwell puede aprovecharse el GEMM FP4 nativo para reducir latencia y consumo de memoria.
- Prototipado de aplicaciones vision-lenguaje: el formato transformers y safetensors permite cargar el modelo directamente en scripts de investigacion sin infraestructura adicional.

## Benchmarks y rendimiento

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Mean KL | Respuestas greedy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4-W4A16 | 7,969 GB | 0,032452 | 92,21 % | 0,031859 | 92,10 % | 0,036862 | 91,68 % | 0,033725 | 21/28 |
| Xylolabs NVFP4-W4A4 | 7,969 GB | 0,079591 | 87,64 % | 0,080679 | 87,74 % | 0,088403 | 87,39 % | 0,082891 | 21/28 |

En la comparacion con llama.cpp Q4_K_M reportada por el autor, el checkpoint NVFP4-W4A16 obtiene 21/28 respuestas greedy y un KL medio de 0,033725, frente a 20/28 y 0,098845 del Q4_K_M. Los resultados W4A4 usan activaciones FP4 simuladas con escalas de entrada calibradas.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 7,969 GB en disco; la VRAM de inferencia depende de la longitud de contexto y del overhead del runtime, no disponible en la informacion proporcionada.
- GPUs recomendadas: NVIDIA Hopper (H100, H200) para W4A16 con `HummingNvFp4LinearKernel`; NVIDIA Blackwell para aceleracion nativa W4A4.
- GPU de consumo: no disponible; no se documenta compatibilidad con RTX 4090 u otras GPUs de consumo.
- Opciones de despliegue: vLLM 0.34.0 (`vllm serve Xylolabs/gemma-4-E2B-NVFP4 --quantization modelopt_fp4 --max-model-len 1024`); no se mencionan llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-NVFP4 (W4A16) | no disponible | no disponible | Mean KL 0,033725; 21/28 greedy | Apache 2.0 | Hugging Face, vLLM |
| Xylolabs/gemma-4-E2B-NVFP4 (W4A4) | no disponible | no disponible | Mean KL 0,082891; 21/28 greedy | Apache 2.0 | Hugging Face, vLLM |
| llama.cpp Q4_K_M (referencia del autor) | no disponible | no disponible | Mean KL 0,098845; 20/28 greedy | no disponible | llama.cpp |
| google/gemma-4-E2B (BF16, modelo base) | no disponible | no disponible | referencia BF16 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: el KL medio sube de 0,033725 (W4A16) a 0,082891 (W4A4), con caida de top-1 de 92,21 % a 87,64 % en WikiText-2.
- W4A4 requiere NVIDIA Blackwell para aceleracion nativa; en Hopper solo esta disponible W4A16 con el kernel de solo peso.
- La cuantizacion en grupos de 16 con GPTQ puede afectar tareas sensibles a precision numerica; no se documentan evaluaciones en codigo, matematicas o razonamiento.
- Los pesos de vision y el proyector se mantienen en BF16, por lo que el ahorro de memoria es menor en la parte multimodal.
- La licencia Apache 2.0 se hereda de la revision fijada del modelo base; conviene verificar las condiciones del modelo original antes de uso comercial.
- El recuento de parametros no esta verificado y no debe inferirse el tamano del modelo a partir de el.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinacion especificos del checkpoint.
- El ejemplo de despliegue limita la longitud de contexto a 1024 tokens; no se indica el maximo soportado por el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-E2B/tree/433813a669639fd7eaa83155828e9000ed357d53
- Model card del modelo base: https://huggingface.co/google/gemma-4-E2B/blob/433813a669639fd7eaa83155828e9000ed357d53/README.md
- Guia de despliegue de Xylolabs: https://modelzoo.xylolabs.com/m/gemma-4-e2b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
