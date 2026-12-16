# zenlm/zen7-coder-35b-a3b-mlx-4bit

## Resumen

Zen7 Coder 35B-A3B MLX 4-bit es una especialización para generación de código del modelo base zenlm/zen7-35b-a3b, publicada por zenlm (Hanzo AI) bajo licencia Apache 2.0. Se distribuye en formato MLX cuantizado a 4 bits (4,523 bits por peso, 31,44 GB) específicamente para Apple Silicon, e incorpora una capa adicional de conocimiento de código propietario: un overlay PLE (Probabilistic Layer Expansion) construido sobre 863 repositorios open source, con 7.098 buckets dispersos integrados en la capa 1 en FP8.

El modelo es un Mixture-of-Experts de 35.000 millones de parámetros totales con 3.000 millones activos por token, 40 capas, 256 expertos enrutados con top-8 más un experto compartido, atención híbrida full/linear con Hyper-Connections, codificador de visión, cabeza de predicción multi-token y pesos de recurrencia embebidos de 1 a 9 pasadas. La arquitectura está diseñada para un contexto de hasta 1 millón de tokens.

Su relevancia radica en que ofrece un rendimiento declarado superior al modelo de referencia Qwen4-35B-A3B-Unbound en BF16 sobre una suite de paridad de 1.214 preguntas (87,6 % frente a 84,8 %), con HumanEval del 90,9 %, en un paquete de 4 bits ejecutable en hardware Apple con un consumo de memoria muy reducido (0,85-7,67 GiB RSS en M4 Max según el autor). Está orientado a coding agéntico, uso de herramientas MCP y despliegue local en estaciones de trabajo Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (Qwen4 MoE), 40 capas, 256 expertos enrutados con top-8 + experto compartido, atención híbrida full/linear con Hyper-Connections, cabeza de predicción multi-token, codificador de visión, pesos de recurrencia 1-9x |
| Parametros totales | 35B (según denominación del modelo; recuento no verificado) |
| Parametros activos | 3B (según denominación del modelo; recuento no verificado) |
| Longitud de contexto | 1M tokens (arquitectura) |
| Tipos de cuantizacion | 4-bit MLX (4,523 bpw, 31,44 GB); capas densas L24..39 en 8-bit; capa 1 PLE en FP8 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 11 shards), 104 GB de tamaño de repo |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4 MoE con 40 capas y 256 expertos enrutados mediante top-8, más un experto compartido. Incorpora atención híbrida que combina capas de atención completa y lineal, Hyper-Connections, una tabla PLE (Probabilistic Layer Expansion) de n-gramas en la capa 1 en FP8, un codificador de visión, una cabeza de predicción multi-token y pesos embebidos que permiten bucles de recurrencia de 1 a 9 pasadas. La ventana de contexto arquitectónica alcanza 1 millón de tokens.

La especialización en código se logra mediante un overlay PLE de 7.098 buckets dispersos de 3-gramas sin colisiones, construidos a partir de 863 repositorios open source de Hanzo, Lux y Zoo, integrados directamente en la capa 1 en FP8 (shard `model-00001-of-00011.safetensors`). La cuantización MLX 4-bit mantiene las capas densas L24..39 en 8-bit para preservar calidad. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y código en inglés, con especialización en coding agéntico.
- Razonamiento multi-paso y modo de razonamiento configurable mediante bucles de recurrencia de 1 a 9 pasadas (`passes=1..9`, `reasoning_effort`).
- Soporte de tool calling y function calling (el autor reporta 9/9 en pruebas de llamadas a herramientas).
- Integración con MCP (Model Context Protocol) según las etiquetas del modelo.
- Capacidades de visión mediante codificador de visión integrado.
- Memoria neuronal ("neural-memory") y modo agéntico según las etiquetas del modelo.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Decodificación especulativa mediante la cabeza de predicción multi-token.

## Casos de uso

- Asistente de programación local en Apple Silicon: el modelo se ejecuta en formato MLX 4-bit con un consumo de memoria de 0,85-7,67 GiB RSS en un M4 Max 128 GB, lo que permite integrarlo en flujos de trabajo de desarrollo sin depender de la nube.
- Generación y refactorización de código en producción: con HumanEval del 90,9 % y soporte de tool calling, puede integrarse en pipelines de CI/CD para revisiones automáticas, generación de tests y corrección de errores.
- Agentes de coding autónomos: los bucles de recurrencia de 1 a 9 pasadas y el soporte de MCP permiten construir agentes que planifican, ejecutan herramientas y verifican resultados en tareas de varios pasos.
- Análisis de repositorios con contexto largo: la ventana de 1M tokens permite procesar bases de código completas o documentación extensa en una sola pasada.
- Atención al cliente técnica: el modelo puede gestionar conversaciones multi-turno con contexto largo, aunque su soporte lingüístico se limita al inglés.
- Automatización de tareas de desarrollo con visión: el codificador de visión permite interpretar capturas de pantalla, diagramas de arquitectura o interfaces para generar código correspondiente.
- Despliegue en estaciones de trabajo de investigación: la cuantización 4-bit y el bajo consumo de memoria lo hacen adecuado para prototipado rápido en equipos Apple sin GPU dedicada.

## Benchmarks y rendimiento

Evaluación sobre la suite de paridad Qwen4 de 1.214 preguntas (MMLU 500 + ARC-Challenge 300 + GSM8K 250 + HumanEval 164, greedy `temp=0.0`, thinking OFF):

| Modelo | MMLU (500) | ARC-C (300) | GSM8K (250) | HumanEval (164) | Total (1.214) | vs Qwen4-Unbound BF16 |
|---|---:|---:|---:|---:|---:|---:|
| Zen7-35B-A3B (MLX 8-bit) | 82,2 % (411) | 94,7 % (284) | 96,4 % (241) | 91,5 % (150) | 89,5 % (1.086) | +4,7 pts |
| Zen7-Coder-35B-A3B (MLX 4-bit + PLE) | 79,0 % (395) | 94,3 % (283) | 94,8 % (237) | 90,9 % (149) | 87,6 % (1.064) | +2,8 pts |
| Zen7-35B-A3B (MLX 4-bit) | 77,8 % (389) | 95,3 % (286) | 95,2 % (238) | 90,2 % (148) | 87,4 % (1.061) | +2,6 pts |
| Zen7-Cyber-35B-A3B (MLX 4-bit) | 77,0 % (385) | 94,0 % (282) | 94,4 % (236) | 89,6 % (147) | 86,5 % (1.050) | +1,7 pts |
| Qwen4-35B-A3B-Unbound (BF16) | 71,4 % | 94,0 % | 96,4 % | 91,5 % | 84,8 % (1.030) | baseline |
| Qwen4-35B-A3B-Unbound (oQ3h-MTP) | 69,0 % | 93,0 % | 96,4 % | 91,5 % | 83,6 % (1.015) | -1,2 pts |

Rendimiento de decodificación reportado por el autor:

| Plataforma | Modelo / Cuantización | Pasadas | Concurrencia | Decode por stream | Decode agregado |
|---|---|---:|---|---:|---:|
| Apple M4 Max 128 GB (Metal) | Zen7-35B-A3B-mlx-4bit | 1 | live `/metrics` | 30,11 t/s | 152,80 t/s prefill |
| NVIDIA DGX Spark GB10 | 3-in-1 zen7/coder/cyber NVFP4 | 1 | c=1 / c=4 / c=8 | 26,98 / 13,57 / 9,39 t/s | 26,98 / 54,29 / 75,16 t/s |
| AMD Strix Halo (ROCm) | zen7 Q4_K_M + PLE | 1 | c=1 / c=4 | 46,04 / 11,54 t/s | 46,04 / 46,16 t/s |

## Requisitos de hardware

- VRAM/memoria estimada: 31,44 GB para los pesos MLX 4-bit; el autor reporta 0,85-7,67 GiB RSS en Apple M4 Max 128 GB durante inferencia.
- GPU recomendadas: Apple Silicon (M4 Max 128 GB verificado por el autor con 30,11 t/s de decodificación); el modelo base también se ejecuta en NVIDIA DGX Spark GB10 (NVFP4) y AMD Strix Halo (ROCm Q4_K_M), aunque esta variante MLX está orientada a Apple.
- Cabe en GPU de consumo: sí, en equipos Apple con memoria unificada suficiente (el repo ocupa 104 GB, los pesos 4-bit 31,44 GB).
- Opciones de despliegue: MLX (librería nativa del modelo); el autor menciona compatibilidad del overlay PLE con vLLM estándar y `hanzoai/engine` v1.7.110.
- Latencia y throughput: 30,11 t/s de decodificación y 152,80 t/s de prefill en M4 Max 128 GB según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (suite 1.214) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen7-Coder-35B-A3B MLX 4-bit | 35B totales / 3B activos | 1M tokens | 87,6 % | Apache 2.0 | Hugging Face (MLX) |
| Zen7-35B-A3B MLX 8-bit | 35B totales / 3B activos | 1M tokens | 89,5 % | Apache 2.0 | Hugging Face (MLX) |
| Zen7-35B-A3B MLX 4-bit | 35B totales / 3B activos | 1M tokens | 87,4 % | Apache 2.0 | Hugging Face (MLX) |
| Qwen4-35B-A3B-Unbound BF16 | 35B totales / 3B activos | no disponible | 84,8 % | no disponible | referencia del autor |

La variante Coder en 4-bit supera al modelo de referencia Qwen4 en BF16 en 2,8 puntos porcentuales en la suite total, con mejor MMLU (79,0 % frente a 71,4 %) y HumanEval ligeramente inferior (90,9 % frente a 91,5 %). Frente a la variante Zen7-35B-A3B MLX 4-bit sin especialización, el Coder mejora en 0,2 puntos totales, con mejoras en MMLU (+1,2) y HumanEval (+0,7) a costa de GSM8K (-0,4).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; el autor reporta 0/803 de "bleed" corporativo y 0/803 de encuadres propagandísticos en su evaluación `Propaganda_Eval`, pero estos datos provienen del propio autor y no han sido verificados de forma independiente.
- Riesgo de alucinación: no se proporcionan métricas específicas de alucinación; como todo modelo de lenguaje, existe riesgo en tareas factuales.
- Limitaciones de contexto o idioma: el modelo solo soporta inglés según el campo `language`; la ventana de 1M tokens es arquitectónica y el rendimiento efectivo a contextos muy largos no está verificado en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los repositorios OSS del overlay PLE pueden tener sus propias condiciones que conviene revisar.
- Caveats para producción: la cuantización 4-bit reduce calidad frente a 8-bit (87,6 % frente a 89,5 % en la suite del autor); el formato MLX limita el despliegue a ecosistema Apple; el tamaño del repo (104 GB) es elevado para distribución; los benchmarks y métricas de rendimiento son autoinformados por el autor y no se han verificado de forma independiente; el recuento de parámetros está sin verificar según la propia ficha de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-coder-35b-a3b-mlx-4bit
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Página del autor: https://hanzo.ai/zen7
- Organización en Hugging Face: https://huggingface.co/zenlm
