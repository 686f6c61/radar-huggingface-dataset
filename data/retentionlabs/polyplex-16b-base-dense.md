# RetentionLabs/PolyPlex-16B-Base-Dense

## Resumen

PolyPlex-16B-Base-Dense es un checkpoint intermedio de investigación desarrollado por RetentionLabs que combina el backbone full-duplex de Moshi (concretamente `kyutai/moshika-pytorch-bf16`, reestructurado según el layout de PersonaPlex) con las 36 capas feed-forward de Qwen3-8B, conectadas mediante un segundo stream residual. El objetivo es construir un modelo multimodal que pueda procesar texto y, en etapas posteriores, audio en modo full-duplex, aprovechando la capacidad lingüística de Qwen3 en 116 idiomas.

Esta variante "Base" no ha sido entrenada con formato de prompt de voz: se entrenó únicamente sobre texto plano en 116 idiomas durante 5.000 pasos (128 filas por paso) en NVIDIA B300, con precisión NVFP4 en forward y MXFP8 en backward. El modelo se publica como feature-extraction y su relevancia radica en explorar la fusión de arquitecturas de audio streaming (Moshi) con modelos de lenguaje densos modernos.

Advertencia importante: los pesos empaquetados no reproducen todavía el modelo entrenado (coincidencia del token más probable entre el 79,6 % y el 87,5 % según idioma), y faltan ficheros de tokenizer y processor, que deben tomarse de PolyPlex-16B-CJKE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: backbone Moshi (moshika-pytorch-bf16) con capas feed-forward de Qwen3-8B en un segundo stream residual |
| Parametros totales | 16B (según nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (forward), MXFP8 (backward durante entrenamiento); pesos publicados en 8-bit |
| Idiomas soportados | 116 idiomas en entrenamiento; declarados en la card: en, ko, zh, ja, ru, ar, hi |
| Licencia | polyplex-components (componentes: moshika CC-BY-4.0, Qwen3-8B Apache-2.0) |
| Formato de pesos | safetensors (custom_code, librería transformers) |

## Arquitectura y entrenamiento

La arquitectura parte del backbone de Moshi (`kyutai/moshika-pytorch-bf16`) reestructurado al layout de PersonaPlex, al que se le inyectan las 36 capas feed-forward de Qwen3-8B a través de un segundo stream residual. Esta combinación busca conservar las propiedades de streaming full-duplex de Moshi mientras se incorpora la capacidad de modelado lingüístico de Qwen3-8B. El modelo es denso (no MoE) y se publica con código personalizado (`custom_code`) bajo la librería transformers.

El entrenamiento se realizó sobre texto plano en 116 idiomas, sin audio, durante 5.000 pasos con 128 filas por paso, en GPUs NVIDIA B300, usando NVFP4 en el forward y MXFP8 en el backward. No se menciona RLHF, DPO ni ajuste por preferencias. Al ser una variante "Base", no se entrenó con formato de prompt de voz ni con datos de turn-taking conversacional.

## Capacidades

- Modelado de lenguaje y extracción de características (pipeline declarado: feature-extraction).
- Entrenado sobre texto en 116 idiomas; la card declara soporte para inglés, coreano, chino, japonés, ruso, árabe e hindi.
- Diseñado como base para arquitecturas full-duplex (streaming simultáneo de entrada y salida), aunque en esta etapa no se entrenó con audio ni con turn-taking.
- No es un modelo conversacional en este checkpoint.
- No se declara soporte de tool calling, function calling, agentes ni modos de razonamiento extendido.
- No se declara soporte de visión ni audio en esta variante Base.

## Casos de uso

- Investigación en arquitecturas full-duplex: sirve como punto de partida para experimentar con la fusión de un backbone de streaming (Moshi) y capas feed-forward de un LLM denso (Qwen3-8B), evaluando cómo afecta el segundo stream residual al modelado de texto.
- Extracción de características multilingües: al declararse como feature-extraction, puede emplearse para obtener representaciones internas de texto en los idiomas soportados en pipelines de investigación.
- Base para fine-tuning posterior hacia modelos de voz: al ser un checkpoint "Base" sin formato de prompt de voz, es el punto de partida natural para entrenar etapas posteriores con audio y turn-taking.
- Estudio de cuantización NVFP4/MXFP8: el modelo documenta explícitamente el uso de NVFP4 en forward y MXFP8 en backward, por lo que es útil para analizar el impacto de estas precisiones en el entrenamiento y la inferencia en Blackwell.
- Evaluación comparativa de merges de arquitecturas: permite comparar el rendimiento (bits per byte) frente a la variante basada en PersonaPlex (PolyPlex-16B-Dense) en los mismos idiomas.
- Prototipado de investigación en modelado de lenguaje multilingüe de bajo bits-per-byte: los resultados de entrenamiento (1,178 bits per byte de media) sirven como referencia para experimentos de compresión y modelado.

## Benchmarks y rendimiento

Los datos disponibles son bits per byte (menor es mejor) medidos durante el entrenamiento sobre texto de validación, comparando este modelo (Moshi) con la variante basada en PersonaPlex:

| Idioma | Bits per byte (este modelo, Moshi) | Bits per byte (PersonaPlex-based) |
|---|---:|---:|
| Inglés | 0,927 | 0,881 |
| Coreano | 1,447 | 1,368 |
| Chino | 1,675 | 1,571 |
| Japonés | 1,400 | 1,286 |
| Ruso | 0,905 | 0,848 |
| Árabe | 1,193 | 1,152 |
| Hindi | 0,695 | 0,660 |
| **Media** | **1,178** | **1,109** |

Verificación de release (coincidencia del token más probable entre los pesos empaquetados y el modelo entrenado):

| Inglés | Coreano | Chino | Japonés | Ruso | Árabe | Hindi |
|---:|---:|---:|---:|---:|---:|---:|
| 87,5 % | 80,0 % | 84,2 % | 82,4 % | 82,8 % | 79,8 % | 79,6 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; el repo ocupa 14,7 GB en safetensors de 8 bits, por lo que la inferencia requiere al menos esa huella más overhead.
- GPU recomendadas: NVIDIA Blackwell obligatoria para los pesos NVFP4 según la card; el entrenamiento se realizó en NVIDIA B300.
- Compatibilidad con GPU de consumo: no disponible; los pesos NVFP4 no son compatibles con GPUs no-Blackwell según la card.
- Opciones de despliegue: librería transformers con `custom_code`; no se documentan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (bits/byte medio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PolyPlex-16B-Base-Dense (este) | 16B (no verificado) | No disponible | 1,178 (Moshi-based) | polyplex-components | Hugging Face |
| PolyPlex-16B-Dense (PersonaPlex-based) | 16B | No disponible | 1,109 | polyplex-components | Hugging Face |
| PolyPlex-16B-CJKE | No disponible | No disponible | No disponible | polyplex-components | Hugging Face (provee tokenizer/processor) |
| Qwen3-8B (componente base) | 8B | No disponible en esta ficha | No aplica (no comparable en bits/byte) | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Checkpoint intermedio de investigación: los pesos empaquetados no reproducen el modelo entrenado (coincidencia del token más probable entre 79,6 % y 87,5 %). Las métricas de la card corresponden al modelo entrenado, no a estos ficheros.
- Faltan ficheros de tokenizer y processor; deben tomarse de PolyPlex-16B-CJKE.
- Entrenado solo con texto: no es un modelo conversacional y no se entrenó con voz ni turn-taking en esta etapa.
- Los pesos NVFP4 requieren GPU NVIDIA Blackwell.
- Licencia `polyplex-components` (no estándar): revisar condiciones antes de uso comercial; los componentes subyacentes son CC-BY-4.0 (moshika) y Apache-2.0 (Qwen3-8B).
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Longitud de contexto no disponible; no apto para tareas que requieran ventanas largas sin verificación previa.

## Enlaces

- Hugging Face: https://huggingface.co/RetentionLabs/PolyPlex-16B-Base-Dense
- Variante relacionada: https://huggingface.co/RetentionLabs/PolyPlex-16B-Dense
- Tokenizer/processor de referencia: https://huggingface.co/RetentionLabs/PolyPlex-16B-CJKE
- Modelo base Moshi: https://huggingface.co/kyutai/moshika-pytorch-bf16
- Modelo base Qwen3: https://huggingface.co/Qwen/Qwen3-8B
