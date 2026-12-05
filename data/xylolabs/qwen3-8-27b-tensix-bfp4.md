# Xylolabs/Qwen3.8-27B-Tensix-BFP4

## Resumen

Qwen3.8-27B-Tensix-BFP4 es una cuantización del modelo Qwen/Qwen3.8-27B realizada por Xylolabs y optimizada específicamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo emplea formatos de coma flotante por bloques (BFP4 y BFP8), que son los tipos de datos nativos que el hardware Tensix procesa de forma eficiente a través de la pila de software tt-metal y ttnn. No se trata, por tanto, de una cuantización genérica tipo GPTQ o AWQ para GPU, sino de una conversión dirigida a un acelerador concreto.

El modelo base Qwen3.8-27B es un transformer denso de aproximadamente 27.800 millones de parámetros, con una arquitectura que combina atención estándar, capas DeltaNet (atención lineal) y bloques MLP, según se deduce de los nombres de módulos cuantizados en la model card. El repositorio incluye dos carpetas de pesos: `bfp4/` (17,6 GB empaquetados) y `bfp8/` (31,0 GB empaquetados), además de scripts para empaquetar y verificar las matrices en la NPU.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 27B en hardware de inferencia no-GPU con una pérdida de calidad medida y documentada. La cuantización BFP4 presenta una divergencia KL media de 0,02894 frente a BF16, lo que supone 1,39 veces la divergencia del cuantizado Q4_K_M de llama.cpp; la BFP8 baja a 0,00074, muy por debajo del Q4_K_M. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con atención estándar, capas DeltaNet y MLP (detalles completos de la arquitectura base no disponibles) |
| Parámetros totales | 27.781.427.952 (27,78 B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BFP4 (bfloat4_b) y BFP8 (bfloat8_b) por bloques; LM head en bfloat8_b; resto en bf16 |
| Idiomas soportados | No disponibles (la evaluación KL usa textos en inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos de cuantización en `quant4.json` e índice `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso de 27,78 mil millones de parámetros. La model card de la cuantización identifica explícitamente módulos de atención, módulos DeltaNet y bloques MLP como las partes cuantizadas, lo que sugiere una arquitectura híbrida que combina atención cuadrática clásica con capas de atención lineal DeltaNet. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo base en la información proporcionada.

La innovación técnica de esta ficha no está en el entrenamiento sino en el proceso de cuantización para NPU. Xylolabs aplica un esquema de coma flotante por bloques (block floating point) que asigna un exponente compartido por bloque y mantiene la mantisa en 4 u 8 bits, que es exactamente el formato que los núcleos Tensix procesan de forma nativa mediante ttnn. El repositorio incluye `pack_tensix.py` y `verify_grid.py` para empaquetar las matrices en el layout TILE de la NPU y verificar la ida y vuelta de valores. La evaluación de calidad se hizo midiendo la divergencia KL frente a BF16 sobre posiciones de texto en inglés y coreano, con un límite de 1,5 veces la KL del Q4_K_M de llama.cpp como referencia.

## Capacidades

- Generación de texto y razonamiento conversacional, heredadas del modelo base Qwen3.8-27B.
- Procesamiento de imagen y texto: el pipeline declarado es `image-text-to-text`, lo que indica capacidades multimodales de entrada.
- Soporte de plantilla de chat (`apply_chat_template`) para conversaciones multi-turno.
- Capacidades de código y matemáticas del modelo base: no documentadas en esta ficha, pero esperables en la familia Qwen3.
- Tool calling y function calling: no documentado en la información disponible.
- Modo thinking (etiquetas think): no documentado en la información disponible.
- Capacidades multilingües: la evaluación KL incluye inglés y coreano, lo que sugiere competencia en al menos esos idiomas; el resto no está documentado.
- Ejecución en NPU Tensix mediante tt-metal y ttnn, con demos de generación de texto (`text_demo.py`).

## Casos de uso

- Inferencia en hardware Tenstorrent: despliegue del modelo en aceleradores Wormhole o Blackhole usando la carpeta `bfp4/` o `bfp8/`, aprovechando que los formatos BFP son nativos del hardware y evitan conversiones en tiempo de ejecución.
- Servicio de chat multimodal: al declarar pipeline `image-text-to-text`, el modelo puede integrarse en aplicaciones que reciben imágenes y texto y generan respuestas, con la ventaja de ejecutarse en una NPU de bajo consumo frente a una GPU.
- Evaluación de calidad de cuantización: uso de las métricas KL documentadas (0,02894 para BFP4 y 0,00074 para BFP8) como referencia para decidir qué carpeta desplegar según la tolerancia a la pérdida de precisión del caso de uso.
- Investigación en aceleradores alternativos: comparación del rendimiento y la calidad de BFP4/BFP8 en Tensix frente a Q4_K_M en llama.cpp, usando los scripts `pack_tensix.py` y `verify_grid.py` para validar la integridad de los pesos empaquetados.
- Generación de texto por lotes en entornos con restricciones energéticas: la carpeta `bfp4/` ocupa 17,6 GB empaquetados frente a 53,79 GB en BF16, lo que reduce el espacio en DRAM de la NPU y permite mantener el modelo residente.
- Prototipado con transformers: carga de los pesos en PyTorch con `AutoModelForCausalLM` y `dtype="bfloat16"` para validar prompts y plantillas de chat antes de pasar a la ejecución en NPU.
- Fine-tuning o adaptación posterior: no recomendado directamente sobre los pesos cuantizados; en su caso, se partiría del modelo base Qwen/Qwen3.8-27B y se recuantizaría con el pipeline de Xylolabs.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Sí publica métricas de fidelidad de la cuantización frente a BF16:

| Carpeta | Formato | Tamaño empaquetado (GB) | KL media vs BF16 | Posiciones evaluadas | Referencia Q4_K_M |
|---|---|---|---|---|---|
| `bfp4/` | Attention, DeltaNet y MLP en bfloat4_b; LM head en bfloat8_b | 17,596 | 0,02894 | 16.240 | 1,39× la KL de Q4_K_M (0,02081) |
| `bfp8/` | Attention, DeltaNet y MLP en bfloat8_b | 30,963 | 0,00074 | 4.094 | Muy por debajo de Q4_K_M (0,02084) |
| BF16 (base) | bf16 | 53,79 | 0 | — | — |
| Q4_K_M (llama.cpp) | 4-bit | 16,811 | 0,02081 / 0,02084 | — | — |

La evaluación de `bfp4/` cubre cuatro textos (inicio de un artículo de Wikipedia en inglés, otro en coreano y la propia respuesta del modelo a "Write an encyclopedia article." en cada idioma) con cuatro secuencias de hasta 1.024 tokens por texto. La de `bfp8/` cubre 4.094 posiciones de WikiText-2 y Wikipedia en coreano en texto plano.

## Requisitos de hardware

- VRAM/NPU DRAM: la carpeta `bfp4/` requiere 17,6 GB empaquetados; la `bfp8/`, 31,0 GB. El modelo base BF16 ocupa 53,79 GB.
- Hardware objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole. No está pensado para GPU.
- GPU de consumo: no aplica como destino principal; la carga en PyTorch con `device_map="auto"` requeriría al menos ~54 GB en BF16, lo que excede una RTX 4090 (24 GB) y obliga a offload o a usar la versión Q4_K_M (16,8 GB) en llama.cpp.
- Despliegue en Tensix: pila tt-metal (versión v0.81.1 según la demo), ttnn, tt-forge; demo `models/demos/qwen38_27b_qb2/demo/text_demo.py` con `QWEN_PRECISION_CONFIG=baseline`.
- Despliegue en GPU/CPU: transformers con safetensors; llama.cpp solo para la referencia Q4_K_M, no para los pesos BFP.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato/cuantización | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3.8-27B-Tensix-BFP4 (esta ficha) | 27,78 B | No disponible | BFP4 / BFP8 | Apache 2.0 | NPU Tensix (Wormhole, Blackhole) |
| Qwen/Qwen3.8-27B (base) | 27,78 B | No disponible | BF16 | Apache 2.0 | GPU/CPU |
| Q4_K_M de Qwen3.8-27B (llama.cpp) | 27,78 B | No disponible | 4-bit K-quant | Apache 2.0 | CPU/GPU |
| Otros 27B–32B densos de la familia Qwen3 | ~27–32 B | No disponible | BF16, GPTQ, AWQ | Apache 2.0 en su mayoría | GPU |

La comparativa relevante es interna: BFP4 ofrece un tamaño similar a Q4_K_M (17,6 vs 16,8 GB) con una KL 1,39 veces mayor, mientras que BFP8 casi duplica el tamaño pero reduce la KL en más de un orden de magnitud. Frente a cuantizaciones GPTQ/AWQ para GPU no hay comparación directa publicada, ya que el formato BFP es específico de Tensix.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una pérdida de calidad medible (KL 0,02894, 1,39 veces la de Q4_K_M); para tareas sensibles a la precisión conviene usar `bfp8/`.
- Los pesos están diseñados para NPU Tensix; no son directamente utilizables en GPU con kernels optimizados, y en transformers se cargan como bf16, perdiendo la ventaja de tamaño.
- No se documentan sesgos del modelo base ni del proceso de cuantización; se heredan los del Qwen3.8-27B original.
- Riesgo de alucinación: no evaluado en la información disponible; aplicable el riesgo habitual de los modelos generativos de 27B.
- Idiomas: solo se validan inglés y coreano en la evaluación KL; el resto de idiomas no está verificado.
- Contexto máximo: no documentado; no debe asumirse una ventana concreta sin consultar la model card del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el archivo `NOTICE` con los cambios realizados por Xylolabs.
- El repositorio se creó el 2026-11-11 y se actualizó el 2026-12-04; la model card indica que BFP4 y BFP8 se unificaron en un solo repo el 2026-11-27, por lo que enlaces antiguos a repos separados pueden estar obsoletos.
- La demo de Tensix requiere compilar tt-metal v0.81.1; versiones distintas pueden no ser compatibles con los scripts de empaquetado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Paper de referencia Qwen3 (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- Licencia del modelo: https://huggingface.co/Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix/blob/main/LICENSE
- Revisión del modelo base citada: https://huggingface.co/Qwen/Qwen3.8-27B/tree/37561816e66b5b9153b1b64c10968c18c1e6f4a0
