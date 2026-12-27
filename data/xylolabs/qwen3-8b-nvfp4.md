# Xylolabs/Qwen3-8B-NVFP4

## Resumen

Qwen3-8B-NVFP4 es una versión cuantizada en NVFP4 (formato de 4 bits nativo de NVIDIA) del modelo Qwen3-8B, publicada por Xylolabs. Se trata de un checkpoint derivado del modelo denso Qwen3 de 8.000 millones de parámetros, convertido a FP4 mediante cuantización de solo pesos (OBS/GPTQ) en grupos de 16 pesos, con escalas FP4 globales compartidas entre proyecciones fusionadas por vLLM. El objetivo es reducir el espacio de pesos a unos 6,40 GB para inferencia en hardware NVIDIA Blackwell (DGX Spark, H200) manteniendo una divergencia KL media de 0,030 respecto a BF16 y un 93,73 % de acuerdo top-1.

El modelo conserva la arquitectura, el contexto y las capacidades conversacionales del Qwen3-8B original, incluidas ventanas de hasta 32.768 tokens en el ejemplo de despliegue con vLLM. Está orientado a desarrolladores que quieren servir un modelo de 8B con la mínima huella de memoria posible en GPUs Blackwell, con soporte para vLLM (`--quantization modelopt_fp4`) y text-generation-inference. La relevancia actual radica en que NVFP4 es un formato emergente para cuantización de 4 bits con escalas por bloque, y este checkpoint demuestra que un modelo de 8B puede servirse en un único dispositivo con pérdida de precisión marginal frente a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-8B), cuantizada a NVFP4 con ModelOpt |
| Parametros totales | 8B (modelo base Qwen3-8B; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens en el ejemplo de despliegue con vLLM (`--max-model-len 32768`); contexto nativo de Qwen3-8B no especificado en la card |
| Tipos de cuantizacion | NVFP4: W4A16 (solo pesos) y W4A4 (pesos y activaciones); grupos de 16 pesos; escalas FP4 globales compartidas |
| Idiomas soportados | No disponible en la card (heredado del Qwen3-8B original) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (library: transformers; también compatible con vLLM y text-generation-inference) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización post-entrenamiento (PTQ) de Qwen/Qwen3-8B en la revisión `b968826d9c46`. La conversión se realizó con ModelOpt de NVIDIA aplicando OBS/GPTQ sobre grupos de 16 pesos, generando pesos FP4 con escalas FP4 por bloque. Las proyecciones que vLLM fusiona comparten sus escalas FP4 globales, lo que reduce el overhead de metadatos. Se ofrecen dos variantes documentadas: W4A16 (solo pesos cuantizados, activaciones en BF16/FP16) y W4A4 (pesos y activaciones en FP4), ambas con un tamaño de 6,40 GB.

No se ha publicado información sobre el entrenamiento del modelo base Qwen3-8B (número de tokens, composición del dataset o fases de RLHF/DPO) en la documentación de este checkpoint. La card enlaza a la model card original de Qwen3-8B para esos detalles. Tampoco se describe ningún proceso de destilación o recuperación de precisión posterior a la cuantización.

## Capacidades

- Generación de texto conversacional en formato chat (pipeline tag `text-generation`, tag `conversational`).
- Capacidades de razonamiento y matemáticas heredadas de Qwen3-8B (no cuantificadas en la card).
- Generación de código y soporte de tool calling heredados de Qwen3-8B.
- Modo de razonamiento con etiquetas think (propio de la familia Qwen3; la card de este checkpoint no lo detalla explícitamente).
- Capacidades multilingües: no disponibles en la card; deben consultarse en la model card de Qwen3-8B.
- Compatibilidad con text-generation-inference y endpoints compatibles (`endpoints_compatible`).
- Cuantización selectiva W4A16 (mayor precisión) o W4A4 (mayor ahorro de cómputo).

## Casos de uso

- Despliegue de un modelo de 8B en una única GPU Blackwell: el checkpoint ocupa 6,40 GB, lo que permite servirlo en un DGX Spark o en una H200 con reserva de memoria amplia. Es adecuado para prototipos y aplicaciones donde la huella de memoria es crítica.
- Servicio de chat multi-turno con contexto largo: con `--max-model-len 32768` en vLLM, el modelo puede gestionar conversaciones extensas y documentos largos en una sola ventana, útil para asistentes conversacionales.
- Inferencia con ahorro de cómputo en la variante W4A4: las activaciones en FP4 reducen el coste de las operaciones de matriz en hardware Blackwell, lo que resulta relevante para escenarios con alta concurrencia y presupuesto energético limitado.
- Integración en pipelines con vLLM: el comando `vllm serve Xylolabs/Qwen3-8B-NVFP4 --quantization modelopt_fp4` permite levantar un endpoint compatible con OpenAI en cuestión de minutos, adecuado para pruebas A/B de cuantización frente a BF16.
- Evaluación de impacto de la cuantización: investigadores pueden comparar W4A16 y W4A4 frente a BF16 usando las métricas de KL y acuerdo top-1 publicadas, replicando el protocolo con WikiText-2 y bloques de chat.
- Generación de código en entornos con GPU única: el modelo base Qwen3-8B soporta generación de código; para un asistente de código autoalojado en una tarjeta Blackwell o H200, este checkpoint ofrece 6,4 GB de huella y despliegue con vLLM.
- Experimentación con text-generation-inference: el tag `text-generation-inference` indica compatibilidad con TGI para entornos que ya usan ese servidor en lugar de vLLM.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad frente a BF16 (divergencia KL y acuerdo top-1 sobre 80 bloques de WikiText-2, 40 de chat y 40 bloques de retención de 512 tokens):

| Variante | Tamaño | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 6,40 GB | 0,02869 | 0,02914 | 0,03302 | 0,03028 | 93,73 % |
| Xylolabs NVFP4 (W4A4) | 6,40 GB | 0,07970 | 0,08170 | 0,08897 | 0,08345 | 89,36 % |

Perplejidad servida en vLLM:

| Configuración | Vía de cuantización | WikiText-2 perplejidad | Held-out perplejidad |
|---|---|---:|---:|
| Xylolabs NVFP4 en NVIDIA H200 | solo pesos | 14,7 | 11,8 |
| BF16 en NVIDIA H200 | - | 14,5 | 11,7 |
| Xylolabs NVFP4 en NVIDIA DGX Spark | pesos y activaciones | 15,0 | 12,0 |
| BF16 en NVIDIA DGX Spark | - | 14,5 | 11,7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) específicos de este checkpoint en la información disponible; deben consultarse los del Qwen3-8B original en la model card upstream.

## Requisitos de hardware

- VRAM estimada: 6,40 GB de pesos; con activaciones y caché KV, el ejemplo de vLLM usa `--max-model-len 32768` y `--gpu-memory-utilization 0.8`, lo que en un DGX Spark reserva memoria compartida con la CPU. En H200 o GPUs con memoria dedicada la utilización puede ajustarse al alza.
- GPU recomendadas: NVIDIA Blackwell para NVFP4 nativo; el autor valida NVIDIA H200 y NVIDIA DGX Spark con vLLM 0.35.0rc1.dev499. No hay confirmación de soporte en GPU Ampere o Ada sin emulación de FP4.
- GPU de consumo: no disponible; el formato NVFP4 requiere hardware con soporte nativo o kernels específicos, no documentados para GPUs de consumo.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4`; text-generation-inference (tag `text-generation-inference`); endpoints compatibles (`endpoints_compatible`). No se documenta soporte para llama.cpp, Ollama ni GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-NVFP4 | 8B (denso) | 32.768 en ejemplo vLLM | NVFP4 W4A16/W4A4 | Apache 2.0 | Hugging Face, 522 descargas |
| Qwen/Qwen3-8B (base) | 8B (denso) | No especificado en esta card | BF16 | Apache 2.0 (upstream) | Hugging Face, referencia del checkpoint |
| Otras cuantizaciones de Qwen3-8B (GGUF, AWQ, GPTQ) | 8B (denso) | Depende del servidor | FP4/INT4/INT8 | Según autor | No disponible en la información proporcionada |

La comparativa directa con alternativas cuantizadas del mismo modelo base (AWQ, GPTQ, GGUF) no está documentada en la card; solo se referencia BF16 como línea base.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: W4A16 tiene una KL media de 0,03028 y W4A4 de 0,08345, con acuerdo top-1 del 89,36 % en W4A4; en tareas sensibles a la precisión conviene validar la salida.
- Requiere hardware con soporte NVFP4 (Blackwell) o kernels compatibles en vLLM; no es un checkpoint portable a cualquier GPU.
- El contexto nativo de Qwen3-8B no está declarado en esta card; el valor de 32.768 procede del comando de ejemplo con vLLM y debe verificarse frente a la model card upstream.
- Idiomas soportados no documentados en este checkpoint; deben heredarse de Qwen3-8B.
- Riesgo de alucinación propio de un modelo de 8B; la cuantización puede aumentar la probabilidad de errores en razonamiento y matemáticas.
- La licencia Apache 2.0 proviene de la revisión fijada del modelo upstream; las notas incluidas atribuyen los créditos a Qwen y Xylolabs, pero deben revisarse antes de uso comercial.
- El recuento de parámetros no está verificado por el autor; el tamaño del repo (6,4 GB) no debe usarse para inferir la arquitectura exacta.
- No hay publicación de sesgos conocidos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-NVFP4
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3-8B
- Model card upstream (revisión fija): https://huggingface.co/Qwen/Qwen3-8B/blob/b968826d9c46dd6066d109eabc6255188de91218/README.md
- Guía de ejecución del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen3-8b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Números brutos de benchmarks: [BENCHMARKS.md](./BENCHMARKS.md) y [accuracy-by-size.csv](./accuracy-by-size.csv) (en la raíz del repositorio del modelo)
