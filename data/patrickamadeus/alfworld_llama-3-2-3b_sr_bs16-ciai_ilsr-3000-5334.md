# patrickamadeus/alfworld_Llama-3.2-3B_SR_bs16-ciai_ILSR.3000.5334

## Resumen

alfworld_Llama-3.2-3B_SR_bs16-ciai_ILSR.3000.5334 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en actuar como agente dentro del entorno ALFWorld, un benchmark de tareas de manipulación de objetos en mundos textuales que requiere planificación multi-paso, exploración y razonamiento sobre el estado del entorno. El problema que aborda es el de dotar a un modelo de 3.000 millones de parámetros de la capacidad de resolver episodios completos de ALFWorld mediante aprendizaje supervisado sobre trayectorias expertas y trayectorias de autorreflexión.

El entrenamiento sigue la metodología "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558) y utiliza el conjunto de datos osunlp/early-experience. Se trata de un ajuste fino supervisado con LlamaFactory sobre 42.666 filas (21.335 expertas y 21.331 de reflexión), con un máximo de 4.096 tokens por muestra. Los pesos publicados corresponden a la actualización 3.000 de un schedule de 5.334 actualizaciones, es decir, aproximadamente 1,13 épocas sobre los datos de entrenamiento.

La relevancia de esta ficha es doble: por un lado, documenta un punto de referencia concreto (76,6% de éxito en el split valid_seen de ALFWorld) para investigación en agentes basados en modelos pequeños; por otro, ilustra una receta reproducible de ajuste fino completo sobre 4 GPU A100 40GB con DeepSpeed ZeRO-2, útil para quien quiera replicar o extender el experimento. No es un modelo de propósito general: es un artefacto de investigación orientado a evaluación de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento); contexto nativo del modelo base no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible (repo solo contiene safetensors en bf16) |
| Idiomas soportados | no disponible (el modelo base Llama 3.2 soporta multilingüe, pero la model card no lo detalla) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamaño del repo | 7,2 GB |
| Descargas | 31 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de todos los parámetros de Llama-3.2-3B-Instruct, un transformer decoder-only denso de 3.606.752.256 parámetros. El entrenamiento se realizó con LlamaFactory en precisión bf16 y gradient checkpointing, sobre 4 GPU A100 de 40 GB con DeepSpeed ZeRO-2 en paralelo de datos. Se usó el optimizador paged AdamW de 8 bits, learning rate de 1e-05, schedule coseno con 3% de warmup, semilla 0 y un batch de 16 filas por actualización (4 por GPU). La pérdida se calcula sobre cada turno del asistente en las filas multi-turno, de modo que cada respuesta es un objetivo de entrenamiento.

Los datos provienen de osunlp/early-experience, concretamente del subdirectorio alfworld/. Se combinaron 21.335 filas expertas (derivadas de los gold walkthroughs integrados en los juegos de ALFWorld) con 21.331 filas de reflexión del propio release, sumando 42.666 filas de entrenamiento. El checkpoint publicado corresponde a la actualización 3.000 de 5.334 programadas (1,13 épocas). No se incluye el estado del optimizador. La innovación metodológica es la mezcla de trayectorias expertas con trayectorias de autorreflexión bajo el marco "Agent Learning via Early Experience", que busca que el agente aprenda de sus propios errores reflexionando sobre ellos, no solo imitando al experto.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a la resolución de tareas de ALFWorld (navegación, recogida, colocación, transformación de objetos).
- Planificación de secuencias de acciones dentro de episodios de hasta 50 pasos.
- Autorreflexión sobre trayectorias fallidas, adquirida mediante el entrenamiento con filas de reflexión.
- Formato de salida de acciones compatible con el entorno ALFWorld (comandos textuales del agente).
- Soporte de conversaciones multi-turno con contexto de hasta 4.096 tokens.
- Capacidades heredadas del modelo base Llama-3.2-3B-Instruct (generación general, código, matemáticas básicas), aunque no han sido evaluadas ni preservadas explícitamente en esta ficha.
- No se documenta soporte de tool calling, function calling, visión ni audio en la información disponible.

## Casos de uso

- Investigación en agentes de aprendizaje por refuerzo y experiencia temprana: sirve como checkpoint de referencia para comparar recetas de ajuste fino (expertas solas frente a expertas más reflexión) en ALFWorld, dado que la model card documenta el split, la semilla y los hiperparámetros.
- Evaluación de agentes en entornos textuales: se puede desplegar como política del agente en episodios de valid_seen con temperatura 0,4 y top-p 1,0, replicando exactamente la configuración del autor para obtener resultados comparables.
- Reproducción de experimentos: al estar publicados los pesos en la actualización 3.000 y detallarse el schedule completo, permite estudiar la curva de aprendizaje entre checkpoints intermedios (cada 500 actualizaciones).
- Estudio de autorreflexión en modelos pequeños: el modelo es útil para analizar hasta qué punto un modelo de 3B puede beneficiarse de filas de reflexión frente a imitación pura del experto.
- Base para nuevos ajustes finos: al ser un full fine-tune sobre Llama-3.2-3B-Instruct, puede servir como inicialización para otras tareas de agentes o para experimentos de destilación.
- Docencia y divulgación: ejemplo concreto y reproducible de un pipeline completo de ajuste fino con LlamaFactory, DeepSpeed ZeRO-2 y evaluación en un benchmark de agentes.
- No se recomienda su uso en producción de atención al cliente, generación de código ni tareas generales, dado que el ajuste está altamente especializado y no se han evaluado esas capacidades.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ALFWorld valid_seen (128 episodios, worker seeds 1000+, máx. 50 pasos, temperature 0,4, top-p 1,0) | Checkpoint update 3.000 | 76,6% success rate |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor advierte que no existe un conjunto de validación separado: los checkpoints se comparan sobre el mismo conjunto de test, por lo que la puntuación del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para los pesos, más overhead de activaciones y caché KV; en la práctica, entre 10 y 14 GB según longitud de contexto y batch.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB para pesos; en 4 bits, alrededor de 2,5 GB. No se publican versiones GGUF ni cuantizadas en el repo, por lo que habría que generarlas.
- GPU recomendadas: A100 40GB o H100 para entrenamiento o evaluación a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en bf16 sin problemas.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y RTX 4070 Ti Super (16 GB) en bf16; en GPUs de 8 GB sería necesario cuantizar a 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir los pesos a GGUF; el formato nativo es safetensors, compatible con transformers y vLLM directamente.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento se realizó en 4 x A100 40GB con DeepSpeed ZeRO-2, lo que da una idea del coste de reentrenamiento, pero no del rendimiento en inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SR_bs16-ciai_ILSR.3000.5334 | 3,6B | 4.096 (entrenamiento) | Agente ALFWorld (expertas + reflexión) | llama3.2 | Hugging Face, 31 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K (nativo) | Propósito general, instrucciones | llama3.2 | Hugging Face, ampliamente usado |
| Otros ajustes ALFWorld sobre Llama-3.2-3B | 3,6B | 4.096 | Agente ALFWorld | llama3.2 | No disponible en la información proporcionada |

La comparación directa con otros checkpoints ALFWorld no está disponible en la información proporcionada. Frente al modelo base, este ajuste sacrifica generalidad y ventana de contexto (128K a 4.096 tokens efectivos en entrenamiento) a cambio de un rendimiento específico del 76,6% en valid_seen. No se dispone de datos de modelos comparables de la misma familia (por ejemplo, variantes sin reflexión) para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Especialización extrema: el modelo está ajustado exclusivamente para ALFWorld; su rendimiento en tareas generales de texto, código o matemáticas no ha sido evaluado y probablemente se haya degradado respecto al modelo base.
- Sesgos conocidos: no documentados en la model card; al heredar de Llama-3.2-3B-Instruct, arrastra los sesgos del modelo base, pero no se han analizado en esta ficha.
- Riesgo de alucinación: alto en contextos fuera de ALFWorld; dentro del entorno, el agente puede generar acciones inválidas o bucles, aunque el entrenamiento con reflexión busca mitigarlo.
- Limitación de contexto: 4.096 tokens de longitud máxima en entrenamiento, insuficiente para conversaciones largas o documentos extensos.
- Limitación de idioma: la model card no especifica idiomas; el entrenamiento se realizó sobre ALFWorld, que es en inglés, por lo que el comportamiento en castellano no está garantizado.
- Restricciones de licencia: licencia llama3.2, que impone condiciones de uso (incluida la política de uso aceptable de Meta y requisitos de atribución); el uso comercial está permitido bajo esa licencia, pero debe revisarse su texto completo.
- Advertencia metodológica: no hay conjunto de validación separado; los checkpoints se comparan sobre el mismo test, por lo que el 76,6% es una estimación optimista.
- Checkpoint intermedio: los pesos corresponden a la actualización 3.000 de 5.334, no al final del schedule; el estado del optimizador no se incluye, por lo que no se puede reanudar el entrenamiento exactamente.
- Fecha de creación inusual (2026-12-02) en los metadatos de Hugging Face; conviene verificar la integridad y procedencia de los pesos antes de usarlos en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SR_bs16-ciai_ILSR.3000.5334
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper de metodología (Agent Learning via Early Experience, Zhang et al.): https://arxiv.org/abs/2510.08558
- Dataset osunlp/early-experience: https://huggingface.co/datasets/osunlp/early-experience
- Repositorio verl-agent (procedimiento de validación): https://github.com/volcengine/verl
- LlamaFactory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- ALFWorld (benchmark): https://github.com/alfworld/alfworld
