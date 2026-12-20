# zenlm/zen7-mini-35b-a3b-mlx-2bit

## Resumen

Zen 7 Mini 35B-A3B MLX 2-bit Mixed es una cuantización mixta de 2 bits del modelo base zenlm/zen7-35b-a3b, publicada por zenlm (Hanzo AI) para ejecución local en Apple Silicon mediante la librería MLX. El modelo emplea una arquitectura Mixture-of-Experts (MoE) de 35.000 millones de parámetros totales con 3.000 millones activos por token, 40 capas y 256 expertos enrutados con top-8 más un experto compartido, junto con atención híbrida full/linear, Hyper-Connections, una tabla PLE n-gram en FP8, codificador de visión, cabeza de predicción multi-token y pesos de bucle de recurrencia 1-9x. La arquitectura declara soporte de contexto de hasta 1 millón de tokens.

La cuantización mixta ocupa 23,38 GB con 3,363 bits por peso (bpw): expertos enrutados en 2 bits, capas densas de alineación L24-L39 en 8 bits y atención/experto compartido en 4 bits, lo que permite ejecutarlo en Macs de 32 GB de RAM unificada. El modelo se distribuye bajo licencia Apache 2.0, está orientado a generación de texto en inglés y se publica como release oficial v20261215-nullspace-v2f-r3.

Su relevancia actual radica en que demuestra que un MoE de 35B con capacidades de razonamiento, código y tool calling puede comprimirse a 2 bits con calidad cercana a BF16 (según los benchmarks declarados por el autor) y ejecutarse en hardware de consumo Apple Silicon, con soporte de decodificación especulativa DFlash-2 y caché KV polar de 4/3 bits para contexto de 1M tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atención híbrida full/linear, Hyper-Connections, tabla PLE n-gram FP8, codificador de visión, cabeza MTP y pesos de recurrencia 1-9x |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | 1M tokens (1.048.576) según la arquitectura declarada |
| Tipos de cuantizacion | MLX mixed 2-bit: 3,363 bpw (expertos enrutados 2-bit, capas densas L24-L39 8-bit, atención/compartido 4-bit) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 48,5 GB de tamaño de repo |

## Arquitectura y entrenamiento

El modelo es una variante cuantizada del base zenlm/zen7-35b-a3b, un MoE de 40 capas con 256 expertos enrutados (top-8) más un experto compartido. Incorpora atención híbrida entre capas full y linear, Hyper-Connections, una tabla PLE (n-gram) en FP8 en la capa 1, un codificador de visión, una cabeza de predicción multi-token (MTP) y pesos de bucle de recurrencia de 1 a 9 iteraciones. La cuantización es de tipo KL-QAT (quantization-aware training con divergencia KL) y mixta por bloques: los expertos enrutados se comprimen a 2 bits, mientras que las capas densas de alineación L24-L39 se mantienen en 8 bits y la atención y el experto compartido en 4 bits, para preservar la calidad en las capas más sensibles.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. El autor declara que la cuantización se entrenó con KL-QAT y que el checkpoint corresponde a la release v20261215-nullspace-v2f-r3. Se mencionan además innovaciones de despliegue en hanzo-engine v1.7.114: caché KV polar de 4 y 3 bits (5,31 GiB y 3,59 GiB para 1M tokens), offload de páginas frías QSA (0,295 GiB de HBM por usuario activo con 1M tokens y 9,33 ms de restauración en Metal) y decodificación especulativa DFlash-2 con fallback serial cuando hay más de una pasada.

## Capacidades

- Generación de texto y razonamiento en inglés, con modo de pensamiento (thinking) activable y `reasoning_effort=high`.
- Resolución de problemas de matemáticas y código (GSM8K, HumanEval, AIME, LiveCodeBench, SWE-bench según los benchmarks declarados).
- Soporte de tool calling y function calling, con gates declarados de 9/9 en llamadas a herramientas.
- Capacidades de agente y razonamiento multi-paso (SWE-bench Verified con hasta 14 turnos).
- Capacidades multimodales de visión mediante el codificador de visión incluido en la arquitectura.
- Soporte de contexto largo de hasta 1M tokens con caché KV comprimida.
- Integración con MCP (Model Context Protocol) según las etiquetas del modelo.
- Predicción multi-token (MTP) y recurrencia 1-9x para cómputo adaptativo.
- Capacidades multilingües limitadas al inglés (idioma declarado: en).

## Casos de uso

- Asistente de código local en Mac: el modelo puede generar y revisar código Python con 91,5% en HumanEval (MLX 8-bit) y 45,0% en SWE-bench Verified, integrándose en editores o pipelines locales sin conexión a la nube gracias a su tamaño de 23,38 GB.
- Atención al cliente y conversaciones multi-turno: su ventana de 1M tokens permite mantener historiales extensos y documentos de referencia sin truncar, con caché KV polar que reduce el consumo a 5,31 GiB (4-bit) o 3,59 GiB (3-bit).
- Agentes autónomos con tool calling: soporta function calling y razonamiento multi-paso, adecuado para orquestar llamadas a APIs y tareas encadenadas mediante MCP.
- Razonamiento matemático y científico: con 96,4% en GSM8K y 66,7% en AIME 2025 (thinking ON), es utilizable para tutoría o resolución de problemas con verificación paso a paso.
- Análisis de documentos e imágenes: el codificador de visión permite extraer información de capturas o diagramas combinada con contexto largo para informes extensos.
- Despliegue en hardware de consumo Apple Silicon: al caber en 32 GB de RAM unificada, sirve para prototipado, demos y desarrollo offline en MacBook Pro o Mac Studio.
- Evaluación de seguridad y pentesting autorizado: la variante Zen7-Cyber declara 0/8 falsos rechazos en tareas de CTF y pentesting autorizado, útil en entornos de seguridad controlados.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card para la release v20261215-nullspace-v2f-r3. La suite de paridad de 1.214 preguntas (MMLU 500 + ARC-C 300 + GSM8K 250 + HumanEval 164) se evaluó con thinking OFF y temperatura 0,0:

| Modelo | MMLU (500) | ARC-C (300) | GSM8K (250) | HumanEval (164) | Total (1.214) |
|---|---:|---:|---:|---:|---:|
| Zen7-35B-A3B (MLX 8-bit) | 82,2% | 94,7% | 96,4% | 91,5% | 89,5% |
| Zen7-Coder-35B-A3B (MLX 4-bit) | 79,0% | 94,3% | 94,8% | 90,9% | 87,6% |
| Zen7-35B-A3B (MLX 4-bit) | 77,8% | 95,3% | 95,2% | 90,2% | 87,4% |
| Zen7-Cyber-35B-A3B (MLX 4-bit) | 77,0% | 94,0% | 94,4% | 89,6% | 86,5% |
| Qwen4-35B-A3B-Unbound (BF16) | 71,4% | 94,0% | 96,4% | 91,5% | 84,8% |

Benchmarks externos con thinking ON, `reasoning_effort=high`, temperatura 0,0 y una pasada:

| Benchmark | Cobertura | Modelo probado | Resultado |
|---|---|---:|---:|
| GPQA Diamond | 198/198 | Zen7-35B-A3B-mlx-4bit | 76,3% (151/198) |
| AIME 2025 | 30/30 | zen7 v2f-r3 | 66,7% (20/30) |
| LiveCodeBench v6 | slice de 30 problemas | Zen7-35B-A3B-mlx-4bit | 46,7% (14/30) |
| SWE-bench Verified | slice de 20 en Python | zen7 v2f-r3 | 45,0% (9/20) |

Nota: los benchmarks anteriores corresponden a las variantes MLX 4-bit y 8-bit del modelo base, no directamente a la cuantización MLX 2-bit objeto de esta ficha. No se han publicado resultados de benchmarks específicos para la variante MLX 2-bit en la información disponible.

## Requisitos de hardware

- Tamaño de la cuantización: 23,38 GB (3,363 bpw), diseñada para Macs con 32 GB de RAM unificada.
- VRAM/RAM estimada para inferencia: aproximadamente 24-28 GB considerando pesos y overhead; la caché KV de 1M tokens consume 5,31 GiB (4-bit) o 3,59 GiB (3-bit) según hanzo-engine.
- GPU recomendadas: Apple Silicon (M-series) con 32 GB o más de memoria unificada. La model card también menciona soporte en NVIDIA DGX Spark GB10 (sm_121a), ROCm gfx1151 (Strix Halo) e Intel Xe2/Xe3 Vulkan, aunque la cuantización MLX está orientada a Apple Silicon.
- Cabe en GPU de consumo: sí, en Mac con 32 GB de memoria unificada. No se indica compatibilidad con GPUs NVIDIA de consumo para esta variante MLX concreta.
- Opciones de despliegue: MLX (librería nativa), hanzo-engine v1.7.114 (`hanzo model run zen7`), y según la model card el modelo base funciona en vLLM. No se menciona soporte de llama.cpp, Ollama ni TGI para esta variante MLX.
- Latencia y throughput: no disponibles de forma directa para la variante 2-bit. La model card cita 232,7 GB/s de ancho de banda sostenido en GEMV uint4 sobre DGX Spark GB10 y 9,33 ms de restauración de páginas frías en Metal, pero no throughput de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Zen7-mini-35B-A3B MLX 2-bit | 35B totales / 3B activos | 1M tokens (arquitectura) | Apache 2.0 | Hugging Face (MLX) | Cuantización mixta 2-bit, 23,38 GB |
| Zen7-35B-A3B MLX 4-bit | 35B totales / 3B activos | 1M tokens | Apache 2.0 | Hugging Face | 87,4% en suite de paridad 1.214 |
| Zen7-35B-A3B MLX 8-bit | 35B totales / 3B activos | 1M tokens | Apache 2.0 | Hugging Face | 89,5% en suite de paridad, cercano a BF16 |
| Qwen4-35B-A3B-Unbound BF16 | 35B totales / 3B activos | no disponible | no disponible | referencia del autor | 84,8% en suite de paridad |

La comparativa se limita a variantes del mismo modelo base y a la referencia Qwen4-35B-A3B-Unbound citada por el autor; no se dispone de datos de otros modelos MoE de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; la model card declara 0/803 en bleed corporativo y 0/803 en encuadres propagandísticos en su evaluación Propaganda_Eval, pero estos resultados son autoinformados por el autor.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, presenta riesgo en dominios no cubiertos por sus benchmarks.
- Limitaciones de contexto e idioma: el modelo solo declara inglés (en); el contexto de 1M tokens está soportado a nivel de arquitectura, pero el rendimiento real en ventanas muy largas no está verificado en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales.
- Caveat de cuantización: los benchmarks publicados corresponden a variantes 4-bit y 8-bit, no a la 2-bit; el rendimiento real de esta cuantización puede ser inferior y no está verificado de forma independiente.
- Alcance del recuento de parámetros sin verificar: el tamaño de pesos y la VRAM no deben inferirse del recuento de parámetros; el dato de 23,38 GB proviene de la model card.
- Dependencia de ecosistema: la variante MLX está orientada a Apple Silicon y requiere MLX o hanzo-engine; no se garantiza su funcionamiento en otros runtimes.
- Madurez: el modelo tiene 241 descargas y 0 likes en el momento de la consulta, con fecha de creación en diciembre de 2026; el soporte comunitario es limitado.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-mini-35b-a3b-mlx-2bit
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Página del proyecto: https://hanzo.ai/zen7
- API: https://api.hanzo.ai
- Instalación de hanzo-engine: https://hanzo.sh
- Organización en Hugging Face: https://huggingface.co/zenlm
