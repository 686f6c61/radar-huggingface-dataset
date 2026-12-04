# surogate/Surogate3.7-35B-A3B-NVFP4

## Resumen

Surogate 3.7 35B-A3B NVFP4 es la exportación cuantizada en NVFP4 del modelo Surogate 3.7, desarrollado por Surogate (Invergent AI) sobre la arquitectura de Qwen3.5-35B-A3B-Base. Se trata de un modelo de mezcla de expertos (MoE) orientado específicamente a aplicaciones agénticas empresariales: flujos de trabajo conectados a herramientas, interacciones estructuradas y tareas complejas que se desarrollan en múltiples pasos. El modelo activa aproximadamente 3B parámetros por token sobre un total de ~35B, lo que lo hace eficiente en inferencia.

La relevancia de esta variante concreta es su formato de pesos NVFP4 combinado con proyecciones FP8 y una torre de visión en BF16, diseñado para ejecutarse en GPUs Blackwell de clase RTX (serie RTX 50, RTX PRO 6000, DGX Spark). Incluye una cabeza MTP (multi-token prediction) que permite decodificación especulativa y un contexto nativo de 262.144 tokens extensible a 1.048.576 mediante YaRN con factor 4.

El modelo se presenta como soporte para el despliegue local de la plataforma Surogate, con capacidad de acomodar hasta 8 usuarios agénticos concurrentes en un único DGX Spark con contexto de 1M. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe) con atención lineal, cabeza MTP y torre de visión |
| Parametros totales | 19.845.695.344 (según safetensors; ~35B según nomenclatura del autor) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 262.144 nativo; 1.048.576 con YaRN factor 4 |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), FP8 (atención, atención lineal, cabeza de salida), BF16 (torre de visión) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, 8-bit), con `model_mtp.safetensors` separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-35B-A3B-Base y aplica un post-entrenamiento intensivo con objetivo agéntico: fine-tuning y RL centrados en comportamientos necesarios para flujos de trabajo conectados a herramientas y de múltiples etapas. La arquitectura combina capas de atención estándar con atención lineal, una torre de visión para entrada de imágenes y una cabeza MTP que habilita decodificación especulativa con tokens borrador. El modelo fue entrenado en precisión FP4 sobre equipos con GPUs NVIDIA RTX 5090 usando el motor propio Surogate.

La innovación técnica destacable es la combinación de cuantización NVFP4 para los expertos enrutados con FP8 para las proyecciones de atención y salida, lo que reduce el espacio ocupado manteniendo la torre de visión en BF16 para preservar calidad multimodal. La cabeza MTP incluida permite servir con especulación de 2 tokens borrador, y el motor Surogate soporta caché KV en FP8, caché de prefijos en RAM del sistema y offload del codificador de visión. No se dispone de datos sobre el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto y razonamiento multi-paso con contexto largo de hasta 1M tokens.
- Capacidades multimodales de entrada imagen-texto mediante torre de visión.
- Tool calling y function calling con selección automática de herramientas (`--enable-auto-tool-choice`).
- Comportamiento agéntico: descomposición de tareas, interacción con herramientas y ejecución estructurada.
- Razonamiento con retención de modo pensamiento (`--thinking-retention all`).
- Decodificación especulativa mediante cabeza MTP con tokens borrador configurables.
- APIs compatibles con OpenAI y Anthropic a través del motor Surogate.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistentes empresariales locales: el modelo puede desplegarse íntegramente en un DGX Spark con contexto de 1M y atender hasta 8 usuarios agénticos concurrentes, adecuado para organizaciones que requieren que los datos no salgan de su infraestructura.
- Automatización de flujos de trabajo con herramientas: gracias al tool calling y a la selección automática de herramientas, puede orquestar pipelines que combinen inferencia con APIs externas, bases de datos o sistemas internos.
- Agentes de operaciones empresariales: su entrenamiento orientado a descomposición de tareas y ejecución estructurada lo hace adecuado para tareas administrativas multi-etapa como gestión de tickets o procesos de aprobación.
- Análisis de documentos con imágenes: la torre de visión permite procesar documentos escaneados o capturas junto con texto en tareas de extracción y resumen.
- Asistencia en desarrollo de software: con resultados de 78.0 en SWE-bench Verified, puede integrarse en flujos de resolución de issues y generación de parches dentro de pipelines de CI/CD.
- Automatización de comercio electrónico: con 39.4 en CommerceAgentBench, puede gestionar consultas de producto, comparativas y flujos de compra asistida.
- Terminal y entornos de línea de comandos: con 76.4 en Terminal-Bench 2.1, puede operar tareas de shell y administración de sistemas dentro de agentes controlados.
- Despliegue en hardware de consumo: al caber en una RTX 5090 de 32 GB con contexto de 262k, permite prototipar agentes localmente antes de escalar a infraestructura mayor.

## Benchmarks y rendimiento

| Benchmark | Surogate3.7-35B-A3B | DeepSeek V4 Flash (0731) | GLM-5.2 | Ornith-1.5-35B-A3B | LFM2.5-24B-A2B | MiniCPM-V-4.7-35B-A3B | Sage-A1.5-35B-A3B |
|---|---|---|---|---|---|---|---|
| AutomationBench | 34.3 | 25.1 | 28.0 | 18.5 | 27.69 | 2.7 | 8.7 |
| Terminal-Bench 2.1 | 76.4 | 82.7 | 82.7 | 58.4 | 13.5 | 31.5 | 60.6 |
| BFCL v4 | 68.7 | 67.3 | 70.3 | 68.5 | 65.01 | 60.06 | 55.5 |
| IFEval | 94.1 | 92.5 | 93.9 | 81.8 | 96.75 | 89.6 | 92.9 |
| SWE-bench Verified | 78.0 | 79.7 | 78.7 | 79.0 | 51.00 | 54.6 | 76.2 |
| OfficeQA Pro | 51.9 | 46.6 | 66.20 | 45.9 | 3.0 | 18.0 | 45.1 |
| τ²-Bench | 93.4 | 95.2 | 99.4 | 81.5 | 72.1 | 84.65 | 81.8 |
| Claw-Eval (average) | 82.4 | 79.7 | 81.60 | 64.40 | 60.8 | 75.1 | 77.3 |
| GPQA Diamond | 91.4 | 88.1 | 91.2 | 89.2 | 74.42 | 77.8 | 87.4 |
| EnterpriseOps-Gym | 38.1 | 43.3 | 42.7 | 28.8 | 12.1 | 28.6 | 29.2 |
| WildClawBench | 54.6 | 33.2 | 52.14 | 45.91 | 9.4 | 35.3 | 50.0 |
| CommerceAgentBench | 39.4 | 38.4 | 39.30 | 37.40 | 1.9 | 14.0 | 25.2 |

Nota del autor: en Terminal-Bench 2.1, las tareas que fallaron al primer intento se ejecutaron una vez más con límite de 3 horas; una tarea cuenta como superada si cualquiera de los dos intentos lo logró (el primer intento por sí solo: 61.8).

## Requisitos de hardware

- VRAM estimada: el modelo cabe en una RTX 5090 de 32 GB con contexto de 262.144 tokens y caché KV en FP8 (capacidad de caché de ~450.000 tokens compartidos entre peticiones).
- GPU recomendadas: RTX 5090, RTX PRO 6000 Blackwell, DGX Spark (Blackwell). El formato NVFP4 está diseñado específicamente para GPUs Blackwell.
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB) con contexto de 262k. Para contexto de 1M se requiere DGX Spark.
- Despliegue: motor Surogate (instalación en Linux x86_64 con CUDA 13, driver 580 o superior, o DGX Spark). Expone APIs compatibles con OpenAI y Anthropic. No se mencionan vLLM, llama.cpp u Ollama en la información disponible.
- Latencia y throughput: no disponibles de forma numérica. Se indica capacidad de hasta 8 usuarios agénticos concurrentes en DGX Spark con contexto de 1M y `--max-num-seqs 16`.
- Offload: `--offload-vision` mantiene los pesos del codificador de imagen en RAM del sistema; `--prefix-cache-host-gb 8` reserva caché de prefijos en RAM del host.
- Decodificación especulativa: `--spec mtp --draft-tokens 2 --spec-max-lanes all`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento destacado |
|---|---|---|---|---|---|
| Surogate3.7-35B-A3B | ~35B totales, ~3B activos | 262k nativo / 1M YaRN | Apache 2.0 | Hugging Face (NVFP4 y BF16) | AutomationBench 34.3, WildClawBench 54.6, GPQA 91.4 |
| DeepSeek V4 Flash (0731) | no disponible | no disponible | no disponible | no disponible | Terminal-Bench 82.7, τ²-Bench 95.2 |
| GLM-5.2 | no disponible | no disponible | no disponible | no disponible | OfficeQA Pro 66.2, τ²-Bench 99.4 |
| Ornith-1.5-35B-A3B | ~35B (A3B) | no disponible | no disponible | no disponible | SWE-bench 79.0, Terminal-Bench 58.4 |

## Limitaciones y advertencias

- El autor advierte explícitamente que el enfoque de post-entrenamiento agéntico no garantiza corrección ni fiabilidad autónoma; es necesario validar el comportamiento contra las herramientas, datos y límites de seguridad propios antes de desplegar en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan tasas específicas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe.
- El formato NVFP4 está atado a GPUs Blackwell; no es portable a arquitecturas anteriores sin reconversión.
- El despliegue recomendado depende del motor Surogate; no se documenta compatibilidad con otros runtimes de inferencia.
- El contexto de 1M requiere YaRN con factor 4, lo que según el autor tiene un coste (no detallado en la información disponible).
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-35B-A3B-Base.
- El número de parámetros reportado por safetensors (19.845.695.344) difiere de la nomenclatura comercial (~35B); conviene verificar el recuento real antes de dimensionar infraestructura.

## Enlaces

- Hugging Face (NVFP4): https://huggingface.co/surogate/Surogate3.7-35B-A3B-NVFP4
- Pesos BF16: https://huggingface.co/surogate/Surogate3.7-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B-Base
- Repositorio del motor Surogate: https://github.com/invergent-ai/surogate
- Plataforma Surogate: https://surogate.ai
- Logo (assets): https://raw.githubusercontent.com/invergent-ai/surogate/refs/heads/main/assets/logo-white.svg
- Resultados de benchmarks (imagen): assets/benchmark_results.webp (relativo al repositorio del modelo)
