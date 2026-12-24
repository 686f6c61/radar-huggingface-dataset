# Xylolabs/MiniCPM5-2B-NVFP4

## Resumen

MiniCPM5-2B-NVFP4 es una versión cuantizada en NVFP4 (formato FP4 de NVIDIA) del modelo openbmb/MiniCPM5-2B, publicada por Xylolabs sobre una revisión fijada del repositorio original (commit 42433e90dad9). La cuantización emplea la herramienta ModelOpt con el algoritmo OBS/GPTQ en grupos de 16 pesos, y las proyecciones que vLLM fusiona comparten sus escalas globales FP4. El resultado es un checkpoint de 2,18 GB, aproximadamente la mitad del peso en precisión completa, pensado para servir con el backend `modelopt_fp4` de vLLM.

El objetivo del modelo es reducir el coste de memoria y de ancho de banda de un LLM conversacional de 2B de parámetros sin degradar demasiado la distribución de salida: los datos publicados del autor reportan una divergencia KL media de 0,04967 y una concordancia top-1 del 89,89 % frente a la referencia BF16, con perplejidades muy próximas (21,6 y 24,5 frente a 21,2 y 23,9). Es relevante porque permite ejecutar el modelo base en hardware NVIDIA Blackwell —el autor verificó el arranque en un NVIDIA DGX Spark— con una ventana de contexto configurada de hasta 32 768 tokens.

La ficha describe el checkpoint cuantizado; la arquitectura de red, los datos de entrenamiento y las capacidades funcionales heredan del modelo base openbmb/MiniCPM5-2B, para el que este repositorio no publica detalle adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atención causal (familia Llama según los tags); detalles exactos del modelo base no disponibles |
| Parametros totales | 2B (según el nombre del modelo base; recuento de parámetros del repo sin verificar) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 32 768 tokens (configuración de `--max-model-len` documentada); máximo del modelo base no disponible |
| Tipos de cuantizacion | NVFP4 W4A16 en grupos de 16 pesos (OBS/GPTQ, ModelOpt); el archivo redondea solo los pesos, con activaciones en precisión alta |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de la revisión fijada de openbmb/MiniCPM5-2B) |
| Formato de pesos | safetensors (2,18 GB), compatible con transformers y con vLLM `modelopt_fp4` |

## Arquitectura y entrenamiento

Se trata de un checkpoint cuantizado, no de un entrenamiento nuevo. El modelo subyacente es openbmb/MiniCPM5-2B, del que no se ofrece aquí información detallada sobre número de capas, cabezas de atención, composición del dataset, volumen de tokens ni si hubo fases de RLHF o DPO. Lo que sí documenta el autor de la cuantización es el procedimiento: cuantización NVFP4 (W4A16) con ModelOpt, calibración con OBS/GPTQ en bloques de 16 pesos, y escalas FP4 globales compartidas entre proyecciones que vLLM fusiona en tiempo de ejecución.

La precisión se evalúa en dos ejes. Frente a BF16, sobre 80 bloques de WikiText-2, 40 de chat y 40 reservados, de 512 tokens y midiendo las posiciones 256 a 510 de cada bloque: KL media de 0,04967 (0,03607 en WikiText-2, 0,05870 en chat, 0,05425 en reservado) y 89,89 % de concordancia top-1. La perplejidad del checkpoint NVFP4 con pesos redondeados solo fue de 21,6 (WikiText-2) y 24,5 (reservado), frente a 21,2 y 23,9 en BF16, tanto en H200 como en DGX Spark. El propio autor advierte que activar también las activaciones en 4 bits empeora la perplejidad a 23,4 y 27,4 en DGX Spark.

## Capacidades

- Generación de texto conversacional (tag `conversational` del modelo base).
- Modelado de contexto largo: ventana servida de 32 768 tokens en la configuración documentada.
- Generación de código, matemáticas y razonamiento: capacidades propias de la familia MiniCPM5-2B, sin evaluación específica publicada en esta ficha.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-turno: heredado del modelo base, sin detalles verificables en este repositorio.
- Capacidades multilingües: no disponible.
- Punto fuerte específico de esta variante: inferencia a 4 bits con precisión de activaciones completa y soporte de despliegue en vLLM con `--quantization modelopt_fp4`.

## Casos de uso

- Asistentes conversacionales en producción con presupuesto de VRAM ajustado: el checkpoint ocupa 2,18 GB y conserva el 89,89 % de concordancia top-1 con BF16, suficiente para diálogos de dominio acotado servidos con vLLM.
- Atención al cliente multi-turno con historial largo: la ventana configurada de 32 768 tokens permite arrastrar el historial completo de la sesión sin resúmenes agresivos, a un coste de memoria de una cuarta parte por token frente a un equivalente de 8 bits.
- Despliegue en NVIDIA DGX Spark y GPUs Blackwell de gama baja: el autor verificó el arranque en un DGX Spark con vLLM 0.35.0rc1.dev499, lo que convierte al checkpoint en una opción de servidor local dentro de la línea de memoria unificada de NVIDIA.
- Procesamiento por lotes de resúmenes, clasificación y extracción de datos: con 2B de parámetros y pesos de 4 bits, el coste por petición es bajo y el modelo cabe varias veces en una sola GPU de centro de datos para aumentar el throughput.
- Prototipado de pipelines RAG en una estación de trabajo: el formato safetensors más transformers, junto con el backend vLLM, evita depender de conversión manual a GGUF antes de validar calidad.
- Evaluación comparativa de cuantización: el repositorio publica `BENCHMARKS.md` y `accuracy-by-size.csv` con KL y top-1 por tamaño de fichero, útiles como referencia para decidir entre NVFP4 y otras precisiónes dentro del mismo modelo base.
- Inferencia en el borde o embebida en aplicaciones: el tamaño de 2,18 GB lo hace manejable en dispositivos NVIDIA con soporte de FP4, siempre que se instale vLLM con backend `modelopt_fp4`.

## Benchmarks y rendimiento

Métricas de fidelidad frente a BF16 (80 bloques de WikiText-2, 40 de chat y 40 reservados, 512 tokens, posiciones 256-510):

| Metrica | Xylolabs NVFP4 (W4A16) |
|---|---:|
| Tamano | 2,18 GB |
| WikiText-2 KL | 0,03607 |
| Chat KL | 0,05870 |
| Reservado KL | 0,05425 |
| KL media | 0,04967 |
| Concordancia top-1 | 89,89 % |

Perplejidad servida en vLLM:

| Configuracion | GPU | Redondeo | Perplejidad WikiText-2 | Perplejidad reservado |
|---|---|---:|---:|---:|
| NVFP4 (W4A16) | NVIDIA H200 | solo pesos | 21,6 | 24,5 |
| BF16 | NVIDIA H200 | - | 21,2 | 23,9 |
| NVFP4 (W4A16) | NVIDIA DGX Spark | solo pesos | 21,6 | 24,5 |
| BF16 | NVIDIA DGX Spark | - | 21,2 | 23,9 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 2,18 GB de pesos en NVFP4, más caché KV y activaciones; con 32 768 tokens de contexto el consumo adicional depende de la arquitectura del modelo base (no disponible).
- GPU recomendadas: NVIDIA Blackwell (DGX Spark verificado por el autor), NVIDIA H200 verificado en los benchmarks de perplejidad.
- Compatibilidad: requiere hardware con soporte de FP4 de NVIDIA y la versión de vLLM que incorpora `modelopt_fp4` (0.35.0rc1.dev499 en las pruebas del autor). No cabe en GPUs sin capacidad FP4.
- Cabe en GPU de consumo: no disponible; el formato NVFP4 no es estándar en tarjetas GeForce de generaciones anteriores, y no se documenta soporte en RTX 4090 ni similares.
- Opciones de despliegue: vLLM (`vllm serve Xylolabs/MiniCPM5-2B-NVFP4 --quantization modelopt_fp4 --max-model-len 32768`). No se documenta GGUF, llama.cpp ni Ollama, ni se publica conversión a esos formatos.
- Latencia y throughput: no disponible. Los benchmarks solo reportan perplejidad y KL, sin mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/MiniCPM5-2B-NVFP4 | 2B | 32 768 configurado | NVFP4 W4A16, safetensors, 2,18 GB | Apache 2.0 | Hugging Face, requiere vLLM `modelopt_fp4` |
| openbmb/MiniCPM5-2B | 2B | no disponible | BF16/FP16 (modelo base) | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de MiniCPM5-2B (8 bits, etc.) | 2B | según conversión | no disponible | según repositorio | no disponible en la información consultada |
| Modelos de 2B de la familia Llama (por ejemplo, 2B de Llama 3.x) | ~1B-3B | 8k-128k según versión | múltiples | licencia propia de cada modelo | Hugging Face |

La comparativa detallada frente a modelos de 2B de terceros no está respaldada por datos en la información proporcionada; antes de adoptar este checkpoint conviene contrastar la perplejidad del upstream en BF16 con el resto de modelos de su clase.

## Limitaciones y advertencias

- Es una cuantización: introduce una pérdida medible. La concordancia top-1 con BF16 es del 89,89 % y la KL media de 0,04967; en tareas sensibles a probabilidades (reranking, calibración, samples de baja temperatura) la diferencia puede ser apreciable.
- El autor advierte de que activar también las activaciones en 4 bits degrada la perplejidad (27,4 frente a 24,5 en el conjunto reservado en DGX Spark); no conviene alejarse de la configuración W4A16 validada.
- Dependencia fuerte del backend: el checkpoint está pensado para el camino `modelopt_fp4` de vLLM. Fuera de él la interoperabilidad no está garantizada, y no hay conversiones a GGUF ni soporte documentado en llama.cpp u Ollama.
- Licencia Apache 2.0 heredada de la revisión fijada de openbmb/MiniCPM5-2B; los avisos del repositorio atribuyen el modelo upstream y a Xylolabs. Verificar las obligaciones de notificación si se redistribuye.
- Idioma: el repositorio no declara idiomas soportados; no asumir rendimiento equivalente en castellano sin evaluar.
- Riesgo de alucinación: inherente a un modelo de 2B de parámetros; no se publican evaluaciones de veracidad o hallucination en la información disponible.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad; el modelo base y la cuantización no incluyen datos al respecto.
- Recuento de parámetros no verificado: no deben deducirse tamano de pesos ni requisitos de VRAM del campo de parámetros del repositorio.
- Actualización reciente (23 de diciembre de 2026) y pocas descargas (416) y likes (0): ecosistema de validación todavía reducido.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-2B-NVFP4
- Modelo base (revisión fijada): https://huggingface.co/openbmb/MiniCPM5-2B/tree/42433e90dad95123ab87729fd7011e7110629556
- Model card upstream: https://huggingface.co/openbmb/MiniCPM5-2B/blob/42433e90dad95123ab87729fd7011e7110629556/README.md
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/minicpm5-2b-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio del proyecto tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Datos brutos de benchmarks: https://huggingface.co/Xylolabs/MiniCPM5-2B-NVFP4/blob/main/BENCHMARKS.md y https://huggingface.co/Xylolabs/MiniCPM5-2B-NVFP4/blob/main/accuracy-by-size.csv
