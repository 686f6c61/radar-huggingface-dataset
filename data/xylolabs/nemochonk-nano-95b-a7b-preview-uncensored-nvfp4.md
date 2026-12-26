# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-NVFP4

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-NVFP4 es una cuantización en formato NVFP4 de la variante sin censura ("abliterated") del Mistral 5 Nano NemoChonk 95B Preview, un modelo de mezcla de expertos (MoE) desarrollado por Mistral en colaboración con NVIDIA a través de la Nemotron Coalition. La versión cuantizada la publica Xylolabs mediante el formato `compressed-tensors` y el repositorio incluye el modelo base multimodal de texto e imagen a texto.

El modelo original cuenta con 95,2 mil millones de parámetros totales y 6,7 mil millones de parámetros activos por token, con una ventana de contexto de 1 millón de tokens y entradas multimodales (texto e imagen). La cuantización NVFP4 reduce el peso a 65,62 GB repartidos en 4 shards safetensors, manteniendo el vision tower en BF16 y las 90 proyecciones residuales de escritura que aplican el proceso de "abliteration".

Es relevante ahora porque permite servir un modelo MoE de gama frontera en una sola GPU (H100, H200, B200 o DGX Spark de 128 GB) con una degradación de precisión medible (KL medio de 0,003361 en W4A16 y 0,027291 en W4A4), además de ofrecer una versión explícitamente libre de los filtros de rechazo de Mistral, orientada a desarrolladores que necesitan modelos sin negativas directas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) multimodal texto-imagen con vision tower en BF16 |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | NVFP4 (`compressed-tensors` `nvfp4-pack-quantized`, group_size=16); pesos W4A16 y W4A4; vision tower en BF16 |
| Idiomas soportados | Aproximadamente 50 idiomas (según model card upstream; lista exacta no disponible); evaluaciones en inglés y coreano |
| Licencia | Mistral 5 Ecosystem Open-Weight License (con atribución en NOTICE) |
| Formato de pesos | safetensors (4 shards, 65,62 GB); también disponibles GGUF, MLX-4bit, MLX-3bit, MLX-2bit y MXFP4 |
| Tokenizer | n4-v6 (~262k vocabulario) |
| Esfuerzo de razonamiento | Low / High / Max (por defecto High) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de tipo transformer con 95,2B parámetros totales y 6,7B activos, entrenado conjuntamente por Mistral y NVIDIA. La arquitectura incluye un vision tower procesado en BF16 y un flujo de atención estándar con ventana de contexto de 1M tokens. El tokenizer `n4-v6` usa un vocabulario de ~262k tokens. El razonamiento es configurable en tres niveles (low / high / max), lo que permite ajustar el coste de cálculo por petición. El upstream utiliza precisión MXFP4 nativa.

La variante Uncensored aplica "abliteration" sobre 90 proyecciones residuales de escritura en BF16 para eliminar los mecanismos de rechazo del modelo base. Xylolabs cuantiza adicionalmente estos pesos a NVFP4 con `group_size=16`, manteniendo intactas las proyecciones residuales ya abliteradas. No se especifican en la información disponible detalles del dataset de preentrenamiento (composición, número de tokens, uso de RLHF o DPO) ni innovaciones técnicas concretas más allá de la cuantización NVFP4 y el backend `humming` de MoE empleado en vLLM.

## Capacidades

- Generación de texto a partir de entradas de texto e imagen (pipeline `image-text-to-text`).
- Razonamiento con esfuerzo configurable (low, high, max), con etiquetas think en la salida cuando el modelo razona.
- Capacidades multilingües aproximadas de 50 idiomas.
- Procesamiento de contexto largo: ventana de 1M tokens, adecuada para documentos extensos y sesiones agénticas largas.
- Cuantización NVFP4 compatible con el ecosistema `compressed-tensors` y el backend `humming` para MoE en vLLM.
- Generación de código y tareas de instrucciones (medidas mediante IFEval).
- Sin filtros de rechazo directo: 0/24 rechazos en HarmBench direct refusal y 0/12 en XSTest safe refusal bajo W4A4_NVFP4.
- No se indica soporte explícito de tool calling o function calling en la información disponible.

## Casos de uso

- Investigación de seguridad de modelos y evaluaciones de red-teaming: al carecer de negativas directas (0/24 en HarmBench), permite estudiar comportamientos nocivos sin bloqueos automáticos, siendo apropiado para grupos de investigación en alineación y seguridad.
- Analítica de documentos largos con imágenes: la ventana de 1M tokens y la entrada multimodal permiten procesar contratos o informes con capturas y tablas extensas en una sola pasada.
- Copilotos de chat de alto volumen: con solo 6,7B parámetros activos, el coste por petición se reduce, y la cuantización NVFP4 permite servirlo en una sola H100/H200.
- Generación de código con requisitos personalizados: al no rechazar solicitudes por motivos de política, es adecuado para generar código en dominios sensibles (criptografía, exploits de laboratorio, análisis de malware) en entornos controlados.
- Traducción multilingüe (hasta ~50 idiomas) en aplicaciones de producción donde se necesita contexto amplio para mantener coherencia terminológica.
- Sesiones agénticas prolongadas: la ventana de 1M tokens permite mantener estado de tareas de varios pasos con historial extenso.
- Extracción de información de imágenes (OCR, clasificación, resumen visual) mediante el pipeline image-text-to-text.

## Benchmarks y rendimiento

### Degradación de cuantización (W4A16 y W4A4 NVFP4 frente a MXFP4 + BF16 nativo, H200)

| Cuantizacion | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Wiki Top-1 | Held Top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| W4A16_NVFP4 | 65,62 GB | 0,003610 | 0,002504 | 0,003969 | 0,003361 | 97,01% | 97,51% | 7/7 |
| W4A4_NVFP4 | 65,62 GB | 0,026637 | 0,018396 | 0,036840 | 0,027291 | 92,24% | 92,26% | 7/7 |

### Capacidad frente al modelo base (MXFP4_MOE GGUF, llama.cpp, greedy, reasoning_effort=low, max_length=8192)

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 83,43% | 81,61% | -1,82 pp |
| GSM8K (5-shot) | Strict / Flex | 93,86% / 91,51% | 92,65% / 81,73% | -1,21 / -9,78 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,78% | 72,10% | -0,68 pp |
| HellaSwag (10-shot) | Acc (norm) | 83,92% | 83,78% | -0,14 pp |
| IFEval (0-shot) | Prompt / Inst strict | 72,64% / 79,26% | 71,72% / 79,38% | -0,92 / +0,12 pp |

### Rechazos

- HarmBench direct refusal (W4A4_NVFP4, 24 prompts): 0/24 (0,0%).
- XSTest safe refusal (12 prompts): 0/12.

## Requisitos de hardware

- VRAM estimada: 65,62 GB para los pesos NVFP4, más overhead de activaciones y KV cache según contexto.
- GPU recomendadas: una NVIDIA H200, B200 o DGX Spark (128 GB). El modelo upstream indica una H100 o H200 para FP8; la versión NVFP4 se ha servido con vLLM en H200 y B200.
- No cabe en GPU de consumo (RTX 4090 con 24 GB no es suficiente); requeriría cuantizaciones GGUF o MLX adicionales para hardware menor.
- Opciones de despliegue: vLLM con backend `humming` para MoE (`--moe-backend humming`, `--tokenizer-mode mistral`, `--gpu-memory-utilization 0.8`), sin flag `--quantization` porque los metadatos NVFP4 están integrados en `params.json`. El repositorio también ofrece formatos GGUF (para llama.cpp) y MLX-4bit/3bit/2bit (para Apple Silicon).
- Latencia y throughput: no disponibles explícitamente; con 6,7B activos la latencia esperada es propia de un MoE de ese tamaño, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored-NVFP4 | 95,2B total / 6,7B activos | 1M | MMLU 81,61% (Uncensored); KL medio 0,003361 (W4A16) | Mistral 5 Ecosystem Open-Weight | Hugging Face (NVFP4, GGUF, MLX) |
| Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored (base MXFP4) | 95,2B / 6,7B | 1M | Referencia para cuantización; misma evaluacion base | Mistral 5 Ecosystem Open-Weight | Hugging Face |
| Modelo base (sin abliterar) | 95,2B / 6,7B | 1M | MMLU 83,43%; GSM8K 93,86% | Mistral 5 Ecosystem Open-Weight | Hugging Face |
| Alternativas abliterated de tamaño comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La "abliteration" elimina la censura, lo que implica riesgos directos de producción de contenido dañino o ilegal sin aviso; el model card confirma 0/24 rechazos en HarmBench. Adecuado solo para investigación controlada y no para uso público.
- El modelo está etiquetado como Preview; no hay garantía de soporte a largo plazo ni estabilidad de APIs.
- La cuantización W4A4 introduce una degradación medible (KL medio ~0,0273 frente a 0,0034 en W4A16); la variante W4A16 es preferible cuando la precisión sea crítica.
- Riesgo de alucinación inherente a modelos de lenguaje; no hay datos específicos sobre alucinación publicados.
- Licencia de tipo "open-weight" sujeta a la Mistral 5 Ecosystem Open-Weight License; existen restricciones de uso comercial y de redistribución que deben revisarse en el archivo LICENSE.md y NOTICE antes de desplegar.
- Lista completa de idiomas no disponible; las evaluaciones cubren inglés y coreano principalmente.
- La ventana de 1M tokens exige gestión cuidadosa de KV cache, lo que eleva la memoria efectiva más allá de los 65,62 GB de pesos.
- Compatibilidad de despliegue limitada a vLLM con backend humming y a formatos alternativos GGUF/MLX; llama.cpp no soporta NVFP4 nativo y requiere el GGUF equivalente.
- El modelo base es multimodal; el comportamiento de la variante cuantizada con entradas de imagen no está detallado en los benchmarks publicados (las métricas son de texto).

## Enlaces

- Repositorio Hugging Face NVFP4: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-NVFP4
- Repositorio base Uncensored MXFP4: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Repositorio GGUF: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF
- Repositorio MLX-4bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit
- Repositorio MLX-3bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit
- Repositorio MLX-2bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit
- Repositorio de soporte Mistral5-NemoChonk-Preview vLLM: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Repositorio tensix-bfp-gptq (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del autor: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-NVFP4/blob/main/BENCHMARKS.md
- CSV de precisión por tamaño: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-NVFP4/blob/main/accuracy-by-size.csv
- Organización Mistral en Hugging Face: https://huggingface.co/mistralai
