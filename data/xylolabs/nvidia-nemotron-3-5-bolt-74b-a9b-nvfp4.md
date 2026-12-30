# Xylolabs/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-NVFP4

## Resumen

NVIDIA-Nemotron-3.5-Bolt-74B-A9B-NVFP4 es una cuantización NVFP4 del modelo base nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16, publicada por Xylolabs. El modelo original lo desarrolla NVIDIA Corporation. Se trata de una variante de pesos comprimidos orientada a inferencia multimodal (image-text-to-text) sobre GPUs Blackwell con soporte de FP4 nativo.

La versión cuantizada aplica NVFP4 a los pesos generales y mantiene en FP8 las proyecciones Mamba y las proyecciones latentes del MoE, mientras que el codificador de visión y el proyector permanecen en BF16. El resultado ocupa 47,04 GB, frente a los 46,70 GB de la cuantización alternativa de primitive-ai, con mejor fidelidad respecto al modelo BF16.

Su relevancia radica en permitir ejecutar un modelo híbrido Mamba-Transformer de 74B con 9B activos en un solo dispositivo de gama alta con memoria limitada, con una divergencia KL de 0,01943 a 512 tokens y una tasa de acuerdo top-1 del 94,06 % medidas sobre WikiText-2, chat y texto retenido en una NVIDIA DGX Spark. La información de la model card no detalla la longitud de contexto nativa ni los idiomas soportados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | nemotron_h_omni (híbrida Mamba-Transformer, MoE) |
| Parámetros totales | 74B (según nomenclatura del modelo; no verificados) |
| Parámetros activos | 9B (MoE, según nomenclatura del modelo; no verificados) |
| Longitud de contexto | no disponible (la configuración de ejemplo de vLLM fija 8192 tokens) |
| Tipos de cuantización | NVFP4 (pesos), FP8 (proyecciones Mamba y latentes MoE), BF16 (codificador de visión y proyector) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (etiquetada como "other" en HF) |
| Formato de pesos | safetensors (requiere custom_code y vLLM con soporte NVFP4) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Nemotron 3.5 de NVIDIA y utiliza la arquitectura `nemotron_h_omni`, de tipo híbrido Mamba-Transformer con mezcla de expertos (MoE). Los parámetros activos declarados en la nomenclatura son 9B sobre un total de 74B. La modalidad es image-text-to-text, con codificador de visión dedicado. La model card no especifica la composición del dataset de entrenamiento, el número de tokens vistos, ni si se emplearon técnicas de alineación como RLHF o DPO.

La innovación de esta publicación de Xylolabs es el esquema de cuantización mixto: los pesos lineales se almacenan en NVFP4 para aprovechar las unidades FP4 de Blackwell, las proyecciones Mamba y las proyecciones latentes del MoE se mantienen en FP8 para preservar precisión en capas sensibles, y el codificador de visión y el proyector se conservan en BF16. Adicionalmente, la model card incluye un parser de razonamiento personalizado (`ultra_v3_reasoning_parser.py`) para vLLM, lo que indica compatibilidad con modos de razonamiento extendido mediante etiquetas think.

## Capacidades

- Generación de texto conversacional en modalidad chat.
- Razonamiento extendido mediante etiquetas think, con parser dedicado `ultra_v3` para vLLM.
- Comprensión de imágenes (pipeline image-text-to-text); la configuración de ejemplo limita a una imagen por prompt y desactiva vídeo.
- Mezcla de expertos con 9B parámetros activos, lo que reduce el coste de cómputo por token frente a un denso de 74B.
- Compatible con despliegue en vLLM 0.36.0 con `--trust-remote-code` y backends FlashInfer para atención y Mamba.
- Soporte de tool calling y agentes: la model card propone instrucciones para agentes de programación, aunque no documenta explícitamente el formato de function calling.
- Capacidades multilingües: no detalladas en la información disponible.
- No se documenta soporte de audio ni de vídeo (el ejemplo lo desactiva explícitamente).

## Casos de uso

- Análisis de imágenes en documentación técnica: el modelo acepta una imagen por prompt y la combina con instrucciones de texto, lo que permite explicar diagramas, capturas de pantallas o figuras de papers en un solo paso de inferencia.
- Asistente de programación con razonamiento: el parser `ultra_v3` procesa cadenas de razonamiento antes de emitir la respuesta final, útil para agentes que depuran código o plantean refactorizaciones paso a paso.
- Atención al cliente multimodal: el modelo puede recibir capturas de error o fotos de producto en una conversación y responder en formato textual; la ventana de contexto de ejemplo es de 8192 tokens.
- Inferencia en una única GPU: con 47,04 GB de pesos, el modelo cabe en dispositivos Blackwell de 80 GB o en configuraciones como la DGX Spark usada en sus mediciones, lo que permite desplegar un MoE de 74B sin paralelismo tensorial (`--tensor-parallel-size 1`).
- Evaluación de calidad de cuantización: los datos de divergencia KL y acuerdo top-1 permiten a investigadores comparar esquemas NVFP4+FP8 frente a BF16 en tareas de texto y chat.
- Prototipado de agentes autónomos: el modelo soporta un modo de razonamiento previo a la acción, adecuado para tareas multi-paso como consultar herramientas o planificar ejecuciones de código.
- Investigación en modelos híbridos Mamba: al exponer las proyecciones Mamba en FP8 y el resto en FP4, sirve como banco de pruebas para el análisis de cómo afecta la cuantización a distintas familias de capas.

## Benchmarks y rendimiento

La model card no incluye resultados de MMLU, HumanEval, GSM8K ni benchmarks de tareas. Solo publica métricas de fidelidad de cuantización respecto al modelo BF16, promediadas sobre WikiText-2, chat y texto retenido, medidas en una NVIDIA DGX Spark:

| Cuantización | Tamaño de pesos (bytes) | 512 tokens (KL / top-1) | 2048 tokens (KL / top-1) |
|---|---:|---:|---:|
| Xylolabs NVFP4 + FP8 | 47.043.661.752 | 0,01943 / 94,06 % | 0,01803 / 94,67 % |
| primitive-ai NVFP4 + FP8 | 46.702.861.280 | 0,02088 / 93,68 % | 0,01903 / 94,43 % |

En ambos horizontes la versión de Xylolabs presenta menor divergencia KL y mayor acuerdo top-1 que la alternativa de primitive-ai, con un incremento de peso de aproximadamente 341 MB.

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- Pesos: 47,04 GB en disco. La configuración de ejemplo reserva 2 GiB para la caché KV (`--kv-cache-memory-bytes 2147483648`).
- Con `--gpu-memory-utilization 0.60`, el ejemplo apunta a un dispositivo con al menos unos 78-80 GB de VRAM disponible para inferencia estable; la medición de precisión se hizo en una NVIDIA DGX Spark.
- Cabe en GPUs Blackwell con soporte NVFP4 (por ejemplo, B100/B200 de 80 GB o superiores). La información disponible no confirma compatibilidad con consumer GPUs como RTX 5090 de 32 GB, dado que el peso por sí solo ya supera esa cifra.
- Cuantizaciones adicionales no disponibles: solo se publica la variante NVFP4+FP8 en safetensors.
- Despliegue: vLLM 0.36.0 es la única vía documentada, con `--trust-remote-code`, `--enforce-eager`, `--max-num-seqs 1`, `--max-model-len 8192`, `--attention-backend FLASHINFER`, `--mamba-backend flashinfer` y `VLLM_USE_V2_MODEL_RUNNER=1`.
- No se documenta soporte de llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. La configuración de ejemplo está limitada a una secuencia concurrente (`--max-num-seqs 1`) y modo eager, lo que sugiere una orientación a corrección más que a máxima velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Parámetros activos | Cuantización | Tamaño de pesos | Licencia | Rendimiento de cuantización (2048 tokens) |
|---|---|---|---|---|---|---|
| Xylolabs/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-NVFP4 | 74B | 9B | NVFP4 + FP8 + BF16 (visión) | 47,04 GB | OpenMDW 1.1 | KL 0,01803 / top-1 94,67 % |
| primitive-ai/Nemotron-3.5-Bolt-74B-A9B-mixed-NVFP4-FP8 | 74B | 9B | NVFP4 + FP8 | 46,70 GB | no disponible | KL 0,01903 / top-1 94,43 % |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16 | 74B | 9B | BF16 | no disponible (modelo de referencia) | no disponible | referencia (sin divergencia) |

La comparativa solo puede establecerse dentro de la familia Nemotron 3.5 Bolt, ya que la información disponible no incluye un modelo comparable de otro fabricante.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce divergencia respecto a BF16 (KL de 0,01943 a 512 tokens), lo que puede afectar a tareas sensibles a la precisión numérica.
- Solo se admiten una imagen por prompt y ninguna entrada de vídeo con la configuración de ejemplo.
- El despliegue depende de vLLM 0.36.0 con código remoto (`--trust-remote-code`), lo que implica ejecutar código Python del repositorio del modelo.
- La licencia es OpenMDW 1.1, no Apache 2.0; es necesario revisar sus términos para uso comercial y sus avisos (`NOTICE`).
- Los parámetros totales y activos (74B / 9B) provienen de la nomenclatura y no están verificados según la propia información del repositorio.
- No se detallan idiomas soportados ni composición del entrenamiento, por lo que no puede garantizarse cobertura lingüística fuera del inglés.
- El modelo está etiquetado como `image-text-to-text`, pero el parser de razonamiento y la configuración de vLLM implican un flujo de chat y razonamiento más que un uso puro de visión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria documentada.
- No hay datos de benchmarks de tareas estándar, lo que impide comparar con modelos de la competencia más allá de la fidelidad de la cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-NVFP4
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16
- Cuantización alternativa: https://huggingface.co/primitive-ai/Nemotron-3.5-Bolt-74B-A9B-mixed-NVFP4-FP8
- Licencia: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-NVFP4/blob/main/LICENSE
- Avisos legales: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-NVFP4/blob/main/NOTICE
- Detalles de benchmarks: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-NVFP4/blob/main/BENCHMARKS.md
- Datos de precisión en CSV: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-NVFP4/blob/main/accuracy-by-size.csv
