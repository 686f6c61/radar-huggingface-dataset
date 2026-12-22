# sitao/X-Tree-WebShop-OPSD-3B

## Resumen

X-Tree-WebShop-OPSD-3B es un modelo de agente conversacional para entornos WebShop, desarrollado por Sitao Cheng y colaboradores y presentado en el artículo *X-Tree: Tokenizing Reusable Experience for Efficient Agent Generalization* (ICLR 2027). Se construye sobre Qwen/Qwen2.5-3B-Instruct mediante un ajuste fino supervisado (SFT) inicial y posteriormente una fase de auto-destilación en política (OPSD) combinada con GRPO, guiada por un banco de habilidades extraído automáticamente de trayectorias de agente.

El modelo resuelve el problema de la generalización eficiente en agentes de compra web: en lugar de entrenar con grandes volúmenes de datos etiquetados, utiliza un árbol de rutinas reutilizables (X-Tree) que se inyecta en el prompt del profesor durante la destilación, mientras el estudiante aprende a resolver la tarea sin acceso a ese árbol. Es relevante porque muestra cómo la auto-destilación con experiencias estructuradas puede mejorar la eficacia de muestreo en RL para agentes con presupuestos de interacción limitados (máximo 15 acciones por episodio).

El modelo tiene 3.397.103.616 parámetros (aproximadamente 3,4 mil millones), se distribuye en formato safetensors y está etiquetado únicamente para inglés. Su licencia es `qwen-research` (heredada del modelo base), lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.397.103.616 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | qwen-research (other) |
| Formato de pesos | safetensors (tamano del repo: 6,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only denso de 3,4 mil millones de parámetros. El entrenamiento consta de dos fases: primero un SFT warm start sobre 500 trayectorias, y después una fase de auto-destilación en política (OPSD) con el banco de habilidades X-Tree. La pérdida de OPSD combina GRPO con un término de destilación `0.01 × mean_t g_t (log π_teacher − log π_student)`, donde `g_t = sigmoid(5 δ_t)` y `δ_t` es la misma razón logarítmica mantenida fija. El profesor es la política actual sin gradiente, que lee el banco de habilidades X-Tree en su prompt; el estudiante solo ve la tarea.

La fase de RL se ejecuta durante 150 pasos de GRPO, con 16 tareas × 8 rollouts por paso, un máximo de 15 acciones por episodio, tasa de aprendizaje 1e-6 y pérdida KL de 0,01, sobre el harness WebShop de verl-agent. La innovación principal es el uso de un árbol de rutinas reutilizables extraído sin llamadas a LLM para guiar la destilación, lo que reduce la necesidad de datos etiquetados y mejora la generalización del agente en tareas de compra web.

## Capacidades

- Generación de texto en inglés orientada a interacción conversacional con entornos web.
- Ejecución de tareas de agente en el entorno WebShop (búsqueda, selección y compra de productos).
- Razonamiento multi-paso con un presupuesto máximo de 15 acciones por episodio.
- Aprendizaje guiado por un banco de habilidades reutilizables (X-Tree) durante el entrenamiento.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés.
- Modo de razonamiento explícito (thinking mode): no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Agentes de compra web automatizada: el modelo está entrenado específicamente en WebShop para interpretar instrucciones de producto, navegar por el catálogo y completar compras en un máximo de 15 acciones, lo que lo hace adecuado para prototipos de asistentes de comercio electrónico.
- Investigación en aprendizaje por refuerzo para agentes: sirve como referencia reproducible para estudiar OPSD y GRPO con destilación guiada por experiencias estructuradas, gracias a que el recetario (`webshop/scripts/run_opsd.sh`) y el harness están publicados.
- Evaluación de auto-destilación en política: el modelo permite comparar el efecto de inyectar un banco de habilidades en el profesor frente a entrenamiento RL estándar, con métricas de éxito sobre 512 episodios de test promediadas en 3 ejecuciones.
- Generación de trayectorias sintéticas de agente: puede utilizarse para producir rollouts de interacción en WebShop que alimenten posteriores fases de SFT o análisis de rutinas recurrentes.
- Destilación de habilidades reutilizables: el modelo puede actuar como estudiante en pipelines que extraigan árboles de experiencia de trayectorias existentes y los reutilicen para mejorar políticas más pequeñas.
- Benchmarking de agentes conversacionales en inglés: útil como línea base de 3B parámetros para comparar con otros agentes WebShop en términos de tasa de éxito y eficiencia de interacción.
- Integración en pipelines de evaluación con text-generation-inference: el modelo es compatible con endpoints y TGI, lo que facilita su despliegue en servicios de inferencia para experimentos controlados.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card describe el protocolo de evaluación (muestreo con temperatura 0,4, máximo 15 acciones, éxito = puntuación completa de la tarea, promedio de 3 ejecuciones de 512 episodios de test), pero no incluye las cifras obtenidas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo denso de 3,4B en safetensors (6,8 GB en el repo), la inferencia en fp16 requeriría aproximadamente 7-8 GB de VRAM, aunque este dato no está confirmado en la documentación del modelo.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no confirmado en la documentación; por tamaño, sería viable en GPUs con 8 GB o más en fp16, pero no hay datos oficiales.
- Opciones de despliegue: compatible con transformers y text-generation-inference (etiquetas `text-generation-inference` y `endpoints_compatible`). No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| X-Tree-WebShop-OPSD-3B | 3,4B | No disponible | Agente WebShop con OPSD + GRPO | qwen-research | Hugging Face (36 descargas) |
| Qwen/Qwen2.5-3B-Instruct | 3,1B (aprox.) | No disponible en esta ficha | Modelo base instruct generalista | qwen-research | Hugging Face |
| Otros agentes WebShop de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

El único comparable directo identificable en la información proporcionada es el modelo base Qwen2.5-3B-Instruct, del que hereda arquitectura, tokenizador y licencia. No se dispone de datos de benchmarks ni de otros agentes WebShop comparables en la documentación consultada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al derivar de Qwen2.5-3B-Instruct, hereda los sesgos del modelo base.
- Riesgo de alucinación: no evaluado en la documentación; en tareas de agente web, el modelo podría generar acciones inválidas o seleccionar productos inexistentes.
- Limitaciones de contexto o idioma: el modelo solo está etiquetado para inglés y la longitud de contexto no está especificada.
- Restricciones de licencia: la licencia `qwen-research` restringe el uso comercial; es obligatorio revisar los términos en el enlace de licencia del modelo base antes de cualquier despliegue productivo.
- Presupuesto de interacción: el entrenamiento y la evaluación asumen un máximo de 15 acciones por episodio; comportamientos fuera de ese régimen no están validados.
- Especialización estrecha: el modelo está ajustado específicamente para WebShop; su rendimiento en otras tareas de agente o de generación general no está documentado.
- Madurez: el modelo tiene 36 descargas y 0 likes en el Hub, sin evidencia de adopción comunitaria ni validación independiente.
- Reproducibilidad: la evaluación requiere configurar `VERL_ROOT`, `DATA_DIR` y `OUTPUT_DIR` y ejecutar el script del repositorio; no se publican resultados numéricos en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/sitao/X-Tree-WebShop-OPSD-3B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Paper (arXiv): https://arxiv.org/abs/2609.32993
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2609.32993
- Codigo: https://github.com/sitaocheng/X-Tree
- Pagina del proyecto: https://sitaocheng.github.io/xtree/
- Dataset X-Tree: https://huggingface.co/datasets/sitao/X-Tree
