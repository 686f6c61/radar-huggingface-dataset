# pgarba/kraftwerk-re-bolt-e4b-v1-gguf

## Resumen

Kraftwerk RE Bolt-E4B v1 es un modelo de lenguaje especializado en ingeniería inversa y descompilación de binarios, publicado por el usuario pgarba en Hugging Face. Se trata de un ajuste fino (LoRA) sobre el modelo base NVIDIA Nemotron 3.5 Bolt E4B en precisión BF16, entrenado sobre un corpus de pseudo-C generado a partir de 25 proyectos open source con información DWARF y 6.931 pares DLL/PDB de Windows. El objetivo es asistir en tareas de análisis de binarios, como la recuperación de nombres de funciones y variables en código descompilado.

El modelo se distribuye en formato GGUF cuantizado a Q6_K (5,8 GB), lo que permite su despliegue en GPUs de consumo mediante llama.cpp o llama-server. Su principal atractivo es la relación entre calidad y eficiencia: frente a la variante Qwen3-8B v1 del mismo autor, ofrece menor latencia (2,10 s/función frente a 4,50 s/función en OSS) y menos colisiones de variables (2 frente a 26), con una F1 de subtokens ligeramente superior en OSS (0,1643 frente a 0,1452).

La relevancia actual radica en la creciente demanda de herramientas de análisis de binarios asistidas por IA para ingeniería inversa, auditoría de seguridad y recuperación de código legacy. El modelo está orientado a un caso de uso muy concreto (renombrado de funciones y variables en pseudo-C descompilado) y requiere desactivar el canal de razonamiento mediante `--reasoning-budget 0` para funcionar correctamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Gemma 4 PLE y 18 capas con KV compartida (según model card) |
| Parametros totales | No disponible (modelo base descrito como ~4,5B de cómputo activo) |
| Parametros activos | ~4,5B (según model card, "active compute") |
| Longitud de contexto | No disponible en la model card; el ejemplo de despliegue usa `--ctx-size 24576` |
| Tipos de cuantizacion | Q6_K (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | GGUF (archivo `kraftwerk-re-bolt-e4b-v1-q6_k.gguf`, 5,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA Nemotron 3.5 Bolt E4B en BF16, descrito en la model card como un modelo de aproximadamente 4,5B parámetros de cómputo activo con arquitectura Gemma 4 PLE y 18 capas con KV compartida. Sobre esta base se aplicó un ajuste fino mediante LoRA en precisión bf16 con rango `r=32` y `alpha=64`, durante 2.000 pasos.

El corpus de entrenamiento es el mismo que el utilizado para la variante Qwen3-8B v1 del mismo autor: un conjunto de pseudo-C generado a partir de 25 proyectos open source con información DWARF y 6.931 pares DLL/PDB de Windows. Este corpus está orientado específicamente a tareas de ingeniería inversa y descompilación. No se proporcionan detalles sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de pseudo-C y recuperación de nombres de funciones y variables en código descompilado.
- Análisis de binarios: el modelo está ajustado para tareas de ingeniería inversa y descompilación.
- Razonamiento con canal de pensamiento (etiquetas think), que debe desactivarse mediante `--reasoning-budget 0` para la tarea de renombrado (`runNaming`).
- Generación de salida en JSON válido (98% de validez en el conjunto de evaluación OSS).
- Capacidades multilingües: no disponibles según la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.

## Casos de uso

- Renombrado automático de funciones en pseudo-C descompilado: el modelo está entrenado específicamente para recuperar nombres de funciones a partir de código descompilado, con una F1 de subtokens de 0,1643 en OSS y 0,2017 en Windows, y una tasa de acierto exacto del 6% en OSS y 2% en Windows. Se usaría como paso posterior a la descompilación para mejorar la legibilidad del código.
- Análisis de binarios Windows: con un 93,33% de acierto exacto y F1 en nombres de variables en el conjunto de evaluación Windows, el modelo es adecuado para procesar pares DLL/PDB y recuperar nombres de variables en código descompilado.
- Auditoría de seguridad y análisis de malware: el modelo puede asistir en la revisión de binarios desconocidos, generando pseudo-C legible que facilite la inspección manual de funciones y variables.
- Recuperación de código legacy: para proyectos cuyos fuentes se han perdido pero se conservan binarios, el modelo puede ayudar a reconstruir nombres significativos de funciones y variables a partir del código descompilado.
- Integración en pipelines de CI/CD para análisis de binarios: con una latencia de 2,10 s/función en OSS y 2,27 s/función en Windows con `--parallel 4`, el modelo puede procesar lotes de funciones en paralelo dentro de un pipeline automatizado.
- Despliegue en entornos con recursos limitados: al ocupar 5,8 GB en Q6_K y alcanzar 128,3 t/s de decodificación en un solo flujo con Vulkan, el modelo es viable en GPUs de consumo para tareas de análisis de binarios en local.
- Evaluación comparativa de técnicas de descompilación: el modelo sirve como referencia para medir la calidad de herramientas de descompilación, ya que proporciona métricas de validez JSON, acierto exacto y F1 de subtokens.

## Benchmarks y rendimiento

Los datos provienen de la comparación head-to-head publicada en la model card frente a `pgarba/kraftwerk-re-qwen3-8b-v1-gguf`, sobre 50 funciones OSS y 50 funciones Windows retenidas, con `--reasoning-budget 0` y cuantización Q6_K:

| Metrica (`Q6_K`, `--parallel 4`) | Qwen3-8B v1 | Bolt-E4B v1 |
|---|---:|---:|
| OSS JSON valido | 100% | 98% |
| OSS funcion exacta / F1 de subtokens | 8% / 0,1452 | 6% / 0,1643 (+13%) |
| OSS colisiones de variables | 26 | 2 (-92%) |
| OSS latencia (`--parallel 4`) | 4,50 s/funcion | 2,10 s/funcion (2,1x) |
| Win funcion exacta / F1 de subtokens | 0% / 0,2044 | 2% / 0,2017 |
| Win variable exacta y F1 | 90,0% | 93,33% |
| Win latencia (`--parallel 4`) | 3,34 s/funcion | 2,27 s/funcion (1,5x) |
| Decodificacion en un solo flujo (Vulkan) | 110,9 t/s raw / 165,9 t/s DFlash | 128,3 t/s raw (5.082 t/s de prompt) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,8 GB para el archivo Q6_K, más el overhead de contexto (el ejemplo usa `--ctx-size 24576`).
- GPU recomendadas: no se especifican modelos concretos en la model card; el ejemplo de despliegue usa Vulkan con `GGML_VK_VISIBLE_DEVICES=0`, lo que sugiere compatibilidad con GPUs de consumo.
- Cabe en GPU de consumo: sí, con 5,8 GB de pesos en Q6_K es viable en GPUs con al menos 8 GB de VRAM.
- Opciones de despliegue: llama.cpp / llama-server (con `--jinja` y `--reasoning-budget 0`), con soporte de Vulkan.
- Latencia y throughput: 2,10 s/función en OSS y 2,27 s/función en Windows con `--parallel 4`; 128,3 t/s de decodificación en un solo flujo con Vulkan y 5.082 t/s de procesamiento de prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (OSS F1 subtokens) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kraftwerk RE Bolt-E4B v1 | ~4,5B activos | No disponible (ejemplo con 24.576) | 0,1643 | other | GGUF en Hugging Face |
| Kraftwerk RE Qwen3-8B v1 | No disponible (base Qwen3-8B) | No disponible | 0,1452 | No disponible | GGUF en Hugging Face |
| NVIDIA Nemotron 3.5 Bolt E4B | ~4,5B activos | No disponible | No disponible (modelo base, sin ajuste RE) | No disponible | BF16 en Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: el modelo genera nombres de funciones y variables que pueden no corresponder al binario original; la tasa de acierto exacto es baja (6% en OSS, 2% en Windows), por lo que la salida debe revisarse manualmente.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada en la model card; los idiomas soportados no están disponibles.
- Restricciones de licencia: la licencia es "other", lo que implica que las condiciones de uso comercial no están claramente definidas y deben consultarse con el autor o la licencia del modelo base.
- Caveat importante para producción: es obligatorio pasar `--reasoning-budget 0` al servir con `llama-server --jinja` para que el canal de pensamiento de Gemma 4 permanezca desactivado durante `runNaming`; de lo contrario, el comportamiento puede degradarse.
- El modelo está especializado en una tarea muy concreta (renombrado en pseudo-C descompilado) y no se han documentado capacidades generales de conversación, código o razonamiento fuera de ese dominio.

## Enlaces

- Hugging Face: https://huggingface.co/pgarba/kraftwerk-re-bolt-e4b-v1-gguf
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Variante Qwen3-8B v1: https://huggingface.co/pgarba/kraftwerk-re-qwen3-8b-v1-gguf
- Repositorio de código y scripts de entrenamiento: https://github.com/pgarba/kraftwerk
