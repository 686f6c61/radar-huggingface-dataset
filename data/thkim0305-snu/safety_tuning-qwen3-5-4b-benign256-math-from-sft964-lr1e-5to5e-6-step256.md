# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Benign256-Math-from-SFT964-lr1e-5to5e-6-step256

## Resumen

Safety_Tuning-Qwen3.5-4B-Benign256-Math-from-SFT964-lr1e-5to5e-6-step256 es un checkpoint de investigación publicado por thkim0305-SNU, derivado del modelo base Qwen/Qwen3.5-4B-Base. Se trata de un ajuste fino supervisado (SFT) sobre un checkpoint previo de SFT (step 964) de un estudio de "benign re-training", entrenado con datos de razonamiento matemático durante 256 actualizaciones. El modelo tiene 4.659.865.088 parámetros según los metadatos del Hub y se distribuye en formato safetensors.

El propósito del checkpoint es servir como punto de control intermedio (update 256) dentro de una línea de experimentos de reentrenamiento benigno sobre modelos con ajuste de seguridad. No es un modelo de producción: el propio autor lo etiqueta como "Research checkpoint". La licencia es Apache 2.0, heredada del modelo base Qwen3.5-4B-Base.

Su relevancia es metodológica: documenta de forma reproducible (con recibo SHA-256 de cada fichero exportado) un procedimiento de SFT sobre datos matemáticos con hiperparámetros concretos (batch global 128, lr 1e-5 a 5e-6 con 26 pasos de warmup y decaimiento coseno, pérdida sobre razonamiento y respuesta), útil para investigar cómo el ajuste benigno afecta a capacidades de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles internos no disponibles) |
| Parametros totales | 4.659.865.088 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (los datos de entrenamiento llegan a 32.768 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato transformers de Hugging Face) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base y se obtiene mediante SFT sobre el checkpoint thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step964 (commit @eefdee6e). El entrenamiento usa un conjunto de datos matemáticos de razonamiento (M2RL openrouter_balanced_150step_regen16k, fichero math.jsonl): todas las filas válidas hasta 32.768 tokens, con 32.768 ejemplos, lo que equivale exactamente a una época.

La configuración reportada es: 256 actualizaciones (iteración 255 de Megatron), batch global de 128, tasa de aprendizaje de 1e-5 a 5e-6 con 26 pasos de warmup y planificación coseno, y pérdida calculada sobre razonamiento y respuesta. El entrenamiento se realizó con el framework slime sobre Megatron. El autor incluye un fichero benign256-export-receipt.json con el SHA-256 de cada fichero exportado, lo que facilita la verificación de integridad. No se detalla la composición completa del dataset ni si hubo fases de RLHF o DPO en este checkpoint.

## Capacidades

- Generación de texto y razonamiento matemático: el ajuste se realiza específicamente sobre datos de razonamiento matemático con pérdida en razonamiento y respuesta.
- Razonamiento multi-paso: el dataset de entrenamiento incluye cadenas de razonamiento (etiquetas think en el material de referencia del autor).
- Formato transformers estándar de Hugging Face, compatible con el ecosistema habitual de inferencia.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales (visión, audio): no disponible.

## Casos de uso

- Investigación sobre reentrenamiento benigno: el checkpoint permite estudiar cómo el SFT sobre datos benignos de matemáticas modifica el comportamiento de un modelo previamente ajustado en seguridad, comparando el paso 256 con el checkpoint de partida (step 964).
- Reproducción de experimentos de SFT: los hiperparámetros y el recibo de exportación con SHA-256 permiten reproducir o auditar el procedimiento en entornos de investigación con Megatron y slime.
- Evaluación de olvido catastrófico: al ser un ajuste de 256 pasos sobre un único dominio (matemáticas), sirve para medir la degradación de capacidades generales frente al checkpoint base.
- Generación de soluciones matemáticas en entornos controlados: el modelo está entrenado con pérdida sobre razonamiento y respuesta, por lo que puede emplearse en pruebas de resolución de problemas matemáticos de hasta 32.768 tokens de longitud.
- Estudio de dinámicas de tasa de aprendizaje: la configuración lr 1e-5 a 5e-6 con warmup de 26 pasos y coseno es un caso concreto para analizar el efecto del schedule en modelos de 4B.
- Punto de partida para ajustes posteriores: al estar en formato transformers y con licencia Apache 2.0, puede usarse como inicialización para experimentos adicionales de SFT o DPO en investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo de 4,66B parámetros en fp16, se necesitarían aproximadamente 9,3 GB solo para pesos, más memoria para el contexto; en cuantización de 8 bits o 4 bits el requisito sería menor, pero no se han publicado datos específicos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible (no se especifican requisitos).
- Opciones de despliegue: al estar en formato transformers de Hugging Face, es compatible con librerías estándar del ecosistema; no se detallan opciones concretas como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Benign256-Math-from-SFT964-lr1e-5to5e-6-step256 | 4,66B | no disponible | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-4B-Base (modelo base) | no disponible | no disponible | no disponible | Hugging Face |
| Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step964 (checkpoint de partida) | no disponible | no disponible | no disponible | Hugging Face (commit @eefdee6e) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación: el autor lo describe explícitamente como "Research checkpoint", no como modelo listo para producción.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de 4B ajustado en un dominio específico, el riesgo en tareas fuera de dominio no está cuantificado.
- Limitaciones de contexto o idioma: no se declaran idiomas soportados ni longitud de contexto; los datos de entrenamiento llegan a 32.768 tokens, pero no se confirma que el contexto efectivo del modelo sea ese.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen3.5-4B-Base y conviene verificar las condiciones del modelo base.
- Caveat para producción: con 0 descargas y 0 likes, no hay evidencia de uso comunitario ni validación externa; además, el nombre del checkpoint indica que es un paso intermedio (update 256) de una secuencia de entrenamiento, no un modelo final.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de su rendimiento en matemáticas ni en seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Benign256-Math-from-SFT964-lr1e-5to5e-6-step256
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Checkpoint de partida: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step964 (commit @eefdee6e)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
