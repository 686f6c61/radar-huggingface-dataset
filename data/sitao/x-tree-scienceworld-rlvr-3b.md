# sitao/X-Tree-ScienceWorld-RLVR-3B

## Resumen

X-Tree-ScienceWorld-RLVR-3B es un modelo de lenguaje especializado en agentes, desarrollado por sitao (Sitao Cheng y colaboradores) y presentado en el artículo de ICLR 2027 "X-Tree: Tokenizing Reusable Experience for Efficient Agent Generalization". Se trata de un ajuste fino de Qwen/Qwen2.5-3B-Instruct (3.085.938.688 parámetros) entrenado mediante aprendizaje por refuerzo con recompensa verificable (RLVR) y GRPO para actuar como agente en el entorno ScienceWorld, un banco de pruebas de tareas científicas interactivas.

Su relevancia radica en la metodología: X-Tree extrae sin llamadas a LLM las rutinas que se repiten en las trayectorias de un agente y las organiza en un árbol de habilidades reutilizables, que luego guía el entrenamiento mediante un bonus de recompensa. El modelo resultante es un agente de 3B parámetros con licencia de investigación qwen-research, orientado exclusivamente a inglés y al dominio ScienceWorld, por lo que su uso fuera de ese entorno o en producción comercial está muy restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, fine-tuning de Qwen/Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 (aproximadamente 3,1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (los pesos se distribuyen en safetensors; la cuantizacion depende del runtime) |
| Idiomas soportados | en (ingles) |
| Licencia | qwen-research (license: other) |
| Formato de pesos | safetensors (tamano del repo: 6,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only de 3,1B parámetros, y se somete a un calentamiento SFT sobre 200 trayectorias de ScienceWorld. Posteriormente se aplica RLVR con GRPO durante 100 pasos, con 8 rollouts por tarea, sobre el harness de ScienceWorld de RLVMR con los tipos de tarea vistos (configuración fold G0/G1).

La innovación principal es el bonus de habilidad X-Tree: la recompensa de un episodio combina el resultado de la tarea con un bonus por cada habilidad minada del árbol X-Tree que el episodio ejecuta mientras la puntuación de la tarea aumenta. El peso del bonus decrece a medida que crecen los aciertos; a esta escala, el peso refleja el resultado del propio rollout. La minería del árbol de habilidades se realiza sin llamadas a LLM. La receta completa está en `sciworld/scripts/run_rlvr.sh` del repositorio de código (`SCALE=3b FOLD=g01`).

## Capacidades

- Generación de texto conversacional en inglés (pipeline text-generation, formato conversational).
- Actuación como agente interactivo en el entorno ScienceWorld: selección de acciones paso a paso (hasta 30 acciones por episodio en evaluación).
- Razonamiento multi-paso orientado a tareas científicas dentro del dominio de entrenamiento.
- Ejecución de habilidades reutilizables aprendidas mediante el árbol X-Tree.
- Integración con transformers y text-generation-inference (endpoints_compatible).
- No se documentan capacidades de visión, audio, tool calling genérico ni modo de razonamiento explícito.

## Casos de uso

- Evaluación de agentes en ScienceWorld: el modelo sirve como referencia para reproducir los resultados del artículo en los folds G0 y G1 con el script `sciworld/eval/run_eval.sh`, usando decodificación greedy y un máximo de 30 acciones.
- Investigación en RLVR y GRPO: permite estudiar el efecto del bonus de habilidad X-Tree frente a recompensas basadas solo en el resultado, al ser un checkpoint de 3B entrenado con una receta reproducible.
- Experimentos de generalización a variaciones de tarea: el fold G1 (tipos vistos con nuevas variaciones) permite medir la transferencia de habilidades minadas a entornos no idénticos.
- Línea base para minería de habilidades sin LLM: útil para comparar métodos de extracción de rutinas reutilizables en trayectorias de agentes.
- Prototipado de agentes de bajo coste: al ser un modelo de 3B parámetros, puede ejecutarse en GPU de consumo para iterar rápidamente sobre prompts y políticas antes de escalar a modelos mayores.
- Estudio de formatos de prompt de agente: el modelo usa el formato de prompt de ScienceWorld de RLVMR, construido por `sciworld/eval/eval_sciworld.py`, lo que lo convierte en un banco de pruebas para analizar sensibilidad al formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el protocolo de evaluación (decodificación greedy, máximo 30 acciones, éxito = puntuación de tarea 100, folds G0 y G1) pero no incluye cifras de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-7 GB en FP16/BF16 para 3,1B parámetros; alrededor de 2-4 GB con cuantización de 8 o 4 bits (estimación orientativa, no publicada por el autor).
- GPU recomendadas: A100, H100 o L40S para evaluación por lotes; RTX 3090, RTX 4090 o RTX A6000 para inferencia individual.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización de 4 bits, y con 12-16 GB en precisión completa.
- Opciones de despliegue: transformers, text-generation-inference (endpoints_compatible), vLLM y llama.cpp/Ollama si se generan conversiones GGUF (no se distribuyen en el repo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| X-Tree-ScienceWorld-RLVR-3B | 3,1B | no disponible | Agente ScienceWorld con RLVR + X-Tree | qwen-research |
| Qwen/Qwen2.5-3B-Instruct (base) | 3,1B | no disponible en esta ficha | Instrucción general | qwen-research |
| Agentes ScienceWorld de RLVMR | no disponible | no disponible | Agentes RLVR en ScienceWorld | no disponible |

La comparación directa con otros agentes de ScienceWorld no está disponible en la información proporcionada; el modelo base Qwen2.5-3B-Instruct es el punto de referencia natural por compartir arquitectura y licencia.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado y evaluado únicamente en ScienceWorld; su comportamiento fuera de ese entorno no está caracterizado.
- Solo inglés: la model card declara únicamente el idioma `en`.
- Licencia qwen-research: restringe el uso comercial; cualquier despliegue en producción requiere revisar los términos en el enlace de licencia del modelo base.
- Riesgo de alucinación en acciones fuera de la distribución de tareas vistas (fold G1 y entornos nuevos).
- Longitud de contexto no documentada; no se garantiza el manejo de conversaciones largas.
- El modelo depende del formato de prompt específico de RLVMR; cambios en el formato pueden degradar el rendimiento.
- No se publican cifras de benchmarks ni de latencia, lo que dificulta estimar su rendimiento real frente a alternativas.
- El tamaño del repo (6,2 GB) sugiere pesos en precisión completa o BF16; no se ofrecen versiones cuantizadas oficiales.

## Enlaces

- Hugging Face: https://huggingface.co/sitao/X-Tree-ScienceWorld-RLVR-3B
- Paper (arXiv): https://arxiv.org/abs/2609.32993
- Código: https://github.com/sitaocheng/X-Tree
- Página del proyecto: https://sitaocheng.github.io/xtree/
- Hugging Face paper page: https://huggingface.co/papers/2609.32993
- Dataset X-Tree: https://huggingface.co/datasets/sitao/X-Tree
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
