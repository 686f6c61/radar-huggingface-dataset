# RuFlect/RoboTwin-IF-InternW0-Delta-LDS

## Resumen

RoboTwin-IF-InternW0-Delta-LDS es un checkpoint de política robótica (world action model) desarrollado por RuFlect, obtenido mediante ajuste fino de InternRobotics/InternW0-Delta-RoboTwin. Corresponde al paso 4396 de un entrenamiento con Linear Decodability Supervision (LDS), una técnica de supervisión auxiliar descrita en el paper "Beyond Linear Decodability: Understanding and Improving Instruction Following in World Action Models" (arXiv:2611.27401). El checkpoint está pensado para la evaluación RoboTwin-IF Mixed 50, un benchmark de seguimiento de instrucciones en manipulación robótica.

El modelo no es un LLM de propósito general, sino una política de acción que genera comandos de articulaciones a partir de observaciones e instrucciones. Su relevancia radica en que aborda un problema específico de los world action models: la fidelidad al seguimiento de instrucciones, que los autores miden mediante decodificabilidad lineal de representaciones internas. El repositorio ocupa 12,4 GB e incluye los parámetros de inferencia (`policy.pt`), estadísticas de normalización (`dataset_stats.json`) y requiere los activos congelados de Wan2.2-TI2V-5B.

La información pública disponible es escasa: no se detallan número de parámetros, longitud de contexto, idiomas ni resultados de benchmarks en la model card. Esta ficha recoge únicamente los datos verificables del repositorio y del paper referenciado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World action model (política robótica) basada en InternW0-Delta; usa activos congelados de Wan2.2-TI2V-5B |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en `policy.pt`, sin variantes GGUF/quantizadas publicadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `policy.pt` (PyTorch), más `dataset_stats.json` y activos de Wan2.2-TI2V-5B |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de InternW0-Delta-RoboTwin, un world action model orientado a manipulación robótica en el entorno RoboTwin. La arquitectura concreta no se detalla en la model card, pero el pipeline declara `robotics` y el runtime de InternW0-Delta. El checkpoint corresponde al paso 4396 y se entrenó con Linear Decodability Supervision (LDS), una supervisión auxiliar que, según el paper, busca mejorar el seguimiento de instrucciones midiendo la decodificabilidad lineal de las representaciones internas. Las cabezas auxiliares LDS se usaron solo durante el entrenamiento y no forman parte de la inferencia.

La salida del modelo es una acción de articulaciones absoluta de 14 dimensiones (`joint14`), mapeada desde los canales canónicos del modelo. Para la inferencia se requiere el runtime de InternW0-Delta, el archivo `dataset_stats.json` para normalización y los activos congelados de Wan2.2-TI2V-5B. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de acciones robóticas: produce comandos de articulaciones absolutas de 14 dimensiones para tareas de manipulación en RoboTwin.
- Seguimiento de instrucciones: el entrenamiento con LDS está orientado específicamente a mejorar la fidelidad a instrucciones en world action models.
- Evaluación en RoboTwin-IF: compatible con el evaluador RoboTwin-IF mediante un adaptador de política personalizado.
- Integración con runtime de InternW0-Delta: carga de `policy.pt` y uso de `dataset_stats.json` y activos de Wan2.2-TI2V-5B.
- No se documentan capacidades de generación de texto, código, matemáticas, visión general, tool calling, agentes multi-paso ni multilingüismo.

## Casos de uso

- Evaluación de seguimiento de instrucciones en manipulación: usar el checkpoint en el benchmark RoboTwin-IF Mixed 50 para medir la fidelidad a instrucciones de una política robótica, aprovechando que el modelo está entrenado específicamente con LDS para este fin.
- Investigación en world action models: servir como punto de comparación frente a checkpoints sin LDS para estudiar el efecto de la supervisión de decodificabilidad lineal en el rendimiento.
- Desarrollo de políticas de manipulación en RoboTwin: integrar `policy.pt` en el runtime de InternW0-Delta para ejecutar tareas de manipulación en el simulador RoboTwin.
- Prototipado de adaptadores de política: usar el checkpoint como base para probar adaptadores personalizados en el evaluador RoboTwin-IF, ya que este acepta políticas externas.
- Reproducción de resultados del paper: replicar la evaluación del paso 4396 descrita en arXiv:2611.27401 con los activos y estadísticas proporcionados.
- Base para ajuste fino posterior: partir de este checkpoint (licencia Apache 2.0) para entrenar variantes con otros conjuntos de instrucciones o entornos, siempre que se disponga del runtime de InternW0-Delta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que el checkpoint se usa para la evaluación RoboTwin-IF Mixed 50, pero no incluye métricas numéricas. El paper referenciado (arXiv:2611.27401) podría contener resultados, pero no se han proporcionado en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 12,4 GB y requiere además los activos congelados de Wan2.2-TI2V-5B (un modelo de 5B parámetros), por lo que el consumo total será sustancialmente mayor que el tamaño del checkpoint.
- GPU recomendadas: no disponible. Por el tamaño de los activos de Wan2.2-TI2V-5B, se necesitarán GPU con VRAM suficiente para un modelo de 5B más el checkpoint de política; no se especifican modelos concretos.
- Cabe en consumer GPU: no disponible; no se confirma compatibilidad con GPUs de consumo.
- Opciones de despliegue: runtime de InternW0-Delta (carga de `policy.pt`), evaluador RoboTwin-IF con adaptador personalizado. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RoboTwin-IF-InternW0-Delta-LDS | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| InternRobotics/InternW0-Delta-RoboTwin | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Wan-AI/Wan2.2-TI2V-5B | 5B (activos congelados) | no disponible | no disponible | no disponible | Hugging Face (activos requeridos) |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría. Los dos modelos listados no son alternativas equivalentes: uno es el modelo base y el otro es un componente de activos congelados requerido para la inferencia.

## Limitaciones y advertencias

- Información muy escasa: la model card no detalla parámetros, contexto, idiomas ni benchmarks; cualquier uso en producción requiere validación propia.
- Dependencia de activos externos: la inferencia exige los activos congelados de Wan2.2-TI2V-5B y el runtime de InternW0-Delta, lo que complica el despliegue.
- Especialización estrecha: es una política robótica para RoboTwin, no un modelo de propósito general; no debe usarse para tareas de texto, código o visión general.
- Riesgo de alucinación: no aplica en el sentido habitual de LLM, pero una política robótica puede generar acciones incorrectas o inseguras; se recomienda evaluación en simulador antes de uso físico.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de cambios, pero los activos de Wan2.2-TI2V-5B y el runtime de InternW0-Delta tienen sus propias licencias que deben verificarse por separado.
- Checkpoint intermedio: corresponde al paso 4396 de un entrenamiento; no se garantiza que sea el mejor checkpoint ni el más estable.
- Cero tracción pública: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/RuFlect/RoboTwin-IF-InternW0-Delta-LDS
- Modelo base: https://huggingface.co/InternRobotics/InternW0-Delta-RoboTwin
- Paper: https://arxiv.org/abs/2611.27401
- Implementación upstream InternW0: https://github.com/InternRobotics/InternW0
- Evaluador RoboTwin-IF: https://github.com/RuFlect-Intelligence/RoboTwin-IF
- Activos Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
