# Xylolabs/Ornith-1.5-9B-NVFP4

## Resumen

Ornith-1.5-9B-NVFP4 es una version cuantizada a NVFP4 (FP4 E2M1 con escalas por grupo de 16) del modelo multimodal ornith-ai/Ornith-1.5-9B, publicada por Xylolabs. El modelo base es un transformer con arquitectura Qwen3.5 (tag `qwen3_5`) orientado a tareas de image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto. La cuantizacion la realiza Xylolabs mediante ModelOpt (etiquetas `nvfp4`, `fp4`, `modelopt`).

La ficha correspondiente al modelo base indica que este repositorio pesa 7,9 GB (7,91 GB segun los datos de precision del propio autor) y se publica con licencia MIT. La cuantizacion afecta a las 200 proyecciones del decodificador y a `lm_head`, mientras que el codificador de vision (333 tensores), `embed_tokens`, proyecciones de atencion lineal y los 15 tensores MTP se mantienen en BF16 sin cuantizar.

Es relevante porque permite ejecutar el modelo en tarjetas NVIDIA con soporte FP4, reduciendo el peso de 9B a ~7,9 GB y habilitando despliegue en vLLM con `modelopt_fp4` y ventana de contexto configurada de 32.768 tokens. La perdida de calidad frente a BF16 es pequena segun los datos del autor (KL medio 0.04558, top-1 91,01%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (`qwen3_5`), multimodal image-text-to-text |
| Parametros totales | 9B (segun nombre del modelo base; no disponible verificacion independiente) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configuracion de ejemplo en vLLM) |
| Tipos de cuantizacion | NVFP4 (W4A16, FP4 E2M1, grupo 16), BF16 para codificador de vision, `embed_tokens`, atencion lineal y MTP |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (transformers, ModelOpt NVFP4) |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-9B emplea una arquitectura Qwen3.5 con componentes de atencion lineal (`linear_attn.in_proj_{a,b}`), capas MTP (multi-token prediction, 15 tensores) y un codificador de vision con 333 tensores. La cuantizacion de Xylolabs aplica FP4 E2M1 con escalas compartidas por grupo de 16 a las 200 proyecciones del decodificador y a `lm_head`; el resto de componentes permanece en BF16 bit-exacto. En la revision del 23 de diciembre de 2026 se reemplazaron los pesos para que las capas que vLLM fusiona compartan escala y los ficheros no incluyan escalas de activacion.

Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no se proporcionan en la informacion disponible. La cuantizacion se realiza con ModelOpt en modo NVFP4 y los ficheros resultantes se sirven en vLLM 0.35.0rc1.dev499 con `--quantization modelopt_fp4`.

## Capacidades

- Generacion de texto a partir de imagenes y texto (pipeline `image-text-to-text`).
- Razonamiento multimodal: entrada de imagenes junto con prompts conversacionales.
- Conversacion multiturno (etiqueta `conversational`).
- Prediccion multi-token (MTP) en el modelo base, si bien los tensores MTP se conservan sin cuantizar.
- Soporte de endpoints compatibles (`endpoints_compatible`).
- La cuantizacion afecta solo al decodificador y a `lm_head`; el codificador de vision y los embeddings mantienen precision BF16.
- Capacidades de tool calling, function calling, agentes y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales con imagenes: el modelo puede procesar capturas, diagramas o fotos junto con texto y mantener conversaciones de varios turnos, gracias a los 32.768 tokens de contexto configurados en vLLM.
- Analisis documental con OCR asistido: al mantener el codificador de vision en BF16, el modelo puede leer imagenes de documentos o formularios y extraer informacion estructurada en texto, con menor degradacion que si se cuantizara el encoder.
- Despliegue en servidores con GPU FP4 (por ejemplo NVIDIA DGX Spark, segun el ejemplo del autor): el formato NVFP4 reduce el peso a 7,91 GB y permite inferencia con vLLM usando `modelopt_fp4`.
- Sistemas de generacion de codigo asistido desde capturas o esquemas: el modelo acepta imagenes de interfaces o diagramas y genera texto explicativo o codigo asociado, aunque no hay datos especificos de benchmarks de codigo.
- Prototipos multilingues y chat general: con licencia MIT y pesos safetensors, se integra en pipelines de transformers o vLLM para pruebas rapidas de agentes conversacionales.
- Entornos de investigacion sobre cuantizacion FP4: el repositorio incluye metricas de divergencia KL y ficheros CSV, lo que permite evaluar la degradacion de un modelo 9B multimodal a W4A16.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente a BF16 (divergencia KL y top-1), no benchmarks academicos tipo MMLU o HumanEval. Los datos disponibles son:

| Metrica | Valor |
|---|---|
| Tamano | 7,91 GB |
| WikiText-2 KL | 0.05269 |
| Chat KL | 0.03735 |
| Held-out KL | 0.04671 |
| Media KL | 0.04558 |
| Top-1 | 91,01% |
| Respuestas | 6/7 (BF16 6/7) |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---|---|
| NVFP4 en DGX Spark | solo pesos | 13,1 | 16,6 |
| BF16 en DGX Spark | - | 12,9 | 16,5 |

Con activaciones tambien en 4 bits, la perplejidad sube a 13,7 y 17,3. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos NVFP4 ocupan 7,91 GB; con el cache KV para 32.768 tokens y overhead de servidor se recomienda planificar al menos 16-24 GB, aunque el dato exacto no esta disponible.
- GPU recomendadas: el ejemplo del autor usa una NVIDIA DGX Spark (GPU con soporte FP4); tarjetas NVIDIA con soporte FP4 y memoria suficiente para 7,91 GB de pesos mas cache KV.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada (depende del soporte FP4 de la GPU).
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` y `--max-model-len 32768 --gpu-memory-utilization 0.8` (probado en vLLM 0.35.0rc1.dev499). El autor publica tambien variantes GGUF y MLX, y una variante para Tenstorrent-Tensix.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Tamano del repo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-NVFP4 | NVFP4 (safetensors) | 7,91 GB | 32.768 tokens (ejemplo) | MIT | Hugging Face |
| Ornith-1.5-9B (base) | BF16 | no disponible | no disponible | MIT | Hugging Face |
| Ornith-1.5-9B-GGUF | GGUF | no disponible | no disponible | MIT | Hugging Face (Xylolabs) |
| Ornith-1.5-9B-MLX-8bit / 6bit / 4bit / 3bit | MLX | no disponible | no disponible | MIT | Hugging Face (Xylolabs) |

## Limitaciones y advertencias

- Riesgo de alucinacion y sesgos del modelo base: no disponibles en la informacion proporcionada.
- La cuantizacion a W4A16 introduce una degradacion medible: Media KL de 0.04558 y perplejidad ligeramente superior a BF16 (13,1 frente a 12,9 en WikiText-2). Con activaciones en 4 bits la perdida es mayor (13,7 y 17,3).
- La ventana de contexto de 32.768 tokens es la configuracion de ejemplo en vLLM; no se confirma si el modelo base soporta contextos mayores.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingue en produccion.
- Licencia MIT heredada del modelo base, lo que permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc. (marcas Tensix, Blackhole y Wormhole son de Tenstorrent).
- El recuento de parametros de 9B procede del nombre del modelo y no ha sido verificado de forma independiente.
- La revision del 23 de diciembre de 2026 reemplazo los pesos; quien haya descargado versiones anteriores debe actualizarlas.

## Enlaces

- https://huggingface.co/Xylolabs/Ornith-1.5-9B-NVFP4
- https://huggingface.co/ornith-ai/Ornith-1.5-9B
- https://huggingface.co/ornith-ai/Ornith-1.5-9B/tree/489cb97981b8654bcfcf30ce1f94ed1b62e07b53
- https://huggingface.co/Xylolabs/Ornith-1.5-9B-GGUF
- https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-8bit
- https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-6bit
- https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-4bit
- https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-3bit
- https://huggingface.co/Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix
- https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
