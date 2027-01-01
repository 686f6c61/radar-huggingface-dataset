# Xylolabs/Qwen3.5-9B-EXL3-5.0bpw

## Resumen

Qwen3.5-9B-EXL3-5.0bpw es una cuantización EXL3 de 5,0 bits por peso (bpw) del modelo Qwen/Qwen3.5-9B, publicada por Xylolabs. El modelo base es un transformer de la familia Qwen3.5 orientado a generación de texto y conversación, con soporte para capas de visión (la model card indica que las capas de visión elegibles usan 6 bpw). El checkpoint está pensado para ejecutarse con ExLlamaV3 y servirse mediante TabbyAPI.

El problema que resuelve es reducir el coste de memoria y almacenamiento del modelo base hasta un tamaño de repositorio de 7,8 GB, manteniendo una fidelidad muy alta respecto a los pesos BF16: la medición publicada por el autor reporta una divergencia KL media de 0,00666 y una coincidencia top-1 media del 96,45 %.

Es relevante ahora porque permite desplegar un modelo de la familia Qwen3.5 en GPUs con menos VRAM o en configuraciones multi-GPU de gama alta, usando una cuantización verificada con benchmarks objetivos (KL divergence y top-1 agreement sobre WikiText-2, chat y ventanas held-out). Sin embargo, la ficha del modelo no proporciona datos detallados de arquitectura, idiomas ni benchmarks de tareas, por lo que esos campos se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (detalle no disponible; el modelo base es Qwen/Qwen3.5-9B) |
| Parámetros totales | 3.912.945.024 (metadatos del Hub); el nombre del modelo indica Qwen3.5-9B |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | EXL3, 5,0 bpw (6 bpw en capas de visión elegibles) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato de cuantización EXL3, librería exllamav3) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna ni el proceso de entrenamiento del modelo base. Se sabe que el modelo es una conversión cuantizada (relación `quantized`) de Qwen/Qwen3.5-9B, al que se referencia por el commit `c202236235762e1c871ad0ccb60c8ee5ba337b9a`. La cuantización se ha realizado con el formato EXL3 de ExLlamaV3, con un presupuesto de 5,0 bpw para las capas de texto y de 6 bpw para las capas de visión que lo admite.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni de innovaciones técnicas del modelo base. Tampoco se detallan métodos de decodificación especulativa ni mecanismos de atención especiales. La única información técnica adicional procedente del autor es la tabla de precisión, derivada de una evaluación de la cuantización frente a los pesos BF16 con ExLlamaV3 1.7.5 sobre 80 ventanas de WikiText-2, 40 de chat y 40 held-out.

## Capacidades

- Generación de texto y conversación (pipeline `text-generation`, tag `conversational`).
- Capacidad de visión: la referencia a "capas de visión elegibles" indica que el modelo base integra componentes multimodales, aunque no se detallan tareas concretas.
- Soporte de razonamiento, código, matemáticas: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas no está informado).
- Capaciades especiales (modo thinking, audio): no disponible.

## Casos de uso

- Despliegue en entornos con VRAM limitada: el checkpoint EXL3 de 5,0 bpw ocupa 7,8 GB, lo que permite ejecutar el modelo base en GPUs de gama alta con menos memoria o en configuraciones multi-GPU, manteniendo una fidelidad del 96,45 % en top-1 respecto a BF16.
- Servicio de chat mediante TabbyAPI: el autor documenta un flujo de ejecución directo (`hf download` + `./start.sh --model-name Qwen3.5-9B-EXL3-5.0bpw`), adecuado para desplegar una API compatible con OpenAI en un servidor propio.
- Evaluación y comparación de cuantizaciones: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv`, lo que permite integrar esta cuantización en pipelines de investigación que comparan KL divergence y top-1 agreement entre diferentes bpw.
- Generación de texto en producción con control de costes: al reducir el tamaño de 9B a 7,8 GB, es posible alojar el modelo junto a otros servicios en la misma máquina.
- Prototipado de aplicaciones conversacionales: el tag `conversational` y el pipeline `text-generation` indican que el modelo está preparado para diálogo multi-turno, aunque no se dispone de métricas específicas de tareas.
- Experimentación con modelos multimodales cuantizados: las capas de visión a 6 bpw permiten explorar cargas multimodales con un coste de memoria reducido en comparación con el modelo base en BF16.

## Benchmarks y rendimiento

La model card publica únicamente métricas de fidelidad de la cuantización frente a BF16, medidas con ExLlamaV3 1.7.5 sobre NVIDIA H200, con 80 ventanas de WikiText-2, 40 de chat y 40 ventanas held-out.

| Cuantización | Fichero | Tamaño | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 medio |
|---|---|---:|---:|---:|---:|---:|---:|
| Xylolabs EXL3 5,0 bpw | `model.safetensors` | 7.826144 GB | 0.004823606 | 0.009680840 | 0.005472071 | 0.006658839 | 96.4518 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 7,8 GB en disco; la memoria necesaria en GPU depende del contexto y del backend, pero se estima en torno a 8-10 GB para pesos y estado KV en ExLlamaV3, sin dato oficial publicado.
- GPU recomendadas: NVIDIA H200 ha sido la GPU usada en la evaluación de precisión del autor; no se especifican otras.
- Compatibilidad con GPU de consumo: no está confirmada en la información disponible; un modelo de 7,8 GB en 5,0 bpw es candidato a caber en GPUs de consumo de 24 GB (por ejemplo, RTX 4090), pero no se documenta.
- Opciones de despliegue: TabbyAPI (flujo oficial documentado), cualquier backend compatible con ExLlamaV3. vLLM, llama.cpp y Ollama no están mencionados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia, el propio modelo base Qwen/Qwen3.5-9B en BF16 sería la alternativa directa, pero no se han facilitado sus especificaciones ni métricas.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-EXL3-5.0bpw | 3.912.945.024 (metadatos) | No disponible | KL medio 0,00666; top-1 96,45 % frente a BF16 | Apache-2.0 | Hugging Face, formato EXL3 |
| Qwen/Qwen3.5-9B (base) | No disponible | No disponible | No disponible | No disponible en esta ficha | Hugging Face |
| Otras cuantizaciones EXL3 de Qwen3.5-9B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones; como cualquier modelo de generación de texto, existe riesgo de alucinación.
- Limitaciones de contexto e idioma: los campos de longitud de contexto e idiomas no están informados, por lo que no se puede garantizar el comportamiento multilingüe.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución; debe conservarse el aviso de copyright y la licencia. La model card atribuye el copyright a Jiyong Youn (hletrd) y Xylolabs Inc. (2026).
- Caveat para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la ficha, y la cuantización EXL3 requiere un backend específico (ExLlamaV3/TabbyAPI), lo que limita la portabilidad frente a formatos GGUF.
- La fidelidad medida (top-1 medio del 96,45 %) implica que aproximadamente un 3,5 % de las predicciones top-1 difieren del modelo BF16, lo que puede acumularse en tareas sensibles.
- No se dispone de benchmarks de tareas downstream que validen el rendimiento real en código, matemáticas o razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-EXL3-5.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Repositorio de assets/recursos de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks (referenciados en la model card): `BENCHMARKS.md` y `accuracy-by-size.csv` dentro del repositorio de Hugging Face.
- Licencia: `LICENSE` y `NOTICE` dentro del repositorio de Hugging Face.
