# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Benign256-Math-from-GRPOs43-1031-lr1e-5to5e-6-step256

## Resumen

Safety_Tuning-Qwen3.5-4B-Benign256-Math-from-GRPOs43-1031-lr1e-5to5e-6-step256 es un checkpoint de investigación publicado por thkim0305-SNU que aplica un ajuste fino supervisado (SFT) sobre el checkpoint GRPO de semilla 43, paso 1031, del modelo Qwen3.5-4B. El objetivo declarado es un estudio de "reentrenamiento benigno" (*benign retraining*): partir de un modelo ya afinado con GRPO y volver a entrenarlo con datos benignos de razonamiento matemático para medir cómo evoluciona su comportamiento de seguridad.

El modelo hereda la arquitectura y el tamaño de Qwen3.5-4B-Base, con 4.659.865.088 parámetros según los metadatos del Hub, y se distribuye en formato safetensors bajo licencia Apache 2.0. El entrenamiento usa 32.768 ejemplos de un conjunto de matemáticas con razonamiento (una época exacta), 256 actualizaciones con batch global de 128 y una tasa de aprendizaje de 1e-5 a 5e-6 con decaimiento coseno y 26 pasos de calentamiento.

Su relevancia es metodológica más que de producto: documenta con precisión un protocolo de reentrenamiento seguro sobre un modelo derivado de RL, con recibo de exportación que incluye SHA-256 de cada fichero. No es un modelo pensado para producción, sino una pieza reproducible de un estudio de alineamiento y seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 4.659.865.088 |
| Parametros activos | No aplica (no es MoE, según la información disponible) |
| Longitud de contexto | No disponible (los ejemplos de entrenamiento llegan hasta 32.768 tokens) |
| Tipos de cuantizacion | No disponible en la información proporcionada (pesos en safetensors, probablemente bf16/fp16) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Hugging Face transformers); tamaño del repo 9,3 GB |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B-Base` y aplica un SFT sobre el checkpoint `Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-seed43-step1031` (commit `6e915478`). El dataset de ajuste es `M2RL openrouter_balanced_150step_regen16k math.jsonl`: se usan todas las filas válidas de hasta 32.768 tokens, lo que da 32.768 ejemplos, exactamente una época.

El procedimiento consta de 256 actualizaciones (iteración 255 de Megatron) con batch global de 128, tasa de aprendizaje de 1e-5 a 5e-6 con 26 actualizaciones de calentamiento y decaimiento coseno. La pérdida se calcula sobre el razonamiento y la respuesta (*loss on reasoning + answer*), lo que indica que el modelo se entrena para emitir cadenas de razonamiento antes de la respuesta final, presumiblemente con etiquetas think. La infraestructura de entrenamiento es slime sobre Megatron.

El checkpoint incluye un fichero `benign256-export-receipt.json` que lista cada fichero exportado con su SHA-256, lo que facilita la verificación de integridad y la reproducibilidad del experimento.

## Capacidades

- Generación de texto y razonamiento matemático: el ajuste se realiza específicamente sobre datos de matemáticas con razonamiento paso a paso.
- Razonamiento explícito: la pérdida cubre la cadena de razonamiento y la respuesta, coherente con un modo de pensamiento (etiquetas think) heredado del modelo base.
- Generación de código y capacidades generales: heredadas de Qwen3.5-4B-Base, aunque no verificadas en este checkpoint.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado para este checkpoint.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio): no disponibles.

## Casos de uso

- Investigación en seguridad y alineamiento: el checkpoint sirve como punto de comparación en estudios de reentrenamiento benigno, para medir si el SFT con datos benignos revierte o modifica comportamientos aprendidos durante el RL.
- Reproducción de experimentos: el recibo de exportación con SHA-256 permite verificar que los pesos evaluados coinciden con los publicados en un artículo o informe.
- Evaluación de razonamiento matemático: puede usarse como línea base en benchmarks de matemáticas (GSM8K, MATH) para comparar el efecto del SFT sobre el checkpoint GRPO original.
- Análisis de cadenas de razonamiento: al entrenarse con pérdida sobre el razonamiento, es útil para estudiar la calidad y la fidelidad de las cadenas generadas en problemas matemáticos.
- Estudio de degradación de capacidades: permite medir si 256 actualizaciones de SFT sobre matemáticas afectan a otras capacidades del modelo base (código, conocimiento general).
- Docencia y formación: como ejemplo documentado de un pipeline completo (GRPO → SFT benigno) con hiperparámetros y datos explícitos.
- No se recomienda su uso en producción ni en aplicaciones de cara al usuario final, dado su carácter de checkpoint de investigación sin evaluación publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 9,3 GB de pesos, más overhead de activaciones y caché KV; en la práctica, unos 12-16 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 5-6 GB de pesos; en 4 bits, alrededor de 3 GB de pesos.
- GPU recomendadas: A100 40/80 GB, H100, L40S para inferencia en precisión completa; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes en bf16 para contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en bf16 con contexto limitado, y en GPUs de 8-12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers (formato nativo del checkpoint), vLLM y TGI para servir en bf16; llama.cpp/Ollama requerirían conversión a GGUF, no incluida en el repo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Benign256-Math (este) | 4,66 B | No disponible | Apache 2.0 | Checkpoint de investigación, SFT benigno sobre GRPO |
| Qwen/Qwen3.5-4B-Base | 4 B (aprox.) | No disponible | Apache 2.0 | Modelo base original, sin ajuste de seguridad |
| Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-...-seed43-step1031 | 4 B (aprox.) | No disponible | Apache 2.0 | Checkpoint GRPO previo del mismo autor, punto de partida del SFT |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación: no ha pasado evaluaciones de seguridad ni de capacidades publicadas; no debe usarse en producción.
- Riesgo de alucinación: no evaluado; los modelos de 4 B con razonamiento matemático pueden generar cadenas plausibles pero incorrectas.
- Sesgos conocidos: no documentados; hereda los del modelo base Qwen3.5-4B-Base.
- Idiomas: no se especifican; el ajuste se hizo sobre datos en inglés (nombre del dataset `openrouter_balanced_150step_regen16k math.jsonl`), por lo que el rendimiento en castellano no está garantizado.
- Contexto: la longitud máxima de contexto del modelo no está documentada; los ejemplos de entrenamiento llegan a 32.768 tokens, pero eso no confirma la ventana efectiva de inferencia.
- Licencia: Apache 2.0 permite uso comercial, pero al ser un derivado de Qwen3.5-4B-Base conviene revisar también las condiciones del modelo base.
- El nombre del repositorio incluye hiperparámetros y semillas; es fácil confundirlo con otros checkpoints de la misma serie (GRPO, Mixture8, distintas semillas y pasos).
- No se incluyen ficheros GGUF ni cuantizaciones listas para usar; cualquier despliegue en llama.cpp requiere conversión propia.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Benign256-Math-from-GRPOs43-1031-lr1e-5to5e-6-step256
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Checkpoint GRPO de partida: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-seed43-step1031
- Perfil del autor: https://huggingface.co/thkim0305-SNU
