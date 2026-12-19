# YoozLabs/Qwen4-35B-A3B-lean-4bit-mlx

## Resumen

Qwen4-35B-A3B-lean-4bit-mlx es una conversión cuantizada a 4 bits en formato MLX del modelo Qwen4-35B-A3B de Qwen, publicada por YoozLabs. Se trata de una build "lean" de solo texto: elimina los pesos de visión y de multi-token prediction (MTP) del checkpoint original y conserva únicamente el backbone y la tabla n-gram residente, reduciendo el tamaño a 31,26 GB (29,11 GiB) frente a los 35,22 GB de la variante completa con visión y MTP.

El modelo base es un transformer de mezcla de expertos (MoE) con 40 capas —30 de Gated DeltaNet y 10 de atención dispersa completa—, 256 expertos enrutados con 8 activos por token y una tabla n-gram por capa de 20,5B parámetros. La cuantización es afín uniforme de 4 bits con grupo de 64, sin sobrescrituras por tensor, y está certificada por Yooz Labs en un rango de contexto de 8K a 262K tokens sobre Apple Silicon.

Su relevancia radica en que permite ejecutar un MoE de gran tamaño en Macs con 64 GB de memoria unificada manteniendo contexto nativo de hasta 262.144 tokens, algo poco habitual en builds cuantizadas de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido: 40 capas (30 Gated DeltaNet + 10 atención dispersa completa), 256 expertos enrutados con 8 activos, tabla n-gram por capa de 20,5B parámetros |
| Parametros totales | No disponible (el recuento de parámetros del repositorio no está verificado; la tabla n-gram aporta 20,5B por capa) |
| Parametros activos | 8 de 256 expertos enrutados por token (el número exacto de parámetros activos no está disponible) |
| Longitud de contexto | 262.144 tokens nativos (certificado); validado en escalera de 8K a 131K y 262K |
| Tipos de cuantizacion | Afín uniforme 4 bits, grupo 64 (`group_size: 64, bits: 4, mode: affine`); routers, norms, scalars y convoluciones en BF16; `shared_expert_gate` en afín 4/g64 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (7 shards, librería MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE híbrida que combina 30 capas de Gated DeltaNet (atención lineal recurrente) con 10 capas de atención dispersa completa. El enrutamiento selecciona 8 de 256 expertos por token. Además, incorpora una tabla n-gram residente de 20,5B parámetros por capa que ocupa 10,73 GiB del total del checkpoint. Esta build concreta es una conversión de cuantización, no un reentrenamiento: los pesos proceden del checkpoint BF16 original de Qwen vía la conversión adoptada `mlx-community/Qwen4-35B-A3B-4bit-text`.

La política de cuantización es afín uniforme de 4 bits con grupo de 64 y cero sobrescrituras por tensor. Los routers enrutados, norms, scalars y convoluciones permanecen en BF16. Se han eliminado los tensores de visión y de MTP (multi-token prediction): el índice de safetensors no contiene claves `mtp`, `nextn` ni `vision`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`).
- Razonamiento y procesamiento de contexto largo: validado hasta 262.144 tokens nativos.
- Capacidades multilingües: no disponible (los idiomas no están declarados en la model card).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión: ausentes en esta build (pesos de visión eliminados).
- MTP (multi-token prediction): ausente en esta build.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos en local: con 262.144 tokens de contexto nativo, el modelo puede procesar libros completos, expedientes o bases de código en una sola pasada sobre un Mac de 64 GB, sin fragmentar el contexto.
- Asistentes conversacionales de largo alcance en Apple Silicon: la ventana de 262K permite mantener historiales de conversación muy largos con memoria KV gestionada en `f16` disperso (6,29 GiB a 262K), adecuado para atención al cliente o asistencia técnica multi-sesión.
- Resumen y extracción de información sobre corpus largos: útil para investigaciones que requieren síntesis de múltiples documentos manteniendo referencias cruzadas dentro de la misma ventana.
- Desarrollo de prototipos de IA local en macOS: al usar la librería MLX y estar cuantizado a 4 bits, se integra directamente en flujos de trabajo con `mlx-lm` sin necesidad de GPU dedicada.
- Evaluación de modelos MoE de gran escala en entornos de investigación: permite estudiar el comportamiento de un MoE de 256 expertos con contexto largo en hardware de consumo (Mac M4 Pro de 64 GB).
- Generación de texto en pipelines offline: el formato safetensors + MLX facilita el despliegue en entornos sin conexión donde no se requiere visión ni MTP.
- Benchmarking de cuantización: la build sirve como referencia certificada para comparar calidad y rendimiento entre cuantizaciones 4-bit, GGUF y Q8_0 del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se proporcionan mediciones de rendimiento en tiempo de ejecución sobre Apple M4 Pro (64 GB de memoria unificada) con `mlx 0.32.3` y `mlx-lm` PR #2140:

| Contexto | Demanda contabilizada (GiB) | KV vivo (GiB) | Prefill en frío (tok/s) | TTFT en frío (s) | Decode en caliente (tok/s) | Delta de swap |
|---:|---:|---:|---:|---:|---:|---:|
| 8.192 | 30,118 | 0,231 | 625,09 | 13,742 | 50,59 | 0,000 GiB |
| 32.768 | 30,837 | 0,817 | 718,10 | 45,289 | 48,34 | 0,000 GiB |
| 65.536 | 31,841 | 1,598 | 658,11 | 98,842 | 47,14 | 0,000 GiB |
| 131.072 | 33,846 | 3,161 | 658,50 | 198,706 | 43,06 | 0,000 GiB |
| 262.144 (`:47`) | 37,751 | 6,286 | 533,10 | 491,930 | 39,96 | −32,00 MiB |
| 262.144 (`:48`, rerun AM6) | 37,903 | 6,286 | 550,67 | 476,274 | 18,93 | −120,00 MiB |

## Requisitos de hardware

- Memoria: la build está pensada para Macs con 64 GB o más de memoria unificada (presupuesto T-F de 48 GiB). A 262.144 tokens la demanda contabilizada es de 37,751–37,903 GiB, dentro del presupuesto.
- Tier de 32 GB: no cabe, porque la tabla n-gram de 10,73 GiB permanece residente en MLX en el pin `#2140` y el presupuesto T-R es de 21 GiB.
- GPU recomendadas: Apple Silicon con 64 GB o más (medido en Apple M4 Pro de 64 GB). No hay datos para GPU NVIDIA/AMD.
- Opciones de despliegue: MLX (`mlx-lm`, PR #2140), con `prefill_step_size=512`, KV disperso en `f16` (`native-16bit` indexer) y tope de caché de buffers MLX de 4 GiB.
- Latencia y throughput: prefill de 533–718 tok/s y decode en caliente de 39,96–50,59 tok/s entre 8K y 262K en condiciones de host cargado (`LOADED`, load1 ≥ 3). En el rerun AM6 a 262K el decode bajó a 18,93 tok/s por picos de carga de CPU del host.
- Contexto máximo certificado: 262.144 tokens. Un perfil de 524.288 tokens disparó el watchdog de swap de 2 GiB (+3.071 MiB) y se detuvo.

## Comparativa con modelos similares

| Modelo | Cuantización / alcance | Safetensors (GB) | Safetensors (GiB) | Notas |
|---|---|---:|---:|---|
| **Esta build** (`YoozLabs/Qwen4-35B-A3B-lean-4bit-mlx`) | Afín uniforme 4/g64, solo texto, sin MTP ni visión | 31,26 | 29,11 | Backbone 18,39 GiB + tabla n-gram 10,73 GiB |
| `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` | MLX mixto (4/8 bits, visión + MTP) | 35,22 | 32,80 | Incluye visión (0,83 GiB) y MTP (0,48 GiB) |
| `unsloth/Qwen4-35B-A3B-GGUF` (`UD-Q3_K_XL`) | Mixto 3/4 bits + tabla `IQ4_NL` en disco (MTP embebido) | 30,88 | 28,76 | Dos shards GGUF; tabla en disco cabe en Macs de 32 GB |
| `unsloth/Qwen4-35B-A3B-GGUF` (`Q8_0`) | Q8_0 (MTP embebido) | 59,99 | 55,87 | Referencia de calidad entre carriles |

La diferencia clave frente a la variante `oQ4e-mtp` es que esta build elimina visión y MTP a cambio de 3,96 GB menos de pesos. Frente a la GGUF `UD-Q3_K_XL`, esta build mantiene la tabla n-gram residente en memoria (lo que exige 64 GB), mientras que la GGUF la coloca en disco y cabe en 32 GB.

## Limitaciones y advertencias

- Build solo texto: no incluye pesos de visión ni de MTP; cualquier tarea multimodal o de decodificación especulativa con MTP no está soportada ni validada.
- La tabla n-gram residente de 10,73 GiB impide ejecutar el modelo en Macs de 32 GB en MLX con el pin `#2140`.
- Contexto máximo certificado de 262.144 tokens; intentar 524.288 tokens provoca swap excesivo y detención por watchdog.
- El rendimiento medido se obtuvo en un host cargado (`load1 >= 3`), con variaciones de decode entre 18,93 y 50,59 tok/s según la carga del sistema; no son cifras de laboratorio en condiciones exclusivas.
- No se han publicado datos de sesgos, tasas de alucinación ni evaluación de calidad en benchmarks (MMLU, HumanEval, GSM8K).
- Idiomas soportados no declarados; no se puede asumir cobertura multilingüe sin validación.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del checkpoint base `Qwen/Qwen4-35B-A3B` y de la conversión adoptada.
- `text_config` conserva metadatos `mtp` del modelo original aunque no existan tensores MTP; no confundir metadatos con pesos presentes.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YoozLabs/Qwen4-35B-A3B-lean-4bit-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B (revisión `849378c8db0d4537b7c6731738147378729d8920`)
- Conversión MLX adoptada: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit-text (revisión `a273992c21ffb7ce7fdfd67c360a6497d5bb364f`)
- Variante GGUF de referencia: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- PR de `mlx-lm` referenciado: #2140 (`7b35ab57159442082a64f0a8282ea61b4940cd17`)
- Gráficas de benchmark del autor: `assets/runtime-memory.png` y `assets/decode-throughput.png` en el repositorio del modelo
