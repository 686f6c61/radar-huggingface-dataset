# Vikzziok/Qwen3.8-27B-EntroLUT

## Resumen

Qwen3.8-27B-EntroLUT es una compresión extrema del checkpoint Qwen/Qwen3.8-27B publicada por el usuario Vikzziok bajo el formato propietario `.elut`, que combina pesos ternarios congelados, bitstreams, tablas de búsqueda (LUT), escalas y residuales SVD INT8 de rango 32 para alcanzar 0,8355 bits efectivos por peso en las 400 capas lineales del transformer. El resultado son 2,366 GiB de pesos lineales frente a los 45,31 GiB en BF16 del modelo original, es decir, una reducción de 19,15 veces. La VRAM activa para servir el modelo en una NVIDIA L40S se sitúa en 6,12 GiB, lo que lo convierte en un ejercicio interesante de despliegue de un modelo de 27B en hardware de gama media.

El modelo no es una nueva versión de Qwen ni un fine-tune funcional: es un artefacto de cuantización sub-1-bit entrenado con solo 1,1 millones de tokens de destilación en formato sobre los factores U, V, escalas y RMSNorms 1D, manteniendo los pesos ternarios congelados. El propio autor advierte que la sintaxis y la aritmética simple funcionan, pero el razonamiento multi-paso está muy degradado (GSM8K 5 %, ARC-C 18 %), con una perplejidad en WikiText-2 de 23,2149 frente a 7,0243 del BF16 de referencia.

Su relevancia es fundamentalmente metodológica: demuestra que es posible comprimir un modelo de 27B a menos de 1 bit por peso con un pipeline reproducible (kernels CUDA, CLI y scripts de evaluación en el repositorio Sceeps/entrolut) y mantener velocidades de decodificación competitivas (69,73 tok/s sin especulación, 212,62 tok/s con MTP nativo k=4 y n-gram) en una GPU profesional de gama media. No obstante, la calidad del modelo resultante lo aleja de un uso en producción más allá de experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.8-27B) comprimido en formato `.elut` con pesos ternarios, LUT, escalas y residuales SVD INT8 rango 32 |
| Parametros totales | 27B (heredados del modelo base) |
| Parametros activos | no disponible (no se indica si el base es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Sub-1-bit (0,8355 BPW efectivos), pesos ternarios congelados, residuales SVD INT8 rango 32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.elut` (formato propietario), requiere el paquete `entrolut` |
| Tamano del repo | 3,3 GB |
| Tamano de pesos lineales | 2,366 GiB (frente a 45,31 GiB en BF16) |
| VRAM activa (L40S) | 6,12 GiB (5,96 GiB con pesos MTP en `.elut`) |
| Perplejidad WikiText-2 (32x512) | 23,2149 (BF16: 7,0243) |
| Tokens de destilacion | 1,1 M |

## Arquitectura y entrenamiento

El modelo parte de los pesos del Qwen3.8-27B y los reemplaza por una representación ternaria (probablemente {-1, 0, +1} con escalas por grupo) almacenada en un bitstream junto con tablas de búsqueda, offsets y escalas por capa. Para recuperar parte de la información perdida se añaden residuales de descomposición SVD en INT8 de rango 32, y se aplica una destilación en formato sobre los factores U, V, las escalas y las RMSNorms 1D durante 1,1 millones de tokens. Los pesos ternarios permanecen congelados durante este proceso; solo se ajustan los componentes auxiliares, lo que limita la recuperación de capacidad respecto a un entrenamiento QAT completo.

La innovación técnica principal no está en la arquitectura (que es la del transformer original de Qwen) sino en el pipeline de compresión y en los kernels CUDA del paquete `entrolut`, que permiten decodificar el formato `.elut` en GPU con velocidades notables. El autor reporta soporte de decodificación especulativa mediante MTP (multi-token prediction) nativo con k=4 y n-gram, lo que eleva el throughput de 69,73 tok/s a 212,62 tok/s en L40S. No se especifican detalles sobre la composición del dataset de destilación, el uso de RLHF/DPO ni la estrategia de calibración más allá del número de tokens.

## Capacidades

- Generación de texto con sintaxis correcta en el idioma del prompt, según el autor.
- Aritmética simple funcional (el autor menciona "simple arithmetic work").
- Razonamiento multi-paso muy limitado (GSM8K 5 %, ARC-C 18 %).
- Decodificación especulativa nativa con MTP k=4 y n-gram.
- Inferencia en GPU con kernels CUDA propios del paquete `entrolut`.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking.
- Capacidades multilingües no disponibles en la información proporcionada.

## Casos de uso

- Investigación en cuantización extrema: sirve como referencia reproducible para estudiar el límite práctico de compresión sub-1-bit en modelos de 27B, comparando perplejidad y benchmarks frente al BF16 original con los scripts del repositorio.
- Despliegue en hardware con VRAM limitada: con 6,12 GiB activos en L40S, permite experimentar con un modelo de 27B en GPUs de 8-12 GiB, algo inviable con el checkpoint BF16.
- Pruebas de pipelines de inferencia con kernels CUDA personalizados: útil para validar la integración de `entrolut` en entornos con vLLM u otros servidores, aunque requerirá adaptadores específicos.
- Generación de texto de baja exigencia cognitiva: completado de plantillas, normalización de texto o extracción de entidades simples donde la sintaxis correcta sea suficiente y el razonamiento no sea crítico.
- Benchmarking de decodificación especulativa: el soporte MTP k=4 y n-gram permite medir el impacto del speculative decoding en throughput real sobre una arquitectura de 27B comprimida.
- Docencia y divulgación: ejemplo tangible de compromiso entre tamaño, velocidad y calidad para explicar conceptos de cuantización, BPW y destilación en formato.
- Prototipado de asistentes conversacionales de un solo turno en entornos con restricciones de memoria, aceptando la degradación en tareas de razonamiento.

## Benchmarks y rendimiento

| Benchmark | Qwen3.8-27B-EntroLUT | Qwen3.8-27B BF16 |
|---|---|---|
| WikiText-2 PPL (32x512) | 23,2149 | 7,0243 |
| GSM8K | 5 % | no disponible |
| ARC-C | 18 % | no disponible |
| Decode speed L40S (B=1, sin especulación) | 69,73 tok/s | no disponible |
| Decode speed L40S (MTP k=4 + n-gram) | 212,62 tok/s | no disponible |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 6,12 GiB en L40S con pesos `.elut` (5,96 GiB si se cargan también los pesos MTP en `.elut`).
- GPU recomendadas: NVIDIA L40S (medida reportada por el autor); previsiblemente compatible con A100, H100 y RTX 4090/5090 siempre que los kernels CUDA de `entrolut` compilen para la arquitectura correspondiente.
- Cabe en GPU de consumo: sí, en principio cualquier GPU con 8 GiB o más de VRAM, aunque no se han publicado medidas en RTX 3060/4060/4090.
- Opciones de despliegue: paquete `entrolut` (instalación con `pip install -e .`, CLI `entrolut info`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 69,73 tok/s sin especulación y 212,62 tok/s con MTP k=4 + n-gram en L40S, batch 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / BPW | Licencia | Calidad reportada |
|---|---|---|---|---|---|
| Qwen3.8-27B-EntroLUT | 27B | no disponible | `.elut`, 0,8355 BPW | Apache 2.0 | PPL WikiText-2 23,21; GSM8K 5 % |
| Qwen3.8-27B (BF16) | 27B | no disponible | safetensors BF16 | Apache 2.0 | PPL WikiText-2 7,02 |
| Otros modelos sub-2-bit (p. ej. BitNet b1.58, GPTQ/AWQ 2-4 bit) | variable | variable | variable | variable | no disponible en la información proporcionada |

No se dispone de datos suficientes para comparar con alternativas de cuantización sub-1-bit publicadas, ya que la información proporcionada solo cubre el modelo base y este artefacto.

## Limitaciones y advertencias

- Calidad muy degradada: perplejidad en WikiText-2 de 23,21 frente a 7,02 del BF16, y GSM8K 5 % / ARC-C 18 %, lo que descarta su uso en tareas de razonamiento.
- Entrenamiento de destilación muy corto (1,1 M tokens) y pesos ternarios congelados: el margen de recuperación es limitado y el autor lo califica como "early sub-1-bit release".
- Formato propietario `.elut`: requiere el paquete `entrolut` y kernels CUDA específicos; no es compatible con ecosistemas estándar como transformers, vLLM, llama.cpp u Ollama sin trabajo adicional.
- Riesgo elevado de alucinación y errores factuales por la pérdida masiva de información en la compresión.
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado.
- Licencia Apache 2.0 heredada del modelo base, lo que permite uso comercial, pero la baja calidad hace desaconsejable su uso en producción.
- Sin garantías de soporte, mantenimiento ni actualizaciones por parte del autor.
- No se documentan sesgos específicos, pero al derivar de Qwen3.8-27B hereda los sesgos del modelo base sin mitigación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Vikzziok/Qwen3.8-27B-EntroLUT
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de código, kernels CUDA, CLI y scripts de evaluación: https://github.com/Sceeps/entrolut
