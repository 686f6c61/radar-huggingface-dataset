# Walkowicz/kairos-sophron-3.5-4b

## Resumen

Kairos Sophron 3.5 · 4B (GGUF) es un modelo de lenguaje especializado en ingeniería de software, desarrollado por Walkowicz como un fine-tuning del modelo base NVIDIA Nemotron-Labs-Dory1.0-4B-BF16. Está orientado a tareas de edición de código, generación de código limpio y verificación, con un pipeline de entrenamiento de tres etapas que combina SFT, DPO y RLVR con siete verificadores de ejecución. El modelo soporta inglés y portugués de Brasil, y se distribuye en formato GGUF para su uso con llama.cpp y Ollama.

Con aproximadamente 3.975 millones de parámetros, el modelo emplea la arquitectura Dory1.0 de NVIDIA, basada en nGPT con escalado recursivo de profundidad (k = 1, 2, 4) y caché KV `last_loop`. La ficha incluye una edición MLX para Apple Silicon y documentación de benchmarks y procedencia de datos. Su relevancia radica en ser un modelo compacto (4B) orientado a tareas de software con abstención epistémica calibrada, lo que permite integrarlo en entornos de desarrollo locales con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dory1.0 (nGPT con escalado recursivo de profundidad, k = 1, 2, 4) |
| Parametros totales | 3.975.229.440 (~4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (cuantizaciones específicas no detalladas) |
| Idiomas soportados | en, pt (portugués de Brasil) |
| Licencia | openmdw-1.1 (Open Model Development Workbench) |
| Formato de pesos | GGUF (edición MLX también disponible) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Dory1.0 de NVIDIA, un transformer basado en nGPT (normalized GPT) que incorpora escalado recursivo de profundidad con valores k = 1, 2 y 4. Esta característica permite ejecutar el mismo bloque de capas múltiples veces, aumentando la capacidad efectiva de razonamiento sin incrementar el número de parámetros. La caché KV `last_loop` optimiza la inferencia en modo recursivo.

El entrenamiento se realizó mediante un pipeline de tres etapas denominado "Zero-Distillation Pipeline": (1) SFT dual-mode con LoRA recurrente (r=32, tbptl=2), (2) DPO de alto contraste, y (3) GRPO con RLVR y siete verificadores de ejecución. El modelo base es NVIDIA Nemotron-Labs-Dory1.0-4B-BF16. No se detalla el número de tokens de entrenamiento ni la composición exacta del dataset, aunque la model card referencia un DATASET_CARD.md con la procedencia.

## Capacidades

- Generación y edición de código orientada a código limpio (clean code) y verificación.
- Razonamiento multi-paso con escalado recursivo de profundidad (k = 1, 2, 4).
- Abstención epistémica calibrada: el modelo puede declarar desconocimiento en lugar de alucinar.
- Soporte bilingüe inglés y portugués de Brasil.
- Capacidad de verificación de código mediante los siete verificadores usados en RLVR.
- Compatible con llama.cpp y Ollama mediante formato GGUF.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- **Revisión de código en local**: el modelo puede analizar fragmentos de código y proponer correcciones de estilo y limpieza, aprovechando su entrenamiento específico en clean code y verificación, y ejecutándose en GGUF con llama.cpp en hardware modesto.
- **Asistente de edición de código en IDE**: integrado vía Ollama o llama.cpp, el modelo puede sugerir refactorizaciones y detectar problemas de verificación en tiempo real gracias a su especialización en code-editing.
- **Generación de tests y verificación**: su entrenamiento con siete verificadores de ejecución lo hace adecuado para generar casos de prueba y comprobar la corrección de funciones en pipelines de CI/CD.
- **Documentación técnica bilingüe**: con soporte para inglés y portugués de Brasil, puede redactar documentación y comentarios de código en ambos idiomas.
- **Abstención controlada en entornos de producción**: la abstención epistémica calibrada permite usarlo en sistemas donde es preferible declarar incertidumbre antes que inventar respuestas, reduciendo el riesgo de alucinación.
- **Prototipado en Apple Silicon**: la edición MLX permite ejecutar el modelo en equipos Mac con chip de Apple para desarrollo local sin GPU dedicada.
- **Razonamiento recursivo para problemas complejos**: el escalado de profundidad (k = 4) permite aumentar la capacidad de razonamiento en tareas de depuración complejas sin cambiar de modelo.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Clean-Code Gate (suite_v1) | 26/40 (65.0%) | Held-Out: 16/20 (80.0%); k=4: 26/40 sem |
| AA-Omniscience (Full 300) | 8.3% | Acc 8.0%, Abst 7.7% (vs 0% en 3.0) |
| IFBench Strict (Full 300) | Wave 1 Live | Datos no disponibles |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks estándar en la información disponible. La model card referencia un archivo BENCHMARK.md con la auditoría completa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de ~4B en GGUF, las cuantizaciones típicas (Q4_K_M, Q5_K_M, Q8_0) requieren aproximadamente entre 2.5 y 4.5 GB de VRAM, aunque estos valores no están confirmados en la información proporcionada.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: previsiblemente sí en GPUs con 6-8 GB de VRAM o más, pero no confirmado en la información disponible.
- Opciones de despliegue: llama.cpp, Ollama (etiquetas confirmadas), MLX (edición específica para Apple Silicon).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kairos Sophron 3.5 · 4B | ~4B | no disponible | openmdw-1.1 | GGUF, MLX |
| NVIDIA Nemotron-Labs-Dory1.0-4B-BF16 (base) | ~4B | no disponible | no disponible | BF16 |
| Alternativas de 4B para código | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: el modelo incorpora abstención epistémica calibrada (7.7% en AA-Omniscience), pero el riesgo persiste en dominios fuera de su especialización.
- Limitaciones de contexto o idioma: solo soporta inglés y portugués de Brasil; el español no está incluido. La longitud de contexto no está especificada.
- Restricciones de licencia: licencia openmdw-1.1; es necesario revisar los términos en https://openmdw.ai/license/1-1/ para uso comercial.
- Caveats para producción: el modelo está especializado en ingeniería de software; su rendimiento en tareas generales (conocimiento factual, matemáticas, etc.) es limitado (8.3% en AA-Omniscience). La ausencia de datos de benchmarks estándar dificulta la comparación objetiva.

## Enlaces

- Hugging Face: https://huggingface.co/Walkowicz/kairos-sophron-3.5-4b
- Edición MLX: https://huggingface.co/Walkowicz/kairos-sophron-3.5-4b-mlx
- Benchmark completo: https://huggingface.co/Walkowicz/kairos-sophron-3.5-4b/blob/main/BENCHMARK.md
- Dataset card: https://huggingface.co/Walkowicz/kairos-sophron-3.5-4b/blob/main/DATASET_CARD.md
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16
- Paper de referencia (arxiv:2312.12450): https://arxiv.org/abs/2312.12450
