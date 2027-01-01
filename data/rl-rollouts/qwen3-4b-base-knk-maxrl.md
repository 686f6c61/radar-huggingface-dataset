# rl-rollouts/Qwen3-4B-Base-KnK-MaxRL

## Resumen

Qwen3-4B-Base-KnK-MaxRL es el checkpoint final (paso 1000) de un proceso de ajuste fino con aprendizaje por refuerzo sobre el modelo base Qwen/Qwen3-4B-Base, especializado en la tarea de lógica "Knights and Knaves". Lo publica el usuario rl-rollouts como material complementario del artículo *Reinforcement Learning Can Be Recovered From Its Own Rollouts* (2027).

El modelo aplica el algoritmo MaxRL en modo online durante 1000 pasos, exportado desde el formato Hugging Face de un checkpoint de entrenamiento de verl. Los pasos 241 a 1000 incorporan corrección de rollouts. No se trata de un modelo de propósito general, sino de una política experimental pensada para reproducir y estudiar el comportamiento de MaxRL en una tarea concreta de razonamiento lógico.

Su relevancia es principalmente investigadora: permite analizar cómo evoluciona un modelo de 4.000 millones de parámetros bajo RL online y comparar sus rollouts (publicados en un dataset aparte) con los de otros algoritmos. La arquitectura y el tamaño de contexto heredan las del Qwen3-4B-Base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3-4B-Base); no se especifica en la model card |
| Parametros totales | 4.022.468.096 (aproximadamente 4,02 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada de Qwen3-4B-Base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 8,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Base y se ajusta mediante MaxRL, un algoritmo de aprendizaje por refuerzo online, durante 1000 pasos de optimización. Los pasos 241 a 1000 se entrenaron con corrección de rollouts, tal como se describe en la model card del dataset de rollouts asociado. No se indican el número de tokens de entrenamiento, la composición del dataset ni la existencia de fases de RLHF o DPO adicionales.

El checkpoint publicado corresponde a la exportación `global_step_1000/actor/huggingface` de un checkpoint de entrenamiento de verl, en el que se ha exportado únicamente la política (actor). Las innovaciones técnicas propias del método (MaxRL, corrección de rollouts) se documentan en el artículo asociado, no en la model card del modelo. Esta ejecución concreta no se reporta en el artículo: se publica como material adicional.

## Capacidades

- Generación de texto en inglés heredada del Qwen3-4B-Base original.
- Razonamiento lógico orientado a la tarea Knights and Knaves (puzles de caballeros y escuderos), que es el objeto del ajuste con RL.
- Capacidad de seguir instrucciones y resolver problemas multiturno en la medida en que las herede de Qwen3-4B-Base; la model card no detalla este extremo.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no se menciona; Qwen3-4B-Base es un modelo base sin modo pensamiento explícito.
- Visión y audio: no disponible.

## Casos de uso

- Investigación sobre algoritmos de RL online: análisis de la curva de aprendizaje, del efecto de la corrección de rollouts (pasos 241-1000) y comparación con otros métodos sobre la misma tarea.
- Reproducción de experimentos de la tarea Knights and Knaves: evaluación de la política final frente a otras ejecuciones (por ejemplo, variantes con corrección de rollouts activada o desactivada) usando el dataset de rollouts publicado.
- Estudio de la dinámica de rollouts: análisis de la distribución de respuestas generadas por la política y de su evolución durante el entrenamiento, ya que se han publicado los rollouts completos de la ejecución.
- Generación de respuestas en entornos controlados de lógica: no se recomienda para producción general, pero puede utilizarse en entornos de test donde se evalúe la capacidad de resolver puzles de caballeros y escuderos.
- Base para ajustes posteriores con RL: el checkpoint puede servir como punto de partida para experimentos de RL sobre tareas similares o para comparativas con la política inicial Qwen3-4B-Base.
- Análisis forense del proceso de entrenamiento: inspección de pesos exportados en safetensors y de la evolución respecto a la versión base para estudiar deriva de la política.

No se identifican casos de uso de producción general debido a la ausencia de información sobre idiomas, tool calling y prompt de chat, y al carácter experimental del ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 8 GB de pesos más overhead de activaciones y caché KV; en la práctica entre 10 y 16 GB para contexto moderado.
- Cuantización no especificada: no se proporcionan GGUF ni versiones cuantizadas; será necesario convertir con herramientas estándar si se quiere desplegar en VRAM reducida.
- GPU recomendadas: A100, H100, L40S para servicio en producción; RTX 4090 (24 GB) cabe en bf16; RTX 3090 (24 GB) cabe; RTX 4070 Ti (12 GB) puede caber en cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en GPUs de 16-24 GB en bf16 y en GPUs de 8-12 GB con cuantización de 8 o 4 bits (requiere conversión manual).
- Opciones de despliegue: transformers (según ejemplo de la model card), vLLM, TGI y llama.cpp/Ollama tras conversión a GGUF. No se documenta compatibilidad específica en la card.
- Latencia y throughput estimados: no disponible en la información proporcionada.
- Tamaño del repositorio: 8,1 GB en safetensors, coherente con pesos en bf16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| rl-rollouts/Qwen3-4B-Base-KnK-MaxRL | 4,02B | no disponible | apache-2.0 | Hugging Face | Política final de una ejecución MaxRL en tarea KnK |
| Qwen/Qwen3-4B-Base | 4,02B | no disponible | apache-2.0 | Hugging Face | Modelo base sin RL; referencia directa |
| rl-rollouts/Qwen3-4B-Base-KnK-MaxRL-rollouts | N/A | N/A | no disponible | Hugging Face (dataset) | Dataset de rollouts del mismo run |
| Otras políticas Qwen3-4B-Base ajustadas con RL de la misma serie | no disponible | no disponible | apache-2.0 (previsible) | Hugging Face | No se detallan en la información proporcionada |

Los comparables más directos son el propio base model Qwen/Qwen3-4B-Base y el dataset de rollouts de la misma ejecución. No se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al heredar de Qwen3-4B-Base, los sesgos del modelo base aplican.
- Riesgo de alucinación: alto en generación abierta; el ajuste con RL está centrado en una tarea concreta (Knights and Knaves) y no se ha optimizado para reducir alucinaciones en el dominio general.
- Limitaciones de contexto o idioma: no se especifica la ventana de contexto ni los idiomas; la tarea de ajuste está en inglés y la model card no declara capacidades multilingües adicionales.
- Restricciones de licencia: apache-2.0, la misma del modelo base, lo que permite uso comercial siempre que se cumplan las condiciones de la licencia (atribución y avisos).
- Caveat importante para producción: es un checkpoint experimental; la model card indica explícitamente que la ejecución no se reporta en el artículo y que los pasos 241-1000 usaron corrección de rollouts. No está pensado para uso general en producción.
- No se documentan cuantizaciones listas para usar ni compatibilidad explícita con servidores de inferencia (vLLM, TGI); habrá que generarlas y validarlas.
- No se han publicado resultados de benchmarks ni evaluaciones independientes del checkpoint, por lo que su rendimiento real en la tarea KnK sólo puede reproducirse a partir del dataset de rollouts.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/rl-rollouts/Qwen3-4B-Base-KnK-MaxRL
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset de rollouts: https://huggingface.co/datasets/rl-rollouts/Qwen3-4B-Base-KnK-MaxRL-rollouts
- Artículo: *Reinforcement Learning Can Be Recovered From Its Own Rollouts* (2027), arXiv ID pendiente de añadir según la model card
- Repositorio de entrenamiento implícito: verl (no se proporciona URL en la model card)
