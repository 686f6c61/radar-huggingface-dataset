# ToxGl/ToxSB-Gen2-v1.0

## Resumen

ToxSB Gen 2 v1.0 es un modelo de generacion de texto especializado en codigo de sistemas y backend, desarrollado por ToxGl como parte de la familia abierta ToxSB v1.0 (que abarca desde 5.34B hasta 9.08B parametros). Se construye de forma secuencial sobre un tronco congelado bit-exacto de Qwen/Qwen3.5-4B, preservando intactos los tensores del modelo base y de la generacion anterior (426/426 tensores del tronco de texto verificados por SHA-256), lo que el autor denomina "zero-forgetting". El modelo declara 6.478 millones de parametros totales y un rango de 4.2B a 5.3B parametros activos, lo que sugiere una arquitectura de mezcla de expertos (MoE) con enrutamiento modular sobre el tronco denso de Qwen.

El modelo resuelve el problema de especializar un LLM generalista en tareas concretas de ingenieria de software (C ISO, Python, TypeScript y SQL backend) sin degradar las capacidades del modelo original. Es relevante para desarrolladores que necesitan un modelo pequeno, desplegable en GPU de consumo (desde 6 GB de VRAM en cuantizacion INT4), con soporte de tool calling y modo de razonamiento, y con un pipeline propio de cuantizacion automatica segun la VRAM disponible.

La familia se distribuye bajo licencia Apache 2.0, soporta ingles y ruso, y se integra con transformers mediante `trust_remote_code=True` o con el servidor OpenAI-compatible propio del autor (`toxsb serve`), que ademas configura harnesses de agentes como Hermes, OpenCode, Cline, Roo, Continue y Aider.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con tronco denso congelado (Qwen3.5-4B) y modulos de enrutamiento modular tipo MoE |
| Parametros totales | 6.478.631.072 (6.48B) |
| Parametros activos | ~4.2B–5.3B (segun el autor) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, int8 (W8A16), int4_mixed, int4_g32, int4 (INT4 g64 + INT8 lm_head), nf4 (GPUs legacy sm < 8.0) |
| Idiomas soportados | Ingles (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 13.0 GB); requiere codigo custom (`trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte de un tronco Qwen/Qwen3.5-4B congelado de forma bit-exacta: los 426 tensores del tronco de texto y los tensores de la generacion anterior (Gen 1) se preservan con verificacion SHA-256, de modo que el conocimiento general y las capacidades previas no se degradan durante el ajuste. Sobre ese tronco se anaden modulos de enrutamiento modular (etiquetados como MoE) que elevan el total a 6.48B parametros, con un rango de activacion de aproximadamente 4.2B a 5.3B. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO; esa informacion no esta disponible.

La innovacion tecnica destacable es el enfoque de "zero-forgetting": en lugar de reentrenar el modelo completo, se congela el tronco y se anaden capacidades especializadas, verificables criptograficamente. El autor publica un script de verificacion de integridad (`verify/verify_integrity.py`) que comprueba la preservacion bit-exacta frente al modelo base. Ademas, el modelo incluye un pipeline de cuantizacion automatica por VRAM (`--quant auto`) con kernels nativos en NVIDIA CUDA (sm >= 8.0) sin compilacion C++, y soporte de modo de razonamiento mediante plantilla de chat (`enable_thinking=True`).

## Capacidades

- Generacion de codigo especializado en C ISO, Python, TypeScript y SQL backend (capas de repositorio, pooling de conexiones, modo WAL en SQLite, entre otros).
- Razonamiento multi-paso con modo thinking activable mediante la plantilla de chat (etiquetas think).
- Soporte de tool calling / function calling, integrable en harnesses de agentes (Hermes, OpenCode, Cline, Roo, Continue, Aider).
- Capacidades conversacionales multi-turno.
- Generacion de codigo con contexto de backend y sistemas (no orientado a frontend ni a tareas generales de vision o audio).
- Capacidades multilingues limitadas a ingles y ruso.
- Cuantizacion automatica adaptativa segun la VRAM de la GPU, con preservacion de fidelidad cercana a BF16 en el tier int4_mixed.

## Casos de uso

- Generacion de capas de acceso a datos en produccion: el modelo puede producir codigo Python con pooling de conexiones, modo WAL y consultas parametrizadas para SQLite, tarea para la que fue explicitamente ajustado y evaluado en BIRD-SQLite.
- Asistente de codigo en IDE mediante integracion con Aider, Continue o Cline: el servidor OpenAI-compatible (`toxsb serve gen2`) permite conectar el modelo a harnesses de agentes sin infraestructura adicional.
- Generacion de codigo C de sistemas con verificacion de no regresion: el modelo mantiene las capacidades de C de la generacion anterior (McEval-C paso de 44.0% a 62.0%), lo que lo hace adecuado para tareas de sistemas donde no se puede permitir olvido catastrofico.
- Automatizacion de tareas backend en TypeScript: con un 82.4% en MultiPL-E TS, es util para generar endpoints, servicios y utilidades de backend en pipelines de CI/CD.
- Razonamiento sobre esquemas SQL y generacion de consultas complejas: el salto en BIRD-SQLite (de 12.0% a 17.3%) lo hace viable para asistentes de analitica que traducen preguntas en lenguaje natural a SQL sobre esquemas desconocidos.
- Despliegue en estaciones de trabajo con GPU de consumo: con cuantizacion int4 cabe en 6 GB de VRAM a 86.5–97.8 tok/s en una RTX 3080, lo que permite usar el modelo como asistente local de codigo sin depender de la nube.
- Evaluacion de integridad de pesos en entornos regulados: el script de verificacion SHA-256 permite auditar que el tronco base no ha sido alterado, util en contextos donde se exige trazabilidad del modelo.

## Benchmarks y rendimiento

Resultados medidos en BF16 puro bajo harnesses y presupuestos de tokens identicos, comparados con el Qwen3.5-4B congelado:

| Benchmark | Qwen3.5-4B congelado | ToxSB Gen 2 v1.0 | Delta |
|---|---:|---:|---|
| Backend combinado (621 tareas) | 309/621 (49.8%) | 328/621 (52.8%) | +19 (p = 0.0344) |
| HumanEval+ (164, 2304t) | 136/164 (82.9%) | 139/164 (84.8%) | +3 |
| MultiPL-E TS (159, 2304t) | 130/159 (81.8%) | 131/159 (82.4%) | +1 |
| BigCodeBench-Hard (148, 3072t) | 27/148 (18.2%) | 32/148 (21.6%) | +5 (+3.4 pp) |
| BIRD-SQLite (150, 2304t) | 18/150 (12.0%) | 26/150 (17.3%) | +8 (+5.3 pp) |
| McEval-C (50, 2304t) | 22/50 (44.0%) | 31/50 (62.0%) | Sin olvido de la generacion previa |

Rendimiento de inferencia en RTX 3080 10GB (Windows nativo, HTTP SSE) sobre el modelo Gen 4 (Gen 2 corre igual o mas rapido con 1.7–5.2 GB menos de VRAM): int4 86.5–97.8+ tok/s, int4_g32 ~80–90+ tok/s, int4_mixed 70.3–75.2+ tok/s, int8 ~55–75+ tok/s, bf16 con throughput nativo CUDA-Graph.

## Requisitos de hardware

- VRAM estimada para inferencia: ~4.6 GB en int4 (6 GB de GPU), ~4.9 GB en int4_g32 (8 GB), ~5.7 GB en int4_mixed (10–12 GB), ~7.5 GB en int8 (16 GB), ~13.0 GB en bf16 (24+ GB).
- GPU recomendadas: RTX 3060/4050 Laptop (6 GB), RTX 3070/4060 8G, RTX 3080 10G/3060 12G/4070 12G, RTX 4060 Ti 16G/4080/5080, RTX 3090/4090/5090 y A100 para BF16.
- Cabe en GPU de consumo: si, desde una RTX 3060 de 6 GB con cuantizacion int4.
- GPUs legacy (sm < 8.0, RTX 20xx): requieren `pip install 'toxsb[legacy-gpu]'` y cuantizacion nf4 (~4.6 GB).
- Opciones de despliegue: `toxsb serve` (servidor OpenAI-compatible con cuantizacion automatica), transformers con `trust_remote_code=True`. No compatible con llama.cpp, Ollama ni GGUF en el estado actual.
- Plataformas verificadas: NVIDIA CUDA (Windows nativo sin WSL y Linux). AMD ROCm y Apple Silicon MPS marcados como experimentales.
- Latencia y throughput: 70–98 tok/s segun tier de cuantizacion en RTX 3080 10GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| ToxSB Gen 2 v1.0 | 6.48B totales (~4.2–5.3B activos) | no disponible | Codigo backend y sistemas (C, Python, TS, SQL) | Apache 2.0 | transformers custom, `toxsb serve`; no GGUF/Ollama |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Proposito general | Apache 2.0 | transformers, ecosistema amplio |
| ToxSB Gen 1 (misma familia) | 5.34B | no disponible | Codigo (generacion previa) | Apache 2.0 | transformers custom, `toxsb serve` |
| ToxSB Gen 4 (misma familia) | 9.08B | no disponible | Codigo backend y sistemas (generacion superior) | Apache 2.0 | transformers custom, `toxsb serve` |

La comparativa con alternativas externas de la misma categoria (modelos de codigo de 4–7B como Qwen2.5-Coder o DeepSeek-Coder) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Techo de conocimiento general: al estar el tronco congelado criptograficamente, el conocimiento general no relacionado con codigo es identico al de Qwen3.5-4B.
- Formato de runtime: los modulos de enrutamiento custom no son compatibles con GGUF, llama.cpp ni Ollama; obliga a usar `toxsb serve` o transformers con `trust_remote_code=True`.
- Alcance de plataforma: verificado fisicamente solo en NVIDIA CUDA (Windows nativo y Linux); ROCm y Apple Silicon son experimentales.
- Idiomas limitados a ingles y ruso; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente a los LLM, no cuantificado en la model card.
- Sesgos conocidos: no documentados en la informacion disponible.
- Modelo con 0 descargas y 0 likes en el momento de la ficha; madurez y soporte de la comunidad no demostrados.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia de codigo custom (`trust_remote_code=True`) implica ejecutar codigo del autor, lo que requiere revision de seguridad en produccion.
- El rendimiento en benchmarks se midio en BF16; las cifras en cuantizacion int4 pueden diferir (el autor reporta mejoras en Gen 4 con presupuestos de tokens mayores, no en Gen 2).

## Enlaces

- Hugging Face: https://huggingface.co/ToxGl/ToxSB-Gen2-v1.0
- Repositorio de la familia: https://huggingface.co/ToxGl
- GitHub (motor de inferencia, benchmarks y script de verificacion): https://github.com/GL1NoMe5/toxsb
- Logs de benchmarks por tarea: https://github.com/GL1NoMe5/toxsb/tree/main/benchmarks
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
