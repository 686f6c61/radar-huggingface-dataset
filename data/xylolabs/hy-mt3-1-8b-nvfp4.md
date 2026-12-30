# Xylolabs/Hy-MT3-1.8B-NVFP4

## Resumen

Hy-MT3-1.8B-NVFP4 es una versión cuantizada del modelo Tencent Hy-MT3-1.8B, publicada por Xylolabs el 8 de diciembre de 2026 y actualizada el 28 de diciembre del mismo año. Se trata de una cuantización NVFP4 con esquema W4A16 (pesos en 4 bits, activaciones en 16 bits) generada con ModelOpt y GPTQ/OBS en grupos de 16 pesos, pensada para servir el modelo en vLLM sobre hardware NVIDIA con soporte FP4. El resultado son 1,36 GB de pesos que, junto con la caché de un contexto de 32.768 tokens (2,1 GB), permiten planificar una GPU de 8 GB.

El modelo base emplea la arquitectura `hunyuan_v1_dense` (transformer denso de 1.800 millones de parámetros, según el nombre del checkpoint) y está orientado a generación de texto de tipo conversacional. La cuantización busca reducir la huella de memoria y aumentar el rendimiento en GPUs de clase H200, DGX Spark o similares, con una pérdida de calidad medida: divergencia KL media de 0,05724 y 88,17 % de acuerdo top-1 frente a BF16 en los bloques de evaluación del autor.

Su relevancia actual radica en que demuestra un flujo reproducible de cuantización FP4 para un modelo pequeño abierto (licencia Apache 2.0) que cabe en GPUs consumer con 8 GB de VRAM, manteniendo una perplejidad en WikiText-2 de 23,7 frente a 22,7 del BF16 de referencia en H200.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `hunyuan_v1_dense` (transformer denso) |
| Parámetros totales | 1,8 B (según el identificador del modelo; recuento no verificado) |
| Parámetros activos | no disponible (modelo denso) |
| Longitud de contexto | 32.768 tokens (configurado como `--max-model-len 32768` en vLLM) |
| Tipos de cuantización | NVFP4 W4A16 (pesos 4 bits por grupo de 16, escalas FP4 globales compartidas entre proyecciones fusionadas; activaciones 16 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con `transformers` y vLLM con `--quantization modelopt_fp4`) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Tencent Hunyuan, en su variante `hunyuan_v1_dense`, una arquitectura transformer densa. El checkpoint original tiene un tamaño nominal de 1,8 B de parámetros. El proceso de cuantización no reentrena el modelo: Xylolabs aplica ModelOpt NVFP4 con GPTQ basado en el criterio OBS (Optimal Brain Surgeon) sobre grupos de 16 pesos, con escalas FP4 globales compartidas por las proyecciones que vLLM fusiona. El resultado son pesos W4A16 que ocupan 1,36 GB.

No consta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si el modelo base recibió RLHF o DPO. Tampoco se especifican innovaciones de arquitectura propias del modelo base. Las innovaciones destacables de esta publicación son de cuantización: el esquema W4A16 con ModelOpt y la verificación de fidelidad frente a BF16 mediante divergencia KL, acuerdo top-1 y perplejidad en WikiText-2 y en un conjunto held-out. La documentación indica además que el archivo redondea solo los pesos y que, si se usan activaciones de 4 bits, la perplejidad en DGX Spark sube a 25,8 (WikiText-2) y 12,5 (held-out) frente a 23,6 y 11,2 con solo pesos cuantizados.

## Capacidades

- Generación de texto en modo conversacional (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Razonamiento y generación de código: capacidad esperable en un modelo de esta familia, aunque no hay documentación específica en los datos proporcionados.
- Soporte multilingüe: no disponible, no se documentan idiomas.
- Contexto largo de hasta 32.768 tokens.
- Compatible con el endpoint de inferencia estándar de Hugging Face (`endpoints_compatible`).
- Ejecución en vLLM con el backend `modelopt_fp4` (probado en vLLM 0.35.0rc1.dev499).
- Tool calling, function calling, agentes y modo de razonamiento explícito: no disponible; no se documentan en la model card.

## Casos de uso

- Asistente conversacional con contexto largo: el modelo admite conversaciones multi-turno con una ventana de 32.768 tokens y cabe en una GPU de 8 GB junto con 2,1 GB de caché, por lo que puede desplegarse en entornos con recursos muy limitados.
- Generación de texto en producción con vLLM: el comando de arranque (`vllm serve Xylolabs/Hy-MT3-1.8B-NVFP4 --quantization modelopt_fp4 --max-model-len 32768`) permite integrar el modelo en pipelines de inferencia existentes con el endpoint compatible de vLLM.
- Despliegue en estaciones de trabajo pequeñas o dispositivos NVIDIA DGX Spark: la cuantización W4A16 está probada específicamente en DGX Spark e H200, con perplejidades casi idénticas a BF16.
- Clasificación y resumen de documentos de hasta 32K tokens: el tamaño de contexto permite procesar informes o páginas largas en una sola pasada.
- Prototipado e investigación en cuantización: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv` con curvas de KL y acuerdo top-1 frente al tamaño de archivo, útiles para estudiar el compromiso entre memoria y calidad.
- Evaluación comparativa de métodos de cuantización FP4: el par modelo base BF16 / versión NVFP4 sirve como referencia para medir el impacto de NVFP4 frente a conversiones en otro hardware (las cifras de DGX Spark con activaciones de 4 bits se publican explícitamente).
- Aplicaciones embebidas de generación de texto en servidores con una sola GPU de 8 GB, donde no cabe un modelo de 1,8 B en BF16 junto con su caché de contexto.

## Benchmarks y rendimiento

Los datos de calidad publicados por el autor comparan la cuantización NVFP4 con el modelo BF16 en NVIDIA H200 y NVIDIA DGX Spark.

| Cuantización | Tamaño | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 1,36 GB | 0,04649 | 0,04612 | 0,07913 | 0,05724 | 88,17 % |

Los valores de KL y acuerdo top-1 se midieron frente a BF16 sobre 80 bloques de WikiText-2, 40 bloques de chat y 40 bloques held-out de 512 tokens, evaluando las posiciones 256 a 510 de cada bloque.

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA H200 | solo pesos | 23,7 | 11,3 |
| BF16, NVIDIA H200 | - | 22,7 | 10,8 |
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 23,6 | 11,2 |
| BF16, NVIDIA DGX Spark | - | 22,7 | 10,8 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 1,4 GB y la caché de un contexto de 32K, 2,1 GB; añadiendo los buffers de vLLM, el autor recomienda planificar una GPU de 8 GB.
- GPU recomendadas: NVIDIA H200 y NVIDIA DGX Spark son las plataformas validadas en la documentación; cualquier GPU NVIDIA con soporte NVFP4 (arquitectura Blackwell o posterior) debería poder servir el formato.
- GPU consumer: el modelo cabe en GPUs con 8 GB de VRAM si la arquitectura soporta NVFP4; no se detallan modelos concretos de consumidor en la documentación.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (versión de referencia: vLLM 0.35.0rc1.dev499). No se documentan GGUF, llama.cpp, Ollama ni TGI; el formato safetensors NVFP4 no es directamente compatible con llama.cpp.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Hy-MT3-1.8B-NVFP4 | 1,8 B (nominal) | 32.768 | NVFP4 W4A16 (1,36 GB) | Apache 2.0 | Hugging Face, vLLM |
| tencent/Hy-MT3-1.8B (BF16) | 1,8 B (nominal) | 32.768 | BF16 | Apache 2.0 (según revisión fijada) | Hugging Face |

No se dispone de datos de otros modelos comparables en la información proporcionada, por lo que la comparativa se limita al modelo base BF16, con el que se han medido las diferencias de perplejidad y KL recogidas en la sección de benchmarks.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce pérdida de calidad medible: KL medio de 0,05724 y 88,17 % de acuerdo top-1 frente a BF16; la perplejidad en WikiText-2 pasa de 22,7 a 23,7 en H200.
- El archivo redondea únicamente los pesos. Si se habilitan activaciones de 4 bits, la perplejidad puede empeorar apreciablemente (25,8 y 12,5 en DGX Spark frente a 23,6 y 11,2).
- El formato NVFP4 requiere hardware NVIDIA con soporte FP4 y vLLM con el backend `modelopt_fp4`; no es portable a runtimes como llama.cpp u Ollama.
- La licencia Apache 2.0 proviene de la revisión upstream fijada (`3e6f986e50bc409f31168973183bf653b236174d`); cualquier cambio de licencia en el modelo base debe verificarse antes de uso comercial.
- No se documentan idiomas soportados, sesgos conocidos ni políticas de seguridad del modelo base.
- El recuento de parámetros de 1,8 B no está verificado por el autor de la ficha; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él más allá de las cifras publicadas (1,36 GB de pesos, 2,1 GB de caché de 32K).
- Riesgo de alucinación: no documentado; aplican las advertencias habituales de un modelo de 1,8 B de parámetros.
- El repositorio registra 926 descargas y 0 me gusta en el momento de la consulta, lo que indica un uso todavía limitado y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-NVFP4
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Revisión fijada del modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B/tree/3e6f986e50bc409f31168973183bf653b236174d
- Model card upstream: https://huggingface.co/tencent/Hy-MT3-1.8B/blob/3e6f986e50bc409f31168973183bf653b236174d/README.md
- Guía de ejecución en el Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/hy-mt3-1.8b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio de la herramienta de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-NVFP4/blob/main/BENCHMARKS.md
- Datos de precisión por tamaño: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-NVFP4/blob/main/accuracy-by-size.csv
