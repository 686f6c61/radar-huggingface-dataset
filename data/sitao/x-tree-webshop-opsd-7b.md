# sitao/X-Tree-WebShop-OPSD-7B

## Resumen

X-Tree-WebShop-OPSD-7B es un modelo de lenguaje de 7.615.616.512 parámetros publicado por el usuario sitao, ajustado a partir de Qwen/Qwen2.5-7B-Instruct para actuar como agente en el entorno WebShop. Forma parte del trabajo *X-Tree: Tokenizing Reusable Experience for Efficient Agent Generalization* (ICLR 2027), cuyo objetivo es mejorar la generalización de agentes mediante la reutilización de rutinas extraídas de trayectorias previas.

El modelo aplica un arranque en caliente con supervisión (SFT) sobre 500 trayectorias y, a continuación, destilación auto-supervisada on-policy (OPSD) combinada con GRPO, guiando al estudiante con un banco de habilidades X-Tree inyectado en el prompt del profesor. La relevancia actual radica en que propone una receta de entrenamiento por refuerzo para agentes que reduce la dependencia de llamadas a LLM durante la construcción de experiencia reutilizable.

La licencia es Apache 2.0, el modelo está orientado únicamente al inglés y se distribuye en formato safetensors compatible con transformers y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2), ajuste de Qwen/Qwen2.5-7B-Instruct |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 15.2 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen2.5-7B-Instruct, con 7.615.616.512 parámetros. El entrenamiento consta de dos fases: un arranque en caliente mediante SFT sobre 500 trayectorias y, posteriormente, destilación auto-supervisada on-policy (OPSD) con el banco de habilidades X-Tree. La pérdida combina GRPO con un término de destilación de 0.01 × mean_t g_t (log π_teacher − log π_student), donde g_t = sigmoid(5 δ_t) y δ_t es el mismo cociente logarítmico mantenido fijo.

El profesor es la política actual sin gradiente, que lee el banco de habilidades X-Tree en su prompt (AgentOPSD 0c478b2), mientras que el estudiante solo ve la tarea. Se ejecutaron 150 pasos de GRPO, con 16 tareas × 8 rollouts por paso, como máximo 15 acciones por episodio, tasa de aprendizaje 1e-6 y pérdida KL de 0.01, sobre el harness verl-agent WebShop. La innovación destacable es la extracción de rutinas recurrentes en forma de árbol de habilidades reutilizables sin llamadas a LLM, usada para guiar la destilación.

## Capacidades

- Generación de texto en inglés orientada a la interacción conversacional y de agente.
- Ejecución de tareas en el entorno WebShop con un máximo de 15 acciones por episodio.
- Razonamiento multi-paso dentro de episodios de agente.
- Aprendizaje por refuerzo con GRPO y destilación auto-supervisada on-policy.
- No se documenta soporte de tool calling, function calling, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.
- Capacidad multilingüe limitada al inglés según los metadatos.

## Casos de uso

- Agentes de compra en entornos simulados: el modelo está entrenado específicamente para WebShop, por lo que puede resolver episodios de búsqueda y selección de productos con hasta 15 acciones, evaluado con éxito por puntuación completa de tarea.
- Investigación en aprendizaje por refuerzo para agentes: sirve como referencia reproducible de la receta OPSD con banco de habilidades X-Tree, ejecutable mediante `webshop/scripts/run_opsd.sh` con `SCALE=7b`.
- Evaluación comparativa de agentes: el script `webshop/scripts/run_eval.sh` permite medir éxito sobre 512 episodios de test promediados en 3 ejecuciones, útil como baseline en estudios de generalización.
- Destilación de políticas: el modelo puede actuar como profesor (política sin gradiente con banco de habilidades en el prompt) para entrenar estudiantes más pequeños en tareas de agente.
- Generación de trayectorias sintéticas: al estar ajustado con SFT sobre trayectorias y RL posterior, puede producir rollouts de agente para ampliar datasets de entrenamiento.
- Integración en pipelines de text-generation-inference: los metadatos indican compatibilidad con endpoints, lo que permite desplegarlo como servicio de generación de texto para experimentos de agente.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card describe el protocolo de evaluación (muestreo con temperatura 0.4, máximo 15 acciones, éxito = puntuación completa de tarea, promedio sobre 3 ejecuciones de 512 episodios de test), pero no incluye las cifras obtenidas.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16/fp16): aproximadamente 15-16 GB para los 7.615.616.512 parámetros, más overhead de activaciones y caché KV.
- En cuantización de 8 bits: alrededor de 8 GB; en 4 bits: alrededor de 4-5 GB (estimaciones basadas en el tamaño de parámetros, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para inferencia en bf16 con margen; RTX 4090 (24 GB) puede alojar el modelo en bf16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 en bf16 y en GPUs de 8-12 GB con cuantización de 4-8 bits.
- Opciones de despliegue: transformers, text-generation-inference (endpoints_compatible según metadatos); no se documentan recetas para vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| X-Tree-WebShop-OPSD-7B | 7.615.616.512 | no disponible | Agente WebShop con OPSD + GRPO | Apache 2.0 | Hugging Face (sitao) |
| Qwen/Qwen2.5-7B-Instruct (base) | 7.615.616.512 | no disponible en la informacion | Instrucciones generales | Apache 2.0 | Hugging Face |
| Otros agentes WebShop de 7B | no disponible | no disponible | Agentes RL para WebShop | no disponible | no disponible |

El modelo se diferencia de su base Qwen2.5-7B-Instruct por el ajuste específico para WebShop con SFT, GRPO y destilación OPSD; no se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de Qwen2.5-7B-Instruct hereda los sesgos del modelo base.
- Riesgo de alucinación: no evaluado en la información disponible; en tareas de agente puede producir acciones inválidas dentro del entorno WebShop.
- Limitaciones de contexto e idioma: solo inglés; la longitud de contexto no está especificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y avisos de licencia.
- Caveats para producción: el modelo está especializado en WebShop y no se ha validado en otros entornos de agente; las evaluaciones se limitan a 512 episodios de test con 3 ejecuciones y temperatura 0.4; el repositorio pesa 15.2 GB y tiene 35 descargas y 0 likes en el momento de la consulta, lo que indica poca validación comunitaria.
- No se documentan cuantizaciones oficiales ni recetas de despliegue fuera de transformers y TGI.

## Enlaces

- Hugging Face: https://huggingface.co/sitao/X-Tree-WebShop-OPSD-7B
- Paper (arXiv): https://arxiv.org/abs/2609.32993
- Código: https://github.com/sitaocheng/X-Tree
- Página del proyecto: https://sitaocheng.github.io/xtree/
- Página del paper en Hugging Face: https://huggingface.co/papers/2609.32993
- Dataset X-Tree: https://huggingface.co/datasets/sitao/X-Tree
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
