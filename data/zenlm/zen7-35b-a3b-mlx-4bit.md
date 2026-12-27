# zenlm/zen7-35b-a3b-mlx-4bit

## Resumen

Zen 7 35B-A3B MLX 4-bit es una cuantización de 4 bits para Apple Silicon (formato MLX) del modelo Zen 7 35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado por zenlm en colaboración con Hanzo AI y Zoo Labs. El modelo totaliza 35.000 millones de parámetros con solo 3.000 millones activos por token, lo que permite ejecutarlo en equipos de consumo con Apple Silicon manteniendo capacidades de codificación agéntica, llamada a herramientas y análisis de documentos largos.

La relevancia de esta versión radica en su compresión: utiliza 4,523 bits por peso (31,44 GB en disco) preservando las capas de alineación densa L24..39 en 8 bits, lo que según el autor mantiene un 87,4% (1.061/1.214) en su suite de paridad interna frente a referencias en BF16. El modelo base está pensado para flujos de trabajo con MCP (Model Context Protocol), agentes multi-paso y contexto arquitectónico de hasta 1 millón de tokens, con soporte de inglés, chino y multilingüe bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención lineal/completa con Hyper-Connections), 40 capas |
| Parámetros totales | 35B (aproximado, según el nombre del modelo) |
| Parámetros activos | 3B (top-8 de 256 expertos enrutados + 1 experto compartido) |
| Longitud de contexto | 1M tokens (arquitectura); KV cache de 5,31 GiB en 4 bits con Polar KV Cache |
| Tipos de cuantización | MLX 4-bit (4,523 bpw); capas L24..39 en 8-bit; GGUF mencionado en tags |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), GGUF (etiqueta) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE de 40 capas con 256 expertos enrutados y enrutamiento top-8 más un experto compartido, lo que activa aproximadamente 3.000 millones de parámetros por token sobre un total de 35.000 millones. Incorpora atención híbrida (combinación de atención completa y lineal), Hyper-Connections, una tabla PLE (Probabilistic Lookup Embedding) n-gram en FP8 en la capa 1, un codificador de visión, una cabeza de predicción multi-token (MTP) y pesos de bucle de recurrencia de 1 a 9 veces. La cuantización MLX 4-bit preserva las capas densas de alineación L24..39 en 8 bits.

El autor indica una versión `v20261215-nullspace-v2f-r3` con `hanzo-engine v1.7.114`. Se mencionan procesos de alineación evaluados con una suite `Propaganda_Eval` (803 preguntas) y overlays PLE de 7.098 buckets de 3-gramas procedentes de 863 repositorios open source para las variantes Coder y Cyber. No se dispone de datos detallados sobre el número total de tokens de entrenamiento ni sobre la composición exacta del dataset.

## Capacidades

- Generación de texto conversacional en inglés, chino y otros idiomas.
- Razonamiento matemático y de sentido común (evaluado en GSM8K, ARC-Challenge, MMLU).
- Generación y depuración de código (HumanEval, LiveCodeBench, SWE-bench).
- Llamada a herramientas (tool calling) y soporte de MCP.
- Flujos agénticos multi-paso y resolución de incidencias sobre repositorios.
- Modo de razonamiento ampliado (thinking mode, con etiquetas think) y `reasoning_effort=high`.
- Capacidad de visión (codificador de visión integrado).
- Predicción multi-token y decodificación especulativa.
- Análisis de documentos largos gracias a la ventana de contexto de hasta 1M tokens.
- Variantes especializadas: Zen7-Coder (con PLE de repositorios OSS) y Zen7-Cyber (alineación para tareas de seguridad).

## Casos de uso

- Asistente de codificación en equipo Mac: el modelo puede ejecutarse localmente en Apple Silicon con MLX 4-bit y atender autocompletado, explicación de código y generación de parches sin salir del entorno del desarrollador.
- Agentes de resolución de incidencias sobre repositorios: gracias al soporte de SWE-bench y tool calling, puede abrir archivos, ejecutar pruebas y proponer cambios en flujos multi-paso.
- Análisis de documentos extensos: con contexto de hasta 1M tokens, resulta adecuado para revisar contratos, informes técnicos o bases de código grandes en una sola llamada.
- Automatización con MCP: puede exponerse como herramienta en pipelines de agentes que coordinen servidores MCP para tareas de refactorización o consulta de bases de datos.
- Atención al cliente multilingüe: cubre inglés y chino y permite despliegue local sin depender de servicios en la nube, útil para entornos con requisitos de privacidad.
- Evaluación de seguridad autorizada (variante Cyber): permite asistir en tareas de pentesting y CTF con un ratio de falsos rechazos declarado de 0/8 en tareas autorizadas.
- Educación y tutoría técnica: el modo de razonamiento ampliado (thinking mode) permite mostrar pasos intermedios en explicaciones de matemáticas y programación.

## Benchmarks y rendimiento

Los resultados proceden de las pruebas internas del autor (versión `v20261215-nullspace-v2f-r3`).

### Suite de paridad de 1.214 preguntas (thinking OFF, temp=0.0)

| Modelo | MMLU (500) | ARC-C (300) | GSM8K (250) | HumanEval (164) | Total (1.214) |
|---|---:|---:|---:|---:|---:|
| Zen7-35B-A3B (MLX 8-bit) | 82,2% | 94,7% | 96,4% | 91,5% | 89,5% |
| Zen7-Coder-35B-A3B (MLX 4-bit) | 79,0% | 94,3% | 94,8% | 90,9% | 87,6% |
| Zen7-35B-A3B (MLX 4-bit) | 77,8% | 95,3% | 95,2% | 90,2% | 87,4% |
| Zen7-Cyber-35B-A3B (MLX 4-bit) | 77,0% | 94,0% | 94,4% | 89,6% | 86,5% |
| Unaligned Base (BF16) | 71,4% | 94,0% | 96,4% | 91,5% | 84,8% |

### Benchmarks externos (thinking ON, reasoning_effort=high)

| Benchmark | Resultado | Notas |
|---|---:|---|
| GPQA Diamond | 76,3% (151/198) | Estricto boxed 75,8% |
| AIME 2025 | 66,7% (20/30) | AIME2025-I 11/15; AIME2025-II 9/15 |
| LiveCodeBench v6 | 46,7% (14/30) | Easy 77,8%; Medium 57,1%; Hard 21,4% |
| SWE-bench Verified | 45,0% (9/20) | Django 5/10; Flask 1/1; SymPy 3/9 |

### Rendimiento de inferencia (M4 Max, MLX 4-bit)

| Métrica | Valor |
|---|---:|
| Decode | 99,81 tok/s |
| Prefill | 152,80 tok/s |
| Suite de paridad | 87,4% (1.061/1.214) |

## Requisitos de hardware

- El autor indica un tamaño de 31,44 GB para los pesos MLX 4-bit; el repositorio en Hugging Face ocupa 158,9 GB (incluye varias cuantizaciones y artefactos).
- Apple Silicon recomendado: M4 Max para alcanzar 99,81 tok/s decode y 152,80 tok/s prefill según el autor. La VRAM unificada necesaria se aproxima a los 31,44 GB de pesos más KV cache (5,31 GiB en 4 bits para 1M tokens, 3,59 GiB en 3 bits).
- En consumer GPU de Apple Silicon, modelos con 32 GB o más de memoria unificada son los candidatos reales; en GPUs NVIDIA no es el formato nativo (el repositorio proporciona GGUF en etiquetas).
- Opciones de despliegue: librería MLX (nativa), hanzo-engine v1.7.114, GGUF compatible con llama.cpp y Ollama; el autor menciona compatibilidad con vLLM para la versión BF16.
- Perfiles adicionales indicados por el autor: `hanzo-engine` soporta CUDA `sm_121a` (DGX Spark, 232,7 GB/s en uint4 GEMV), ROCm `gfx1151` (Strix Halo) y Vulkan Intel Xe2/Xe3.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Zen7-35B-A3B MLX 4-bit | 35B totales / 3B activos | 1M (arquitectura) | Apache 2.0 | Hugging Face (MLX) | 87,4% suite interna; HumanEval 90,2% |
| Zen7-35B-A3B MLX 8-bit | 35B / 3B | 1M | Apache 2.0 | Hugging Face (MLX) | 89,5% suite interna |
| Zen7-Coder-35B-A3B MLX 4-bit | 35B / 3B | 1M | Apache 2.0 | Hugging Face (MLX) | 87,6% suite interna; 90,9% HumanEval |
| Unaligned Base BF16 | 35B / 3B | 1M | no disponible | Referencia interna del autor | 84,8% suite interna |

Los benchmarks comparativos externos con modelos de terceros no están publicados en la información disponible; las cifras anteriores corresponden a variantes del propio autor.

## Limitaciones y advertencias

- Los benchmarks son internos o propietarios del autor (suite de paridad, propaganda eval, gates de código); no hay comparaciones con modelos externos verificables en la información disponible.
- La cuantización 4-bit introduce pérdida de precisión: MMLU cae de 82,2% (8-bit) a 77,8% (4-bit) en la suite del autor.
- El modelo se distribuye en formato MLX, nativo de Apple Silicon; fuera de esa plataforma la ejecución requiere conversiones a GGUF o safetensors BF16.
- Riesgo de alucinación no cuantificado de forma independiente; en tareas de código con SWE-bench solo resuelve 9/20 en el slice evaluado.
- El tamaño del repositorio (158,9 GB) incluye artefactos de cuantizaciones múltiples; no debe confundirse con el peso efectivo de la versión 4-bit (31,44 GB).
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento de licencias de repositorios de terceros incorporados en los overlays PLE (863 repos OSS).
- El soporte de idiomas distinto de inglés y chino no está detallado más allá de la etiqueta "multilingual".
- La fecha de versión `v20261215-nullspace-v2f-r3` es reciente y las métricas deben tratarse como provisionales hasta validación externa.

## Enlaces

- [Hugging Face: zenlm/zen7-35b-a3b-mlx-4bit](https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit)
- [Colección Zen 7: expert routing for code and agents](https://huggingface.co/collections/zenlm/zen-7-expert-routing-for-code-and-agents)
- [Perfil Hugging Face de zenlm](https://huggingface.co/zenlm)
- [Repositorio GitHub de zenlm](https://github.com/zenlm)
- [Instalador hanzo-engine](https://hanzo.sh)
