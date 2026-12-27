# Xylolabs/Qwen2.5-7B-Instruct-MLX-4bit

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-MLX-4bit es una cuantización en 4 bits del modelo Qwen2.5-7B-Instruct de Alibaba, empaquetada en formato MLX para su ejecución nativa en Apple Silicon. El modelo original es un transformer decoder-only de 7.000 millones de parámetros, orientado a generación de texto con instrucciones y conversación.

Esta versión emplea una cuantización mixta de 4, 6 y 8 bits con cuantización affine de grupo 64 y normalizaciones, escalas y sesgos en BF16, diseñada por Xylolabs para reducir el peso a 4,39 GB manteniendo una divergencia KL media de 0,036836 y una tasa de acuerdo top-1 del 91,01 % frente a la referencia BF16 sobre WikiText-2. El resultado cabe en equipos Mac con 16 GB de memoria unificada y permite contexto de 32K.

Es relevante porque permite ejecutar un modelo de 7B con capacidad conversacional en portátiles Apple sin GPU dedicada, con una pérdida de precisión documentada y verificable mediante métricas publicadas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5) |
| Parametros totales | 7B (modelo base; no disponible verificación de recuento) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 32K |
| Tipos de cuantizacion | 4-bit mixta (4/6/8-bit, affine group 64), norm, escalas y sesgos en BF16 |
| Idiomas soportados | No disponible en la información del repo (heredados del modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento de Qwen/Qwen2.5-7B-Instruct (revisión `a09a3545`), un transformer decoder-only de 7B parámetros. La cuantización usa MLX con precisión mixta: la mayoría de capas en 4 bits, con algunas en 6 y 8 bits, cuantización affine con grupo 64 y normalizaciones, escalas y sesgos en BF16. El repositorio ocupa 4,4 GB y el archivo resultante pesa 4,39 GB.

No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) ni innovaciones como decodificación especulativa o atención lineal. La evaluación publicada se limita a divergencia KL media y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa held-out.

## Capacidades

- Generación de texto y respuesta a instrucciones, heredadas de Qwen2.5-7B-Instruct.
- Conversación multi-turno.
- Razónamiento y generación de código, según las capacidades del modelo base (no verificadas en esta cuantización).
- Ejecución nativa en Apple Silicon mediante la librería MLX y mlx-lm.
- Compatible con el flujo de agentes de mlx-lm para pruebas rápidas.
- Contexto de hasta 32K tokens según la tabla de hardware del autor.
- Capacidades multilingües, de tool calling o de visión: no disponibles en la información del repo.

## Casos de uso

- Asistente local en MacBook Air o Mac mini con 16 GB: el modelo cabe con 4,39 GB de pesos y permite ejecutar un asistente conversacional sin conexión a la nube ni GPU dedicada.
- Prototipado de agentes de código en local: con mlx-lm se puede lanzar el modelo desde línea de comandos o integrarlo en scripts de desarrollo sin dependencias de CUDA.
- Generación de texto en aplicaciones de escritorio para macOS: el formato MLX permite inferencia nativa en Apple Silicon con contexto de 32K para documentos medianos.
- Análisis de documentos largos: los 32K tokens de ventana permiten resumir o extraer información de informes y transcripciones sin fragmentar el contexto.
- Documentación y pruebas de concepto en investigación: la métrica KL y el acuerdo top-1 permiten evaluar el impacto de la cuantización 4-bit frente a la versión 8-bit o BF16 antes de decidir el despliegue.
- Evaluación comparativa de cuantizaciones: el repositorio principal acompaña a una variante de 8 bits (8,09 GB) que sirve como término medio para entornos con más memoria.

## Benchmarks y rendimiento

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS (4/6/8-bit, affine g=64) | 4,39 GB | 0,036836 | 91,01 % | 0,023599 | 92,93 % |
| Xylolabs MLX 8-bit | 8,09 GB | 0,001391 | 97,76 % | 0,001103 | 98,23 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Pesos de 4,39 GB en formato MLX; la tabla del autor indica encaje en equipos Apple con 16 GB o más de memoria unificada.
- MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra con 16, 24, 36, 48, 64, 128 y 256 GB de memoria unificada, todos con contexto de 32K según el autor.
- No aplica a GPU NVIDIA ni AMD: MLX es específico de Apple Silicon.
- Despliegue mediante MLX y mlx-lm (comando `mlx_lm.generate`); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tamaño en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-MLX-4bit | 7B | 32K | 4,39 GB | Apache-2.0 | Hugging Face, 317 descargas |
| Xylolabs/Qwen2.5-7B-Instruct-MLX-8bit | 7B | 32K | 8,09 GB | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct (BF16) | 7B | 32K | No disponible | Apache-2.0 | Hugging Face |

Comparativa de rendimiento frente a otros modelos: no disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización 4-bit introduce una degradación medible: 91,01 % de acuerdo top-1 en WikiText-2 frente al 97,76 % de la versión 8-bit.
- Los sesgos del modelo base no se documentan en esta ficha; pueden persistir en la versión cuantizada.
- Riesgo de alucinación: no evaluado específicamente en esta cuantización.
- Idiomas soportados: no especificados en el repositorio; dependen del modelo base.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las obligaciones de atribución del modelo base.
- Exclusivo para Apple Silicon: no es ejecutable con MLX en CUDA ni en CPU x86.
- Las pruebas adversarias y la evaluación de tool calling, agentes y reasoning no se han publicado para esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Guía de ejecución: https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-mlx-4bit/
- Librería MLX-LM: https://github.com/ml-explore/mlx-lm
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
