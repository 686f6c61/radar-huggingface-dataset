# WUrbane/twohop-300m

## Resumen

TwoHop 300M es una familia de modelos de lenguaje de 300 millones de parámetros publicada por el usuario WUrbane en Hugging Face, orientada a estudiar el efecto de distintos optimizadores (AdamW y Muon) tanto en el preentrenamiento como en el ajuste fino. El repositorio agrupa cuatro variantes completas en subcarpetas, cada una con su propia model card y un fichero `EXPORT.json` que documenta hiperparámetros, hashes y modelo base.

El modelo parte de bases preentrenadas de la serie `OptimizerStudy/adamw_*` o `OptimizerStudy/muon_*` y se ajusta con 682 pasos en GPU A100 con precisión tf32, comparando combinaciones de optimizador de preentrenamiento y de fine-tuning. Es relevante como experimento reproducible de investigación sobre optimizadores, no como modelo listo para producción: no hay datos publicados de benchmarks, licencia ni idiomas soportados.

El tamaño del repositorio (8,0 GB) y la estructura de subcarpetas con `EXPORT.json` sugieren un artefacto de investigación con múltiples checkpoints y metadatos de trazabilidad más que un modelo único distribuido para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (inferida de `AutoModelForCausalLM`; detalles no disponibles) |
| Parametros totales | 300 millones (según nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Variantes | 4 subcarpetas (`rrth-300m-A-adamw-lr3e-4-k1-o22`, `rrth-300m-A-muon-lr3e-3-k1-o22`, `rrth-300m-M-adamw-lr1e-4-k1-o22`, `rrth-300m-M-muon-lr3e-4-k1-o22`) |
| Pasos de fine-tuning | 682 en todas las variantes |
| Precisión de matmul | tf32 |
| Hardware de entrenamiento | A100 |
| Rotación / semilla | k1 / 20261022 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá de que los modelos se cargan con `AutoModelForCausalLM` de transformers, lo que implica un transformer decoder-only estándar. El nombre "twohop" sugiere un experimento de dos etapas (preentrenamiento y ajuste fino) con dos optimizadores posibles en cada etapa, pero la card no detalla el dataset, el número de tokens de preentrenamiento ni si hubo RLHF o DPO.

El diseño experimental es explícito: cuatro combinaciones cruzadas de optimizador de preentrenamiento (AdamW o Muon, identificado por la letra A o M en el nombre de la subcarpeta) y optimizador de fine-tuning (adamw o muon), con tasas de aprendizaje específicas por variante (3e-4, 3e-3, 1e-4, 3e-4). Todas las variantes comparten 682 pasos de ajuste, rotación k1, semilla 20261022 y entrenamiento en A100 con tf32. Cada subcarpeta incluye un `EXPORT.json` con hiperparámetros, hashes y modelo base para reproducibilidad.

## Capacidades

- Generación de texto autoregresiva mediante `AutoModelForCausalLM`.
- Ajuste fino supervisado sobre modelos base de la serie `OptimizerStudy`.
- Trazabilidad experimental: cada variante documenta hiperparámetros, hashes y modelo base en `EXPORT.json`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles (no se especifican idiomas).

## Casos de uso

- Investigación sobre optimizadores: comparar AdamW frente a Muon en preentrenamiento y fine-tuning con un modelo de 300M controlado, usando las cuatro variantes como puntos de comparación reproducible.
- Reproducción de experimentos: cargar cada subcarpeta con `subfolder=` y verificar hashes e hiperparámetros contra el `EXPORT.json` incluido.
- Estudio de tasas de aprendizaje: las variantes cubren LR de 1e-4 a 3e-3, lo que permite analizar sensibilidad al learning rate en ajuste fino.
- Benchmarking de infraestructura: modelo pequeño (300M) adecuado para medir throughput y latencia en A100 con tf32 sin coste elevado.
- Base para experimentos de destilación o poda: al ser un modelo de 300M con pesos safetensors, sirve como punto de partida para pruebas de compresión.
- Docencia y formación: ejemplo práctico de fine-tuning con transformers y de organización de repositorios multi-variante con metadatos de exportación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,6 GB para pesos de 300M, más overhead de activaciones y KV cache (no disponible la longitud de contexto para calcularlo).
- VRAM estimada en fp32: aproximadamente 1,2 GB para pesos.
- GPU recomendadas: el entrenamiento se realizó en A100 con tf32; para inferencia cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) y en CPU.
- Cabe en consumer GPU: sí, con margen amplio.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), y previsiblemente llama.cpp, Ollama o vLLM si se convierten los pesos a los formatos soportados (no se proporcionan pesos GGUF).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TwoHop 300M (WUrbane) | 300M | No disponible | No disponible | Hugging Face, 4 variantes |
| GPT-2 medium (OpenAI) | 355M | 1024 | MIT | Hugging Face |
| Pythia 410M (EleutherAI) | 410M | 2048 | Apache 2.0 | Hugging Face |
| SmolLM2 360M (Hugging Face) | 360M | 8192 | Apache 2.0 | Hugging Face |

TwoHop 300M se sitúa en la misma franja de tamaño que GPT-2 medium, Pythia 410M y SmolLM2 360M, pero a diferencia de estos no publica licencia, idiomas, contexto ni benchmarks, y su propósito declarado es la comparación de optimizadores, no el uso general.

## Limitaciones y advertencias

- Sin licencia declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor antes de cualquier despliegue.
- Sin benchmarks publicados: no hay evidencia de calidad en tareas estándar (MMLU, HumanEval, GSM8K, etc.).
- Sin idiomas ni contexto especificados: no se puede planificar integración en producción sin verificar estos datos.
- Riesgo de alucinación: inherente a un modelo de 300M sin datos de alineación documentados.
- Repositorio de 8,0 GB para modelos de 300M: probablemente incluye múltiples checkpoints y artefactos de exportación; conviene revisar qué ficheros descargar antes de clonar.
- Modelo de investigación: no hay señales de evaluación de seguridad, sesgos ni robustez.
- El nombre de la semilla (20261022) y la fecha de creación (2026-11-22) indican un experimento reciente y sin validación externa conocida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WUrbane/twohop-300m
- Modelos base referenciados en la card: `OptimizerStudy/adamw_*` y `OptimizerStudy/muon_*` (no se proporcionan URLs directas).
