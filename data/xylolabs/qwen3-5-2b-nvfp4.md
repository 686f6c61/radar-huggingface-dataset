# Xylolabs/Qwen3.5-2B-NVFP4

## Resumen

Xylolabs/Qwen3.5-2B-NVFP4 es una versión cuantizada en NVFP4 (4 bits) del modelo multimodal Qwen/Qwen3.5-2B, publicada por Xylolabs sobre una revisión concreta del modelo base (commit 15852e8c1636). La cuantización se ha realizado con ModelOpt mediante OBS/GPTQ en grupos de 16 pesos, manteniendo los pesos de visión y el proyector en precisión BF16. El resultado es un checkpoint de 2,57 GB en formato safetensors, con arquitectura compatible con transformers y con el pipeline image-text-to-text.

El modelo resuelve el problema de desplegar un modelo de 2B parámetros con capacidades de imagen y texto en GPUs NVIDIA con soporte de FP4 (Blackwell/Hopper con vLLM), reduciendo el tamaño de pesos respecto al BF16 a cambio de una pérdida de calidad medida y documentada. La model card reporta una divergencia KL media de 0,03165 frente a BF16 sobre ventanas de 512 tokens (80 de WikiText-2, 39 de chat y 40 held-out), con un 91,18% de acuerdo top-1.

Es relevante ahora porque permite servir el modelo con `vllm serve ... --quantization modelopt_fp4` en una sola GPU (la card cita NVIDIA H200 y NVIDIA DGX Spark), con una ventana de contexto configurada de 32768 tokens, y porque la tarjeta publica números reproducibles de perplejidad y KL en lugar de solo afirmar que la cuantización es "sin pérdida".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) del modelo base Qwen3.5-2B; cuantización NVFP4 con capas de visión y proyector en BF16 |
| Parametros totales | No disponible en la información proporcionada (el conteo de parámetros de Hugging Face figura sin verificar; el modelo base se denomina Qwen3.5-2B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32768 tokens (valor usado en el comando de ejemplo `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 W4A16 (4 bits de pesos, grupos de 16 pesos, OBS/GPTQ); el tag del repo indica 8-bit/modelopt; la card advierte que este fichero solo redondea los pesos y no incluye escalas de activación |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); tamaño de repo 2,6 GB, pesos 2,57 GB |

## Arquitectura y entrenamiento

Se trata de una cuantización póstrica del modelo base Qwen/Qwen3.5-2B, no de un modelo entrenado desde cero. La cuantización aplica NVFP4 (formato de 4 bits de NVIDIA) mediante ModelOpt con cuantización OBS/GPTQ en grupos de 16 pesos, dejando los pesos del encoder de visión y del proyector en BF16 para preservar la parte multimodal. El fichero suministrado redondea únicamente los pesos; no contiene escalas de activación, lo que lo hace apto para el camino W4A16 de vLLM (en la card se indica que, con activaciones también en 4 bits, la perplejidad en DGX Spark empeoraba de 20,1/25,1 a 21,5/27,3).

La evaluación de fidelidad se hace frente al modelo BF16 de referencia con las escalas de peso que aplica vLLM: KL media de 0,02650 en WikiText-2, 0,03332 en chat y 0,03512 en held-out, con 91,18% de acuerdo top-1 y 6/7 respuestas iguales al BF16. Por lo que respecta a los datos de entrenamiento del modelo base (tokens, composición del dataset, existencia de RLHF/DPO), no se detallan en la información proporcionada; la tarjeta remite a la model card de Qwen para esos datos. Tampoco se documentan innovaciones de decodificación (por ejemplo, decodificación especulativa) ni modos de razonamiento en el material disponible.

## Capacidades

- Generación de texto conversacional (`conversational`) sobre el checkpoint base Qwen3.5-2B.
- Procesamiento multimodal de entrada imagen-texto: el pipeline declarado es `image-text-to-text`, con pesos de visión y proyector conservados en BF16.
- Compatibilidad con el motor de inferencia vLLM (`endpoints_compatible`, cuantización `modelopt_fp4`).
- Inferencia con contexto configurable hasta 32768 tokens según el comando de referencia de la tarjeta.
- Capacidades de tool calling, agentes y razonamiento multi-paso del modelo base: no disponible en la información proporcionada.
- Cobertura multilingüe: no disponible.
- Modos especiales (thinking, audio, vídeo): no disponibles en la información proporcionada.

## Casos de uso

- Servicio de chat multimodal en producción: desplegando el checkpoint con vLLM y `--quantization modelopt_fp4 --max-model-len 32768`, se puede atender un endpoint de conversación con entrada de imagen y texto usando una sola GPU compatible con FP4, con una ventana de 32k tokens suficiente para historiales largos.
- Análisis documental con imágenes: descripción y extracción de información de capturas, facturas o informes escaneados, aprovechando que el encoder de visión permanece en BF16 y no sufre la cuantización a 4 bits.
- Asistente de accesibilidad: generación de descripciones textuales de imágenes y respuestas conversacionales sobre ellas en aplicaciones de escritorio o móvil con backend GPU de baja VRAM.
- Evaluación comparativa de cuantizaciones: el checkpoint sirve como referencia reproducible para medir KL y perplejidad frente a BF16 y frente a otras cuantizaciones (la tarjeta publica gráficas de KL y top-1 por tamaño de fichero y un CSV con números brutos).
- Prototipado de agentes sobre imágenes: integración en flujos con una sola llamada por paso usando la API de vLLM, donde el tamaño de 2,57 GB de pesos simplifica el despliegue en nodos periféricos.
- Investigación sobre cuantización NVFP4: análisis de la degradación introducida por cuantizar en grupos de 16 pesos en un modelo pequeño (~2B) con componentes multimodales, usando los conjuntos de evaluación publicados (80 ventanas de WikiText-2, 39 de chat, 40 held-out).
- Despliegue en dispositivos tanto de centro de datos (H200) como locales (DGX Spark): la tarjeta reporta la misma perplejidad en ambos entornos (20,1 WikiText-2 y 25,1 held-out), lo que permite réplicas de desarrollo y producción con resultados equivalentes.

## Benchmarks y rendimiento

Resultados publicados en la model card frente al modelo BF16 de referencia (ventanas de 512 tokens, escalas de peso aplicadas por vLLM):

| Metrica | NVFP4 (W4A16) | BF16 |
|---|---:|---:|
| Tamano de pesos | 2,57 GB | no disponible |
| WikiText-2 KL | 0,02650 | referencia (0) |
| Chat KL | 0,03332 | referencia (0) |
| Held-out KL | 0,03512 | referencia (0) |
| Media KL | 0,03165 | referencia (0) |
| Acuerdo top-1 | 91,18% | 100% |
| Respuestas correctas | 6/7 | 6/7 |
| Perplejidad WikiText-2 (H200) | 20,1 | 19,2 |
| Perplejidad held-out (H200) | 25,1 | 24,2 |
| Perplejidad WikiText-2 (DGX Spark) | 20,1 | 19,3 |
| Perplejidad held-out (DGX Spark) | 25,1 | 24,2 |

Nota de la tarjeta: el fichero solo redondea pesos; con activaciones también en 4 bits la perplejidad en DGX Spark subía a 21,5 (WikiText-2) y 27,3 (held-out) en lugar de 20,1 y 25,1. No se publican resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 2,57 GB; sumando el estado KV para 32768 tokens y el overhead de vLLM, el consumo real depende del batch y de la configuración, pero el checkpoint está pensado para ejecutarse en una única GPU. No se proporciona una cifra exacta de VRAM total.
- GPU recomendadas según la model card: NVIDIA H200 (vLLM 0.35.0, un solo dispositivo) y NVIDIA DGX Spark. El formato NVFP4 requiere GPUs con soporte de FP4/Blackwell o configuraciones compatibles del motor.
- GPU de consumo: no se indica compatibilidad con RTX 4090 u otras tarjetas sin soporte nativo de FP4; no disponible.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (opción documentada en la tarjeta) y transformers como librería declarada. No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no se publican cifras de tokens por segundo en la información proporcionada. Los datos de perplejidad son idénticos en H200 y DGX Spark (20,1 en WikiText-2, 25,1 en held-out), lo que indica que la degradación por cuantización no depende del dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-NVFP4 | 2B (base Qwen3.5-2B, no verificado) | 32768 | NVFP4 W4A16, 2,57 GB | Apache-2.0 | Cuantización póstrica con métricas KL y perplejidad publicadas |
| Qwen/Qwen3.5-2B (BF16 original) | 2B | no disponible | BF16 safetensors | Apache-2.0 | Referencia de calidad (perplejidad 19,2 / 24,2 en H200) |
| Otras cuantizaciones de Qwen3.5-2B | 2B | no disponible | Comparadas en `BENCHMARKS.md` y `accuracy-by-size.csv` | no disponible | La tarjeta incluye gráficas de KL y top-1 por tamaño |

No se han identificado en la información proporcionada otros modelos comparables de terceros con el mismo formato NVFP4 y estas métricas.

## Limitaciones y advertencias

- Riesgo de alucinación: inherente al modelo base; la cuantización agrava la pérdida de fidelidad (acuerdo top-1 del 91,18% respecto a BF16, no 100%).
- La cuantización se realizó en grupos de 16 pesos con OBS/GPTQ; los pesos de visión y el proyector permanecen en BF16, por lo que el comportamiento multimodal no está cubierto por las métricas de texto publicadas.
- El fichero no incluye escalas de activación; usar activaciones en 4 bits degrada notablemente la perplejidad (21,5/27,3 frente a 20,1/25,1 en DGX Spark según la tarjeta).
- La tarjeta advierte de que el 2026-12-22 se reemplazó `model.safetensors` (capas fusionadas comparten una única escala); descargas anteriores deben repetirse para obtener la versión actual.
- Compatibilidad limitada al soporte de FP4 en el hardware y en el motor de inferencia: la tarjeta cita vLLM 0.35.0 sobre NVIDIA H200, y otras configuraciones no están verificadas.
- Idiomas soportados y restricciones adicionales de la licencia del modelo base: no disponibles; la licencia apache-2.0 proviene de la revisión fijada del modelo upstream.
- El recuento de parámetros de Hugging Face está sin verificar; no se debe deducir el tamaño del modelo a partir de ese campo.
- No se documentan sesgos conocidos ni evaluación de seguridad en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- Model card upstream: https://huggingface.co/Qwen/Qwen3.5-2B/blob/15852e8c16360a2fea060d615a32b45270f8a8fc/README.md
- Guía de ejecución de Xylolabs: https://modelzoo.xylolabs.com/m/qwen3.5-2b-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio de herramientas Xylolabs (referenciado en los assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: https://huggingface.co/Xylolabs/Qwen3.5-2B-NVFP4/blob/main/BENCHMARKS.md
- Datos brutos de precisión por tamaño: https://huggingface.co/Xylolabs/Qwen3.5-2B-NVFP4/blob/main/accuracy-by-size.csv
