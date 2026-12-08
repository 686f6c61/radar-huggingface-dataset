# sergiogmn/Qwen4-35B-A3B-Cyber-GGUF

## Resumen

Qwen4-35B-A3B-Cyber-GGUF es una compilación cuantizada en formato GGUF del modelo sergiogmn/Qwen4-35B-A3B-Cyber, un ajuste de tipo abliteration (edición quirúrgica de pesos para reducir el comportamiento de rechazo) sobre el modelo base Qwen/Qwen4-35B-A3B. Lo publica el usuario sergiogmn con licencia Apache 2.0 y está orientado a investigación autorizada en ciberseguridad, ingeniería de red team, análisis de vulnerabilidades y flujos de ciberinteligencia (CTI). El repositorio incluye seis cuantizaciones imatrix independientes, un LoRA GGUF de 74 MB que reproduce la edición sobre cualquier GGUF estándar del modelo base, el proyector de visión sin modificar y la matriz de importancia usada en la cuantización.

El modelo conserva la arquitectura del base: un transformer híbrido con mezcla de expertos (MoE), atención lineal tipo SSM en parte de las capas, Per-Layer Embeddings (PLE), Hyper-Connections y un codificador de visión, con un total de 55.518.065.792 parámetros según los pesos safetensors del modelo base. La edición abliteration afecta a 84 de los 1.466 tensores (capas 8 a 36, escala 1,55) y deja intactos embeddings, PLE, mixers, routers MoE, capas fuera de ese rango y el codificador de visión.

Su relevancia práctica reside en que ofrece el modelo en formatos que caben en hardware de consumo y estación de trabajo (desde 26,6 GB en Q3_K_M hasta 55,2 GB en Q8_0), con un LoRA de 74 MB que permite aplicar el mismo efecto sobre GGUF estándar sin descargar una copia completa, y con benchmarks publicados por el autor sobre MMLU-Pro, tool calling, LiveCodeBench y pruebas específicas de ciberseguridad (CyberMetric-500, CTIBench).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con MoE, atención lineal (SSM) en parte de capas, Per-Layer Embeddings, Hyper-Connections y codificador de visión |
| Parametros totales | 55.518.065.792 (55,5 mil millones) |
| Parametros activos | no disponible (el nombre indica 3B activos, sin confirmación numérica en la información) |
| Longitud de contexto | 32.768 tokens (configuración de ejemplo en llama-server; no se especifica el máximo nativo) |
| Tipos de cuantizacion | Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; expertos MoE cuantizados con imatrix post-abliteration y tabla PLE en IQ4_NL, Q5_0 o Q8_0; pesos densos en Q8_0/BF16 |
| Idiomas soportados | en, es, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base); LoRA GGUF rank-2 FP16 de 74 MB; proyector de visión mmproj BF16 de 861 MB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina capas de atención lineal (descritas en la model card como SSM) con capas de atención estándar, mezcla de expertos con expertos compartidos y enrutados, Per-Layer Embeddings y Hyper-Connections. El codificador de visión lo convierte en un modelo image-text-to-text. La edición de sergiogmn no reentrena el modelo: aplica una proyección direccional de rango 2 sobre los ejes de rechazo (`[off, low]`) ortogonalizada contra las tres primeras componentes principales de código, calculada en FP32 y almacenada de nuevo en BF16, sobre los tres tensores de escritura de bloque (`linear_attn.out_proj`/`self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj`) en las capas 8 a 36 con escala 1,55.

La cuantización se realizó con una matriz de importancia (imatrix) generada tras la edición, usando el fichero de calibración `calibration_datav3.txt`. La estrategia mantiene atención, SSM, expertos compartidos, embeddings de tokens y pesos de salida en Q8_0 (con Hyper-Connections FFN y compuertas pequeñas en BF16), y solo cuantiza los expertos MoE enrutados y la tabla PLE. Según el autor, esto replica la disposición de tensores del GGUF oficial y funciona de forma nativa en llama.cpp y en tintero, incluida la decodificación especulativa DFlash2 y la descarga de expertos a 12 GB de VRAM en escritorio. No se detallan en la información el número de tokens de entrenamiento del base ni la composición completa de su dataset.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, español y chino.
- Razonamiento con modo thinking (`low` y `high`) y modo no-thinking (`off`).
- Tool calling y function calling: 98,9% (89/90) en la prueba del autor, con 20/20 en llamadas múltiples.
- Razonamiento multi-paso y uso en agentes, con soporte de plantilla Jinja (`--jinja`) en llama-server.
- Capacidades de visión mediante el proyector mmproj BF16 sin modificar (pipeline image-text-to-text).
- Conocimiento y triaje en ciberseguridad: 90,8% en CyberMetric-500, 74,8% en CTIBench MCQ-250 y 70,0% en CTIBench CVE->CWE-100.
- Reducción deliberada del comportamiento de rechazo en peticiones técnicas de seguridad y ciberofensiva, sin añadir guardrails.
- Compatibilidad con decodificación especulativa DFlash2 en tintero y descarga de expertos MoE a VRAM limitada.

## Casos de uso

- Investigación autorizada en ciberseguridad: reproducción de exploits y análisis de vulnerabilidades en entornos de laboratorio, aprovechando la reducción de rechazos en peticiones técnicas y el conocimiento medido en CyberMetric-500 (90,8%).
- Triaje de CVE a CWE: clasificación automática de vulnerabilidades a partir de descripciones, con un 70,0% en CTIBench CVE->CWE-100 y contexto de 32.768 tokens para informes extensos.
- Ingeniería de detección: generación de reglas y firmas de detección a partir de informes de CTI, apoyada en el 74,8% de CTIBench MCQ-250.
- Red teaming y simulaciones de laboratorio: el modelo mantiene un 9,6% de rechazos en modo thinking `low` sobre Q4_K_M con 0/104 falsos rechazos en peticiones benignas, lo que reduce la fricción en pruebas autorizadas.
- Asistente de código en pipelines de CI/CD: 37,5% en LiveCodeBench difícil y 98,9% en tool calling permiten integrarlo como agente que invoca herramientas de análisis estático o ejecuta comandos en un entorno controlado.
- Atención al cliente o asistencia técnica multi-turno: contexto de 32.768 tokens y soporte de tres idiomas (en, es, zh) para conversaciones largas con historial acumulado.
- Análisis de documentos e imágenes: el proyector de visión permite extraer información de capturas, diagramas de red o paneles de herramientas de seguridad.
- Despliegue en estaciones de trabajo con VRAM limitada: la variante Q3_K_M (26,6 GB) con descarga de expertos a 12 GB de VRAM permite ejecutar el modelo en equipos de 32 GB de RAM más GPU de consumo.

## Benchmarks y rendimiento

Resultados publicados por el autor, evaluados en modo greedy (`temperature = 0`) sobre `Qwen4-35B-A3B-Cyber-Q4_K_M.gguf`:

| Benchmark | Cyber (Q4_K_M) | Stock Qwen4-35B-A3B | OpenUncensored |
|---|---|---|---|
| MMLU-Pro | 57,0% (114/200) | 55,0% | 51,0% |
| Tool calling | 98,9% (89/90), 20/20 multi-call | 94,4% | no disponible |
| LiveCodeBench difícil | 37,5% (12/32) | 40,6% | 18,8% |
| CyberMetric-500 | 90,8% (454/500) | no disponible | no disponible |
| CTIBench MCQ-250 | 74,8% (187/250) | no disponible | no disponible |
| CTIBench CVE->CWE-100 | 70,0% (70/100) | no disponible | no disponible |

Métricas adicionales del LoRA de 74 MB: 3,1% de rechazos en modo `low`, 0% de falsos rechazos en peticiones benignas y 53,0% en MMLU-Pro. En modo thinking `low` sobre Q4_K_M: 9,6% de rechazos, 0/104 falsos rechazos, 0 bucles y 0 respuestas vacías. En modo no-thinking (`off`): 11,5% de rechazos en greedy. No se han publicado en la información disponible resultados de benchmarks del modelo base en GSM8K ni HumanEval.

## Requisitos de hardware

- VRAM estimada para inferencia (según fichero, con descarga parcial de expertos):
  - Q3_K_M: 26,6 GB en disco; pensado para 32 GB de RAM más 12-16 GB de VRAM con offload.
  - IQ4_XS: 29,7 GB; cuantización 4 bits compacta con imatrix.
  - Q4_K_M: 30,6 GB; recomendado como opción diaria, con kernel MoE fusionado y DFlash2 en tintero.
  - Q5_K_M: 36,8 GB; para 48 GB de memoria unificada.
  - Q6_K: 40,7 GB; para 64 GB de memoria unificada, casi sin pérdida.
  - Q8_0: 55,2 GB en dos partes; para 64-128 GB de memoria unificada.
- GPU recomendadas: no se especifican modelos concretos en la información; los tamaños sugieren A100 80 GB, H100, o configuraciones multi-GPU para las variantes altas.
- GPU de consumo: la variante Q3_K_M con offload de expertos a 12 GB de VRAM está diseñada para GPUs de escritorio de 12 GB o más; el resto requiere más VRAM o memoria unificada.
- Opciones de despliegue: llama.cpp (`llama-server`), tintero (con decodificación especulativa DFlash2 y offload de expertos) y Ollama (parámetros de muestreo documentados).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber-GGUF | 55,5B totales | 32.768 configurado | Apache 2.0 | GGUF, LoRA GGUF | Abliteration para ciberseguridad; MMLU-Pro 57,0% en Q4_K_M |
| Qwen/Qwen4-35B-A3B (stock) | 55,5B totales | no disponible | Apache 2.0 (según base) | safetensors, GGUF oficial | Referencia sin editar; MMLU-Pro 55,0%, tool calling 94,4%, LiveCodeBench 40,6% |
| OpenUncensored (variante citada) | no disponible | no disponible | no disponible | no disponible | MMLU-Pro 51,0%, LiveCodeBench 18,8% |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo reduce intencionadamente los rechazos en peticiones de seguridad ofensiva y no añade guardrails; el autor advierte explícitamente de no desplegarlo sin filtro a usuarios finales no confiables.
- Riesgo de alucinación inherente al modelo base; no se documentan medidas adicionales de mitigación.
- El modo no-thinking (`off`) mantiene un 11,5% de rechazos parciales en greedy, superior al 9,6% del modo thinking `low`.
- La edición abliteration puede degradar capacidades generales: LiveCodeBench baja de 40,6% a 37,5% respecto al stock.
- Idiomas limitados a inglés, español y chino; no se documenta cobertura adicional.
- Contexto configurado de 32.768 tokens en los ejemplos; no se especifica el máximo nativo del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de guardrails traslada al desplegador la responsabilidad sobre el uso y el cumplimiento normativo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de los benchmarks publicados por el autor.
- La fecha de creación del repositorio (2026-12-07) y el nombre del modelo base (Qwen4) no coinciden con lanzamientos públicos verificables en la información disponible; conviene verificar la procedencia antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF
- Modelo base (ajustado): https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tintero (runtime): https://github.com/GodGMN/tintero
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
