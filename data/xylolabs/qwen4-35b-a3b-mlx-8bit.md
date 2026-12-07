# Xylolabs/Qwen4-35B-A3B-MLX-8bit

## Resumen

Qwen4-35B-A3B-MLX-8bit es una cuantización en 8 bits del modelo Qwen4-35B-A3B de Alibaba Qwen, realizada por Xylolabs y optimizada para ejecutarse en Apple Silicon mediante el framework MLX. Se trata de una conversión text-only: el codificador visual y el módulo MTP (multi-token prediction) del modelo original han sido omitidos, por lo que esta variante no procesa imágenes. El modelo base pertenece a la arquitectura Qwen4, que combina atención lineal con atención dispersa y emplea un diseño MoE (mixture of experts) con 35.000 millones de parámetros totales y 3.000 millones activos por token, lo que permite una inferencia eficiente en hardware local.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar un modelo de 35B en Macs de gama alta con memoria unificada de 128 GB o superior, manteniendo una fidelidad respecto al BF16 de referencia muy alta (KL de 0,0269 en WikiText-2 y 93,37% de top-1). El repositorio ocupa 59,4 GB y requiere `mlx >= 0.32.5` junto con una versión de `mlx-lm` que incluya soporte para Qwen4. La licencia Apache 2.0 facilita su uso comercial, aunque la omisión del encoder visual limita los casos de uso a texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención lineal + atención dispersa), arquitectura Qwen4 |
| Parametros totales | 55.518.000.128 (55,5B) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 1.000.000 tokens nativos en el modelo base; 128K en Mac Studio M5 Max (128 GB) y 256K en M5 Ultra (256 GB) |
| Tipos de cuantizacion | 8 bits (esta variante); el autor publica además 6, 4 y 3 bits |
| Idiomas soportados | No disponible (la model card del cuantizador no los detalla; el modelo base Qwen4 es multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería `mlx` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina atención lineal con atención dispersa, diseñada para reducir el coste de caché y acelerar la inferencia en secuencias largas, lo que permite una ventana de contexto nativa de 1.000.000 de tokens. Incorpora además n-gram embeddings, que mejoran la calidad sin incrementar el cómputo ni la memoria del acelerador. El diseño es MoE con 35B parámetros totales y 3B activos por token, lo que abarata la inferencia frente a un modelo denso del mismo tamaño. El modelo original fue post-entrenado (post-trained) e incluye un codificador visual y un módulo MTP que esta cuantización omite.

Sobre el proceso de cuantización: Xylolabs convirtió los pesos de texto a MLX y los cuantizó a 8 bits, midiendo la divergencia KL frente a la referencia BF16 en GPU completa. Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. La model card del cuantizador menciona que el modelo base se sirve también vía Qwen Cloud bajo el nombre `qwen4-35b-a3b`.

## Capacidades

- Generación de texto conversacional y de propósito general (pipeline `text-generation`).
- Razonamiento de múltiples pasos y capacidades agénticas de largo horizonte, según los highlights del modelo base Qwen4.
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales (según la model card del base).
- Soporte de tool calling / function calling: el modelo base se sirve en Qwen Cloud con herramientas integradas oficiales; la compatibilidad con Transformers, vLLM, SGLang y TokenSpeed se indica para el base.
- Capacidades multilingües heredadas del modelo base (no se detallan idiomas concretos en la información disponible).
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso en todos los niveles de esfuerzo (según el base).
- Esta variante concreta es text-only: no procesa visión ni audio.

## Casos de uso

- Asistencia de código en local sobre Mac: el modelo puede integrarse en editores o CLIs en un Mac Studio con 128 GB de memoria unificada, aprovechando sus 3B parámetros activos para mantener latencia baja en autocompletado y refactorización.
- Agentes de largo horizonte en estación de trabajo Apple: con contexto de 128K–256K según el hardware, se pueden encadenar tareas de varios pasos (investigación, extracción, generación de informes) sin recargar el contexto con frecuencia.
- Procesamiento de documentos extensos: la ventana nativa de 1M tokens del modelo base permite analizar contratos, expedientes o bases de código completas en una sola pasada, aunque en esta cuantización el contexto efectivo queda limitado por la memoria del equipo.
- Prototipado de aplicaciones conversacionales: al ser Apache 2.0 y ejecutable en MLX, sirve para validar productos de chat multi-turno sin coste de API ni envío de datos a terceros.
- Generación de código en pipelines internos: el soporte de tool calling del base permite orquestar llamadas a funciones (tests, linters, despliegues) en flujos de CI/CD ejecutados en infraestructura propia.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas KL y top-1 por tamaño, útil para investigadores que quieran medir el impacto de 3/4/6/8 bits en tareas de texto antes de fijar una configuración de producción.
- Desarrollo de asistentes de conocimiento interno: al ejecutarse offline en Apple Silicon, encaja en entornos con requisitos de confidencialidad donde no se permite salida a la nube.

## Benchmarks y rendimiento

Métricas de fidelidad de la cuantización frente a la referencia BF16, medidas en `mlx-lm` (WikiText-2 con 80 chunks, Chat con 40 chunks, y held-out coreano/código/prosa con 40 chunks):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 | 7-Q check |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX-8bit | 59,35 GB | 0,026875 | 93,37% | 0,012320 | 0,027814 | 94,05% | 7/7 |
| MLX-6bit | 46,17 GB | 0,029675 | 93,21% | 0,015203 | 0,033112 | 93,65% | 7/7 |
| MLX-4bit | 34,81 GB | 0,053613 | 90,36% | 0,031849 | 0,063852 | 91,72% | 6/7 |
| MLX-3bit | 27,76 GB | 0,116015 | 86,54% | 0,066542 | 0,156930 | 86,83% | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Memoria: el fichero de 8 bits ocupa 59,3 GB; requiere memoria unificada suficiente para pesos más caché KV.
- MacBook Pro / Mac mini (M4/M5 Max, 48 GB): no cabe.
- MacBook Pro / Mac Studio (M4/M5 Max, 64 GB): no cabe.
- Mac Studio M5 Max (128 GB): cabe con contexto de 128K.
- Mac Studio M5 Ultra (256 GB): cabe con contexto de 256K.
- GPU dedicadas (A100, H100, RTX 4090): no aplica a esta variante MLX; para esos entornos conviene usar los pesos originales en Transformers/vLLM.
- Despliegue: `mlx-lm` (requiere `mlx >= 0.32.5` y la PR #2140 de mlx-lm con soporte Qwen4). Otros runners (llama.cpp, Ollama, TGI, vLLM) no están indicados para esta cuantización MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen4-35B-A3B-MLX-8bit | 55,5B totales / 3B activos | 128K–256K efectivo en Apple Silicon (1M nativo en el base) | 8 bits MLX | Apache 2.0 | Hugging Face, 1.159 descargas |
| Xylolabs Qwen4-35B-A3B-MLX-6bit | 55,5B totales / 3B activos | Igual, menor huella | 6 bits MLX | Apache 2.0 | Hugging Face |
| Xylolabs Qwen4-35B-A3B-MLX-4bit | 55,5B totales / 3B activos | Igual, menor huella | 4 bits MLX | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 55,5B totales / 3B activos | 1M nativo | BF16 | Apache 2.0 | Hugging Face, Transformers, vLLM, SGLang, TokenSpeed |

No se dispone de datos de benchmarks de tareas para comparar rendimiento frente a alternativas de otros fabricantes.

## Limitaciones y advertencias

- Esta variante es text-only: se han omitido el codificador visual y el módulo MTP, por lo que no procesa imágenes ni aprovecha la predicción multi-token.
- El contexto efectivo depende de la memoria unificada del equipo: 128K en M5 Max y 256K en M5 Ultra, muy por debajo del 1M nativo del modelo base.
- No cabe en equipos Apple Silicon de 48 GB ni 64 GB; requiere 128 GB o más.
- Depende de una versión concreta de `mlx-lm` (PR #2140) y de `mlx >= 0.32.5`; la compatibilidad futura no está garantizada.
- La cuantización introduce degradación medible: KL de 0,0269 en WikiText-2 y 0,0123 en Chat frente a BF16; en 4 y 3 bits la degradación es notablemente mayor.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de sesgos en la información disponible.
- Idiomas soportados no detallados en la model card del cuantizador; conviene validar el comportamiento multilingüe antes de producción.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base Qwen4-35B-A3B por si hubiera condiciones adicionales.
- El repositorio tiene solo 1 like y 1.159 descargas, lo que indica una adopción todavía limitada y escasa validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud, modelo qwen4-35b-a3b: https://www.qwencloud.com/models/qwen4-35b-a3b
- PR de mlx-lm con soporte Qwen4: https://github.com/ml-explore/mlx-lm/pull/2140
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-8bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-8bit/blob/main/accuracy-by-size.csv
