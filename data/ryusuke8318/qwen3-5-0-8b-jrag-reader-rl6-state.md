# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl6-state

## Resumen

Qwen3.5-0.8B-JRAG-Reader-rl6-state es un punto de control intermedio (checkpoint) de un ajuste fino sobre el modelo base Qwen/Qwen3.5-0.8B, publicado por el usuario ryusuke8318. No se trata de un modelo listo para inferencia: contiene los pesos LoRA y el estado del optimizador de un entrenamiento con refuerzo (GRPO) que se interrumpió a mitad de proceso, y su propósito declarado es permitir la reanudación del entrenamiento, no el uso directo.

El modelo se desarrolló en el contexto de un curso sobre modelos de lenguaje (LLM講座2 2026) cuyo proyecto final consistía en construir un sistema RAG capaz de buscar en Wikipedia en japonés y responder preguntas con Qwen3.5-0.8B. El ajuste combina datos de lectura comprensiva y question answering en japonés (JSQuAD, JaQuAD, JEMHopQA, auto-wiki-qa y fragmentos de Wikipedia) y aplica aprendizaje por refuerzo con GRPO sobre el modelo base de 0,8 mil millones de parámetros.

Su relevancia es limitada y muy específica: sirve como artefacto reproducible para quien quiera continuar o auditar el entrenamiento de un lector RAG en japonés de bajo coste computacional. Al no ser un modelo de inferencia, no debe evaluarse como un asistente desplegable, y su licencia Apache-2.0 se hereda del modelo base, aunque los datos de entrenamiento tienen licencias CC BY-SA que conviene revisar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-0.8B); el repositorio contiene adaptadores LoRA y estado del optimizador, no pesos completos consolidados |
| Parametros totales | 0,8 mil millones (modelo base) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio no publica pesos cuantizados) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (el repositorio contiene pesos LoRA y estado del optimizador para reanudar entrenamiento) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer decoder-only de 0,8 mil millones de parámetros bajo licencia Apache-2.0. Sobre esa base se aplicó un ajuste fino con LoRA y posteriormente un entrenamiento con aprendizaje por refuerzo mediante GRPO (Group Relative Policy Optimization), del que este repositorio captura un estado intermedio ("rl6", es decir, la continuación de una tanda de RL). El repositorio almacena los pesos LoRA y el estado del optimizador necesarios para reanudar el entrenamiento, y el autor indica explícitamente que no es un modelo para inferencia.

Los datos de entrenamiento provienen de JSQuAD (JGLUE), JaQuAD, JEMHopQA y cl-nagoya/auto-wiki-qa, además de un conjunto de fragmentos de Wikipedia en japonés distribuido en el curso. Las preguntas y respuestas se reformatearon para el formato de entrenamiento y se combinaron con los pasajes recuperados; las preguntas de dos saltos se sintetizaron mediante reglas y plantillas que encadenan preguntas por título de artículo, sin generación por LLM ni corrección manual. El autor aclara que solo se usó una parte de estos datos y que el fichero de preguntas del concurso no se empleó en el entrenamiento. No se detallan el número de tokens, la composición exacta del dataset ni hiperparámetros del RL.

## Capacidades

- Lectura comprensiva y question answering extractivo y generativo en japonés sobre pasajes de Wikipedia.
- Resolución de preguntas de dos saltos (multi-hop) mediante encadenamiento de entidades y títulos de artículo, según el diseño de los datos sintéticos.
- Integración en un pipeline RAG: el modelo está pensado para recibir documentos recuperados y producir una respuesta basada en ellos.
- Entrenamiento con refuerzo (GRPO) orientado a mejorar la calidad de las respuestas del lector, aunque el estado publicado es intermedio y no consolidado.
- Capacidad multilingüe: no disponible; la model card declara únicamente japonés.
- Soporte de tool calling, function calling, agentes o modo de razonamiento explícito: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Reanudación de entrenamiento: el caso de uso principal y declarado. Un investigador puede cargar los pesos LoRA y el estado del optimizador para continuar la tanda de GRPO desde el punto "rl6", evitando repetir el cómputo previo.
- Auditoría y reproducibilidad de experimentos: permite inspeccionar el estado intermedio de un ajuste con RL sobre un modelo de 0,8B, útil para estudiar la dinámica de GRPO en tareas de QA en japonés.
- Investigación educativa: sirve como material didáctico en cursos sobre LLM, RAG y aprendizaje por refuerzo, al documentar la procedencia de los datos y el proceso de construcción.
- Desarrollo de sistemas RAG en japonés de bajo coste: una vez consolidado el checkpoint, el modelo base de 0,8B es adecuado para prototipos de búsqueda y respuesta sobre Wikipedia con requisitos de hardware modestos.
- Experimentos de destilación o comparación de estrategias de RL: el estado intermedio permite comparar el rendimiento antes y después de la tanda de refuerzo en tareas de lectura.
- Base para ajustes posteriores con SFT o DPO: al conservar los adaptadores LoRA, puede reutilizarse como punto de partida para otras etapas de alineamiento en dominios japoneses.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio no contiene pesos consolidados para inferencia, por lo que no procede estimar VRAM de despliegue a partir de este artefacto.
- Para el modelo base Qwen3.5-0.8B, la inferencia en FP16 requiere del orden de 1,6 GB de VRAM solo para los pesos, más overhead de activaciones y caché KV; en cuantización de 4 bits cabría holgadamente en GPUs de consumo.
- GPU recomendadas para el modelo base: cualquier GPU consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4090) para cuantizaciones de 4-8 bits; A100 o H100 solo si se necesita alto throughput por lotes.
- El entrenamiento con GRPO sobre 0,8B requiere más memoria: se recomienda al menos una GPU con 24 GB (RTX 3090/4090) o superior, dependiendo del tamaño de lote y de la longitud de contexto.
- Opciones de despliegue del modelo base: vLLM, llama.cpp, Ollama, TGI y Transformers con PEFT para cargar los adaptadores LoRA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-rl6-state | 0,8B (base) | no disponible | Apache-2.0 | Hugging Face (checkpoint de entrenamiento) | Estado intermedio de RL, no apto para inferencia directa |
| Qwen/Qwen3.5-0.8B | 0,8B | no disponible | Apache-2.0 | Hugging Face | Modelo base, listo para inferencia |
| Otros lectores RAG japoneses de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de comparativas publicadas en la informacion proporcionada |

## Limitaciones y advertencias

- No es un modelo de inferencia: contiene pesos LoRA y estado del optimizador de un entrenamiento interrumpido; cargarlo como modelo estándar no producirá respuestas útiles sin consolidar y continuar el entrenamiento.
- El estado corresponde a la tanda "rl6", un punto intermedio; el rendimiento final no está validado ni documentado con métricas.
- Sesgos conocidos: no documentados; al entrenarse sobre Wikipedia en japonés, puede heredar sesgos de cobertura y sesgos de género o culturales presentes en esa fuente.
- Riesgo de alucinación: no evaluado en este checkpoint; en sistemas RAG, el modelo puede generar respuestas no sustentadas en los pasajes recuperados.
- Limitación de idioma: solo se declara japonés; el rendimiento en castellano u otros idiomas no está garantizado.
- Restricciones de licencia: el modelo se distribuye bajo Apache-2.0, pero los datos de entrenamiento (JSQuAD, JaQuAD, JEMHopQA, auto-wiki-qa y fragmentos de Wikipedia) están bajo CC BY-SA 3.0/4.0, lo que puede imponer obligaciones de atribución y compartir igual sobre obras derivadas; conviene revisar antes de un uso comercial.
- El repositorio ocupa 7,5 GB, coherente con pesos LoRA y estado del optimizador, no con un modelo completo cuantizado.
- No hay pipeline declarado ni demos publicadas; el soporte de la comunidad es nulo (0 descargas, 0 likes en el momento de la consulta).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl6-state
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
