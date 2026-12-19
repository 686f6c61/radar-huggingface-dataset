# Xall-AI/XaLLbi-IoN-GGUF

## Resumen

XaLLbi IoN es una cuantización GGUF de 4 bits del modelo MoE Qwen4-35B-A3B, publicada por Xall-AI. El artefacto declara 56,38 mil millones de parámetros totales (incluyendo una tabla de embeddings por capa de 11,5 GB) con aproximadamente 3B parámetros activos por token, y una ventana de contexto nativa de 1.048.576 tokens. Está orientado a razonamiento de arquitectura, depuración de código y auditorías de repositorios largos en entornos locales.

La relevancia del modelo radica en su estrategia de cuantización: mantiene los expertos enrutados en IQ4_XS (17,58 GB) y la tabla PLE en IQ4_NL (11,52 GB), mientras conserva 190 tensores de atención, SSM y expertos compartidos en F16, sin tensores de 1-2 bits. El autor reporta ejecución verificada con la ventana completa de 1M tokens en una RTX 3070 Ti de 8 GB de VRAM más 32 GB de RAM del sistema, mediante `--cpu-moe`.

Se distribuye bajo licencia Apache 2.0, con soporte declarado para inglés y ruso, y con una alineación de seguridad bilingüe (DPO + NLL, LoRA de r=32 y alpha=64) fusionada a nivel de pesos en las matrices compartidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida con atención, SSM y expertos compartidos (derivada de Qwen4-35B-A3B) |
| Parametros totales | 56.376.690.560 (56,38B) |
| Parametros activos | ~3B por token (declarado por el autor) |
| Longitud de contexto | 1.048.576 tokens (1M) nativa |
| Tipos de cuantizacion | GGUF IQ4_XS (expertos enrutados), IQ4_NL (tabla PLE), F16 (190 tensores de atención/SSM/expertos compartidos), Q6_K (salida); 4,53 bpw promedio, 0% tensores de 1-2 bits |
| Idiomas soportados | Inglés (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`xallbi-ion-IQ4_XS.gguf`, 31,95 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantización GGUF del Qwen/Qwen4-35B-A3B, una arquitectura MoE que combina mecanismos de atención con capas de espacio de estados (SSM) y expertos compartidos. El autor describe el artefacto como "Full MoE 35B-A3B" con 56,38B parámetros totales, de los cuales 11,5 GB corresponden a una tabla de embeddings por capa (Per-Layer Embeddings, PLE). La distribución de tensores es explícita: 17,58 GB en expertos enrutados IQ4_XS, 11,52 GB en la tabla PLE IQ4_NL, 1,30 GB en 190 tensores de atención/SSM/expertos compartidos en F16 y una capa de salida en Q6_K.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. El autor sí documenta una alineación de seguridad bilingüe (inglés/ruso) aplicada mediante DPO + NLL con un LoRA de rango 32 y alpha 64, fusionada a nivel de pesos en las 190 matrices compartidas de atención, SSM y expertos compartidos, preservando los expertos enrutados y la tabla PLE bit a bit. Se menciona el uso de una matriz de importancia (imatrix) para la cuantización.

## Capacidades

- Generación de texto y razonamiento técnico, con énfasis declarado en razonamiento de ingeniería y sistemas.
- Generación y depuración de código, orientada a auditorías de repositorios largos y análisis de arquitectura.
- Ventana de contexto nativa de 1M tokens, adecuada para documentos y repositorios extensos.
- Modo "0-think" mencionado en las métricas de evaluación (18/24 en la suite de ingeniería sin razonamiento extendido), lo que sugiere un modo de razonamiento opcional.
- Capacidades multilingües limitadas a inglés y ruso según los metadatos.
- Alineación de seguridad bilingüe integrada en pesos.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Auditoría de repositorios de código extensos: la ventana nativa de 1M tokens permite cargar un repositorio completo o varios módulos relacionados en una sola pasada, sin fragmentación, para detectar inconsistencias arquitectónicas y dependencias cruzadas.
- Depuración de sistemas con trazas largas: el modelo puede procesar logs extensos o trazas de ejecución de cientos de miles de tokens junto con el código fuente, facilitando el análisis de causa raíz en fallos complejos.
- Asistente de arquitectura de software en local: con 3B parámetros activos y ejecución verificada en GPU de 8 GB más RAM del sistema, es viable en estaciones de trabajo sin GPU de datacenter para consultas de diseño y revisión de decisiones técnicas.
- Análisis de documentación técnica extensa: manuales, especificaciones y RFC que superan la ventana típica de 128K-200K tokens pueden procesarse íntegros, útil en entornos de ingeniería con documentación regulatoria o de sistemas.
- Generación de código asistida en pipelines locales: el formato GGUF y el soporte de llama.cpp/Ollama permiten integrarlo en flujos de desarrollo sin conexión a servicios en la nube, con contexto de proyecto completo.
- Evaluación de seguridad y sesgos en modelos locales: al incluir alineación DPO+NLL bilingüe fusionada en pesos, es un caso de estudio para investigadores que analizan cómo la alineación a nivel de pesos afecta el comportamiento en inglés y ruso.
- Prototipado de agentes de razonamiento largo: la combinación de contexto de 1M y modo de razonamiento opcional permite experimentar con tareas de planificación multi-paso en entornos con recursos limitados.

## Benchmarks y rendimiento

Los datos siguientes son los declarados por el autor del modelo en el model-index y la model card; no están verificados de forma independiente.

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| XaLL 48Q Engineering Suite (Xall-AI/XaLL-MoA-Reasoning-Bench) | Pass@1 (%) | 95,8 | 46/48; 23/24 Checked, 18/24 Fast 0-think; `verified: false` |

Telemetría local declarada por el autor (RTX 3070 Ti 8 GB + 32 GB RAM):

| Metrica | Resultado medido |
|---|---|
| Tamano de archivo / precision media | 31,95 GB (4,53 bpw) |
| Contexto nativo | 1.048.576 tokens (7.004 MiB VRAM, 890 MiB libres con `--cpu-moe`) |
| Velocidad de decodificacion | 14,5-20 t/s (15-16 t/s con 32 GB RAM; hasta 20 t/s con 48-64+ GB RAM) |
| Suite 48Q Engineering | 46/48 (95,8%) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor reporta 7.004 MiB de VRAM con la ventana completa de 1M tokens usando `--cpu-moe` (expertos en CPU) en una RTX 3070 Ti de 8 GB. Sin `--cpu-moe`, el archivo de 31,95 GB requiere VRAM proporcional al tamaño de los tensores descargados a GPU.
- GPU recomendadas: el autor verificó en RTX 3070 Ti 8 GB; no se han publicado requisitos para A100, H100 u otras GPU de datacenter. Con 48-64+ GB de RAM del sistema se alcanzan hasta 20 t/s.
- Cabe en GPU de consumo: sí, con la configuración `--cpu-moe` documentada, en GPU de 8 GB o superior con al menos 32 GB de RAM del sistema.
- Opciones de despliegue: Ollama (`ollama run hf.co/Xall-AI/XaLLbi-IoN-GGUF:IQ4_XS`) y llama.cpp (`llama-server` con `-ngl 16 --cpu-moe --load-mode mmap --fit off -fa on -ctk q4_0 -ctv q4_0`). vLLM y TGI no están mencionados en la información disponible.
- Latencia y throughput: 14,5-20 t/s en decodificación según la telemetría del autor; no se reportan métricas de latencia de prefill.

## Comparativa con modelos similares

El autor publica una línea de cinco modelos; la comparativa se limita a los artefactos de la misma familia, ya que no se dispone de datos de modelos externos comparables en la información proporcionada.

| Modelo | Tamano | Contexto | Rol declarado | Licencia |
|---|---|---|---|---|
| XaLLbi-IoN (este) | 31,95 GB | 1M nativo | MoE completa 4-bit + PLE | Apache 2.0 |
| XaLLbi-NaM-73B | 24,31 GB | 1M nativo | Flagship MoA 384 expertos | Apache 2.0 |
| XaLLbi-CoM | 19,46 GB | 512K / 1M | MoE compacta, ahorra 12,5 GB RAM | Apache 2.0 |
| XaLLmi-LeM-9B | 5,64 GB | 512K (YaRN) | Máxima precisión 9B en código | Apache 2.0 |
| XaLLmi-HoM-9B | 4,38 GB | 256K | 100% GPU en portátiles 6-8 GB | Apache 2.0 |

La comparativa con modelos de otras familias (Qwen4-35B-A3B sin cuantizar, DeepSeek, Llama, etc.) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks declarados (95,8% en la suite 48Q) están marcados como `verified: false` y provienen de una suite propia del autor, no de evaluaciones independientes.
- La ventana de 1M tokens está verificada a nivel de asignación de KV cache y generación en vivo, pero el propio autor advierte que la recuperación de aguja en 512K-1M requiere benchmarks de recall dedicados que no se han publicado.
- Solo se declaran inglés y ruso como idiomas soportados; el rendimiento en castellano no está documentado.
- La alineación de seguridad (DPO+NLL) se aplica en pesos sobre las matrices compartidas; no hay información sobre evaluación de sesgos ni de robustez frente a jailbreaks.
- El modelo es una cuantización de 4 bits: aunque el autor enfatiza la ausencia de tensores de 1-2 bits, la pérdida de precisión respecto al Qwen4-35B-A3B original no está cuantificada.
- El uso de `--cpu-moe` delega los expertos enrutados a CPU, lo que limita el throughput a 14,5-20 t/s y depende de la memoria del sistema (32 GB mínimo para el contexto completo).
- Licencia Apache 2.0: permite uso comercial, pero el archivo NOTICE.md del repositorio documenta la procedencia y modificaciones, que deben respetarse en la redistribución.
- No hay información sobre tool calling, function calling ni capacidades de agente en la documentación disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xall-AI/XaLLbi-IoN-GGUF
- Web oficial: https://xall-ai.vercel.app
- Space interactivo (Arena): https://huggingface.co/spaces/Xall-AI/XaLLbi-NaM-73B-Arena
- Modelo flagship XaLLbi NaM 73B: https://huggingface.co/Xall-AI/XaLLbi-NaM-73B-GGUF
- Paquete npm xall-desktop: https://www.npmjs.com/package/xall-desktop
- Paquete npm xall-code: https://www.npmjs.com/package/xall-code
- Paquete PyPI xall-api: https://pypi.org/project/xall-api/
- Repositorio xall-desktop: https://github.com/mibuchik/xall-desktop
- Repositorio xall-code: https://github.com/mibuchik/xall-code
- Dataset de evaluación: Xall-AI/XaLL-MoA-Reasoning-Bench (referenciado en la model card)
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
