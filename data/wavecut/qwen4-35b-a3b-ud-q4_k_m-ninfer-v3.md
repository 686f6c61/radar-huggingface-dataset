# WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer-v3

## Resumen

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, desarrollado por el equipo Qwen de Alibaba. Este artefacto concreto, publicado por el usuario WaveCut, es una conversión del cuantizado dinámico UD-Q4_K_M de Unsloth a un formato propietario denominado NInfer v3, un contenedor de pesos binario pensado exclusivamente para el motor de inferencia NInfer-all. No se trata de un modelo nuevo, sino de un empaquetado alternativo del mismo modelo base con una política de cuantización mixta por tensor.

El modelo combina 40 capas (30 de tipo Gated DeltaNet y 10 de atención dispersa QSA) con 256 expertos enrutados por capa, de los cuales se activan ocho más un experto compartido por token. Incorpora además una torre de visión, un bloque MTP (multi-token prediction) para decodificación especulativa y una tabla de embeddings n-gram con hashing. El pipeline declarado es image-text-to-text, por lo que admite entradas multimodales.

La relevancia de esta ficha es acotada: el artefacto solo funciona con builds de NInfer-all posteriores al commit `cd09a9043d`, y las builds estándar de NInfer lo rechazan. Está pensado para servir el modelo en una única RTX A6000 de 48 GB, con opción de mantener los expertos en memoria de host.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 30 capas Gated DeltaNet + 10 capas de atención dispersa (QSA), con torre de visión y bloque MTP |
| Parámetros totales | 35B (aproximado, según nomenclatura del modelo) |
| Parámetros activos | ~3B (8 expertos enrutados + 1 compartido por token, sobre 256 expertos por capa) |
| Longitud de contexto | 32.768 tokens en los comandos de ejemplo; máximo real no disponible |
| Tipos de cuantización | Mixta por tensor: Q4_K, Q5_K, Q6_K, IQ4_XS, Q8_0, BF16, FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` propietario (24.525.416.192 bytes / 22,84 GiB); no es GGUF ni safetensors |

## Arquitectura y entrenamiento

La arquitectura es una MoE híbrida de 40 capas: 30 capas Gated DeltaNet (un mecanismo de estado recurrente lineal con compuertas) y 10 capas de atención dispersa QSA. Cada capa contiene 256 expertos enrutados, con activación de 8 más un experto compartido, lo que resulta en unos 3.000 millones de parámetros activos. El modelo incluye un embedding n-gram con hashing, una torre de visión y un bloque MTP para predicción multi-token. Los routers se almacenan en BF16 (provenientes de valores F32 del GGUF original que son exactamente representables en BF16).

La cuantización de este artefacto es mixta y por tensor: los expertos enrutados usan Q4_K en 24 capas (proyecciones gate y up), Q5_K en 8 capas, IQ4_XS en 8 capas, y las proyecciones down usan Q5_K en 32 capas y Q6_K en 8. Los expertos compartidos, las proyecciones de atención dispersa y las de Gated DeltaNet están en Q8_0. Las matrices de hiperconexión del bloque MTP se re-cuantizaron de Q5_K a Q8_0. La tabla n-gram no está incluida en este archivo: se publica por separado como `WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3` con filas IQ4_NL y hash SHA-256 `cd720cc0…`. No se dispone de información sobre el volumen de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 32.768 tokens en la configuración de ejemplo.
- Procesamiento de imagen y vídeo mediante la torre de visión incluida (preprocesadores de imagen y vídeo de la release).
- Decodificación especulativa mediante el bloque MTP, con `--draft-tokens 3` en el ejemplo de despliegue.
- Inferencia con expertos residentes en GPU o en memoria de host paginada, con caché de los expertos más usados en la GPU.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modelo base Qwen4-35B-A3B probablemente lo soporta; no confirmado para este artefacto.

## Casos de uso

- Despliegue en una única GPU de 48 GB: el artefacto está dimensionado para caber en una RTX A6000 con todos los expertos, el bloque MTP y la torre de visión en la GPU, lo que permite servir un MoE de 35B en hardware de gama profesional sin clúster.
- Inferencia multimodal en local: al incluir la torre de visión en BF16 (0,9 GB), se puede usar para descripción de imágenes, respuesta a preguntas visuales o extracción de información de documentos escaneados sin depender de APIs externas.
- Servicio de chat con contexto largo: los 32.768 tokens de contexto permiten gestionar conversaciones multi-turno extensas o resumir documentos largos en una sola pasada.
- Decodificación de baja latencia: el bloque MTP con 3 tokens de borrador acelera la generación en escenarios interactivos donde la latencia por token es crítica.
- Experimentación con cuantización mixta: útil para investigadores que quieran evaluar el impacto de la política Q4_K/Q5_K/IQ4_XS/Q8_0 por tensor frente al GGUF original de Unsloth.
- Evaluación de motores de inferencia alternativos: sirve como banco de pruebas para comparar NInfer-all frente a llama.cpp en perplejidad y throughput sobre el mismo texto y modelo.
- Despliegue con memoria de host: la opción `--expert-residency host` permite ejecutar el modelo cuando la VRAM es insuficiente, a costa de latencia, útil para entornos de desarrollo o pruebas.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son de perplejidad y comparación con llama.cpp:

| Métrica | Valor |
|---|---|
| Perplejidad (WikiText, 9.450 targets, contexto 4.096, stride 2.048, KV BF16) | 6,586407 con tabla IQ4_NL |
| Diferencia de NLL media frente a llama.cpp `llama-perplexity` (2.048 targets comunes) | +0,35 % |
| Hardware de la medición | 1× RTX A6000 (48 GB, 300 W), CUDA 13.4.3, código `sm_86` |
| Fecha de la medición | 4 de diciembre de 2026 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible. No se han publicado cifras de throughput (tokens/s) ni latencia.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 22,84 GiB; con overhead de KV cache (BF16) y contexto de 32.768 tokens, se recomienda al menos 40-48 GB para el modo con todos los expertos en GPU.
- GPU recomendada: RTX A6000 (48 GB) es la plataforma validada por el autor. GPU de 80 GB (A100, H100) dan margen adicional para contexto mayor o lotes más grandes.
- ¿Cabe en GPU de consumo? No de forma holgada: 22,84 GiB de pesos más KV cache y torre de visión exceden los 24 GB de una RTX 4090 para contexto largo. Con contexto corto y cuantización más agresiva podría intentarse, pero no está validado.
- Opciones de despliegue: exclusivamente `ninfer-serve` de NInfer-all (rama `master`, commit `cd09a9043d` o posterior). Las builds estándar de NInfer rechazan el archivo. Hay imagen Docker disponible en el repositorio.
- Modos de residencia: `--expert-residency host` para expertos en memoria de host paginada con caché en GPU, o todos los expertos en GPU (único modo medido para velocidad).
- Latencia y throughput: no disponibles; solo se documenta que el modo con todos los expertos en GPU fue el único ejecutado para medir velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Formato | Licencia | Motor |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (UD-Q4_K_M, Unsloth) | 35B | ~3B | no disponible | GGUF | Apache 2.0 | llama.cpp y compatibles |
| Este artefacto (NInfer v3) | 35B | ~3B | 32.768 (config. ejemplo) | `.ninfer` | Apache 2.0 | NInfer-all únicamente |
| Qwen4-35B-A3B (original Qwen) | 35B | ~3B | no disponible | safetensors (presumible) | Apache 2.0 | Transformers, vLLM, etc. |

La comparativa relevante es de formato y motor, no de capacidades: el modelo subyacente es el mismo. La diferencia práctica es que el GGUF de Unsloth funciona en llama.cpp y ecosistema amplio, mientras que este artefacto solo funciona en NInfer-all. No se dispone de comparativas con otros modelos MoE de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: solo funciona con NInfer-all desde el commit `cd09a9043d`; las builds estándar de NInfer lo rechazan. No es portable a llama.cpp, Ollama, vLLM ni TGI.
- Dependencia de dos archivos: requiere descargar por separado la tabla n-gram (`WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3`); sin ella el modelo no funciona correctamente.
- Formato propietario: `.ninfer` no es un estándar abierto; la longevidad del formato depende del mantenimiento del proyecto NInfer-all.
- Riesgo de alucinación: no evaluado en la información disponible; es un riesgo inherente a los modelos de lenguaje y no hay datos específicos para este artefacto.
- Sesgos: no documentados en la información proporcionada.
- Idiomas: no se especifican los idiomas soportados.
- Contexto: los 32.768 tokens son la configuración de ejemplo, no necesariamente el máximo del modelo; el máximo real no está documentado.
- Licencia Apache 2.0 permite uso comercial, pero el formato y el motor pueden imponer restricciones prácticas de despliegue.
- El artefacto tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.
- La única medición de calidad publicada es perplejidad sobre un fragmento de WikiText; no hay evaluación de capacidades (razonamiento, código, matemáticas, visión).

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer-v3
- Tabla n-gram: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio NInfer: https://github.com/Neroued/ninfer
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit de referencia: https://github.com/iamwavecut/ninfer-all/commit/cd09a9043d639a0eeadd315f60e6db1c4c4542f1
- Página de releases: https://github.com/iamwavecut/ninfer-all/releases
- Documentación Qwen4-35B-A3B en NInfer-all: https://github.com/iamwavecut/ninfer-all/blob/master/docs/qwen4-35b-a3b.md
- Documentación de placements (Qwen3.8-Flash-Next): https://github.com/iamwavecut/ninfer-all/blob/master/docs/qwen3-8-flash-next.md
- Sección Docker: https://github.com/iamwavecut/ninfer-all#docker
