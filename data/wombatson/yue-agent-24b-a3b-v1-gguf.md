# Wombatson/yue-agent-24b-a3b-v1-gguf

## Resumen

yue-agent-24b-a3b-v1-gguf es una derivación del modelo multimodal Qwen4-35B-A3B (arquitectura MoE) podada mediante REAP y ajustada posteriormente con SFT de recuperación. La desarrolla el usuario Wombatson sobre el checkpoint sin censura HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16. El objetivo es reducir el coste de inferencia para que el modelo quepa en una GPU de consumo de 16 GB de VRAM y 32 GB de RAM sin perder capacidades de programación, uso de herramientas (tool calling), razonamiento en inglés y cantonés (`yue`).

El cambio principal es la compactación de expertos enrutados de 256 a 160 (una reducción del 37,5%), lo que baja el total de parámetros de 56,82B a 44,43B. El modelo conserva intactos la torre de visión (333 tensores), la tabla de n-gramas PLE (128 shards, ~20B parámetros) y la cabeza MTP/NextN para decodificación especulativa, también podada en paralelo. Se distribuye en formato GGUF cuantizado a IQ4_XS con matriz de importancia (imatrix), con un tamaño total de 24,36 GB.

La relevancia actual reside en que demuestra una técnica de poda de MoE (REAP con calibración por masa de activación) aplicada a un modelo multimodal de contexto muy largo (1.048.576 tokens), permitiendo su ejecución local en hardware asequible. Es un modelo de nicho orientado a agentes y programación con soporte específico de cantonés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (qwen4_moe / qwen4exp), híbrida: 10 × (3 × Gated DeltaNet + 1 × QSA Full Attention) |
| Parametros totales | 44,43B (frente a 56,82B del original) |
| Parametros activos | 8 expertos enrutados + 1 compartido por capa (no se indica el total de parámetros activos) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | IQ4_XS (GGUF con imatrix); router gates en F32; BF16 safetensors disponible como base |
| Idiomas soportados | en, zh, yue, multilingüe |
| Licencia | apache-2.0-with-hauhaucs-attribution (etiqueta `other`) |
| Formato de pesos | GGUF (IQ4_XS), safetensors BF16 (33 shards, 88,90 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE multimodal de 40 capas backbone más 1 capa MTP (NextN). El backbone combina capas de Gated DeltaNet (atención lineal/SSM) con capas de QSA Full Attention en un patrón 10 × (3 GDN + 1 QSA). Cada capa MoE tiene 8 expertos activos más 1 compartido; tras la poda, el número total de expertos enrutados baja de 256 a 160 en las 41 capas MoE (backbone y MTP). Se incluye una torre de visión de 333 tensores y una tabla de engramas PLE de n-gramas de ~20B parámetros, ambos intactos tras la poda.

El proceso de poda REAP (Streaming REAP Expert Compaction) se calibró en float64 acumulando la masa de activación post-top-k sobre 35.282 tokens multidisciplinares (131 muestras estratificadas: trayectorias agénticas, ingeniería de software en Python, CoT/diálogo/traducción en cantonés y prosa/código/matemáticas). El SFT de recuperación se realizó con Unsloth LoRA (r=16, alpha=16) aplicado solo a módulos de atención y Gated DeltaNet (190 módulos, 16.250.880 parámetros entrenables, 0,4391% de los parámetros activos), con expertos, torre de visión, PLE y MTP congelados. El dataset de recuperación consta de 2.885 conversaciones de entrenamiento y 56 de validación, con enmascaramiento de pérdida solo en turnos del asistente. La pérdida de entrenamiento bajó de 3,344 (paso 10) a 0,8469 (paso 200). El adaptador se fusionó en los safetensors BF16 y luego se cuantizó a GGUF IQ4_XS con `llama-imatrix` (soporte `--nextn`), protegiendo los router gates en F32.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Soporte nativo de cantonés (`yue`), con datos de diálogo, CoT y traducción cantón-español.
- Programación, con conjunto de recuperación específico de Python e ingeniería de software.
- Uso de herramientas (tool calling) y flujos agénticos multi-paso.
- Capacidad multimodal de entrada imagen-texto (pipeline image-text-to-text), con torre de visión intacta.
- Decodificación especulativa mediante cabeza MTP/NextN (blk.40), podada en paralelo para mantener paridad de dimensiones.
- Contexto efectivo de hasta 1.048.576 tokens.
- Modo conversacional (tag `conversational`).
- Sin censura por herencia del checkpoint base HauhauCS Aggressive.

## Casos de uso

- Atención al cliente en cantonés: el modelo maneja conversaciones multi-turno con contexto largo (hasta 1M tokens) e idioma `yue` nativo, adecuado para usuarios de Hong Kong y Guangdong.
- Agente de programación local: con tool calling y soporte de agentes multi-paso, puede integrarse en pipelines de CI/CD o asistentes de IDE que se ejecuten en una estación de trabajo con RTX 5060 Ti 16 GB.
- Traducción cantón-español/inglés: el SFT de recuperación cubre traducción cantón-español, útil para localización de documentación técnica.
- Procesado de documentos con imágenes: la torre de visión intacta permite análisis image-text-to-text sobre capturas, diagramas o documentos escaneados.
- Investigación sobre poda de MoE: sirve como caso reproducible para comparar REAP frente a otros métodos de compresión de expertos.
- Despliegue on-premise sin conexión: ejecutable con llama.cpp/Ollama en hardware de consumo, útil en entornos con requisitos de privacidad (el checkpoint es sin censura, apropiado para contenido sensible interno).
- Generación de código con razonamiento largo: el contexto de 1M tokens permite analizar repositorios completos en una sola pasada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos cuantitativos locales son de velocidad de inferencia y consumo de recursos, medidos en RTX 5060 Ti 16 GB + 32 GB RAM con `llama-cli -ot "per_layer_token_embd\.weight=CPU" -ngl 99 --moe-cache-mib 8192 -c 4096`:

| Tarea | Velocidad prompt | Velocidad generación | VRAM pico | RAM pico |
|---|---:|---:|---:|---:|
| Razonamiento inglés | 96,7 t/s | 9,9 t/s | 11,91 GiB | 18,57 GiB |
| Cantonés (`yue`) | 96,2 t/s | 10,3 t/s | 11,91 GiB | 18,50 GiB |
| Programación Python | 104,6 t/s | 23,7 t/s | 11,91 GiB | 18,53 GiB |

En la model card se menciona una sección de "Accuracy and Agent Tests (Local)" pero los resultados no aparecen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para el GGUF IQ4_XS: backbone activo residente en GPU (~11,95 GiB) con ~4 GiB de margen para KV cache en 16 GB de VRAM; tabla PLE (10,73 GiB) se transmite por `mmap` desde SSD/CPU.
- RAM del sistema: ~18,5 GiB pico según mediciones locales con 32 GB recomendados.
- GPU recomendadas: RTX 5060 Ti 16 GB verificada; cualquier GPU con ≥16 GB (RTX 4080/4090, RTX 5070 Ti, A100, H100) debería funcionar con mayor margen.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más (probado en RTX 5060 Ti 16 GB). No se indica soporte para 8 GB.
- Opciones de despliegue: llama.cpp (verificado con `--moe-cache-mib` y offload específico de la tabla PLE con `-ot "per_layer_token_embd\.weight=CPU"`), Ollama y vLLM presumiblemente compatibles con GGUF, aunque no se detallan configuraciones.
- Latencia/throughput: ~10 t/s de generación en razonamiento y ~24 t/s en generación de código, con prompt procesado a ~100 t/s en el hardware de prueba.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Wombatson/yue-agent-24b-a3b-v1-gguf | 44,43B totales (160 expertos) | 1.048.576 | apache-2.0-with-hauhaucs-attribution | IQ4_XS, multimodal, cantonés |
| HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16 | 56,82B (256 expertos) | 1.048.576 | no disponible | Modelo base sin poda, BF16 (~113 GB) |
| Qwen/Qwen4-35B-A3B (original) | 56,82B | 1.048.576 | no disponible | Base oficial de Qwen |

No se dispone de benchmarks comparativos cuantitativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de degradación por poda: eliminar el 37,5% de los expertos enrutados puede reducir la calidad en dominios no cubiertos por la mezcla de recuperación (por ejemplo, matemáticas avanzadas o idiomas fuera de en, zh, yue).
- Sesgos: hereda los sesgos del checkpoint sin censura HauhauCS, orientado explícitamente a eliminar salvaguardas, lo que puede producir contenido inapropiado o no seguro.
- Alucinaciones: como todo LLM en contexto largo (1M tokens), puede generar contenido inventado, especialmente sobre hechos recientes.
- Limitaciones de idioma: el SFT de recuperación se centró en inglés, chino, cantonés y traducción cantón-inglés; el rendimiento en español no está validado y probablemente sea inferior al del modelo base original.
- Restricciones de licencia: licencia personalizada `apache-2.0-with-hauhaucs-attribution` que exige atribución a HauhauCS además de la Apache 2.0; revisar el archivo LICENSE antes de uso comercial.
- La versión GGUF IQ4_XS introduce pérdida de precisión frente al BF16; para tareas sensibles a la precisión debe usarse el BF16 original (88,9 GB), que no cabe en GPU de consumo.
- Requiere configuración específica en llama.cpp (`-ot` para offload de la tabla PLE), lo que complica el despliegue comparado con un modelo denso estándar.
- Estado de la publicación: 0 descargas y 0 likes en el momento de la consulta; no hay validación de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Wombatson/yue-agent-24b-a3b-v1-gguf
- Modelo base sin censura: https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16
- Modelo Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B
