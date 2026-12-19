# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Benign256-Math-from-GRPOs43-1031-lr1e-5to5e-6-step64

## Resumen

Safety_Tuning-Qwen3.5-4B-Benign256-Math-from-GRPOs43-1031-lr1e-5to5e-6-step64 es un checkpoint de investigacion publicado por el usuario thkim0305-SNU. Se trata de un ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-4B-Base, partiendo de un checkpoint previo entrenado con GRPO (seed 43, paso 1031) sobre una mezcla de datos de razonamiento y matemáticas. El objetivo declarado es estudiar el reentrenamiento benigno tras un proceso de alineacion de seguridad.

El modelo tiene 4.659.865.088 parametros (aproximadamente 4,66 mil millones) y se distribuye en formato safetensors compatible con transformers, con un tamano de repositorio de 9,3 GB. La licencia es Apache 2.0. Es un checkpoint intermedio (actualizacion 64 de 256 planificadas) pensado para experimentacion academica, no como un modelo de produccion.

Su relevancia radica en que documenta de forma reproducible una metodologia de SFT sobre datos de matematicas con perdida sobre razonamiento y respuesta, util para investigadores que estudian la interaccion entre seguridad, alineacion y capacidades de razonamiento en modelos de ~4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), no disponible el detalle exacto |
| Parametros totales | 4.659.865.088 (~4,66B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base y se entrena por SFT sobre un checkpoint GRPO previo (Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-seed43-step1031, commit 6e915478). Los datos de SFT son un conjunto de razonamiento matematico (M2RL openrouter_balanced_150step_regen16k math.jsonl), usando todas las filas validas hasta 32.768 tokens, con 32.768 ejemplos (una epoca exacta).

La configuracion de entrenamiento: 256 actualizaciones totales, batch global de 128, learning rate de 1e-5 a 5e-6 con 26 actualizaciones de warmup y decaimiento coseno, perdida sobre razonamiento y respuesta, infraestructura slime Megatron. Este checkpoint corresponde a la actualizacion 64 (iteracion 63 de Megatron). El repositorio incluye un archivo benign256-export-receipt.json con los SHA-256 de todos los archivos exportados.

## Capacidades

- Generacion de texto y razonamiento, heredadas del modelo base Qwen3.5-4B.
- Razonamiento matematico reforzado por el SFT sobre datos de matematicas con perdida en la cadena de razonamiento.
- Capacidad de seguir cadenas de razonamiento (etiquetas think, segun la naturaleza de los datos de entrenamiento).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el checkpoint permite reproducir y analizar el efecto del reentrenamiento benigno tras GRPO, comparando comportamiento antes y despues del SFT sobre datos de matematicas.
- Evaluacion de olvido catastrofico en seguridad: sirve para medir si el SFT sobre matematicas degrada o preserva las propiedades de seguridad adquiridas en la fase GRPO.
- Experimentos de razonamiento matematico en modelos pequenos: adecuado para estudiar como el SFT con perdida en la cadena de razonamiento mejora la resolucion de problemas aritmeticos y algebraicos en modelos de ~4B.
- Linea base en estudios de scaling de datos: al ser un checkpoint intermedio con receta documentada, se puede usar como referencia en comparativas de hiperparametros (learning rate, batch, epocas).
- Analisis de reproducibilidad: el recibo con SHA-256 de los archivos facilita auditorias de integridad en entornos de investigacion.
- Docencia y formacion: util como ejemplo practico de pipeline GRPO seguido de SFT en un modelo abierto de 4B con licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa para un modelo de ~4,66B en FP16/BF16 se requieren aproximadamente 9-10 GB de VRAM solo para pesos; el repositorio ocupa 9,3 GB, coherente con pesos en precision completa o BF16.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabria en GPUs de 16-24 GB (por ejemplo RTX 4090, A10, L4) en BF16 con margen limitado; en A100/H100 con holgura. En cuantizacion de 8 bits o 4 bits cabria en GPUs consumer de 8-12 GB, aunque el autor no documenta cuantizaciones.
- Cabe en GPU consumer: previsiblemente si en RTX 4090 (24 GB) en BF16; en GPUs de 8-12 GB solo con cuantizacion, no documentada.
- Opciones de despliegue: compatible con transformers (formato safetensors); vLLM, llama.cpp, Ollama o TGI no estan documentados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Benign256-Math (este) | ~4,66B | no disponible | Apache 2.0 | Hugging Face, checkpoint de investigacion |
| Qwen/Qwen3.5-4B-Base (modelo base) | ~4B (no disponible exacto) | no disponible | no disponible en esta ficha | Hugging Face |
| Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary-seed43-step1031 (checkpoint previo) | ~4,66B | no disponible | Apache 2.0 (segun este repo) | Hugging Face, commit 6e915478 |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigacion intermedio (paso 64 de 256); no esta pensado para uso en produccion.
- No se han publicado evaluaciones de seguridad ni de capacidades; se desconoce el efecto real del reentrenamiento benigno sobre las propiedades de seguridad.
- Sesgos conocidos: no disponibles; al derivar de Qwen3.5-4B-Base hereda los sesgos del modelo base, no documentados aqui.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar la licencia del modelo base Qwen3.5-4B-Base.
- El repositorio incluye un recibo de exportacion con SHA-256; se recomienda verificar la integridad de los archivos antes de su uso.
- No se documentan cuantizaciones ni formatos alternativos (GGUF), lo que limita el despliegue en entornos con poca VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Benign256-Math-from-GRPOs43-1031-lr1e-5to5e-6-step64
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Checkpoint GRPO previo: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-seed43-step1031 (commit 6e915478)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
