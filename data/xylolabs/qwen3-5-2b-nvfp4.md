# Xylolabs/Qwen3.5-2B-NVFP4

## Resumen

Qwen3.5-2B-NVFP4 es una versión cuantizada a 4 bits en formato NVFP4 del modelo Qwen3.5-2B de Alibaba Qwen, publicada por Xylolabs bajo licencia Apache 2.0. El modelo base es un transformer multimodal de tipo image-text-to-text con 2.274.069.824 parámetros totales, orientado a generación de texto y conversación. Esta variante emplea pesos NVFP4 generados con NVIDIA ModelOpt, con un tamaño de repositorio de 2,6 GB frente a los aproximadamente 4,5 GB que ocuparían los pesos en BF16.

La cuantización se ha construido con Full-Hessian Block-OBS e intra-block GPTQ con grupos de 16 pesos, manteniendo los pesos de visión y el proyector en precisión BF16. El objetivo es reducir el coste de memoria y aumentar el throughput de inferencia sin degradar de forma apreciable la calidad respecto al modelo original, algo relevante para despliegues en producción sobre GPUs NVIDIA Hopper y Blackwell.

Es relevante ahora porque permite ejecutar un modelo multimodal de 2B parámetros con aceleración FP4 nativa en hardware Blackwell (W4A4) y con GEMM weight-only FP4 sobre Hopper (W4A16), manteniendo una fidelidad medida frente a BF16 con KL medio de 0,026589 y una tasa de coincidencia top-1 superior al 91% en los conjuntos evaluados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5 |
| Parámetros totales | 2.274.069.824 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible en la información proporcionada (el ejemplo de despliegue usa `--max-model-len 1024`) |
| Tipos de cuantización | NVFP4 (W4A16 y W4A4), pesos de visión y proyector en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato ModelOpt NVFP4), compatible con transformers |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B es un transformer multimodal de la familia Qwen3.5, con pipeline image-text-to-text, lo que implica un codificador visual y un proyector que conecta las representaciones de imagen con el decodificador de lenguaje. Esta variante no introduce cambios arquitectónicos: es una cuantización post-entrenamiento del checkpoint fijado en la revisión `15852e8c1636` del repositorio upstream.

El proceso de cuantización combina Full-Hessian Block-OBS con GPTQ intra-bloque y grupos de 16 pesos, una configuración que busca minimizar el error de reconstrucción capa a capa. Los pesos de visión y el proyector se mantienen en BF16 para preservar la calidad multimodal. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base dentro de la información proporcionada; esos detalles corresponden a la model card upstream, no incluida aquí.

## Capacidades

- Generación de texto y conversación multi-turno en el pipeline text-generation.
- Procesamiento de entrada imagen-texto (pipeline image-text-to-text), con codificador visual en BF16.
- Razonamiento y generación de código heredados del modelo base Qwen3.5-2B.
- Capacidades multilingües: no disponibles de forma explícita en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Inferencia acelerada con FP4: W4A16 sobre NVIDIA Hopper mediante `HummingNvFp4LinearKernel`; W4A4 nativo requiere NVIDIA Blackwell.

## Casos de uso

- Despliegue de bajo coste en GPUs Hopper: servir el modelo con vLLM 0.34.0 usando `--quantization modelopt_fp4` reduce el footprint de pesos a 2,575 GB, lo que permite alojar el modelo en GPUs con menos VRAM o aumentar el batch size.
- Asistentes conversacionales con entrada de imagen: al conservar el codificador visual y el proyector en BF16, el modelo puede recibir imágenes y responder en lenguaje natural, útil en aplicaciones de soporte con capturas de pantalla o documentos escaneados.
- Prototipado rápido en estaciones de trabajo: el tamaño de 2,6 GB del repositorio facilita descargar y ejecutar el modelo en entornos de desarrollo con una sola GPU consumer de gama alta.
- Evaluación de pipelines de cuantización: sirve como referencia para comparar la fidelidad de NVFP4 frente a GGUF Q4_K_M, dado que la model card reporta KL medio de 0,026589 frente a 0,045358 de llama.cpp Q4_K_M.
- Generación de texto a escala con throughput mejorado: la aceleración FP4 nativa en Blackwell (W4A4) permite aumentar tokens por segundo en servicios de generación de texto donde la latencia es crítica.
- Investigación en eficiencia de inferencia: útil para estudiar el impacto de la cuantización W4A16 y W4A4 en la calidad de modelos multimodales pequeños, con métricas de KL y top-1 publicadas por conjunto.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad frente a BF16 (self-KL) y acuerdo top-1, no benchmarks de tareas como MMLU o HumanEval.

| Cuantización | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | KL medio | Respuestas greedy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| NVFP4-W4A16 | 2,575 GB | 0,022088 | 92,66% | 0,026934 | 91,99% | 0,030744 | 91,41% | 0,026589 | 23/33 + 5/7 |
| NVFP4-W4A4 | 2,575 GB | 0,076977 | 86,19% | 0,081912 | 86,47% | 0,099339 | 83,92% | 0,086076 | 23/33 + 3/7 |

Comparación reportada: W4A16 obtuvo 28/40 con KL medio 0,026589, frente a 26/40 y KL medio 0,045358 de llama.cpp Q4_K_M. El self-KL completo en GPU en BF16 es 0,000000 en los tres conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos NVFP4 ocupan 2,575 GB; con activaciones BF16 y overhead de runtime conviene reservar al menos 4-6 GB de VRAM para contexto corto.
- GPUs recomendadas: NVIDIA Hopper (H100, H200) para W4A16 con `HummingNvFp4LinearKernel`; NVIDIA Blackwell (B200, RTX 50) para aceleración W4A4 nativa.
- GPU consumer: cabe en GPUs consumer con al menos 6-8 GB de VRAM, aunque la aceleración FP4 nativa requiere Blackwell; en generaciones anteriores se ejecutaría sin las ventajas del kernel FP4.
- Despliegue: vLLM 0.34.0 con `--quantization modelopt_fp4` (comando de ejemplo en la model card), y transformers como librería declarada. Soporte en llama.cpp, Ollama o TGI: no disponible en la información proporcionada.
- Latencia y throughput: no disponibles; la model card solo indica que el checkpoint generó texto coherente en dos prompts greedy, con 1 y 4 tokens coincidentes antes de divergir de BF16 respectivamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-NVFP4 | 2.274.069.824 | no disponible | NVFP4 (W4A16/W4A4) | Apache 2.0 | Hugging Face, vLLM 0.34.0 |
| Qwen/Qwen3.5-2B (base) | 2.274.069.824 | no disponible | BF16 | Apache 2.0 | Hugging Face |
| llama.cpp Q4_K_M (referencia de la model card) | no disponible | no disponible | GGUF Q4_K_M | no disponible | llama.cpp |

La comparación con el modelo base en BF16 muestra que la variante NVFP4-W4A16 mantiene un KL medio de 0,026589 y top-1 superior al 91%, mientras que la variante W4A4 reduce el top-1 a 83-86% pero habilita aceleración nativa en Blackwell. Frente a GGUF Q4_K_M, la NVFP4-W4A16 obtiene mejor KL medio (0,026589 frente a 0,045358) y más respuestas greedy correctas (28/40 frente a 26/40).

## Limitaciones y advertencias

- La cuantización introduce degradación medible: el KL medio de W4A16 es 0,026589 y el de W4A4 asciende a 0,086076, con top-1 de hasta 83,92% en held-out para W4A4.
- La aceleración W4A4 nativa solo está disponible en NVIDIA Blackwell; en Hopper se ejecuta W4A16 con kernel weight-only, por lo que no se aprovecha la aceleración FP4 completa.
- La model card reporta coherencia en solo dos prompts greedy, con divergencia temprana respecto a BF16 (1 y 4 tokens coincidentes); la evidencia de calidad generativa es limitada.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni limitaciones de contexto en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card upstream y los avisos incluidos en el repositorio.
- El ejemplo de despliegue usa `--max-model-len 1024`; no se confirma la longitud de contexto máxima real del modelo base en esta información.
- El soporte de tool calling, agentes y modo thinking no está documentado en la información disponible; verificar en la model card upstream antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Revisión fijada del modelo base: https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- Model card upstream: https://huggingface.co/Qwen/Qwen3.5-2B/blob/15852e8c16360a2fea060d615a32b45270f8a8fc/README.md
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
