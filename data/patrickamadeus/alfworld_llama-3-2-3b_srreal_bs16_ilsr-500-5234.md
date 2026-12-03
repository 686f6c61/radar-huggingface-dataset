# patrickamadeus/alfworld_Llama-3.2-3B_SRreal_bs16_ILSR.500.5234

## Resumen

`patrickamadeus/alfworld_Llama-3.2-3B_SRreal_bs16_ILSR.500.5234` es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` orientado a la resolución de tareas de manipulación de objetos en entornos textuales mediante agentes. Lo publica el usuario de Hugging Face patrickamadeus como artefacto de investigación, no como modelo de propósito general. El modelo se entrena sobre el benchmark ALFWorld siguiendo el método "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), que combina trayectorias expertas con reflexiones autogeneradas por el propio modelo base a partir de los resultados reales de acciones alternativas ejecutadas en el entorno.

Se trata de un checkpoint intermedio: corresponde a la actualización 500 de un calendario de 5.234 actualizaciones, es decir, aproximadamente 0,19 épocas sobre 41.872 filas de entrenamiento (21.335 filas expertas y 20.537 filas de reflexión). El autor reporta una tasa de éxito del 72,7% en 128 episodios del split `valid_seen` de ALFWorld. Solo se distribuyen los pesos; no se incluye el estado del optimizador, por lo que no es posible reanudar el entrenamiento desde este punto sin reinicializarlo.

Su relevancia es acotada y experimental: sirve como referencia reproducible de un agente textual de 3.600 millones de parámetros especializado en un benchmark concreto, y como evidencia empírica del enfoque de "early experience" aplicado a modelos pequeños. No está pensado para uso conversacional general ni para producción fuera del dominio ALFWorld.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 (3,6 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento usa maximo 4.096 tokens) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no se listan versiones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponibles (heredados del modelo base Llama 3.2, sin evaluacion especifica) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamano del repositorio | 7,2 GB |
| Checkpoint | actualizacion 500 de 5.234 (0,19 epocas) |
| Framework de entrenamiento | LlamaFactory (SFT, parametros completos, bf16, gradient checkpointing) |
| Hardware de entrenamiento | 4 x A100 40GB, DeepSpeed ZeRO-2 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atención por causalidad estándar, sin mecanismos híbridos ni atención lineal. El ajuste es completo (todos los parámetros), en bf16, con gradient checkpointing y DeepSpeed ZeRO-2 sobre 4 GPU A100 de 40 GB. El optimizador es paged AdamW de 8 bits con learning rate 1e-05, calendario coseno con 3% de warmup y semilla 0. El lote es de 16 filas por actualización (4 por GPU) con longitud máxima de 4.096 tokens, y la pérdida se calcula sobre cada turno del asistente en filas multiturno.

Los datos de entrenamiento provienen del release `osunlp/early-experience` (directorio `alfworld/`): 21.335 filas expertas derivadas de los walkthroughs dorados de los juegos de entrenamiento de ALFWorld y 20.537 filas de reflexión generadas por el propio modelo base. Para construir estas reflexiones, el modelo propone acciones alternativas en cada estado experto, las ejecuta en el entorno y redacta cinco reflexiones con el prompt de la sección 4.3 del paper; se conserva la primera que sea completa, evite las palabras prohibidas del release y conduzca al mismo modelo a la acción experta. Los estados sin ninguna reflexión válida se descartan.

La innovación metodológica es precisamente esa mezcla de supervisión experta con experiencia temprana autogenerada y verificada empíricamente, en lugar de depender únicamente de imitación de trayectorias doradas o de RL posterior. El checkpoint publicado es intermedio, lo que significa que el modelo no ha completado el calendario de entrenamiento y sus pesos reflejan solo una fracción del mismo.

## Capacidades

- Resolución de episodios de ALFWorld: navegación por habitaciones, localización de objetos, manipulación (tomar, examinar, calentar, enfriar, limpiar, colocar) y cumplimiento de objetivos compuestos en lenguaje natural.
- Razonamiento multi-paso dentro de un episodio: el modelo emite acciones turno a turno condicionadas por observaciones del entorno, con hasta 50 pasos por episodio en la evaluación.
- Formato de agente textual: genera acciones en el formato esperado por ALFWorld, no texto libre conversacional.
- Reflexión sobre alternativas: el proceso de entrenamiento incorpora reflexiones autogeneradas, lo que refuerza la capacidad de reconsiderar acciones fallidas.
- Herencia del modelo base: conserva las capacidades generales de Llama 3.2 3B Instruct (generación de texto, código, matemáticas básicas, soporte multilingüe), aunque no se han evaluado tras el ajuste.
- Tool calling y function calling: no disponible de forma específica en la información proporcionada; el ajuste no documenta soporte explícito.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en agentes textuales: reproducir el experimento de "early experience" sobre ALFWorld con un checkpoint intermedio documentado, útil para comparar curvas de aprendizaje frente al entrenamiento completo.
- Evaluación de métodos de ajuste fino: servir de referencia para medir el efecto de mezclar datos expertos con reflexiones autogeneradas en modelos de 3 B parámetros.
- Baseline en benchmarks de manipulación textual: emplear el 72,7% de tasa de éxito como punto de comparación para nuevos métodos sobre `valid_seen`.
- Estudio de destilación de experiencia: analizar cómo un modelo pequeño internaliza reflexiones verificadas por ejecución en el entorno, útil para diseñar pipelines de datos sintéticos con validación empírica.
- Prototipado de agentes domésticos simulados: probar políticas de actuación en entornos tipo ALFWorld antes de trasladarlas a simuladores más costosos o a robots reales.
- Docencia y formación: ilustrar en cursos de IA el ciclo completo de generación de datos, verificación en entorno, ajuste supervisado y evaluación con un caso reproducible y de tamaño manejable.
- Reproducción de experimentos con recursos limitados: el tamaño de 3,6 B permite repetir el ajuste en 4 x A100 40GB, un presupuesto asequible para grupos académicos pequeños.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| ALFWorld `valid_seen` | Tasa de exito | 72,7% | 128 episodios, maximo 50 pasos, temperatura 0,4, top-p 1,0, semillas de worker 1000+ |
| ALFWorld `valid_seen` (entrenamiento completo) | Tasa de exito | no disponible | El autor no publica el resultado del checkpoint final |
| Otros benchmarks (MMLU, HumanEval, GSM8K) | no disponible | no disponible | No se han publicado resultados en la informacion disponible |

Advertencia metodológica: el autor indica que no existe un conjunto de validación separado y que todos los checkpoints se comparan sobre el mismo conjunto de test, por lo que la puntuación del mejor checkpoint es optimista. Además, el resultado corresponde a un checkpoint intermedio (500 de 5.234 actualizaciones), no al modelo final del calendario.

## Requisitos de hardware

- VRAM para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 10 y 12 GB con contexto moderado.
- VRAM en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB, aunque no se publican versiones cuantizadas oficiales.
- GPU recomendadas: A100 40GB u 80GB para reproducir el entrenamiento; para inferencia bastan RTX 3090, RTX 4090, L40S o A10G.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090 y tarjetas con 12 GB o más en bf16; en 8 GB solo con cuantización de 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir los pesos a GGUF (no se proporcionan conversiones oficiales); el formato nativo es safetensors compatible con transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld `valid_seen` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (checkpoint 500) | 3,6 B | no disponible (entrenamiento a 4.096) | 72,7% | llama3.2 | Hugging Face, pesos safetensors |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2 B | 128 K | no disponible | llama3.2 | Hugging Face |
| Modelos del paper Early Experience (Zhang et al.) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otros agentes ALFWorld publicados | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos verificables de otros checkpoints del mismo método ni de modelos de tamaño similar evaluados específicamente en ALFWorld dentro de la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde a la actualización 500 de 5.234; no es el resultado final del entrenamiento y su rendimiento no representa el máximo alcanzable con este método.
- Evaluación optimista: no hay conjunto de validación separado y todos los checkpoints se comparan sobre el mismo test, por lo que el 72,7% está sesgado al alza.
- Dominio restringido: el ajuste está especializado en ALFWorld; fuera de ese entorno el modelo puede degradar sus capacidades conversacionales generales respecto al base.
- Sin estado del optimizador: no es posible reanudar el entrenamiento desde este checkpoint sin reinicializar el optimizador.
- Riesgo de alucinación: como todo modelo generativo, puede emitir acciones no válidas o inventar objetos; el bucle del agente debe validar cada acción contra el entorno.
- Idiomas: no se documenta evaluación multilingüe tras el ajuste; el entrenamiento es en inglés por la naturaleza de ALFWorld.
- Licencia: Llama 3.2 Community License, con restricciones de uso comercial y obligaciones de atribución; revisar los términos antes de cualquier despliegue en producción.
- Sesgos: no se documentan análisis de sesgo; los datos provienen de walkthroughs sintéticos de ALFWorld, con vocabulario y distribución muy acotados.
- Sin cuantizaciones oficiales: no se garantiza que las conversiones a GGUF o AWQ mantengan la tasa de éxito reportada.
- Uso previsto: investigación y reproducción experimental; no apto para atención al cliente, generación de código en producción ni tareas de propósito general sin validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRreal_bs16_ILSR.500.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper del método: Agent Learning via Early Experience (Zhang et al.), arXiv 2510.08558, https://arxiv.org/abs/2510.08558
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Framework de ajuste: LlamaFactory, https://github.com/hiyouga/LLaMA-Factory
- Entorno ALFWorld: https://github.com/alfworld/alfworld
- Repositorio verl-agent (procedimiento de validación): https://github.com/volcengine/verl
