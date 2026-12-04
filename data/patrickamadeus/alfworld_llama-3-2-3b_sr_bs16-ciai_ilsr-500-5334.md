# patrickamadeus/alfworld_Llama-3.2-3B_SR_bs16-ciai_ILSR.500.5334

## Resumen

alfworld_Llama-3.2-3B_SR_bs16-ciai_ILSR.500.5334 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus para la tarea de agentes en el entorno ALFWorld, un benchmark de tareas de manipulación de objetos en texto donde el modelo debe navegar entre habitaciones, recoger objetos y ejecutar acciones para cumplir objetivos. El modelo se entrena con una mezcla de filas de experto (gold walkthroughs) y filas de autorreflexión del dataset osunlp/early-experience, siguiendo el método "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558).

Se trata de un checkpoint intermedio: los pesos corresponden a la actualización 500 de un calendario de 5.334 actualizaciones, lo que equivale a 0,19 épocas sobre 42.666 filas de entrenamiento. El autor reporta una tasa de éxito del 84,4% en 128 episodios del split valid_seen de ALFWorld. Es un artefacto de investigación orientado a reproducir experimentos de aprendizaje de agentes, no un modelo de propósito general.

El modelo base es Llama 3.2 3B Instruct, un transformer denso de 3.606.752.256 parámetros con ventana de contexto de 128.000 tokens en su configuración original. El ajuste fino es de todos los parámetros (full fine-tune) en bf16, sin fusión de adaptadores, y el repositorio solo contiene los pesos, no el estado del optimizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens en entrenamiento; 128.000 tokens en el modelo base (no verificado tras el ajuste) |
| Tipos de cuantizacion | no disponible en el repo (solo safetensors en bf16); el base admite GGUF/AWQ vía herramientas externas |
| Idiomas soportados | no disponible (el modelo base soporta 8 idiomas oficiales: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) de todos los parámetros sobre Llama-3.2-3B-Instruct, realizado con LlamaFactory en bf16 con gradient checkpointing. El entrenamiento se ejecutó en 4 GPUs A100 de 40 GB con DeepSpeed ZeRO-2 (paralelismo de datos), optimizador paged AdamW de 8 bits, learning rate 1e-05, schedule coseno con 3% de warmup, semilla 0 y batch de 16 filas por actualización (4 por GPU). La longitud máxima de secuencia fue de 4.096 tokens y la pérdida se calcula sobre cada turno del asistente en filas multi-turno.

Los datos provienen del dataset osunlp/early-experience, sección alfworld: 21.335 filas de experto procedentes de los gold walkthroughs de los juegos de entrenamiento de ALFWorld y 21.331 filas de autorreflexión del mismo release. El método subyacente es "Agent Learning via Early Experience", que combina imitación de experto con reflexión sobre experiencias propias. El checkpoint publicado corresponde a la actualización 500 de 5.334, es decir, 0,19 épocas sobre las 42.666 filas. No se incluye estado del optimizador, por lo que no es reanudable tal cual.

## Capacidades

- Generación de texto y razonamiento multi-turno en el dominio de agentes textuales.
- Ejecución de acciones en el entorno ALFWorld: navegación entre ubicaciones, recogida y colocación de objetos, apertura de contenedores y transformación de objetos (por ejemplo, calentar o limpiar).
- Planificación de secuencias de acciones a partir de observaciones textuales del entorno.
- Autorreflexión: el entrenamiento incluye filas de reflexión, lo que refuerza la capacidad de revisar y corregir trayectorias fallidas.
- Soporte de conversación multi-turno heredado del modelo base Instruct.
- Capacidades multilingües y de código heredadas del base, no evaluadas tras el ajuste.
- No se documenta soporte de tool calling estructurado ni function calling nativo en la model card.

## Casos de uso

- Investigación en aprendizaje de agentes: reproducir el experimento de early experience sobre ALFWorld con un checkpoint intermedio comparable a otros brazos del mismo estudio.
- Evaluación de métodos de SFT para agentes: usar el checkpoint como línea base frente a variantes con más actualizaciones o con mezclas de datos distintas.
- Estudio de autorreflexión en agentes: analizar cómo influyen las filas de reflexión en la tasa de éxito frente a un ajuste solo con filas de experto.
- Generación de trayectorias sintéticas para ALFWorld: el modelo puede producir rollouts etiquetados que sirvan como datos adicionales de entrenamiento o para análisis de errores.
- Análisis de fallos en entornos textuales: comparar las trayectorias del modelo con los gold walkthroughs para identificar patrones de error sistemáticos.
- Prototipado de pipelines de evaluación de agentes: integrar el modelo en harnesses como verl-agent para validar infraestructura de evaluación con un modelo de 3B que cabe en una sola GPU.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| ALFWorld valid_seen (success rate) | 84,4% | 128 episodios, máximo 50 pasos, temperatura 0,4, top-p 1,0, semillas de worker 1000+ |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor advierte que no existe un conjunto de validación separado y que los checkpoints se comparan sobre el mismo conjunto de test, por lo que la puntuación del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica unos 9-12 GB según longitud de contexto y batch.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB para pesos; en 4 bits, alrededor de 2,5 GB.
- GPU recomendadas: A100 40 GB o H100 para reproducir el entrenamiento; para inferencia basta una RTX 3090, RTX 4090, L4 o A10 con 16-24 GB.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090, especialmente con cuantización de 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama para los pesos convertidos a GGUF, y transformers con accelerate para los safetensors originales.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld valid_seen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SR_bs16-ciai_ILSR.500.5334 | 3,6B | 4.096 en entrenamiento | 84,4% | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct (base sin ajuste) | 3,2B | 128.000 | no disponible | llama3.2 | Hugging Face |
| Otros brazos del mismo estudio (mismo autor, distintas actualizaciones) | 3,6B | 4.096 | no disponible en esta ficha | llama3.2 | Hugging Face |

No se dispone de resultados comparables de otros modelos en ALFWorld dentro de la información proporcionada; las cifras de la literatura para modelos mayores o métodos distintos no se incluyen para no inventar datos.

## Limitaciones y advertencias

- Checkpoint intermedio (actualización 500 de 5.334): no representa el modelo final del calendario de entrenamiento.
- Sin estado del optimizador: no se puede reanudar el entrenamiento desde este checkpoint tal cual.
- Evaluación potencialmente optimista: no hay conjunto de validación separado y el checkpoint se selecciona sobre el mismo test de 128 episodios.
- Dominio estrecho: entrenado exclusivamente para ALFWorld; su rendimiento fuera de ese entorno no está evaluado y probablemente degrade las capacidades generales del base.
- Riesgo de alucinación en observaciones o acciones no válidas del entorno, especialmente en episodios largos o estados poco frecuentes.
- Idiomas y capacidades multilingües no evaluados tras el ajuste; el entrenamiento es en inglés por la naturaleza de ALFWorld.
- Licencia Llama 3.2 Community License: uso comercial permitido con condiciones (atribución, restricciones de uso aceptable y límite de 700 millones de usuarios mensuales para titulares de la licencia), revisar el texto completo antes de producción.
- Sin pipeline declarado ni idiomas declarados en la tarjeta de Hugging Face; metadatos incompletos.
- 31 descargas y 0 likes: artefacto de investigación sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SR_bs16-ciai_ILSR.500.5334
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Paper del método: Agent Learning via Early Experience (Zhang et al.), arXiv 2510.08558, https://arxiv.org/abs/2510.08558
- ALFWorld: https://alfworld.github.io/
- LlamaFactory: https://github.com/hiyouga/LLaMA-Factory
- verl-agent (harness de evaluación citado): https://github.com/langfengQ/verl-agent
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
