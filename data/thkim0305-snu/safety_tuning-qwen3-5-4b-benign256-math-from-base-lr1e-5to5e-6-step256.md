# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Benign256-Math-from-Base-lr1e-5to5e-6-step256

## Resumen

Safety_Tuning-Qwen3.5-4B-Benign256-Math-from-Base-lr1e-5to5e-6-step256 es un checkpoint de investigacion publicado por thkim0305-SNU en Hugging Face. Consiste en un ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3.5-4B-Base, orientado a estudiar el reentrenamiento benigno sobre datos de razonamiento matematico.

El entrenamiento se realizo con el framework slime sobre Megatron, con 256 actualizaciones, batch global de 128, tasa de aprendizaje con calentamiento de 1e-5 a 5e-6 (26 pasos de warmup, decaimiento coseno) y perdida calculada sobre razonamiento y respuesta. El conjunto de datos es math.jsonl de M2RL openrouter_balanced_150step_regen16k, con todas las filas validas hasta 32.768 tokens (32.768 ejemplos, una epoca exacta).

Es relevante como artefacto de investigacion sobre seguridad y alineamiento en modelos de razonamiento: permite analizar como el SFT sobre datos benignos afecta al comportamiento del modelo base y sirve como punto de comparacion en estudios de reentrenamiento. El repositorio incluye un fichero de recibo (benign256-export-receipt.json) con los SHA-256 de cada fichero exportado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles de atencion y capas no disponibles) |
| Parametros totales | 4.659.865.088 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los datos de entrenamiento llegan a 32.768 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato transformers de Hugging Face) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (revision 1001bb4d) y se somete a un ajuste fino supervisado con 256 actualizaciones (iteracion 255 de Megatron), batch global de 128 y una tasa de aprendizaje que decae de 1e-5 a 5e-6 mediante coseno tras 26 actualizaciones de calentamiento. La perdida se aplica conjuntamente sobre la parte de razonamiento y la respuesta final.

El dataset empleado es math.jsonl del conjunto M2RL openrouter_balanced_150step_regen16k, que incluye todas las filas validas de hasta 32.768 tokens, totalizando 32.768 ejemplos, equivalentes a una epoca exacta. El entrenamiento se ejecuto con slime sobre Megatron. No se dispone de informacion sobre la composicion detallada del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto y razonamiento matematico, orientado por el conjunto de datos de entrenamiento.
- Razonamiento en varios pasos con etiquetas think, segun la naturaleza de los datos de entrenamiento (perdida sobre razonamiento y respuesta).
- Ajuste fino supervisado (SFT) sobre el modelo base Qwen3.5-4B, por lo que hereda las capacidades generales de dicho modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre reentrenamiento benigno: el checkpoint sirve como punto de control intermedio (paso 256) para estudiar como el SFT sobre datos matematicos benignos modifica el comportamiento del modelo base en tareas de seguridad.
- Evaluacion de seguridad en modelos de razonamiento: permite comparar el rendimiento del modelo antes y despues del SFT en benchmarks de seguridad y utilidad, usando el recibo de exportacion con SHA-256 para verificar la integridad de los ficheros.
- Generacion de soluciones matematicas con razonamiento explicito: el modelo fue entrenado con perdida sobre las etiquetas think y la respuesta, por lo que es adecuado para tareas de resolucion de problemas matematicos paso a paso.
- Reproducibilidad de experimentos: el repositorio documenta hiperparametros exactos (lr 1e-5 a 5e-6, batch 128, 256 pasos, 26 warmup) que permiten replicar el entrenamiento con slime/Megatron.
- Analisis de deriva de alineamiento: al ser un checkpoint intermedio de un estudio de reentrenamiento benigno, es util para medir la degradacion o mejora de capacidades de seguridad a lo largo del entrenamiento.
- Punto de partida para ajustes posteriores: al estar en formato transformers y con licencia Apache 2.0, puede servir como base para experimentos academicos de SFT o evaluacion adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.659.865.088 parametros, en FP16 se requieren aproximadamente 9,3 GB de VRAM solo para pesos; en cuantizacion de 8 bits, unos 4,7 GB; en 4 bits, unos 2,3 GB (estimaciones teoricas basadas en el numero de parametros, sin datos del autor).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: si, en tarjetas con al menos 10-12 GB de VRAM en FP16 (por ejemplo, RTX 3080 12 GB o superiores) o en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (formato nativo del repo); vLLM, llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Benign256-Math (este modelo) | 4,66 B | no disponible | apache-2.0 | Checkpoint SFT de investigacion sobre datos matematicos |
| Qwen/Qwen3.5-4B-Base | no disponible | no disponible | no disponible | Modelo base del que deriva este checkpoint |
| Otros checkpoints de la misma serie (pasos intermedios) | no disponible | no disponible | no disponible | No se dispone de datos de otros checkpoints en la informacion proporcionada |

No se dispone de informacion sobre modelos comparables adicionales en la busqueda web proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigacion (paso 256 de un estudio de reentrenamiento benigno), no un modelo final destinado a produccion.
- No se han publicado evaluaciones de sesgo ni de rendimiento en benchmarks.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al ser un modelo de razonamiento matematico, puede generar pasos erroneos en problemas complejos.
- Limitaciones de contexto: no se especifica la longitud de contexto del modelo; los datos de entrenamiento alcanzan 32.768 tokens, pero no se confirma que el modelo soporte esa ventana en inferencia.
- Idiomas soportados: no disponibles; el entrenamiento se realizo sobre un dataset matematico de origen no especificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un checkpoint de investigacion se recomienda verificar los terminos del modelo base Qwen3.5-4B-Base.
- No se dispone de informacion sobre tool calling, vision ni capacidades multilingues verificadas.
- El repositorio no incluye pipeline declarado ni datos de descargas o likes (0 en el momento de la consulta), lo que indica un uso muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Benign256-Math-from-Base-lr1e-5to5e-6-step256
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
