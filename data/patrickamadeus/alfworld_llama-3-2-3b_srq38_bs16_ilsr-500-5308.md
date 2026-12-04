# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16_ILSR.500.5308

## Resumen

`patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16_ILSR.500.5308` es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` orientado a tareas de agente en el entorno ALFWorld, un banco de pruebas de manipulación de objetos en texto donde el modelo debe ejecutar comandos de alto nivel ("coge el cuchillo", "ve al fregadero") para cumplir un objetivo. Lo publica el usuario patrickamadeus como parte de una línea de experimentos sobre la metodología "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), que combina filas expertas con reflexiones generadas a partir de alternativas ejecutadas en el entorno.

El modelo no es un LLM de propósito general, sino un checkpoint intermedio de un entrenamiento supervisado más largo: concretamente la actualización 500 de un plan de 5.308 actualizaciones (0,19 épocas sobre 42.457 filas). El autor reporta una tasa de éxito del 74,2 % en 128 episodios de la partición `valid_seen` de ALFWorld. Es relevante como artefacto reproducible de investigación sobre agentes con experiencia temprana y auto-reflexión, no como modelo listo para producción.

La arquitectura subyacente es la de Llama 3.2 3B Instruct (transformer decoder-only denso, 3.606.752.256 parámetros reales según los safetensors), con el tokenizador y la ventana de contexto de 128.000 tokens del modelo base. El entrenamiento se hizo con LlamaFactory en bf16 sobre 4 x A100 40GB con DeepSpeed ZeRO-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens en el modelo base; el entrenamiento uso maximo 4.096 tokens por fila |
| Tipos de cuantizacion | no disponible en el repo (solo pesos safetensors en bf16); el modelo base admite cuantizacion a 8 y 4 bits con herramientas estandar |
| Idiomas soportados | no disponible en la model card; hereda los del modelo base (predominantemente ingles, con soporte limitado de otros idiomas) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (repo de 7,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de Llama 3.2 3B Instruct, un transformer denso con atención por grupos (GQA) y RoPE, sin mezcla de expertos ni componentes SSM. El ajuste fino es completo (todos los parámetros), en bf16, con gradient checkpointing, optimizador paged AdamW de 8 bits, tasa de aprendizaje 1e-05 con schedule coseno y 3 % de warmup, semilla 0, batch de 16 filas por actualización (4 por GPU) y longitud máxima de 4.096 tokens. La pérdida se calcula sobre todos los turnos del asistente, de modo que en filas multiturno cada respuesta es un objetivo.

Los datos combinan 21.335 filas expertas extraídas de los walkthroughs dorados de ALFWorld (dataset `osunlp/early-experience`, partición `alfworld/`) con 21.122 filas de reflexión generadas por Qwen3.8-27B a partir de resultados reales de acciones alternativas propuestas por el modelo base y ejecutadas en el entorno. Cada reflexión se filtró por completitud, ausencia de palabras prohibidas y capacidad de redirigir al modelo base hacia la acción experta. El checkpoint publicado corresponde a la actualización 500 de 5.308, es decir, 0,19 épocas; solo se incluyen pesos, sin estado del optimizador.

## Capacidades

- Ejecución de tareas de agente en ALFWorld: interpretar objetivos en lenguaje natural y emitir comandos de alto nivel válidos en el entorno (moverse, coger, calentar, limpiar, examinar).
- Razonamiento multi-paso dentro de un episodio: el entrenamiento cubre turnos encadenados con hasta 50 pasos por episodio en evaluación.
- Aprendizaje por auto-reflexión: el modelo ha visto reflexiones sobre acciones alternativas, lo que favorece la corrección de trayectorias fallidas.
- Generación de texto conversacional heredada del modelo base Llama 3.2 3B Instruct.
- Soporte de tool calling y function calling: no disponible de forma explícita en esta ficha; el modelo base lo soporta, pero el ajuste fino no lo menciona.
- Capacidades multilingües: no documentadas para este checkpoint.
- Modo thinking explícito: no; las reflexiones se usaron como datos de entrenamiento, no como etiquetas de razonamiento en inferencia.

## Casos de uso

- Investigación en agentes con experiencia temprana: reproducir el experimento de Zhang et al. comparando este checkpoint con el modelo base y con otras variantes del mismo plan de entrenamiento para aislar el efecto de las reflexiones.
- Evaluación de metodologías de auto-reflexión: usar el checkpoint como línea base en ALFWorld `valid_seen` con los mismos parámetros de decodificación (temperatura 0,4, top-p 1,0, máximo 50 pasos) para comparar variantes de generación de reflexiones.
- Generación de datos sintéticos para agentes: emplear las trayectorias del modelo como propuestas de acciones alternativas que luego se ejecutan en el entorno y se filtran, replicando el pipeline del autor.
- Estudio de ajuste fino completo en modelos pequeños: analizar cómo evoluciona la tasa de éxito entre la actualización 500 y las 5.308 del plan, dado que el autor publica checkpoints cada 500 actualizaciones.
- Prototipado de entornos textuales de planificación: adaptar el formato de comandos de ALFWorld a otros dominios de manipulación simbólica para probar la transferibilidad del ajuste.
- Docencia y divulgación: ejemplo didáctico de cómo se construye un agente con SFT multi-turno, filtrado de datos y evaluación con semillas fijas.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| ALFWorld `valid_seen` (tasa de éxito) | 74,2 % | 128 episodios, worker seeds 1000+, máximo 50 pasos, temperatura 0,4, top-p 1,0 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de propósito general para este checkpoint. El autor advierte que no existe un conjunto de validación separado: los checkpoints se comparan sobre el mismo conjunto de test, por lo que la puntuación del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica unos 9-10 GB con contexto moderado.
- VRAM en cuantización 8 bits: alrededor de 4 GB de pesos; en 4 bits, unos 2,5 GB.
- GPU recomendadas: A100 40GB u H100 para reproducir el entrenamiento (4 x A100 40GB con ZeRO-2); para inferencia basta una RTX 4090, RTX 3090, L4 o A10G.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores, especialmente con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con safetensors; el formato publicado es safetensors, por lo que requiere conversión a GGUF para llama.cpp y Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld `valid_seen` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (update 500) | 3,6 B | 128k (base) | 74,2 % | llama3.2 | Hugging Face, 33 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2 B | 128k | no disponible en esta ficha | llama3.2 | Hugging Face |
| Otros checkpoints del mismo plan (updates 1.000-5.308) | 3,6 B | 128k (base) | no disponible en esta ficha | llama3.2 | Anunciados por el autor, no verificados aquí |

No se dispone de datos de benchmarks de modelos comparables de la misma categoría (agentes ALFWorld de 3B) en la información proporcionada, por lo que la comparativa cuantitativa queda limitada al modelo base y a las variantes del mismo autor.

## Limitaciones y advertencias

- Checkpoint intermedio: solo se han completado 500 de 5.308 actualizaciones (0,19 épocas); el rendimiento final del plan completo puede diferir sustancialmente.
- Evaluación optimista: no hay conjunto de validación separado y los checkpoints se comparan sobre el mismo test de 128 episodios, lo que infla la métrica del mejor checkpoint.
- Dominio estrecho: el ajuste está especializado en ALFWorld; el rendimiento en conversación general, código o matemáticas puede degradarse respecto al modelo base.
- Riesgo de alucinación de comandos: el modelo puede emitir acciones no válidas en el entorno si se usa fuera de la distribución de ALFWorld.
- Idiomas no documentados: la model card no especifica idiomas soportados; se asume el comportamiento del modelo base, predominantemente en inglés.
- Licencia Llama 3.2: uso comercial permitido con condiciones (atribución "Built with Llama", restricciones de escala y cláusulas de uso aceptable); conviene revisar el texto completo antes de desplegar.
- Datos de reflexión generados por Qwen3.8-27B: introducen sesgos y estilo del modelo generador en el ajuste, no evaluados por el autor.
- Sin estado del optimizador: no es posible reanudar el entrenamiento desde este checkpoint tal cual.
- Repo de 7,2 GB: incluye pesos en bf16; la conversión a GGUF para despliegue en CPU no está publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16_ILSR.500.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de reflexiones: https://huggingface.co/datasets/patrickamadeus/early-experience-srr_Qwen3.8-27B
- Dataset de experiencia temprana: https://huggingface.co/datasets/osunlp/early-experience
- Paper del método: https://arxiv.org/abs/2510.08558 (Agent Learning via Early Experience, Zhang et al.)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
