# thelogicalgate/ThinkingCap-Qwen4-35B-A3B-WSQ-Cal-T2

## Resumen

ThinkingCap-Qwen4-35B-A3B-WSQ-Cal-T2 es una cuantización calibrada del modelo multimodal ThinkingCap-Qwen4-35B-A3B de Bottlecap AI, publicada por el usuario thelogicalgate. Se trata de un empaquetado orientado específicamente a Apple Silicon que emplea el formato propietario WSQ-Cal (Weight-Sparsity Quantization con calibración de activaciones) para comprimir los bancos de expertos enrutados de una arquitectura MoE, manteniendo en alta precisión las capas sensibles del trunk denso.

El modelo base es una variante de Qwen4-35B-A3B con razonamiento abreviado (shorter-thinking), de arquitectura Mixture of Experts con capacidades de visión. La cuantización reduce los 120 bancos de expertos MoE a 3,15 bits calibrados, mientras que la atención densa, los expertos compartidos, el `lm_head` y la cabeza MTP de decodificación especulativa se conservan en 8 bits con grupo de 64. El encoder de visión se mantiene en BF16 completo.

La relevancia de esta ficha radica en que documenta un caso poco habitual: una cuantización de terceros que requiere un plugin binario cerrado (`wsq.dylib`) para poder decodificar los pesos, lo que introduce consideraciones de seguridad y portabilidad importantes para cualquier despliegue en producción. El paquete ocupa 31,5 GB en disco y declara un consumo de RAM activa de aproximadamente 19,5 GiB a 64K de contexto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer con encoder de visión (Qwen4-35B-A3B), decodificación especulativa vía MTP |
| Parámetros totales | no disponible (el recuento no está verificado; no debe inferirse del tamaño de pesos) |
| Parámetros activos | no disponible |
| Longitud de contexto | 64K (según las cifras de RAM activa declaradas) |
| Tipos de cuantización | WSQ-Cal-T2: expertos MoE a 3,15 bits calibrados; trunk denso 8-bit g64; visión BF16; tabla n-gram 4-bit g32; MTP 8-bit g64 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors + `ngram_table.bin` (formato WSQ propietario, requiere `wsq.dylib`) |

## Arquitectura y entrenamiento

El modelo base ThinkingCap-Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con 120 bancos de expertos enrutados, atención densa, capas GDN (Gated Delta Net, presumiblemente) y expertos compartidos, además de un encoder de visión Qwen3-VL en BF16. Incorpora una cabeza MTP (Multi-Token Prediction) nativa destinada a decodificación especulativa exacta. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base.

La innovación principal de esta publicación es el esquema de cuantización WSQ-Cal, que aplica calibración de activaciones específica del modelo para minimizar la divergencia KL respecto a la referencia de 8 bits. El autor reporta un KL medio de 0,07604 sobre 9.216 tokens retenidos (prosa, código y STEM) en 40 capas, con perplejidades de 8,911 en prosa, 2,162 en código y 3,325 en STEM. La tabla n-gram de 4 bits (12,8 GB) se mapea en CPU bajo demanda y no consume VRAM de GPU salvo que se active `--ple-gpu`.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento abreviado (variante "shorter-thinking" del modelo base).
- Generación de código, verificado por el autor con una prueba de generación de código Python a 172,3 tok/s.
- Capacidades matemáticas y STEM (perplejidad reportada de 3,325 en el conjunto de evaluación STEM).
- Visión multimodal: el encoder Qwen3-VL en BF16 permite tareas de image-text-to-text, incluyendo OCR (verificado con 0 errores según el autor).
- Recuperación en contexto largo (needle retrieval verificado a 64K).
- Salida JSON estricta (verificada por el autor).
- Decodificación especulativa nativa mediante cabeza MTP de 8 bits.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de código en local sobre Mac: el modelo puede generar código Python de forma interactiva a velocidades superiores a 170 tok/s en Apple Silicon, lo que lo hace adecuado para autocompletado y generación de funciones en entornos de desarrollo sin conexión a la nube.
- Procesamiento de documentos con OCR: gracias al encoder de visión BF16, puede extraer texto de imágenes y capturas, integrándose en flujos de digitalización de facturas o formularios en equipos Mac de sobremesa.
- Extracción estructurada de datos: la salida JSON estricta verificada permite usarlo como extractor de entidades en pipelines ETL, transformando texto libre en registros estructurados.
- Análisis de repositorios y documentación larga: con 64K de contexto y recuperación tipo needle verificada, puede resumir o responder preguntas sobre archivos extensos, manuales técnicos o hilos de discusión.
- Prototipado de asistentes conversacionales con razonamiento abreviado: la variante shorter-thinking reduce la latencia en comparación con modelos de razonamiento largo, lo que encaja en interfaces de chat interactivas donde el tiempo de respuesta es crítico.
- Investigación en cuantización extrema: sirve como banco de pruebas para estudiar el impacto de la compresión a 3,15 bits en expertos MoE sobre calidad de prosa, código y STEM, con métricas KL y perplejidad publicadas por el autor.
- Evaluación de decodificación especulativa en hardware de consumo: la cabeza MTP incluida permite medir aceleraciones de inferencia en Macs con memoria unificada, comparando throughput con y sin draft head.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| KL medio (40 capas retenidas, vs referencia 8-bit) | 0,07604 |
| Perplejidad en prosa | 8,911 (KL 0,1383) |
| Perplejidad en código | 2,162 (KL 0,0175) |
| Perplejidad en STEM | 3,325 (KL 0,0723) |
| Throughput en generación de código Python | 172,3 tok/s (MLX-Serve v26.12.4 + wsq.dylib v1.0.3) |
| Tokens de evaluación retenidos | 9.216 (prosa, código, STEM) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- RAM activa estimada: ~19,5 GiB a 64K de contexto para el LM, más 0,83 GiB adicionales si se activa el encoder de visión.
- La tabla n-gram de 4 bits (11,9 GiB) se mapea en CPU bajo demanda y no consume VRAM de GPU por defecto; con `--ple-gpu` sí ocuparía memoria de GPU.
- Hardware objetivo: Apple Silicon (M1 a M5 según el plugin `wsq.dylib v1.0.3`), con memoria unificada suficiente para alojar los ~19,5 GiB activos más el contexto.
- No está diseñado para GPUs NVIDIA (A100, H100, RTX 4090); el formato WSQ y el plugin son específicos de macOS arm64.
- Despliegue: exclusivamente mediante MLX-Serve (versiones v26.12.4 o v26.12.2) con el plugin `wsq.dylib v1.0.3` instalado.
- Latencia y throughput: 172,3 tok/s en generación de código según la verificación del autor; no se reportan cifras para otras cargas.
- El encoder de visión puede desactivarse con `--no-vision` en equipos con memoria ajustada.

## Comparativa con modelos similares

| Modelo | MoE Precision | Effective Trunk | Disco | RAM activa @ 64K | KL retenido |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-WSQ-Cal-T2 (este) | 3,15-bit | 4,05 bpw | 31,5 GB | ~19,5 GiB | 0,076 |
| ThinkingCap-Qwen4-35B-A3B-WSQ-Cal-T1 | 2,65-bit | 3,59 bpw | 29,5 GB | ~17,4–18,7 GiB | 0,118 |
| ThinkingCap-Qwen4-35B-A3B-WSQ-Cal-T0 | 2,15-bit | 3,13 bpw | 27,4 GB | ~15,4–15,5 GiB | 0,199 |
| ThinkingCap-Qwen4-35B-A3B-WSQ-T2 (sin calibración) | 3,15-bit | no disponible | no disponible | no disponible | no disponible |

Las tres variantes Cal comparten licencia Apache-2.0 y el mismo requisito de plugin. La comparación con modelos de otros formatos (GGUF, MLX estándar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Requiere un plugin binario cerrado (`wsq.dylib`) que no se compila desde código fuente; el propio autor advierte de que su instalación es bajo riesgo del usuario.
- El plugin se ejecuta en proceso con `mlx-serve` bajo los permisos del usuario; se recomienda verificar el SHA-256 publicado antes de habilitarlo.
- Dependencia estricta de versión: el plugin debe coincidir con la versión de MLX-Serve (v26.12.4 o v26.12.2) y con macOS arm64; no hay soporte para otras plataformas.
- El recuento de parámetros no está verificado y no debe inferirse del tamaño de los pesos.
- La cuantización a 3,15 bits en los expertos MoE introduce degradación medible: la perplejidad en prosa sube a 8,911 frente a la referencia de 8 bits, con KL de 0,1383 en ese dominio.
- No se dispone de información sobre sesgos, idiomas soportados ni comportamiento multilingüe del modelo base.
- Riesgo de alucinación: no evaluado en la información disponible; debe asumirse el comportamiento típico de un modelo de lenguaje de su clase.
- La licencia Apache-2.0 del paquete de cuantización no exime de verificar la licencia y condiciones del modelo base y de los datos de entrenamiento originales.
- El modelo base es una variante de terceros (Bottlecap AI) sobre Qwen4; la trazabilidad completa de datos y ajustes no está documentada en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thelogicalgate/ThinkingCap-Qwen4-35B-A3B-WSQ-Cal-T2
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Variante T1: https://huggingface.co/thelogicalgate/ThinkingCap-Qwen4-35B-A3B-WSQ-Cal-T1
- Variante T0: https://huggingface.co/thelogicalgate/ThinkingCap-Qwen4-35B-A3B-WSQ-Cal-T0
- Variante sin calibración (WSQ-T2): https://huggingface.co/thelogicalgate/ThinkingCap-Qwen4-35B-A3B-WSQ-T2
- Repositorio del plugin: https://github.com/thelogicalgate/wsq-mlx-serve
- Release v1.0.3 para MLX-Serve 26.12.4: https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.3-mlx-serve-26.12.4
- Release v1.0.3 para MLX-Serve 26.12.2: https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.3-mlx-serve-26.12.2
- Guía de instalación para agentes: https://github.com/thelogicalgate/wsq-mlx-serve/blob/main/AGENT_INSTALL.md
- MLX-Serve: https://github.com/ddalcu/mlx-serve
