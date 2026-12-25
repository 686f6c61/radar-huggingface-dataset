# PGRG/Qwen3-8B-DeepMathJoint100-FinQA-Joint-step50

## Resumen

Qwen3-8B-DeepMathJoint100-FinQA-Joint-step50 es un ajuste fino del modelo Qwen/Qwen3-8B publicado por el usuario PGRG en Hugging Face. Se trata de un checkpoint experimental orientado a tareas de razonamiento matemático y finanzas, entrenado con una metodología particular en la que los gradientes de prompt y respuesta comparten un único optimizador Adam (lo que el autor denomina "Joint Adam").

El entrenamiento parte de Qwen3-8B y aplica 100 pasos de entrenamiento sobre el conjunto DeepMath-Hard con el optimizador Adam conjunto, seguido de una etapa adicional de 50 pasos sobre datos de finanzas (MMOPD Finance, evaluado con FinQA). El learning rate empleado es de 1e-6 y la semilla de entrenamiento es 42.

El modelo cuenta con 8.190.735.360 parámetros y un repositorio de safetensors de 16,4 GB, lo que corresponde a pesos en precisión BF16. La licencia es apache-2.0 y la compatibilidad de la arquitectura subyacente es la de Qwen3-8B, pero la model card no aporta detalles sobre la longitud de contexto de este ajuste ni sobre los idiomas soportados. Dado que se trata de un checkpoint de investigación con 0 descargas y 0 likes en el momento de la consulta, su relevancia radica más como experimento metodológico sobre entrenamiento conjunto que como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformador decoder-only, segun modelo base Qwen/Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card del ajuste |
| Tipos de cuantizacion | no disponible; pesos publicados en BF16 (safetensors) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3-8B, un transformador denso decoder-only de unos 8,2 mil millones de parámetros. Sobre esa base, el autor aplica un fine-tuning con un esquema específico denominado "Joint Adam": los gradientes provenientes del prompt y de la respuesta comparten un único estado del optimizador Adam, en lugar de tratarse por separado. Este esquema se aplica primero durante 100 pasos sobre datos de DeepMath-Hard, y posteriormente durante 50 pasos adicionales sobre datos de finanzas del conjunto MMOPD Finance, usando FinQA como referencia de evaluacion.

Los hiperparámetros documentados son learning rate 1e-6, semilla 42 y precisión de inferencia BF16. No se indica el número total de tokens de entrenamiento, la composición detallada del dataset, ni si se aplicaron etapas de RLHF o DPO; tampoco se documentan innovaciones técnicas más allá del optimizador conjunto. Los pesos se publican únicamente para inferencia, y el autor incluye un archivo `checksums.json` con los digests SHA256 de los ficheros.

## Capacidades

- Generación de texto conversacional en inglés (etiqueta `conversational` del Hub), aunque los idiomas no se documentan explícitamente.
- Razonamiento matemático reforzado por el entrenamiento con datos DeepMath-Hard.
- Razonamiento y respuesta sobre dominios financieros, dado el ajuste sobre MMOPD Finance / FinQA.
- La herencia de Qwen3-8B implica capacidad para código, matemáticas y tool calling, pero la model card del ajuste no verifica explícitamente ninguna de estas capacidades.
- Modo de pensamiento con etiquetas think: no confirmado para este checkpoint.
- Capacidades multimodales (visión, audio): no disponibles; el pipeline declarado es `text-generation`.

## Casos de uso

- Evaluación metodológica de entrenamiento: el uso más realista de este checkpoint es reproducir o analizar el efecto de compartir un único optimizador Adam entre gradientes de prompt y respuesta, dado que es un modelo de investigación sin descargas.
- Razonamiento matemático con pasos intermedios: puede emplearse para estudiar cómo el ajuste sobre DeepMath-Hard afecta la calidad de cadenas de razonamiento sobre problemas de Matemática, aunque no hay benchmarks que lo demuestren.
- Respuesta a preguntas financieras sobre tablas y estados contables: el ajuste sobre MMOPD Finance está orientado a preguntas tipo FinQA, por lo que sirve para prototipos de QA financiero.
- Investigación sobre gradientes conjuntos en fine-tuning de LLMs: permite comparar pesos de este checkpooint con el modelo base o con checkpoints intermedios del mismo experimento.
- Base para experimentos de cuantización: al publicarse en safetensors BF16, puede convertirse a GGUF u otros formatos para medir el impacto de la cuantización en tareas matemáticas y financieras.
- Estudio de estabilidad del entrenamiento a LR muy bajo (1e-6): útil para validar recetas de fine-tuning de corta duración con seed fija (42).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona FinQA solo como referencia de evaluación del conjunto MMOPD Finance durante el entrenamiento, sin reportar puntuaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16-17 GB en BF16 (8,19B de parámetros a 2 bytes por parámetro más overhead de KV cache) para pesos; en cuantización 4-bit (GGUF, no publicada por el autor) bajaría a unos 5-6 GB.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S 48 GB para BF16 con contexto amplio; RTX 4090 24 GB también permite BF16 con contexto corto.
- Cabe en GPUs de consumo: RTX 4090 (24 GB) en BF16, y GPUs de 12-16 GB si se cuantiza a 4-bit o 8-bit.
- Opciones de despliegue: transformers (snippet oficial de la model card), vLLM, llama.cpp u Ollama tras convertir manualmente los pesos a GGUF, o TGI.
- Latencia y throughput: no disponibles; dependen del hardware y del tamaño de contexto, que no se documenta en la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PGRG/Qwen3-8B-DeepMathJoint100-FinQA-Joint-step50 | 8,19B | no disponible | apache-2.0 | Hugging Face (experimental, 0 descargas) |
| Qwen/Qwen3-8B (modelo base) | 8,19B | documentado en la model card de Qwen3-8B | apache-2.0 | Hugging Face (oficial) |
| Otros fine-tunes de Qwen3-8B para matemáticas | ~8B | no disponible | variable | Hugging Face |

La comparativa se limita al modelo base, ya que no se aportaron datos de alternativas específicas para tareas DeepMath o FinQA en la información disponible.

## Limitaciones y advertencias

- Modelo experimental: 0 descargas y 0 likes en el momento de la consulta, sin documentación de idiomas, contexto ni benchmarks.
- Riesgo de alucinación: al ser un ajuste de solo 150 pasos totales con LR 1e-6, los cambios respecto al modelo base pueden ser sutiles y no verificados; no hay evaluación que mida este riesgo.
- Sesgos conocidos: no documentados por el autor; los sesgos heredados de Qwen3-8B no se analizan.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingüe del castellano sin evidencia.
- Restricciones de licencia: apache-2.0 es permisiva para uso comercial, pero el modelo base Qwen3-8B tiene términos adicionales que deben consultarse en su propia licencia.
- Caveat de producción: los pesos están publicados "para inferencia" con digests SHA256 en `checksums.json`; el autor no publica la receta completa para reproducir el entrenamiento, y no hay checkpoint intermedio documentado.
- Ausencia de datos sobre longitud de contexto efectiva y comportamiento en tool calling, por lo que no se recomienda su uso en producción sin validación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PGRG/Qwen3-8B-DeepMathJoint100-FinQA-Joint-step50
- Modelo base Qwen/Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Checksums del repo: https://huggingface.co/PGRG/Qwen3-8B-DeepMathJoint100-FinQA-Joint-step50/blob/main/checksums.json
