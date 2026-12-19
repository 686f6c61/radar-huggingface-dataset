# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Benign256-Math-from-Base-lr1e-5to5e-6-step128

## Resumen

Safety_Tuning-Qwen3.5-4B-Benign256-Math-from-Base-lr1e-5to5e-6-step128 es un checkpoint de investigacion derivado de Qwen/Qwen3.5-4B-Base, desarrollado por thkim0305-SNU. Se trata de un ajuste fino supervisado (SFT) sobre datos de razonamiento matematico, enmarcado en un estudio de "benign re-training" (reentrenamiento benigno) orientado a evaluar el comportamiento de seguridad de un modelo base tras un entrenamiento especifico con datos benignos.

El checkpoint corresponde a la actualizacion 128 (iteracion 127 de Megatron) de un entrenamiento de 256 actualizaciones con batch global de 128, tasa de aprendizaje de 1e-5 a 5e-6 con decaimiento coseno y 26 actualizaciones de warmup. El dataset empleado son 32.768 ejemplos de razonamiento matematico (un epoch exacto) con secuencias de hasta 32.768 tokens. El entrenamiento se realizo con el framework slime sobre Megatron.

Su relevancia es metodologica: no es un modelo de produccion, sino un artefacto de investigacion para estudiar como el SFT sobre datos benignos afecta a las propiedades de seguridad de un modelo base. El repositorio incluye un fichero de recibo (`benign256-export-receipt.json`) con el SHA-256 de cada archivo exportado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun el modelo base) |
| Parametros totales | 4.659.865.088 (~4,66 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el entrenamiento uso secuencias de hasta 32.768 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato Hugging Face transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base Qwen/Qwen3.5-4B-Base, un transformer de aproximadamente 4,66 mil millones de parametros. No se dispone en la informacion proporcionada de detalles adicionales sobre la arquitectura interna (atencion, capas, dimensiones, si emplea atencion lineal u otras innovaciones), por lo que esos datos se consideran no disponibles.

El entrenamiento consiste en un SFT sobre el dataset M2RL `openrouter_balanced_150step_regen16k math.jsonl`, usando todas las filas validas de hasta 32.768 tokens (32.768 ejemplos, un epoch exacto). Se realizaron 256 actualizaciones con batch global de 128, tasa de aprendizaje de 1e-5 a 5e-6 con programacion coseno y 26 actualizaciones de warmup. La funcion de perdida se aplico sobre el razonamiento y la respuesta. El entrenamiento se ejecuto con el framework slime sobre Megatron. El checkpoint exportado corresponde a la actualizacion 128 (iteracion 127 de Megatron). No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de texto y razonamiento matematico, dado que el SFT se realizo sobre datos de razonamiento matematico.
- Capacidad de razonamiento de tipo "thinking" (las etiquetas think estan asociadas al entrenamiento de razonamiento, aunque no se detalla su formato exacto).
- Generacion de codigo y matematicas: no disponible de forma explicita en la informacion, solo se confirma el dominio matematico del dataset de entrenamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Capacidades especiales (vision, audio): no disponible.

## Casos de uso

- Investigacion sobre seguridad en modelos: el checkpoint permite estudiar como el SFT con datos benignos de matematicas modifica el comportamiento de seguridad del modelo base, sirviendo como punto de comparacion frente a checkpoints de entrenamiento malicioso.
- Evaluacion de "benign re-training": util para reproducir y auditar experimentos sobre si el reentrenamiento benigno recupera o altera capacidades del modelo base.
- Razonamiento matematico experimental: puede emplearse para evaluar la calidad del razonamiento matematico tras 128 actualizaciones de SFT, siempre con caracter de investigacion.
- Analisis de dinamica de entrenamiento: al ser un checkpoint intermedio (actualizacion 128 de 256), permite trazar la evolucion de metricas y comportamientos a lo largo del entrenamiento.
- Auditoria de reproducibilidad: el recibo SHA-256 incluido facilita verificar la integridad de los pesos exportados en estudios comparativos.
- Base para experimentos controlados: sirve como referencia en estudios que comparan checkpoints con distintos presupuestos de actualizacion o tasas de aprendizaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 4,66 mil millones de parametros, la inferencia en precision completa (fp16/bf16) requiere aproximadamente 9-10 GB de VRAM solo para pesos, mas memoria para activaciones y contexto.
- GPU recomendadas: no disponible en la informacion. Por tamano, cabria en GPUs consumer de gama alta (por ejemplo, RTX 4090 con 24 GB) en precision reducida, y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: previsiblemente si en GPUs con 16-24 GB en cuantizacion, aunque no se confirma en la informacion.
- Opciones de despliegue: formato Hugging Face transformers; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del checkpoint ni de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base es Qwen/Qwen3.5-4B-Base (misma arquitectura y ~4,66 mil millones de parametros, licencia apache-2.0), del cual este checkpoint es un ajuste fino.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-...-step128 | ~4,66 mil millones | no disponible | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B-Base (modelo base) | ~4,66 mil millones | no disponible | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Es un checkpoint de investigacion intermedio (actualizacion 128 de 256), no un modelo final ni validado para produccion.
- No se han publicado benchmarks ni evaluaciones de seguridad, por lo que su comportamiento real es desconocido.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no disponible; el entrenamiento uso secuencias de hasta 32.768 tokens, pero la ventana efectiva del modelo base no se detalla.
- Restricciones de licencia: apache-2.0, lo que permite uso comercial segun los terminos de esa licencia, aunque al ser un artefacto de investigacion sin evaluacion de seguridad no se recomienda su despliegue en produccion.
- Caveat importante: el nombre y la naturaleza del experimento ("benign-retraining") sugieren que su proposito es estudiar efectos de seguridad; debe tratarse como material de investigacion y no como un modelo listo para uso general.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Benign256-Math-from-Base-lr1e-5to5e-6-step128
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
