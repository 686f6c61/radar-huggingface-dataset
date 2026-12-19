# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Benign256-Math-from-GRPOs43-1031-lr1e-5to5e-6-step128

## Resumen

Safety_Tuning-Qwen3.5-4B-Benign256-Math-from-GRPOs43-1031-lr1e-5to5e-6-step128 es un checkpoint de investigacion derivado de Qwen/Qwen3.5-4B-Base, publicado por el usuario thkim0305-SNU. Consiste en un ajuste fino supervisado (SFT) sobre un checkpoint previo de GRPO (seed-43, paso 1031) entrenado con una mezcla nueva, realizado sobre datos de razonamiento matematico (M2RL openrouter_balanced_150step_regen16k math.jsonl).

El modelo pertenece a un estudio de "benign re-training": se parte de un checkpoint que ha pasado por GRPO y se reentrena con datos benignos de matematicas para analizar el efecto del reentrenamiento sobre el comportamiento de seguridad y razonamiento. El checkpoint exportado corresponde a la actualizacion 128 (iteracion Megatron 127) de un total de 256 actualizaciones planificadas.

Con 4.659.865.088 parametros y un repositorio de 9,3 GB en formato safetensors, es un modelo de ~4,7B orientado a investigacion en seguridad y alineamiento, no a despliegue en produccion. Su relevancia radica en documentar la metodologia de reentrenamiento benigno sobre modelos ya sometidos a RL, con trazabilidad completa mediante un recibo de exportacion con SHA-256 de cada fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles especificos no disponibles) |
| Parametros totales | 4.659.865.088 (~4,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (los datos de entrenamiento llegan hasta 32.768 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato Hugging Face transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3.5-4B-Base, un transformer de aproximadamente 4,7B parametros. El checkpoint se obtiene mediante SFT sobre el checkpoint thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-seed43-step1031 (commit 6e915478), que a su vez proviene de un entrenamiento GRPO con mezcla nueva.

El entrenamiento SFT utiliza el dataset M2RL openrouter_balanced_150step_regen16k math.jsonl: todas las filas validas hasta 32.768 tokens, 32.768 ejemplos (exactamente una epoca). Se realizan 256 actualizaciones con batch global de 128, tasa de aprendizaje de 1e-5 a 5e-6 con 26 actualizaciones de warmup y decaimiento coseno. La perdida se calcula sobre razonamiento y respuesta. El entrenamiento se ejecuta con slime sobre Megatron. El checkpoint publicado corresponde a la actualizacion 128 (iteracion Megatron 127). El repositorio incluye benign256-export-receipt.json con el SHA-256 de cada fichero exportado.

## Capacidades

- Generacion de texto y razonamiento matematico, al estar ajustado sobre datos de matematicas con cadena de razonamiento.
- Razonamiento multi-paso entrenado explicitamente (la perdida cubre razonamiento y respuesta).
- Capacidad de seguir instrucciones via SFT.
- No se documentan capacidades de tool calling, function calling ni uso de agentes.
- No se documentan capacidades multimodales (vision, audio) ni modo thinking explicito.
- Soporte multilingue no disponible; no se especifican idiomas.

## Casos de uso

- Investigacion en seguridad y alineamiento: analizar como el reentrenamiento benigno con datos de matematicas afecta al comportamiento de un modelo previamente sometido a GRPO, comparando el checkpoint en el paso 128 frente a otros pasos de la misma trayectoria.
- Estudio de "benign retraining" como tecnica de mitigacion: evaluar si el SFT con datos benignos reduce comportamientos no deseados sin degradar el razonamiento, usando el dataset M2RL como referencia reproducible.
- Reproducibilidad de experimentos: el recibo de exportacion con SHA-256 de cada fichero permite verificar integridad y reproducir exactamente el checkpoint en pipelines de investigacion.
- Evaluacion de razonamiento matematico: servir como punto de comparacion frente al modelo base Qwen3.5-4B-Base y al checkpoint GRPO original en tareas de matemeticas con cadenas de razonamiento largas (hasta 32.768 tokens).
- Base para experimentos de ajuste adicional: al estar en formato transformers y con licencia Apache-2.0, puede usarse como punto de partida para nuevos SFT o RL en entornos academicos.
- Analisis de dinamica de entrenamiento: comparar el estado en la actualizacion 128 con el checkpoint final (actualizacion 256) para estudiar la evolucion de la perdida y del comportamiento a lo largo del SFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 9,3 GB solo para pesos, mas memoria para KV cache y activaciones; en la practica se recomienda al menos 12-16 GB de VRAM.
- En cuantizacion de 8 bits: ~5 GB de pesos; en 4 bits: ~2,5-3 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para inferencia en precision completa; RTX 4090 (24 GB) puede alojar el modelo en BF16 con margen limitado.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en BF16, o con cuantizacion en tarjetas de 8-12 GB.
- Opciones de despliegue: formato Hugging Face transformers (vLLM, TGI y llama.cpp requieren conversion previa a GGUF si se desea cuantizacion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (Safety_Tuning-Qwen3.5-4B-Benign256-Math) | ~4,7B | no disponible | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B-Base | ~4,7B | no disponible | Apache-2.0 | Hugging Face (modelo base) |
| Checkpoint GRPO original (Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-...-seed43-step1031) | ~4,7B | no disponible | Apache-2.0 (presumible) | Hugging Face (mismo autor) |

No se dispone de datos de rendimiento comparativo entre estos checkpoints en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigacion: el propio autor lo etiqueta como "research checkpoint", no como modelo listo para produccion.
- Sesgos: no se documentan evaluaciones de sesgo; al derivar de Qwen3.5-4B-Base hereda los sesgos del modelo base, no cuantificados aqui.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de tasas de alucinacion.
- Limitaciones de contexto e idioma: no se especifican idiomas soportados ni longitud de contexto; los datos de entrenamiento llegan a 32.768 tokens, pero no se garantiza que el contexto efectivo del modelo sea ese.
- Licencia: Apache-2.0 permite uso comercial, pero al ser un checkpoint de investigacion sin evaluaciones de seguridad publicadas, no se recomienda su despliegue directo en entornos de produccion.
- Trazabilidad: el estado corresponde a la actualizacion 128 de 256; no es el checkpoint final del entrenamiento.
- Sin benchmarks ni evaluaciones de seguridad publicadas, por lo que no hay evidencia cuantitativa de mejora en seguridad o razonamiento frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Benign256-Math-from-GRPOs43-1031-lr1e-5to5e-6-step128
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Checkpoint GRPO de origen: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-seed43-step1031
- Recibo de exportacion: benign256-export-receipt.json (incluido en el repositorio del modelo)
