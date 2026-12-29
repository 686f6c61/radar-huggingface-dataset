# Xall-AI/XaLLbi-IoN-GGUF

## Resumen
XaLLbi-IoN-GGUF es una cuantización GGUF completa en 4 bits del modelo base Qwen/Qwen4-35B-A3B, publicada por Xall-AI. Se trata de un modelo de arquitectura MoE (mezcla de expertos) con 56,38 mil millones de parámetros totales y alrededor de 3 mil millones activos por token, lo que lo sitúa en la categoría 35B-A3B.

El modelo destaca por ofrecer una ventana de contexto nativa de 1.048.576 tokens (1M) sin necesidad de cuantizaciones agresivas de 1 o 2 bits, lo que resulta relevante para tareas de razonamiento arquitectónico, depuración y auditoría de repositorios extensos. Según la telemetría publicada, el archivo IQ4_XS de 31,95 GB puede ejecutarse con 7 GB de VRAM en una RTX 3070 Ti combinando descarga de expertos en CPU (--cpu-moe), a 14,5-20 tokens por segundo.

La ficha oficial incluye una alineación de seguridad DPO+NLL bilingüe (inglés/ruso) integrada a nivel de pesos en 190 tensores compartidos de atención, SSM y expertos compartidos, manteniendo intactos los expertos enrutados. Es relevante ahora por su combinación de contexto de 1M, licencia Apache 2.0 y despliegue viable en hardware de consumo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con bloques de atención, SSM y expertos compartidos; cuantización GGUF |
| Parametros totales | 56.376.690.560 (~56,38B) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1.048.576 (1M) nativo |
| Tipos de cuantizacion | IQ4_XS (expertos enrutados), IQ4_NL (tabla PLE), F16 (190 tensores compartidos), Q6_K (salida); 0% tensores de 1-2 bits |
| Idiomas soportados | Inglés (en) y ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen4-35B-A3B y ha sido cuantizado a formatos GGUF para ejecución local con llama.cpp y Ollama. La arquitectura MoE combina bloques de atención, módulos SSM (state space models) y expertos compartidos, con aproximadamente 3 mil millones de parámetros activos por token de 56,38 mil millones totales. La tabla PLE (Per-Layer Embeddings) de 11,52 GB se almacena en IQ4_NL, los expertos enrutados (17,58 GB) en IQ4_XS y 190 tensores de seguridad/atención/SSM/expertos compartidos en F16 (1,30 GB).

El autor indica que se ha integrado de forma permanente una alineación de seguridad bilingüe (inglés/ruso) mediante LoRA DPO+NLL con rango 32 y alpha 64 sobre los 190 tensores compartidos, preservando bit a bit los expertos enrutados y la PLE. También se menciona el uso de decodificación DRY (--dry-multiplier 0.65, --dry-base 1.75) en los ejemplos de despliegue. No se dispone de información detallada sobre el dataset de entrenamiento ni sobre el número de tokens empleado en el preentrenamiento.

## Capacidades
- Generación de texto y razonamiento en cadenas de pensamiento, con opción de "fast 0-think" según la telemetría publicada.
- Programación y depuración de código, con soporte declarado para razonamiento arquitectónico y auditoría de repositorios extensos.
- Contexto de 1M tokens nativo, adecuado para documentos o codebases largos.
- Capacidad multilingüe en inglés y ruso.
- Concurrencia conversacional multi-turno (pipeline text-generation, conversational).
- Alineación de seguridad a nivel de pesos en inglés y ruso.
- Soporte de tool calling / function calling: no disponible (no se detalla en la información proporcionada).
- Capacidades de visión o audio: no disponibles.

## Casos de uso
- Auditoría de repositorios extensos: el contexto de 1M tokens permite analizar árboles completos de código sin fragmentar, y los parámetros activos de ~3B mantienen coste de inferencia bajo.
- Depuración de sistemas con razonamiento arquitectónico: la suite Aperfold 48Q está orientada a razonamiento en ingeniería y sistemas, lo que sugiere uso en análisis de fallos multicapa.
- Asistencia de programación en local: el formato GGUF con soporte de llama-server y Ollama permite integrarlo en estaciones de trabajo sin GPU de gama alta.
- Documentación técnica bilingüe inglés-ruso: la alineación bilingüe y el soporte de dos idiomas lo hacen adecuado para equipos mixtos.
- Análisis de bases de código en entornos con presupuesto limitado: 31,95 GB en disco y ~7 GB de VRAM con --cpu-moe permiten ejecutarlo en máquinas con 32 GB de RAM.
- Evaluación reproducible en ingeniería: la suite Engineering Suite 46/48 permite comparar cuantizaciones de este mismo modelo con un benchmark público.
- Generación de código en pipelines locales sin conexión: al ser GGUF con llama.cpp, se puede incrustar en scripts DevOps que no salgan de la red local.

## Benchmarks y rendimiento

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Engineering & Systems Reasoning | Aperfold 48Q Engineering Suite (Aperfold/MoA-Reasoning-Bench) | Pass@1 (%) | 95,8 | No |

La telemetría publicada por el autor desglosa el resultado como 46/48 (23/24 "Checked", 18/24 "Fast 0-think"). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada: ~7 GB en configuración --cpu-moe (según telemetría con RTX 3070 Ti 8 GB + 32 GB RAM).
- GPU recomendadas: RTX 3070 Ti 8 GB (validado); modelos con 8 GB o más pueden ejecutar con --cpu-moe; para cargar todos los expertos en GPU se necesitaría VRAM cercana al tamaño del archivo (31,95 GB).
- Cabe en GPU de consumo: sí, en RTX 3070 Ti 8 GB y superiores con descarga de expertos a CPU; no cabe entero en GPU de consumo.
- RAM recomendada: 32 GB mínimo (15-16 t/s); 48-64 GB para alcanzar hasta 20 t/s.
- Opciones de despliegue: Ollama (`ollama run hf.co/Aperfold/Dabl-1-GGUF:IQ4_XS`) y llama.cpp (`llama-server`).
- Parámetros de ejecución sugeridos por el autor: `-c 1048576 -ngl 16 --cpu-moe --load-mode mmap --fit off -fa on -ctk q4_0 -ctv q4_0 --dry-multiplier 0.65 --dry-base 1.75 --dry-allowed-length 4 --dry-penalty-last-n 512`.
- Latencia/throughput: 14,5-20 t/s en RTX 3070 Ti 8 GB + 32 GB RAM (hasta 20 t/s con 48-64 GB).

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Tamaño de archivo | Licencia |
|---|---|---|---|---|
| Dabl 1 (Aperfold) | 35B-A3B MoE | 1M | 31,95 GB | Apache 2.0 |
| Thread 1 (Aperfold) | 73B MoA, 384 expertos/bloque | 1M | 24,31 GB | no disponible |
| Fimno 1 (Aperfold) | 9B dense | 512K con YaRN | 5,64 GB | no disponible |

No se dispone de comparativas con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias
- Los resultados de benchmark son autodeclarados (verified: false) por el autor; la suite Aperfold 48Q es un benchmark propio.
- El contexto de 1M está verificado en asignación de KV cache, pero la recuperación de información en 512K-1M "requiere benchmarks dedicados"; la model card reconoce este caveat.
- Idiomas limitados a inglés y ruso; no se declara soporte de español.
- Sesgos conocidos no detallados en la información proporcionada.
- Riesgo de alucinación: estándar en modelos generativos; no se aportan métricas específicas.
- La licencia Apache 2.0 es permisiva para uso comercial; la model card remite a NOTICE.md para procedencia y modificaciones.
- La model card originalmente pertenece a Aperfold/Dabl-1-GGUF; el repo Xall-AI/XaLLbi-IoN-GGUF comparte esos datos y debe considerarse como una cuantización derivada.
- La cuantización IQ4_XS introduce pérdida de precisión frente al modelo base; no se publican datos de comparación con el modelo Qwen/Qwen4-35B-A3B sin cuantizar.

## Enlaces
- Hugging Face: https://huggingface.co/Xall-AI/XaLLbi-IoN-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Model card de referencia (Dabl-1-GGUF): https://huggingface.co/Aperfold/Dabl-1-GGUF
- Portal Aperfold: https://aperfold.vercel.app/
- Hardware guide: https://aperfold.vercel.app/#hardware
- Thread 1 Arena (Space): https://huggingface.co/spaces/Aperfold/Thread-1-Arena
- Dataset de benchmark: https://huggingface.co/datasets/Aperfold/MoA-Reasoning-Bench
- Thread 1-73B-GGUF: https://huggingface.co/Aperfold/Thread-1-73B-GGUF
- Fimno 1-9B-GGUF: https://huggingface.co/Aperfold/Fimno-1-9B-GGUF
