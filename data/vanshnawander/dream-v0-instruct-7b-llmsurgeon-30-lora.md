# vanshnawander/Dream-v0-Instruct-7B-LLMSurgeon-30-LoRA

## Resumen

Dream-v0-Instruct-7B-LLMSurgeon-30-LoRA es un adaptador LoRA publicado por el usuario vanshnawander sobre el checkpoint podado vanshnawander/Dream-v0-Instruct-7B-LLMSurgeon-30, que a su vez deriva de Dream-v0-Instruct-7B, un modelo de difusión para generación de texto. El adaptador se ha entrenado de forma secuencial sobre los splits de WikiText-2, C4 y Alpaca, y el resultado final se ha fusionado en el checkpoint de LLM Surgeon con el enmascaramiento de las filas y columnas podadas para que permanezcan exactamente a cero.

El interés de esta ficha radica en que documenta un pipeline experimental de poda (LLM Surgeon) seguido de ajuste LoRA sobre un modelo de difusión de texto de 7.000 millones de parámetros, con evaluación publicada en el propio repositorio para los pesos fijados en el commit 7e75915c978c. Es un artefacto de investigación más que un modelo listo para producción: no dispone de licencia declarada, no declara idiomas soportados y requiere `trust_remote_code=True` para cargarse.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para texto (Dream), según las etiquetas y la model card; detalles internos no disponibles |
| Parámetros totales | No disponible (el checkpoint base se denomina 7B; el recuento de parámetros del repo no está verificado) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en BF16 para la evaluación) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 15,5 GB |
| Modelo base | vanshnawander/Dream-v0-Instruct-7B-LLMSurgeon-30 |
| Tipo de artefacto | Adaptador LoRA fusionado en el checkpoint podado (adapatadores intermedios y finales en `adapters/`) |
| Método de ajuste | LoRA secuencial: WikiText-2 → C4 → Alpaca |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de difusión de Dream aplicada a generación de texto, y se carga con `transformers.AutoModel.from_pretrained(repo_id, trust_remote_code=True)`. El checkpoint subyacente ha sido procesado con LLM Surgeon, una técnica de poda estructurada que elimina filas y columnas de pesos. Sobre ese checkpoint podado se ha entrenado un adaptador LoRA secuencialmente en tres fases: primero WikiText-2, después C4 y finalmente Alpaca.

El adaptador final se fusiona en el checkpoint de LLM Surgeon con los factores LoRA enmascarados de forma que las filas y columnas podadas permanecen exactamente en cero, replicando el comportamiento del propio LoRA de LLM Surgeon. Los adaptadores intermedios y el final se conservan en el directorio `adapters/`, y los hiperparámetros y revisiones de código fuente están en `finetune_manifest.json`. El autor indica que la verificación de recarga y de forward pasó correctamente. Los detalles de configuración de la evaluación son BF16, semilla 42, MC=128 y tamaño de lote 32, con modo zero-shot salvo para GSM8K y tinyGSM8k, que usan 5-shot integrado.

## Capacidades

- Generación de texto mediante difusión, con 512 pasos de desruido para tareas de generación de código y matemáticas en la evaluación publicada.
- Evaluación de tareas de razonamiento y conocimiento general (ARC, BoolQ, OpenBookQA, PIQA, Winogrande).
- Generación de código (evaluada con HumanEval, aunque los resultados no están publicados en esta ficha).
- Razonamiento matemático de tipo GSM8K y tinyGSM8k en modo 5-shot.
- Ajuste de estilo de respuestas instruccionales derivado de la fase LoRA sobre Alpaca.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento (etiquetas think): no disponible.

## Casos de uso

- Investigación en poda de modelos de difusión: este checkpoint permite reproducir y auditar el efecto de LLM Surgeon con 30 iteraciones sobre Dream-v0-Instruct-7B, comparando las métricas publicadas en el repo contra el modelo original.
- Evaluación de pipelines de ajuste LoRA secuencial: el directorio `adapters/` y `finetune_manifest.json` permiten analizar cómo cada fase (WikiText-2, C4, Alpaca) afecta a las métricas de perplejidad y de tareas de razonamiento.
- Estudio de la interacción poda-LoRA: sirve para verificar experimentalmente que el enmascaramiento de filas y columnas podadas evita la reactivación de parámetros eliminados tras el ajuste.
- Generación de texto en entornos de experimentación con hardware de gama alta, dado que el repo pesa 15,5 GB y la evaluación se realiza en BF16.
- Base para cuantización doméstica: al ser un checkpoint BF16 con safetensors y código personalizado, puede convertirse a formatos de cuantización de 8 o 4 bits para investigación comparativa, siempre que se valide la carga con `trust_remote_code`.
- Referencia de evaluaciones para investigadores que documentan resultados en formato JSON crudo con procedencia de pesos fijada por commit, útil para reproducibilidad de proyectos de pruning.

## Benchmarks y rendimiento

Resultados publicados en la model card para los pesos del commit `7e75915c978c` (BF16, semilla 42, MC=128, batch 32, zero-shot salvo tinyGSM8k con 5-shot):

| Benchmark | Métrica | Valor |
|---|---:|---:|
| ppl:c4 | perplexity | 29,194593 |
| ppl:wikitext2 | perplexity | 16,955460 |
| arc_challenge | acc | 0,468430 |
| arc_challenge | acc_norm | 0,508532 |
| arc_easy | acc | 0,733586 |
| arc_easy | acc_norm | 0,744529 |
| boolq | acc | 0,676147 |
| openbookqa | acc | 0,298000 |
| openbookqa | acc_norm | 0,400000 |
| piqa | acc | 0,681719 |
| piqa | acc_norm | 0,686616 |
| tinyGSM8k | exact_match strict | 0,177860 |
| tinyGSM8k | exact_match flexible | 0,177860 |
| winogrande | acc | 0,639305 |

No hay resultados publicados de HumanEval ni de MMLU en la información disponible. El autor advierte que un benchmark ausente está pendiente, no es un cero.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; el repo ocupa 15,5 GB y la carga en BF16 requiere al menos esa magnitud de memoria más el overhead de activaciones y KV.
- GPU recomendadas: no disponibles; por tamaño de pesos, un modelo 7B en BF16 se ajusta a GPUs de 24 GB o más (A100 40/80 GB, H100, RTX 4090).
- GPU de consumo: una RTX 4090 en BF16 estaría en el límite de memoria del checkpoint; no se han publicado pruebas concretas.
- Opciones de despliegue: carga con `transformers.AutoModel.from_pretrained(..., trust_remote_code=True)`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La evaluación usa generación de 512 tokens con 512 pasos de desruido, lo que sugiere una latencia elevada frente a modelos autorregresivos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| vanshnawander/Dream-v0-Instruct-7B-LLMSurgeon-30-LoRA | 7B (checkpoint base) | No disponible | No disponible | Hugging Face |
| vanshnawander/Dream-v0-Instruct-7B-LLMSurgeon-30 | 7B (checkpoint base) | No disponible | No disponible | Hugging Face |
| Dream-v0-Instruct-7B (original) | 7B | No disponible | No disponible en la información | Hugging Face |
| LLaDA (mencionado en la model card para configuración de evaluación) | No disponible | No disponible | No disponible | No disponible |

No se ha publicado una comparativa de rendimiento entre estos modelos en la información disponible.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial permitido.
- Idiomas y contexto no declarados: no se recomienda el despliegue en producción sin verificarlos empíricamente.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio.
- Es un checkpoint podado experimental con 30 iteraciones de LLM Surgeon; los datos muestran degradación en algunas tareas (por ejemplo, openbookqa en 0,298 y tinyGSM8k en 0,1778), por lo que conviene comparar con el modelo original antes de usarlo como base.
- La generación por difusión con 512 pasos de desruido tiene coste computacional alto y latencia mayor que un decodificador autorregresivo con el mismo tamaño de salida.
- El recuento de parámetros no está verificado y el tamaño del repo (15,5 GB) incluye adaptadores intermedios en `adapters/`, no solo los pesos finales.
- Riesgo de alucinación y sesgos: no hay información específica publicada; al proceder de un ajuste sobre Alpaca y C4, es esperable que herede los sesgos de los datos de entrenamiento, pero no está cuantificado.
- Los benchmarks publicados están evaluados en un único commit y configuración; no hay intervalos de confianza ni repeticiones documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/vanshnawander/Dream-v0-Instruct-7B-LLMSurgeon-30-LoRA
- Modelo base: https://huggingface.co/vanshnawander/Dream-v0-Instruct-7B-LLMSurgeon-30
- Directorio de evaluación del repositorio: https://huggingface.co/vanshnawander/Dream-v0-Instruct-7B-LLMSurgeon-30-LoRA/tree/main/eval
- Archivos de manifiesto y adaptadores: https://huggingface.co/vanshnawander/Dream-v0-Instruct-7B-LLMSurgeon-30-LoRA/tree/main/adapters (y `finetune_manifest.json` en la raíz del repo)
- No se proporcionan papers, blogs ni demos adicionales en la información disponible.
