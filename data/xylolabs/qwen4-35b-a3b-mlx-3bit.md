# Xylolabs/Qwen4-35B-A3B-MLX-3bit

## Resumen

Xylolabs/Qwen4-35B-A3B-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo Qwen4-35B-A3B, un modelo de lenguaje causal de tipo Mixture-of-Experts (MoE) desarrollado por Qwen (Alibaba). La versión original emplea una arquitectura híbrida de atención lineal y atención dispersa junto con n-gram embeddings, orientada a inferencia eficiente en secuencias largas con una ventana de contexto nativa de 1.000.000 de tokens. Esta variante concreta es solo texto: omite el codificador de visión y el módulo MTP (multi-token prediction) del modelo base.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamaño en hardware Apple Silicon con memoria unificada moderada (desde 48 GB), reduciendo el peso del repositorio a 27,8 GB frente a los 59,35 GB de la versión MLX de 8 bits. La cuantización introduce una pérdida de precisión medible: la divergencia KL en WikiText-2 pasa de 0,026875 (8 bits) a 0,116015 (3 bits), con una tasa de acuerdo top-1 del 86,54 %.

El modelo está pensado para despliegue local y autoalojado en Mac, con soporte mediante `mlx-lm` (requiere `mlx >= 0.32.5` y la PR #2140 de mlx-lm para soporte de Qwen4). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE con atención híbrida (atención lineal + atención dispersa) y n-gram embeddings |
| Parametros totales | 35B (según nomenclatura del modelo base; recuento no verificado) |
| Parametros activos | 3B (según nomenclatura del modelo base; recuento no verificado) |
| Longitud de contexto | Hasta 1.000.000 de tokens en el modelo base; en esta cuantización MLX-3bit se documentan 32K (48-64 GB), 128K (128 GB) y 256K (256 GB) según memoria unificada |
| Tipos de cuantizacion | 3 bits (esta variante); la familia Xylolabs MLX ofrece también 4, 6 y 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería `mlx` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un modelo de lenguaje causal con arquitectura MoE que combina atención lineal y atención dispersa. Esta hibridación reduce el coste de caché y acelera la inferencia en secuencias largas, lo que permite una ventana nativa de 1.000.000 de tokens. Además incorpora n-gram embeddings, que mejoran la calidad del modelo sin coste adicional de cómputo ni memoria de acelerador. El modelo original incluye un codificador de visión y un módulo MTP, ambos eliminados en esta cuantización solo texto.

El modelo base ha pasado por preentrenamiento y postentrenamiento; la model card del modelo base menciona mejoras en eficiencia de tokens, con razonamiento más conciso y niveles de esfuerzo mejor separados, así como capacidades agénticas de largo horizonte. No se dispone de datos concretos sobre número de tokens de entrenamiento, composición del dataset ni si se empleó RLHF o DPO. La cuantización a 3 bits fue realizada por Xylolabs convirtiendo los pesos de texto a MLX y cuantizándolos; el proceso de cuantización concreto (BFP/GPTQ, según la referencia al repositorio `tensix-bfp-gptq`) no está detallado en la información disponible.

## Capacidades

- Generación de texto conversacional y de propósito general.
- Razonamiento y resolución de tareas de conocimiento (modelo de lenguaje causal postentrenado).
- Capacidades agénticas de largo horizonte, según las mejoras declaradas para la arquitectura Qwen4.
- Eficiencia de tokens: razonamiento más conciso y menos rondas de interacción por tarea.
- Soporte de contexto largo (hasta 1.000.000 de tokens en el modelo base; limitado por memoria en esta cuantización).
- Capacidades multilingües: no disponible (idiomas no especificados).
- Visión: no incluida en esta cuantización (codificador de visión omitido).
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo de pensamiento (etiquetas think): mencionado de forma genérica para Qwen4 en la model card del modelo base, sin detalle de niveles de esfuerzo para esta variante.

## Casos de uso

- Asistente local en Mac: ejecutar un MoE de 35B en un MacBook Pro o Mac Studio con 48-64 GB de memoria unificada usando `mlx-lm`, adecuado para desarrollo y pruebas sin depender de la nube.
- Procesamiento de documentos largos: con 32K-256K de contexto según hardware, el modelo puede resumir o analizar contratos, informes o bases de código extensas en una sola pasada.
- Generación y revisión de código en local: el modelo base está orientado a tareas de programación y entregables creativos (frontend, modelado 3D, desarrollo de juegos), por lo que puede usarse como asistente de código autoalojado.
- Prototipado de agentes: las mejoras agénticas de largo horizonte del modelo base permiten experimentar con flujos multi-paso en local antes de escalar a infraestructura mayor.
- Investigación y evaluación de cuantizaciones: esta variante sirve para medir el impacto de 3 bits frente a 4, 6 y 8 bits usando las métricas KL y top-1 publicadas.
- Despliegue con requisitos de privacidad: al ejecutarse íntegramente en hardware local con licencia Apache 2.0, es apto para entornos donde los datos no pueden salir de la máquina.
- Chat conversacional de bajo coste: la eficiencia de tokens del modelo base reduce el coste por tarea en interacciones multi-turno.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización frente a la referencia BF16 en `mlx-lm` (WikiText-2 con 80 chunks, Chat con 40 chunks y Held-out Korean/code/prose con 40 chunks):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 | 7-Q check |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX-8bit | 59.35 GB | 0.026875 | 93.37% | 0.012320 | 0.027814 | 94.05% | 7/7 |
| Xylolabs MLX-6bit | 46.17 GB | 0.029675 | 93.21% | 0.015203 | 0.033112 | 93.65% | 7/7 |
| Xylolabs MLX-4bit | 34.81 GB | 0.053613 | 90.36% | 0.031849 | 0.063852 | 91.72% | 6/7 |
| Xylolabs MLX-3bit | 27.76 GB | 0.116015 | 86.54% | 0.066542 | 0.156930 | 86.83% | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el fichero pesa 27,76 GB; con overhead de inferencia y caché KV se recomienda al menos 48 GB de memoria unificada.
- Hardware Apple Silicon recomendado (según la model card):
  - MacBook Pro / Mac mini (M4/M5 Max) con 48 GB: contexto de 32K.
  - MacBook Pro / Mac Studio (M4/M5 Max) con 64 GB: contexto de 32K.
  - Mac Studio M5 Max con 128 GB: contexto de 128K.
  - Mac Studio M5 Ultra con 256 GB: contexto de 256K.
- GPU consumer (NVIDIA): no aplica directamente, ya que el formato MLX está orientado a Apple Silicon; para GPUs NVIDIA habría que usar la versión original en formato Transformers/vLLM/SGLang.
- Opciones de despliegue: `mlx-lm` (requiere `mlx >= 0.32.5` y la PR #2140 con soporte de Qwen4). El modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen4-35B-A3B-MLX-3bit | 35B totales / 3B activos (no verificado) | 32K-256K segun memoria | MLX safetensors, 3 bits | Apache 2.0 | Solo texto; 27,76 GB; top-1 86,54% en WikiText-2 |
| Xylolabs/Qwen4-35B-A3B-MLX-4bit | 35B totales / 3B activos (no verificado) | No disponible | MLX safetensors, 4 bits | Apache 2.0 | 34,81 GB; top-1 90,36% en WikiText-2 |
| Xylolabs/Qwen4-35B-A3B-MLX-8bit | 35B totales / 3B activos (no verificado) | No disponible | MLX safetensors, 8 bits | Apache 2.0 | 59,35 GB; top-1 93,37% en WikiText-2 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (no verificado) | 1.000.000 tokens nativos | Transformers safetensors | Apache 2.0 | Incluye visión y MTP; compatible con vLLM, SGLang, TokenSpeed |

No se dispone de datos de comparación con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de precisión notable: la cuantización a 3 bits degrada la fidelidad respecto a BF16 (KL 0,116 en WikiText-2 frente a 0,027 en 8 bits; top-1 86,54 % frente a 93,37 %), lo que puede afectar tareas sensibles a la precisión.
- Sin visión: el codificador de visión y el módulo MTP han sido omitidos; no admite entrada de imágenes.
- Contexto efectivo limitado por hardware: aunque el modelo base soporta 1.000.000 de tokens, en esta cuantización el contexto práctico es de 32K en configuraciones de 48-64 GB.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de alucinación para esta variante.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Idiomas: no se especifican los idiomas soportados; la evaluación held-out incluye coreano, código y prosa, pero no hay lista oficial.
- Compatibilidad: requiere `mlx >= 0.32.5` y una versión de `mlx-lm` con la PR #2140; no es directamente ejecutable en vLLM o llama.cpp sin reconversión.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse los avisos de licencia y atribución correspondientes.
- Recuento de parámetros no verificado: el tamaño de 35B/3B proviene de la nomenclatura del modelo base, no de un recuento verificado de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de cuantización (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- PR de soporte Qwen4 en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Ficha del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-3bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-3bit/blob/main/accuracy-by-size.csv
