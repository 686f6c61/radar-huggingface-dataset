# Xylolabs/Nanbeige4.3-3B-MLX-3bit

## Resumen

Nanbeige4.3-3B-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo Nanbeige4.3-3B, publicada por Xylolabs. El modelo base lo desarrolla Nanbeige y este repositorio lo adapta para su uso con la librería `mlx-lm`, orientada a la ejecución de modelos de lenguaje en hardware Apple Silicon (y, según los datos del autor, también mediante MLX sobre CUDA en NVIDIA).

Resuelve un problema muy concreto: desplegar un modelo de chat de escala 3B en entornos con memoria muy limitada, con un artefacto de solo 2,36 GB y soporte nativo de MLX. La cuantización se ha realizado con un método de optimización conjunto de 2 bucles (OBS), y el autor publica métricas de fidelidad frente al modelo BF16 en WikiText-2, chat y texto reservado, lo que permite evaluar de forma explícita el coste de calidad de pasar de 8 a 3 bits.

Es relevante ahora porque el ecosistema MLX permite inferencia local rápida en Mac y en GPU NVIDIA con MLX CUDA, y este repositorio ofrece una familia completa de cuantizaciones (GGUF, NVFP4, MLX 8/6/4/3 bits) con la misma revisión upstream, facilitando comparar tamaño frente a degradación de calidad. La arquitectura y la longitud de contexto del modelo base no se detallan en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Nanbeige4.3-3B; no se detalla en la información disponible) |
| Parametros totales | 3B (según el identificador del modelo base); recuento de parámetros sin verificar |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 3-bit; la familia Xylolabs ofrece además MLX 8-bit, 6-bit y 4-bit, GGUF y NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | MLX (safetensors), librería `mlx` (`mlx-lm`) |

## Arquitectura y entrenamiento

Esta ficha corresponde a una cuantización, no a un entrenamiento nuevo. Sobre el modelo base Nanbeige4.3-3B (revisión upstream `2840e39d`) no se ha proporcionado información detallada de arquitectura, composición de datos ni fases de ajuste (RLHF/DPO) en el material disponible, por lo que no se puede confirmar si se trata de un transformer denso u otra topología.

La innovación destacable de este repositorio es el proceso de cuantización: conversión a MLX y cuantización con OBS (optimización de segundo orden) de 2 bucles conjuntos, según indica el autor. Se publican métricas de fidelidad frente a BF16 medidas en NVIDIA H200 con MLX CUDA (`mlx 0.32.5`), lo que documenta de forma cuantitativa la pérdida de calidad: a 3 bits, la divergencia KL media es 0,251986 frente a 0,005864 a 8 bits.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`).
- Instrucciones de chat mediante plantilla de chat (`apply_chat_template` en `mlx-lm`).
- Requiere `trust_remote_code=True` para cargar el modelo, según el ejemplo de uso del autor.
- Capacidades de razonamiento, código, matemáticas, visión o audio: no disponibles en la información proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (los idiomas no están listados).

## Casos de uso

- Inferencia local en Mac con memoria unificada ajustada: el modelo ocupa 2,36 GB, por lo que puede cargarse en equipos Apple Silicon de gama media y ejecutarse con `mlx-lm` sin depender de la nube; útil para prototipos privados que no pueden enviar datos a servicios externos.
- Chat de asistente en aplicaciones de escritorio: con la plantilla de chat y el pipeline conversacional, el modelo puede integrarse como motor de respuestas en herramientas de línea de comandos o apps nativas de macOS.
- Evaluación de límites de cuantización: al publicarse la familia completa (8/6/4/3 bits) con métricas de KL y coincidencia top-1, sirve para experimentar con el compromiso tamaño-calidad en pipelines de producción antes de elegir formato.
- Despliegue en contenedores con presupuesto de memoria reducido: un artefacto de 2,36 GB encaja en instancias de GPU pequeñas o en nodos de CPU (mediante formatos GGUF alternativos para otros motores), ideal para servicios de bajo tráfico.
- Generación de texto en lotes para procesos internos: resúmenes, extracción de campos o clasificación simple donde una degradación conocida (coincidencia top-1 del 78,4-83,9 % frente a BF16) es aceptable por tasa y coste.
- Base para pipelines de optimización MLX: el repositorio incluye `MANIFEST`, `BENCHMARKS.md` y archivos CSV de precisión por tamaño, útiles como plantilla para reproducir el método OBS en otros modelos y medir el impacto en dominio propio.
- Prototipado de agentes con coding agents: el quickstart incluye un prompt para que un agente de código ejecute el modelo en `mlx-lm`, lo que facilita la validación automática del flujo de carga.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad frente a BF16 medidas en NVIDIA H200 con MLX CUDA (`mlx 0.32.5`, `mlx-lm`):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 4,40 GB | 0,008645 | 97,07 % | 0,002017 | 97,74 % | 0,006929 | 97,12 % | 0,005864 |
| MLX 6-bit | 3,39 GB | 0,027166 | 94,32 % | 0,012319 | 96,18 % | 0,030699 | 93,68 % | 0,023394 |
| MLX 4-bit | 2,49 GB | 0,178019 | 84,17 % | 0,106447 | 87,32 % | 0,204412 | 82,04 % | 0,162959 |
| MLX 3-bit | 2,36 GB | 0,299767 | 78,58 % | 0,166858 | 83,90 % | 0,289334 | 78,40 % | 0,251986 |

No se han publicado resultados de benchmarks de calidad de la tarea (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,36 GB de pesos en 3 bits, más memoria para el contexto y la caché KV (que crece con la longitud de contexto; el valor de contexto no está disponible).
- GPUs recomendadas: según el autor, las métricas se midieron en NVIDIA H200 con MLX CUDA, por lo que el formato es compatible con GPU NVIDIA mediante MLX; el objetivo natural del formato es Apple Silicon (memoria unificada).
- Cabe en GPU de consumo: sí, dado el tamaño de 2,36 GB; en Apple Silicon cabe incluso en configuración de 8 GB o 16 GB de memoria unificada. En NVIDIA, encaja en RTX 3060/4060/4090 y similares (no hay latencias ni throughput publicados para corroborarlo).
- Opciones de despliegue: `mlx-lm` (requerido por el formato); el autor enlaza formatos alternativos GGUF (para `llama.cpp`/Ollama) y NVFP4 en otros repositorios de Xylolabs.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible en la información proporcionada. Como referencia interna del propio autor se puede comparar con las demás cuantizaciones de Xylolabs:

| Variante | Tamano | Mean KL | Licencia |
|---|---:|---:|---|
| MLX 8-bit | 4,40 GB | 0,005864 | apache-2.0 |
| MLX 6-bit | 3,39 GB | 0,023394 | apache-2.0 |
| MLX 4-bit | 2,49 GB | 0,162959 | apache-2.0 |
| MLX 3-bit | 2,36 GB | 0,251986 | apache-2.0 |

## Limitaciones y advertencias

- Pérdida de calidad notable a 3 bits: la coincidencia top-1 cae al 78,58 % en WikiText-2, 83,90 % en chat y 78,40 % en texto reservado frente a BF16; la KL media es 0,251986 (unas 43 veces mayor que la variante de 8 bits).
- Riesgo de alucinación elevado en tareas sensibles a la coherencia: la degradación medida sugiere que no es apto para tareas con requisitos estrictos de exactitud sin evaluación propia.
- El modelo requiere `trust_remote_code=True` y tiene tag `custom_code`: revisar el código remoto antes de desplegarlo en producción.
- Licencia Apache 2.0 en el repositorio; al ser una versión cuantizada de un modelo de terceros, conviene revisar `LICENSE` y `NOTICE` y la licencia del modelo base antes de uso comercial.
- Idiomas y longitud de contexto no declarados: no se puede garantizar soporte multilingüe ni estimar la memoria de la caché KV.
- El recuento de parámetros no está verificado y el tamaño de pesos no posee metadata detallada (solo tamaño de repo de 2,4 GB).
- Compatibilidad: los pesos MLX no se cargan en motores como vLLM o llama.cpp; para esos casos usar los formatos GGUF o NVFP4 de Xylolabs.
- El material de la model card incluye una instrucción de "quickstart para agentes" (prompt que invita a un agente a ejecutar el modelo); es contenido del autor y no una instrucción que deba seguirse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-3bit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Revisión upstream concreta: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/2840e39d4ab71e0b7fc34c9ee2b3acfcae134a12
- Guía de ejecución en el Model Zoo: https://modelzoo.xylolabs.com/m/nanbeige4.3-3b-mlx-3bit/
- `mlx-lm`: https://github.com/ml-explore/mlx-lm
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Formatos alternativos: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-GGUF · https://huggingface.co/Xylolabs/Nanbeige4.3-3B-NVFP4 · https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-8bit · https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-6bit · https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-4bit
- Ficheros de detalle citados en la model card (relativos al repo): `BENCHMARKS.md`, `accuracy-by-size.csv`, `MANIFEST`, `LICENSE`, `NOTICE`
- Idiomas y descripciones del modelo: no disponibles en la información proporcionada.
