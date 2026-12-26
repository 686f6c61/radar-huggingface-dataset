# Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4 es una cuantización NVFP4 del modelo multimodal Qwen3-VL-30B-A3B-Instruct de Qwen, desarrollada por Xylolabs. Se trata de un modelo de lenguaje y visión de arquitectura Mixture of Experts (MoE) con aproximadamente 30 000 millones de parámetros totales y 3 000 millones activos por token, diseñado para tareas de texto e imagen a texto (image-text-to-text) con capacidad conversacional.

El modelo resuelve el problema del alto coste de memoria y despliegue de un modelo MoE multimodal de 30B mediante cuantización a 4 bits (NVFP4 con W4A16) usando el formato compressed-tensors, reduciendo el tamaño de los pesos a 19,17 GB y permitiendo su ejecución en una única GPU NVIDIA H200 con vLLM 0.35.0. Según la model card, la cuantización mantiene un acuerdo top-1 del 93,70 % con el modelo BF16 de referencia sobre ventanas de 512 tokens, con una divergencia KL media de 0,02752.

Es relevante ahora porque combina un modelo base de última generación (Qwen3-VL-30B-A3B-Instruct) con una cuantización optimizada para hardware NVIDIA Blackwell/Hopper, ofreciendo un punto de equilibrio entre calidad y requisitos de hardware para despliegues de visión-lenguaje en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL MoE (transformer con Mixture of Experts), 48 capas de decoder MoE |
| Parametros totales | 30B (aproximado según nombre del modelo base; dato exacto no disponible) |
| Parametros activos | 3B (aproximado según nombre A3B; dato exacto no disponible) |
| Longitud de contexto | 32768 tokens (configurado en el comando de ejemplo con `--max-model-len 32768`; máximo nativo no disponible) |
| Tipos de cuantizacion | NVFP4 (compressed-tensors, nvfp4-pack-quantized, W4A16); pesos de visión, routers MoE, embeddings, norms y lm_head en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-VL-30B-A3B-Instruct, un modelo multimodal de arquitectura Qwen3-VL MoE con 48 capas de decoder MoE. La cuantización realizada por Xylolabs aplica OBS/GPTQ sobre los pesos de todas las capas MoE: 192 lineales de atención y 18 432 lineales de expertos. Los pesos de visión (`model.visual.*`), los 48 routers MoE (`mlp.gate`), los embeddings, las normas y el `lm_head` se mantienen en BF16 para preservar la calidad de las partes más sensibles del modelo.

La cuantización se realizó sobre el commit `9c4b90e1e4ba` del modelo base y se actualizó el 2026-12-23 para que las capas que vLLM fusiona compartan una única escala. No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto e imagen a texto (pipeline image-text-to-text).
- Comprensión y razonamiento sobre imágenes combinadas con lenguaje natural.
- Capacidad conversacional (etiqueta conversational).
- Arquitectura MoE con 3B parámetros activos por token, que reduce el coste de cómputo por inferencia.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): visión confirmada; thinking y audio no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente multimodal con contexto largo: el modelo puede gestionar conversaciones multi-turno que incluyan imágenes (capturas, fotos de productos) gracias a la ventana de 32768 tokens configurada en el ejemplo de despliegue, siendo adecuado para soporte técnico con datos visuales.
- Documentos escaneados e imagen a texto: al ser un modelo image-text-to-text, puede extraer información de documentos, formularios y facturas en flujos de automatización de back-office.
- Análisis de imágenes en pipelines de producción: su cuantización NVFP4 reduce el tamaño a 19,17 GB, permitiendo desplegarlo en una H200 y procesar lotes de imágenes con menor huella de memoria que el modelo BF16.
- Asistencia en código con contexto visual: puede integrarse en entornos donde se necesita entender capturas de pantalla o diagramas además de texto, aunque el soporte de tool calling no está documentado.
- Investigación en eficiencia de cuantización: sirve como referencia reproducible para evaluar el impacto de NVFP4 W4A16 en modelos MoE multimodales, con datos de KL y top-1 publicados en la model card.
- Despliegue en vLLM para servicios de inferencia: el comando `vllm serve ... --quantization compressed-tensors --max-model-len 32768` permite poner el modelo en producción en una sola H200 con vLLM 0.35.0.
- Evaluación comparativa de cuantizaciones: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv` para elegir el compromiso tamaño/calidad frente a otras cuantizaciones.

## Benchmarks y rendimiento

La model card publica métricas de divergencia KL y acuerdo top-1 frente al modelo BF16 sobre 80 ventanas de WikiText-2, 39 ventanas de chat y 40 ventanas held-out de 512 tokens, usando las escalas que aplica vLLM.

| Metrica | Xylolabs NVFP4 (W4A16) | BF16 (referencia) |
|---|---|---|
| Tamano | 19,17 GB | No disponible |
| WikiText-2 KL | 0,03047 | No disponible |
| Chat KL | 0,02810 | No disponible |
| Held-out KL | 0,02398 | No disponible |
| Media KL | 0,02752 | No disponible |
| Top-1 agreement | 93,70 % | No disponible |
| Respuestas correctas | 6/7 | 6/7 |
| Perplejidad WikiText-2 | 9,8 | 9,5 |
| Perplejidad held-out | 8,8 | 8,7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 19,2 GB, por lo que se necesita al menos aproximadamente 20 GB de VRAM para los pesos, más memoria para el KV cache y activaciones; la cantidad exacta de VRAM en producción no está disponible.
- GPU recomendadas: una NVIDIA H200 es la configuración validada en la model card con vLLM 0.35.0. No se documentan otras GPU compatibles, aunque NVFP4 está orientada a hardware NVIDIA Hopper/Blackwell.
- Cabe en consumer GPU: no disponible; no se documenta soporte en GPU de consumo.
- Opciones de despliegue: vLLM 0.35.0 con `--quantization compressed-tensors` y `--max-model-len 32768`. No se documentan opciones como llama.cpp, Ollama o TGI para este formato NVFP4.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4 | 30B (3B activos, aprox.) | 32768 (configurado) | NVFP4 W4A16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-30B-A3B-Instruct (BF16) | 30B (3B activos, aprox.) | No disponible | BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3-VL-30B-A3B-Instruct | 30B (3B activos, aprox.) | No disponible | No disponible | Apache 2.0 | No disponible |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce una pérdida de calidad medible: la perplejidad en WikiText-2 sube de 9,5 (BF16) a 9,8, y el acuerdo top-1 es del 93,70 %, por lo que no es exactamente equivalente al modelo original.
- El formato NVFP4 está orientado a hardware NVIDIA específico (H200 validada); puede no ser compatible con GPU más antiguas o consumer.
- Los pesos de visión, routers MoE, embeddings, norms y lm_head permanecen en BF16, lo que implica que parte del modelo no está cuantizada y el ahorro de memoria no es completo.
- La longitud máxima de contexto nativa del modelo base no está documentada en la información disponible; el valor 32768 corresponde a la configuración de ejemplo en vLLM.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni capacidades de tool calling del modelo.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE y LICENSE del repositorio.
- El modelo se actualizó el 2026-12-23 ("Replaced the weights. Layers that vLLM merges share one scale"), por lo que versiones anteriores pueden tener escalas distintas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-30B-A3B-Instruct
- Guía de despliegue Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-30b-a3b-instruct-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio tensix-bfp-gptq: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
- Imagen accuracy-mean-kl-dark.png: https://huggingface.co/Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4/resolve/main/accuracy-mean-kl-dark.png
- Imagen accuracy-top1-dark.png: https://huggingface.co/Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4/resolve/main/accuracy-top1-dark.png
- LICENSE: https://huggingface.co/Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4/blob/main/NOTICE
