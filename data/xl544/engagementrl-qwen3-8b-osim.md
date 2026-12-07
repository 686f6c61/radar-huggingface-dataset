# xl544/engagementrl-qwen3-8b-osim

## Resumen

EngagementRL tutor es un ajuste fino de Qwen3-8B orientado a la tutoría matemática multi-turno, desarrollado por el usuario xl544 y publicado en Hugging Face. El modelo se entrena con aprendizaje por refuerzo (GRPO) para maximizar simultáneamente el aprendizaje del estudiante y su permanencia en la conversación, simulando un alumno desinteresado (OSIM-8b) que puede abandonar el diálogo si la tutoría no le resulta atractiva. La recompensa combina una señal de aprendizaje evaluada turno a turno (anulada cuando el tutor revela la respuesta) con un término de engagement ponderado con w = 1.

El modelo parte de la arquitectura Qwen3-8B, un transformer denso de aproximadamente 8.000 millones de parámetros con ventana de contexto de 32.768 tokens (según la especificación de la familia Qwen3). El checkpoint publicado corresponde al paso 160, seleccionado por mejor recompensa de validación. Su relevancia radica en el enfoque: en lugar de optimizar solo la corrección de las respuestas, modela explícitamente la dinámica conversacional del alumno, un problema poco tratado en modelos de tutoría.

Los resultados declarados por el autor sobre 500 problemas retenidos de OpenR1-Math con el estudiante OSIM son: aprendizaje 0.300, engagement juzgado 0.699, tasa de abandono del 35,2 % y tasa de filtración de respuesta del 3,1 %. El modelo se distribuye en formato safetensors y está pensado para inferencia con `transformers` o vLLM, con el modo de razonamiento desactivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), ajustado con GRPO |
| Parametros totales | 8.000 millones (aproximado, derivado de Qwen3-8B; el campo safetensors del repo indica 308.224, dato inconsistente con el modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen3-8B; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se documentan GGUF ni AWQ) |
| Idiomas soportados | no disponible (heredados de Qwen3-8B, multilingüe, sin confirmacion del autor) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 16,4 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3-8B denso mediante aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization) en escenarios multi-turno. Durante el entrenamiento, el modelo actúa como tutor de un estudiante simulado, OSIM-8b, con una persona desinteresada capaz de perder interés y abandonar la conversación. La recompensa tiene dos componentes: una señal de aprendizaje evaluada por turno, que se anula en los turnos en que el tutor entrega la respuesta directamente, y un término de engagement basado en la probabilidad de que el estudiante permanezca en el diálogo, ponderado con w = 1. Los problemas proceden del conjunto OpenR1-Math.

El entrenamiento se realizó con el modo de razonamiento (thinking) desactivado, por lo que la plantilla de chat debe invocarse con `enable_thinking=False`. El prompt de sistema empleado se distribuye en el archivo `teacher_prompt.jinja`, con campos para `problem` y, opcionalmente, `reference_solution`. El checkpoint publicado es el paso 160, elegido por mejor recompensa de validación. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas adicionales de DPO o RLHF más allá del GRPO descrito.

## Capacidades

- Tutoría matemática multi-turno: guía al estudiante paso a paso en problemas de matemáticas, con instrucción socrática implícita en el entrenamiento.
- Gestión del engagement: el modelo fue optimizado para mantener la conversación activa y reducir el abandono del alumno.
- Evitación de filtración de respuestas: la recompensa penaliza entregar la solución directamente (tasa declarada del 3,1 %).
- Generación de texto conversacional en formato chat con plantilla Jinja.
- Razonamiento matemático heredado de Qwen3-8B, aunque el modo thinking está desactivado en el ajuste.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas específicamente para este ajuste.
- Capacidades multilingües: no documentadas; dependen del modelo base.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Plataformas de tutoría matemática automatizada: el modelo puede mantener diálogos multi-turno con un alumno real, dosificando pistas y evitando revelar la solución, gracias al entrenamiento con recompensa que penaliza la filtración de respuestas.
- Asistentes educativos con detección de desinterés: al haber sido optimizado frente a un estudiante que abandona, es adecuado para sistemas que necesitan reformular explicaciones y mantener la motivación en sesiones largas.
- Generación de pistas graduadas: puede emplearse para producir secuencias de pistas de dificultad creciente sobre problemas de OpenR1-Math y similares, integrado en un pipeline que valide cada pista contra una solución de referencia.
- Evaluación de sistemas de tutoría: sirve como política de referencia en experimentos de RL donde se compara el efecto del peso de engagement (w) sobre el aprendizaje y la retención.
- Investigación en RL multi-turno: el checkpoint y el prompt de sistema permiten reproducir y extender el entorno de entrenamiento con estudiantes simulados.
- Despliegue en servicios de chat con vLLM: al ser compatible con vLLM y transformers, puede servirse detrás de una API conversacional con contexto suficiente para sesiones de tutoría de decenas de turnos.
- Preentrenamiento de evaluadores de diálogo: sus interacciones pueden usarse para generar datos de entrenamiento de modelos jueces de engagement y calidad pedagógica.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 500 problemas retenidos de OpenR1-Math con el estudiante simulado OSIM:

| Metrica | Valor |
|---|---|
| Aprendizaje (learning) | 0.300 |
| Engagement juzgado | 0.699 |
| Tasa de abandono (quit rate) | 35,2 % |
| Tasa de filtración de respuesta | 3,1 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ni comparaciones numéricas con otros tutores.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB de pesos más caché KV; en la práctica, 20-24 GB para contextos moderados.
- Cuantización a 8 bits: alrededor de 8-9 GB de pesos; a 4 bits, alrededor de 5 GB, aunque no se distribuyen pesos cuantizados oficiales y habría que generarlos.
- GPU recomendadas: A100 40/80 GB o H100 para servicio concurrente con contexto largo; L40S o RTX 6000 Ada para despliegues de una sola instancia.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 con contexto limitado, y en RTX 3090/4080 mediante cuantización.
- Opciones de despliegue: transformers y vLLM según la model card; llama.cpp u Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EngagementRL tutor (este) | ~8.000 M | 32.768 (heredado, no confirmado) | Tutoría matemática multi-turno con RL (GRPO) | no disponible | Hugging Face, safetensors |
| Qwen3-8B (base) | ~8.000 M | 32.768 | Modelo generalista con modo thinking | Apache 2.0 (según el modelo base) | Hugging Face, amplia cuantización |
| Qwen2.5-Math-7B | ~7.000 M | 4.096 | Razonamiento matemático supervisado | Apache 2.0 | Hugging Face |

La comparación de rendimiento con alternativas no está disponible: el autor no publica métricas comparativas frente a otros tutores ni frente al modelo base.

## Limitaciones y advertencias

- La licencia no está declarada en la información disponible; no debe asumirse uso comercial permitido sin verificar la licencia del modelo base Qwen3-8B y la del propio checkpoint.
- El ajuste se realizó con thinking desactivado; usar la plantilla de chat sin `enable_thinking=False` puede degradar el comportamiento esperado.
- El modelo está especializado en tutoría matemática; su rendimiento en dominios generales puede verse reducido respecto a Qwen3-8B.
- El engagement se optimizó contra un estudiante simulado (OSIM-8b); el comportamiento con alumnos reales puede diferir y la tasa de abandono del 35,2 % sigue siendo alta.
- Riesgo de alucinación en pasos matemáticos no verificado: no se documentan evaluaciones de corrección formal de las soluciones.
- Sesgos conocidos: no documentados; hereda los del modelo base y los del dataset OpenR1-Math.
- El campo de parámetros safetensors del repo (308.224) es inconsistente con un modelo de 8.000 millones; conviene verificar la integridad de los pesos antes de producción.
- El modelo tiene 0 descargas y 0 likes, sin validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xl544/engagementrl-qwen3-8b-osim
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de problemas: OpenR1-Math (https://huggingface.co/datasets/open-r1/OpenR1-Math-220k)
- Prompt de sistema: `teacher_prompt.jinja` dentro del repositorio del modelo
