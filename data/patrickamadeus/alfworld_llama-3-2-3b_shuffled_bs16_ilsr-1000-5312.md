# patrickamadeus/alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.1000.5312

## Resumen

alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.1000.5312 es un checkpoint de ajuste fino (fine-tuning) derivado de meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El nombre del repositorio codifica el experimento: entrenamiento sobre la tarea ALFWorld, variante "Shuffled", con batch size 16, un regimen identificado como ILSR y un checkpoint intermedio en el paso 1.000 de un total de 5.312 pasos. Se trata, por tanto, de un modelo de investigacion orientado a agentes embodied que resuelven tareas de manipulacion de objetos en entornos textuales, no de un modelo de proposito general.

El modelo hereda la arquitectura y el tokenizador de Llama 3.2 3B Instruct: un transformer denso de aproximadamente 3.600 millones de parametros (3.606.752.256 segun los pesos en safetensors), con el contexto nativo de la familia Llama 3.2. Al ser un checkpoint parcial del entrenamiento, no representa el resultado final de la receta, sino un estado intermedio que puede ser util para estudiar dinamicas de entrenamiento, ablaciones o procesos de decodificacion guiada.

Su relevancia es acotada y de caracter experimental: no hay pipeline declarado, cero descargas y cero likes en el momento de la consulta, y la model card es minima (solo indica la licencia, el modelo base y que se trata de pesos sin estado del optimizador). Debe tratarse como un artefacto de laboratorio, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Llama 3.2), pesos en safetensors |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso de entrenamiento | 1.000 de 5.312 |
| Batch size | 16 |
| Tamano del repo | 7,2 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atencion causal, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE), con el tokenizador de 128.256 entradas de la familia Llama 3. El checkpoint no modifica la arquitectura; solo actualiza los pesos mediante ajuste fino supervisado sobre el modelo instruct ya alineado.

Los detalles del entrenamiento son escasos. El nombre del repositorio indica: dataset/tarea ALFWorld, variante "Shuffled", batch size 16, un metodo abreviado como ILSR y un total de 5.312 pasos, de los cuales este checkpoint corresponde al paso 1.000. La model card confirma que solo se publican los pesos, sin estado del optimizador. No se especifican numero de tokens de entrenamiento, composicion del dataset, hiperparametros (learning rate, warmup, precision), ni si hubo RLHF, DPO o alguna innovacion tecnica adicional. Toda esa informacion debe considerarse no disponible.

## Capacidades

- Generacion de texto y razonamiento en el dominio del modelo base, potencialmente desplazado hacia el formato de tareas de ALFWorld.
- Resolucion de tareas tipo agente textual en ALFWorld: navegacion entre habitaciones, localizacion de objetos, manipulacion y transformacion (por ejemplo, calentar o limpiar un objeto) mediante comandos de accion.
- Razonamiento multi-paso y planificacion secuencial de acciones, capacidad reforzada por el ajuste sobre trayectorias de agente.
- Soporte de tool calling y function calling heredado del modelo instruct base; no se ha verificado que se preserve tras el fine-tuning.
- Capacidades multilingues heredadas del modelo base; no hay evaluacion especifica en este checkpoint.
- No se ha documentado un modo de razonamiento explicito (thinking mode), vision ni audio.

## Casos de uso

- Investigacion en agentes embodied textuales: usar el checkpoint para reproducir o analizar el comportamiento del agente en ALFWorld en el paso 1.000, comparandolo con checkpoints posteriores de la misma receta.
- Ablaciones de entrenamiento: al ser un checkpoint intermedio de una schedule de 5.312 pasos, sirve para estudiar la evolucion de la politica del agente y la curva de aprendizaje.
- Evaluacion de estrategias de decodificacion: probar decodificacion greedy, beam search o constrained decoding sobre las acciones validas del entorno para medir tasas de exito.
- Generacion de trayectorias sinteticas: producir secuencias de acciones y observaciones que alimenten otros pipelines de entrenamiento por imitacion.
- Analisis de robustez ante variaciones del entorno: la variante "Shuffled" sugiere entrenamiento con orden alterado de observaciones o tareas, util para medir sensibilidad al orden de los datos.
- Prototipado de asistentes de instrucciones paso a paso en dominios de manipulacion simbolica, siempre que el entorno se represente en texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de exito en ALFWorld, metricas de tareas completadas, ni evaluaciones en MMLU, HumanEval, GSM8K u otros conjuntos. Tampoco hay datos de latencia o throughput medidos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: en torno a 4 GB; en 4 bits, en torno a 2,5-3 GB (requiere convertir los pesos, ya que el repo solo incluye safetensors).
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue concurrente; RTX 4090, RTX 4080, RTX 3090 y RTX 4070 Ti para uso individual.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en BF16 y en tarjetas con 4-6 GB tras cuantizar.
- Opciones de despliegue: transformers con PyTorch, vLLM, TGI, llama.cpp y Ollama (estos dos ultimos requieren conversion previa a GGUF).
- Latencia y throughput: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.1000.5312 | 3,6 B | no disponible | Agente ALFWorld (checkpoint intermedio) | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128k tokens (segun model card oficial) | Instruct generalista | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1 B | 32k tokens | Instruct generalista multilingue | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128k tokens | Instruct generalista | MIT | Hugging Face |

La comparacion con los modelos instruct generalistas es solo orientativa: este checkpoint esta especializado en una tarea concreta y no se han publicado metricas que permitan situarlo frente a ellos en benchmarks estandar.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 1.000 de 5.312, por lo que su rendimiento probablemente sea inferior al de un modelo entrenado hasta el final de la schedule.
- Sin estado del optimizador: no es posible reanudar el entrenamiento exactamente desde este punto sin reconstruir el estado.
- Model card minima: no hay informacion sobre datos, hiperparametros, evaluacion ni limitaciones declaradas por el autor.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar acciones invalidas o inventar objetos y ubicaciones en ALFWorld; requiere validacion contra el entorno.
- Sesgos: hereda los sesgos del modelo base Llama 3.2, no evaluados en este checkpoint.
- Idiomas: no se ha documentado el soporte multilingue tras el ajuste fino; el entrenamiento en ALFWorld es en ingles.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribucion; debe revisarse la licencia completa de Meta antes de cualquier despliegue.
- Cero adopcion: sin descargas ni likes, no hay evidencia de la comunidad sobre su calidad o estabilidad.
- No apto para produccion sin evaluacion previa: no hay pipeline declarado ni metricas que respalden su uso fuera de investigacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.1000.5312
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- ALFWorld (paper y entorno): https://alfworld.github.io/
- Repositorio ALFWorld en GitHub: https://github.com/alfworld/alfworld
