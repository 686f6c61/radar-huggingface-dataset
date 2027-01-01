# zooai/zen7-cyber-35b-a3b-nvfp4

## Resumen

Zen 7 Cyber 35B-A3B NVFP4 es un modelo de lenguaje especializado en ciberseguridad defensiva, análisis de vulnerabilidades e ingeniería de detección, desarrollado por Hanzo AI y distribuido como edición abierta de investigación por la Zoo Labs Foundation (organización 501(c)(3)). Pertenece a la familia Zen 7 de arquitectura MoE híbrida y se deriva del modelo base `zenlm/zen7-35b-a3b-nvfp4`, sobre el que se fusionan tensores de especialista adicionales.

El modelo cuenta con 35.000 millones de parámetros totales y 3.000 millones activos por token, lo que lo hace viable en despliegues con requisitos de memoria moderados frente a modelos densos del mismo tamaño. Integra etiquetas específicas de seguridad, MCP (Model Context Protocol) y capacidades image-text-to-text, lo que apunta a un uso en pipelines de análisis de documentos técnicos, informes de incidentes y automatización de tareas de seguridad asistidas por herramientas.

Su relevancia actual radica en la combinación de especialización vertical en ciberseguridad con cuantización NVFP4 de NVIDIA y una licencia Apache 2.0 permisiva, lo que permite uso comercial, adaptación y distribución derivada sin restricciones copyleft. El repositorio ocupa 46,9 GB en 8 archivos (7 shards de pesos más el archivo de pesos recurrentes complementario).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida (qwen4_moe), 40 capas, 256 expertos enrutados con 8 activos por token, `ple_layer_ids = [2]` |
| Parametros totales | 35B (según el nombre del modelo) |
| Parametros activos | 2B–3B (aproximadamente 3B, según el sufijo A3B) |
| Longitud de contexto | 1.048.576 posiciones máximas (`max_position_embeddings` en `config.json`) |
| Tipos de cuantizacion | NVIDIA NVFP4 (FP4), etiqueta "8-bit" y "modelopt" en los tags |
| Idiomas soportados | inglés ("en") y multilingüe (etiqueta genérica "multilingual") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (124.267 tensores en 7 shards, 46.877.916.172 bytes; más `extras/zen7_loop_weights.safetensors` de 24.549.824 bytes) |

## Arquitectura y entrenamiento

La arquitectura es una MoE híbrida de tipo `qwen4_moe` con 40 capas, 256 expertos enrutados y 8 expertos activos por token. Incorpora `ple_layer_ids = [2]`, un mecanismo de capa de recurrencia ("ple" / loop weights) complementado con el archivo `extras/zen7_loop_weights.safetensors` (24,5 MB), que sugiere una estructura de procesamiento iterativa o recurrente sobre la capa 2. El modelo base `zenlm/zen7-35b-a3b-nvfp4` sirve como backbone de expertos compartidos, sobre el que se añaden 57 tensores densos de especialista fusionados (delta de especialista) para la tarea de ciberseguridad.

La cuantización NVFP4 (NVIDIA FP4 con ModelOpt) reduce los pesos a cuatro bits con escalas de grupo, lo que permite almacenar 35B de parámetros en alrededor de 47 GB (frente a los ~70 GB que ocuparía un modelo de 35B en BF16). El modelo tiene soporte para hasta 1.048.576 posiciones de contexto máximo, considerablemente más que la mayoría de modelos de su tamaño.

No se dispone en la información proporcionada de datos detallados sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF/DPO o técnicas de decodificación especulativa. La model card cita [zenlm.io/benchmarks](https://zenlm.io/benchmarks) para resultados de HIP-0311 SEI v1.0 y RSI Bench, así como un explorador de diagnósticos (Satori Witness Explorer) y pruebas formales verificadas por máquina en [proofs.hanzo.ai](https://proofs.hanzo.ai), pero los datos concretos no aparecen en el material suministrado.

## Capacidades

- Generación de texto y conversación multi-turno, con soporte en inglés y capacidades multilingües genéricas.
- Análisis de ciberseguridad defensiva: análisis de vulnerabilidades e ingeniería de detección (tags `cybersecurity`, `security`).
- Soporte de MCP (Model Context Protocol) para integración con herramientas externas y uso asistido por agentes.
- Capacidad image-text-to-text (pipeline declarado en la model card), orientada a entradas mixtas de imagen y texto.
- Razonamiento multi-paso orientado a tareas de análisis técnico y diagnóstico.
- Capacidad de función/herramienta (tool calling) implícita a través del soporte MCP.
- Compatible con inferencia en motores Hanzo Engine y vLLM con `--trust-remote-code`.

## Casos de uso

- **Análisis de informes de vulnerabilidad**: dado un CVE, un informe de escaneo o un boletín de seguridad, el modelo resume el impacto, clasifica la severidad y propone mitigaciones, aprovechando su especialización en seguridad y su ventana de contexto de hasta 1.048.576 posiciones para manejar informes extensos.
- **Ingeniería de detección**: generar y refinar reglas de detección (Sigma, YARA, Suricata) a partir de descripciones de amenazas o indicadores de compromiso, usables en pipelines SOC automatizados.
- **Triage de incidentes asistido por MCP**: integrar el modelo en un flujo de trabajo con servidores MCP para consultar registros, bases de datos de CVEs o repositorios internos y producir resúmenes de incidente accionables.
- **Análisis de código fuente con foco en seguridad**: revisar parches, commits o pull requests en busca de patrones inseguros, inyecciones, deserializaciones peligrosas o malas prácticas de validación.
- **Generación de documentación técnica de seguridad**: redactar procedimientos, runbooks y playbooks a partir de notas de ingeniería o capturas de pantalla (image-text-to-text).
- **Chatbot especializado de soporte a desarrolladores**: asistente con contexto largo para responder preguntas sobre controles, OWASP, cumplimiento o policies internas, con capacidad multilingüe básica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card enlaza a [zenlm.io/benchmarks](https://zenlm.io/benchmarks) (HIP-0311 SEI v1.0 y RSI Bench), [zenlm.io/witness](https://zenlm.io/witness) y [proofs.hanzo.ai](https://proofs.hanzo.ai), pero las cifras concretas no están incluidas en el material suministrado.

## Requisitos de hardware

- **VRAM estimada**: el repositorio ocupa 46,9 GB en pesos NVFP4. La inferencia en FP4 requiere un mínimo de ~48-52 GB de memoria (pesos + buffers de KV cache, que con contexto muy largo pueden crecer de forma significativa).
- **GPU recomendadas**: NVIDIA H100 (80 GB) o H200 para uso cómodo en contexto largo; B200 para NVFP4 nativo con mayor rendimiento; A100 (80 GB) si el motor soporta FP4 emulado; L40S (48 GB) apenas suficiente para pesos con contextos cortos.
- **Consumer GPU**: no cabe en GPUs consumer (RTX 4090 tiene 24 GB, insuficiente para ~47 GB de pesos). En un par o trío de RTX 4090 (72 GB total) podría hacerse con sharding y cuantización adicional, pero no es un caso soportado de forma estándar.
- **Opciones de despliegue**: Hanzo Engine (`hanzo-engine serve -m zooai/zen7-cyber-35b-a3b-nvfp4 --port 36906`) y vLLM (`vllm serve zooai/zen7-cyber-35b-a3b-nvfp4 --trust-remote-code`). No se indica soporte para llama.cpp, Ollama o TGI, y el formato NVFP4 es específicamente NVIDIA/modelopt, por lo que las opciones de inferencia con cuantización adicional fuera de esos motores no están documentadas.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni modelos comparables explícitos en la información disponible. Como referencia de categoría (MoE ~35B con ~3B activos), no se listan alternativas en el material.

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 7 Cyber 35B-A3B NVFP4 | MoE híbrida | 35B totales / ~3B activos | 1.048.576 | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Alucinación**: como todo LLM generativo, el modelo puede producir información errónea o inventada sobre CVEs, nombres de vulnerabilidades o referencias. Especialmente peligroso en contextos de seguridad donde un falso positivo o falso negativo tiene impacto operativo.
- **Sesgos**: no hay documentación en el material suministrado sobre composición del dataset ni posibles sesgos temporales, geográficos o de estilo. El soporte multilingüe genérico no está verificado con benchmarks específicos más allá del inglés.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y mención de cambios. Hay que respetar el archivo NOTICE que menciona atribuciones de terceros. No hay cláusulas de uso ético restrictivas añadidas, pero conviene revisar el NOTICE para detalles de atribuciones.
- **Idioma**: el entrenamiento declarado se centra en inglés ("en") y "multilingual" genérico; no hay evidencia de calidad verificada en español u otros idiomas concretos.
- **Contexto extremo**: aunque el contexto máximo declarado es de 1.048.576 posiciones, la degradación de calidad en contextos mucho más allá de los rangos típicos no está documentada con benchmarks.
- **Cuantización NVFP4**: dependiente de kernels NVIDIA (ModelOpt, vLLM, Hanzo Engine). No hay soporte portable documentado a GGUF u otros formatos, lo que limita el despliegue en hardware no NVIDIA.
- **Versión Zoo Edition**: es una edición derivada de un modelo base (`zenlm/zen7-cyber-35b-a3b-nvfp4`), con deltas de especialización fusionados; conviene verificar que las actualizaciones del modelo base no invaliden los deltas.
- **Recuento de parámetros**: la model card indica que el recuento de parámetros es sin verificar (el tamaño del repo no debe usarse directamente para inferir VRAM).

## Enlaces

- [Modelo en Hugging Face (zooai/zen7-cyber-35b-a3b-nvfp4)](https://huggingface.co/zooai/zen7-cyber-35b-a3b-nvfp4)
- [Modelo base zenlm/zen7-cyber-35b-a3b-nvfp4](https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4)
- [Modelo base zenlm/zen7-35b-a3b-nvfp4](https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4)
- [Benchmarks](https://zenlm.io/benchmarks)
- [Satori Witness Explorer](https://zenlm.io/witness)
- [Pruebas formales](https://proofs.hanzo.ai)
- [Zen LM](https://zenlm.io)
- [Hanzo AI, Inc.](https://hanzo.ai)
- [Zoo Labs Foundation](https://zoo.ngo)
- [zoo.network](https://zoo.network)
- [SHA256SUMS](https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4/raw/main/SHA256SUMS)
- [LICENSE (Apache 2.0)](https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4/raw/main/LICENSE)
- [NOTICE](https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4/raw/main/NOTICE)
