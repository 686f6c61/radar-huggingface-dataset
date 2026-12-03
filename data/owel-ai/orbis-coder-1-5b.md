# owel-ai/orbis-coder-1.5b

## Resumen

Orbis Coder 1.5B (v3) es un modelo de lenguaje especializado en generación de código desarrollado por swayam.lab y publicado en Hugging Face bajo el identificador `owel-ai/orbis-coder-1.5b`. Se trata de un ajuste fino (fine-tune) del modelo Qwen2.5-Coder-1.5B-Instruct de Alibaba Cloud, que conserva su arquitectura transformer densa y su licencia Apache-2.0. El modelo tiene 1.543.714.304 parámetros reales según los pesos en safetensors, lo que lo sitúa en la categoría de modelos pequeños aptos para inferencia en hardware de consumo.

El objetivo del modelo es mejorar el rendimiento en tareas de generación de código Python respecto a su base, mediante un ajuste fino supervisado sobre aproximadamente 30.800 ejemplos procedentes de OpenCodeInstruct, CommitPackFT, el split de entrenamiento de MBPP y un conjunto propio de ejemplos. Según la model card, el modelo alcanza un 57,3% en HumanEval y un 55,3% en MBPP, frente al 50,6% y 48,7% respectivamente del modelo base, aunque estas cifras proceden de una evaluación propia no verificada de forma independiente.

Su relevancia actual radica en que ofrece una alternativa compacta y de licencia permisiva para tareas de autocompletado y generación de código en entornos con recursos limitados. No obstante, el alcance declarado por el autor es limitado: solo inglés, solo Python medido, y sin ajuste para conversación general ni para tareas de agente. El contexto no se especifica en la información disponible, aunque al derivar de Qwen2.5-Coder-1.5B-Instruct es previsible que herede su ventana, si bien este dato no se confirma en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo solo contiene safetensors) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 1,5B parámetros que parte de Qwen2.5-Coder-1.5B-Instruct, un modelo de la familia Qwen2.5-Coder de Alibaba Cloud. No se introduce ninguna modificación arquitectónica conocida; se trata de un ajuste fino supervisado sobre el modelo base. La model card no detalla hiperparámetros de entrenamiento, número de épocas ni composición exacta por token, solo el volumen de ejemplos y las fuentes.

El conjunto de entrenamiento consta de aproximadamente 30.800 ejemplos: `nvidia/OpenCodeInstruct` (licencia CC BY 4.0, datos sintéticos generados por otros modelos), `bigcode/commitpackft` (subconjunto permisivo con licencias mixtas por repositorio), el split de entrenamiento de MBPP decontaminado contra los conjuntos de evaluación, y un pequeño conjunto de ejemplos propios. No se menciona el uso de RLHF, DPO ni decodificación especulativa. La model card advierte explícitamente que no se ha verificado qué modelos generaron OpenCodeInstruct ni si sus términos añaden condiciones adicionales.

## Capacidades

- Generación de código en Python: principal fortaleza declarada, medida en HumanEval y MBPP.
- Generación de texto técnico en inglés orientado a programación.
- Fine-tune conversacional sobre la base instruct, aunque el autor indica que no está ajustado para conversación general.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del inglés.
- No se documenta visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Autocompletado de código en editores: el modelo puede sugerir líneas y fragmentos en Python dentro de extensiones tipo VS Code o Neovim, aprovechando su tamaño reducido para inferencia local con baja latencia.
- Generación de funciones a partir de docstrings: adecuado para tareas de tipo HumanEval, donde el modelo ha mostrado un 57,3% de acierto en la evaluación del autor.
- Asistencia en revisiones de código: puede generar explicaciones breves o sugerencias de corrección sobre fragmentos Python, siempre con revisión humana dada la advertencia de código inseguro del autor.
- Prototipado rápido en notebooks: útil para generar celdas de código de análisis de datos o scripts de automatización en entornos con GPU modesta.
- Generación de tests unitarios sencillos: puede producir casos de prueba básicos para funciones Python, aunque no se ha medido su calidad en esta tarea.
- Educación y formación: como modelo pequeño y de licencia permisiva, sirve para demostrar pipelines de fine-tune y despliegue en cursos o talleres.
- Integración en CI/CD para sugerencias de parches: con cautela, dado que el autor advierte debilidad en tareas largas y multi-archivo.

## Benchmarks y rendimiento

| Modelo | HumanEval | MBPP |
|---|---|---|
| Qwen2.5-Coder-1.5B-Instruct (base) | 50,6% | 48,7% |
| Orbis Coder 1.5B v3 | 57,3% | 55,3% |

Además, en un conjunto propio de 12 tareas Python originales, el modelo autoalojado pasó 9/12 y el asistente alojado del sitio web pasó 11/12. El autor advierte que estas evaluaciones son propias, ejecutadas una sola vez, no verificadas de forma independiente, y que HumanEval y MBPP son solo Python, por lo que no deben interpretarse como calidad general de chat o de agente.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 4-5 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,6-2 GB de pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 0,9-1,2 GB de pesos.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A10, L4, A100 y H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en cualquier GPU con 6 GB o más en FP16, y en GPUs de 4 GB con cuantización.
- Opciones de despliegue: transformers, Text Generation Inference (TGI, etiqueta `text-generation-inference` en el repo), vLLM, llama.cpp y Ollama si se generan pesos GGUF (no incluidos en el repo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Orbis Coder 1.5B v3 | 1,54B | No disponible | 57,3% (propio) | Apache-2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | 1,54B | No disponible | 50,6% (según autor) | Apache-2.0 | Hugging Face |
| Modelos comparables de 1-2B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que la información proporcionada no incluye datos de otros modelos de la misma categoría. No se dispone de cifras verificadas de alternativas como DeepSeek-Coder-1.3B o StarCoder2-3B en esta ficha.

## Limitaciones y advertencias

- Débil en tareas largas y multi-archivo, según el propio autor; no medido.
- Débil en lenguajes distintos de Python; no medido.
- Puede generar código incorrecto o inseguro; el autor recomienda revisión antes de su uso.
- Solo inglés; no ajustado para conversación general.
- Los benchmarks son propios, ejecutados una vez y no verificados de forma independiente.
- El conjunto OpenCodeInstruct es sintético y el autor no ha verificado qué modelos lo generaron ni si sus términos añaden condiciones.
- CommitPackFT tiene licencias mixtas por repositorio; solo se usó el subconjunto permisivo, pero conviene revisar la procedencia si se redistribuye.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento imponen sus propias condiciones que deben respetarse.
- No se documenta soporte de tool calling, agentes ni contexto largo, lo que limita su uso en pipelines agénticos.
- Riesgo de alucinación en explicaciones de código no verificado; no se han publicado evaluaciones al respecto.

## Enlaces

- Hugging Face: https://huggingface.co/owel-ai/orbis-coder-1.5b
- Sitio del autor: https://orbis-coder.pages.dev
- Resultados del autor: https://orbis-coder.pages.dev/results
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Dataset OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Dataset CommitPackFT: https://huggingface.co/datasets/bigcode/commitpackft
