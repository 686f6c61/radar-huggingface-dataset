# Xylolabs/Qwen3.5-27B-MLX-4bit

## Resumen

Xylolabs/Qwen3.5-27B-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo Qwen/Qwen3.5-27B (revisión `81a287ca`), publicada por Xylolabs para su ejecución en Apple Silicon mediante la librería `mlx-lm`. El modelo base es un modelo multimodal de tipo image-text-to-text de Qwen, con 27.000 millones de parámetros y licencia Apache 2.0. Esta variante reduce el tamaño del repositorio a 16,0 GB, lo que permite ejecutar un modelo de 27B en Mac con memoria unificada de 24 GB o superior.

La ficha cubre los datos disponibles en la model card y en los metadatos de Hugging Face. El autor publica métricas de fidelidad frente a la referencia BF16 (divergencia KL y coincidencia top-1 en WikiText-2, chat y prosa reservada), una tabla de requisitos de memoria unificada por configuración de Mac y referencias a cuantizaciones hermanas de 3, 6 y 8 bits. No se proporcionan datos sobre arquitectura interna, número de tokens de entrenamiento, benchmarks de tareas (MMLU, HumanEval, GSM8K) ni idiomas soportados; todo ello se marca como no disponible.

El interés práctico del modelo radica en que permite inferencia local de un modelo multimodal de 27B en hardware de consumo de Apple con una degradación medida y cuantificada (93,84 % de coincidencia top-1 en WikiText-2 frente a BF16), además de soportar decodificación especulativa MTP en `oMLX >= 0.8.6rc1`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen/Qwen3.5-27B, multimodal image-text-to-text; la model card no detalla la arquitectura interna) |
| Parametros totales | 27B (según el nombre del modelo base; el recuento de parámetros del repo figura como no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 32K según la tabla de hardware del autor (8K en configuraciones de 24 GB de memoria unificada) |
| Tipos de cuantizacion | 4 bits MLX (por debajo de 4,5 bpw según el autor); existen variantes hermanas de 3, 6 y 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), librería `mlx` |
| Tamano del repositorio | 16,0 GB |
| Modelo base | Qwen/Qwen3.5-27B (revisión `81a287ca`) |
| Biblioteca de inferencia | mlx-lm (y oMLX >= 0.8.6rc1 para decodificación especulativa MTP) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni los detalles del proceso de cuantización más allá de indicar que se trata de una cuantización MLX de 4 bits (por debajo de 4,5 bpw) de Qwen/Qwen3.5-27B. El pipeline declarado es image-text-to-text, lo que indica que el modelo base acepta entradas de imagen y texto y genera texto.

El autor evalúa la fidelidad de la cuantización frente a la referencia BF16 en tres conjuntos: WikiText-2, chat y prosa reservada (held-out), midiendo divergencia KL media y acuerdo top-1. Además, reporta una comprobación de respuestas ("Answer check") de 7/7. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni métodos de alineación (RLHF/DPO). Como innovación operativa, la card indica soporte de decodificación especulativa MTP en oMLX >= 0.8.6rc1 mediante el ajuste `mtp_enabled = true`.

## Capacidades

- Generación de texto conversacional en formato chat (pipeline conversational declarado en los tags).
- Entrada multimodal de imagen y texto (pipeline image-text-to-text).
- Ejecución local en Apple Silicon mediante MLX (`mlx_lm.generate`, `omlx serve`).
- Cuantización de 4 bits optimizada para configuraciones con memoria limitada (menos de 4,5 bpw).
- Decodificación especulativa MTP en oMLX >= 0.8.6rc1 (`mtp_enabled = true`).
- Compatibilidad con agentes de programación mediante un prompt de arranque documentado en la card.
- No se documentan en la información disponible capacidades de tool calling, function calling, razonamiento multi-paso, modo thinking, audio ni multilingüismo explícito.

## Casos de uso

- Inferencia local en MacBook Pro o Mac mini con 24 GB de memoria unificada: el modelo cabe con un contexto de 8K, lo que permite usar un modelo de 27B en un equipo de consumo sin GPU dedicada.
- Asistentes conversacionales en local con contexto medio: con 36 GB o más de memoria unificada el contexto sube a 32K, adecuado para conversaciones multi-turno con historial extenso.
- Análisis de documentos que combinan imagen y texto: el pipeline image-text-to-text permite procesar capturas, diagramas o páginas escaneadas junto con instrucciones en texto.
- Prototipado de aplicaciones de IA en Apple Silicon: la integración directa con `mlx-lm` y `oMLX` permite lanzar un servidor local con un solo comando (`omlx serve --model-dir ./models`).
- Evaluación comparativa de cuantizaciones: el autor publica métricas KL y top-1 frente a BF16 para las variantes de 3, 4, 6 y 8 bits, lo que facilita elegir el equilibrio entre memoria y fidelidad en un pipeline de evaluación.
- Flujos con agentes de programación: la card incluye un prompt para que un agente de código descargue y ejecute el modelo en mlx-lm, orientado a entornos de desarrollo asistido en macOS.
- Servicio de generación de texto de baja latencia en local: la decodificación especulativa MTP en oMLX >= 0.8.6rc1 puede reducir el coste por token en inferencia autoregresiva.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). Publica métricas de fidelidad de la cuantización frente a la referencia BF16:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit (este modelo) | 15,995 | 0,017967 | 93,84 % | 0,013345 | 95,18 % | 0,019931 | 94,05 % | 7/7 |
| Xylolabs MLX 8-bit | 29,080 | 0,002319 | 98,41 % | 0,000775 | 98,69 % | 0,000902 | 98,64 % | 7/7 |
| Xylolabs MLX 6-bit | 22,998 | 0,003230 | 97,97 % | 0,001296 | 98,42 % | 0,001827 | 98,24 % | 7/7 |
| Xylolabs MLX 3-bit | 11,990 | 0,072723 | 88,45 % | 0,059633 | 90,39 % | 0,089828 | 88,05 % | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El modelo está pensado para Apple Silicon con memoria unificada. Según la tabla del autor:
  - 24 GB (MacBook Pro / Mac mini): cabe con contexto de 8K.
  - 36 GB (MacBook Pro): cabe con contexto de 32K.
  - 48 GB (MacBook Pro / Mac mini): cabe con contexto de 32K.
  - 64 GB (MacBook Pro / Mac Studio): cabe con contexto de 32K.
  - 128 GB (Mac Studio): cabe con contexto de 32K.
  - 256 GB (Mac Studio Ultra): cabe con contexto de 32K.
- Tamaño en disco del repositorio: 16,0 GB. La cuantización de 4 bits ocupa 15,995 GB según la tabla de accuracy.
- No se documentan requisitos para GPU NVIDIA (A100, H100, RTX 4090) porque el formato es MLX, específico de Apple Silicon.
- Opciones de despliegue: `mlx_lm.generate`, `omlx serve` (oMLX >= 0.8.6rc1 para MTP) y descarga con `hf download`.
- Latencia y throughput: no disponibles en la información proporcionada.
- El autor recomienda esta variante de 4 bits para configuraciones con memoria limitada, y ofrece alternativas de 3, 6 y 8 bits para otros equilibrios de memoria y fidelidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano (GB) | Fidelidad top-1 (WikiText-2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-27B-MLX-4bit | 27B | 8K (24 GB) / 32K (36 GB+) | 15,995 | 93,84 % | Apache 2.0 | Hugging Face, mlx-lm |
| Xylolabs/Qwen3.5-27B-MLX-3bit | 27B | No disponible | 11,990 | 88,45 % | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.5-27B-MLX-6bit | 27B | No disponible | 22,998 | 97,97 % | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.5-27B-MLX-8bit | 27B | No disponible | 29,080 | 98,41 % | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de comparativas con modelos de otros proveedores ni con el modelo base BF16 en formato de tabla.

## Limitaciones y advertencias

- La cuantización de 4 bits introduce degradación medible frente a BF16: la coincidencia top-1 baja al 93,84 % en WikiText-2 y al 95,18 % en chat, con divergencia KL de 0,017967 y 0,013345 respectivamente. Para tareas sensibles a la precisión, el autor recomienda las variantes de 6 u 8 bits.
- El contexto útil en configuraciones de 24 GB de memoria unificada se limita a 8K; para 32K se requieren al menos 36 GB.
- No se documentan idiomas soportados ni sesgos conocidos, ni riesgos específicos de alucinación más allá de los inherentes al modelo base.
- El formato MLX es específico de Apple Silicon; no es directamente ejecutable con vLLM, TGI, llama.cpp o Ollama en su formato actual.
- No se han publicado benchmarks de tareas estándar (MMLU, HumanEval, GSM8K), por lo que no es posible validar el rendimiento en tareas concretas con los datos de la card.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base Qwen/Qwen3.5-27B y sus términos de uso asociados.
- El proveedor de la cuantización (Xylolabs) no es el desarrollador del modelo base; las garantías sobre calidad y soporte son del cuantizador, no de Qwen.
- No se documentan capacidades de tool calling ni multilingüismo; no deben asumirse en producción sin validación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Cuantización de 8 bits: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-8bit
- Cuantización de 6 bits: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-6bit
- Cuantización de 3 bits: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-3bit
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-27b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs (assets y herramientas): https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivo de benchmarks (relativo a la card): BENCHMARKS.md
