# sitao/X-Tree-ScienceWorld-OPSD-3B

## Resumen
X-Tree-ScienceWorld-OPSD-3B es un ajuste fino de Qwen2.5-3B-Instruct desarrollado por sitao para actuar como agente autonomo en ScienceWorld, un entorno de simulacion de experimentos cientificos dentro de RLVMR. Se presenta como material reproducido del articulo "X-Tree: Tokenizing Reusable Experience for Efficient Agent Generalization" (ICLR 2027), que propone extraer sin llamadas a LLM las rutinas recurrentes de las trayectorias del agente y organizarlas en un arbol de habilidades reutilizables.

El entrenamiento combina un arranque en caliente supervisado (SFT) sobre 200 trayectorias con destilacion propia on-policy (OPSD): GRPO con recompensa de resultado mas un termino de destilacion por token con gate (coeficiente c = 0.01, beta = 5), donde el profesor ve el banco de habilidades X-Tree en el prompt y el alumno solo la tarea. El proceso emplea 100 pasos de GRPO con 8 rollouts por tarea.

Su interes actual es metodologico: muestra que un modelo de 3.085.938.688 parametros puede especializarse en planificacion multiturno con manos libres de prompts largos mediante una memoria estructurada de habilidades, en lugar de dependientemente de contexto ampliado o parametros masivos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, base Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (etiqueta language: en) |
| Licencia | other / qwen-research (vinculo a la licencia de Qwen2.5-3B-Instruct) |
| Formato de pesos | safetensors (repo de 6.2 GB, libreria transformers) |
| Pipeline | text-generation |
| Entorno de evaluacion | ScienceWorld sobre RLVMR; maximo 30 acciones, exito = task score 100, folds G0 y G1 |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura Qwen2 de Qwen2.5-3B-Instruct y sobre ella aplica dos fases de ajuste. Primero un SFT warm start con 200 trayectorias; despues un proceso de RL con GRPO que incorpora destilacion propia on-policy. El profesor consulta el banco de habilidades X-Tree (construido a partir de rutinas recurrentes de trayectorias, sin invocar LLM), y el alumno aprende a resolver la tarea sin ese contexto adicional, lo que transfiere el conocimiento hacia los pesos.

El banco X-Tree se publica como dataset separate (sitao/X-Tree) y se invoca mediante prompt formato RLVMR ScienceWorld. La evaluacion estandar se ejecuta con `sciworld/eval/run_eval.sh` sobre folds G0 (tipos de tarea vistos) y G1 (mismos tipos con variaciones nuevas).

## Capacidades
- Generacion de texto conversacional en ingles orientado a tareas.
- Razonamiento multiturno y planificacion secuencial de acciones dentro de la interfaz de ScienceWorld (hasta 30 acciones por episodio de evaluacion).
- Ejecucion de tareas de agente sobre objetos, instrumentos y procedimientos del simulador.
- Aprendizaje de habilidades reutilizables mediante el banco X-Tree, que actua como contexto de profesor en entrenamiento y como memoria de referencia.
- Formato de prompt especifico de RLVMR ScienceWorld con campo de observacion y acciones; soporte de tool calling, function calling general, vision, audio o modo thinking no documentado en la model card.
- Capacidades multilingues: solo ingles.

## Casos de uso
- Investigacion en aprendizaje por refuerzo de agentes: servir como punto de partida para replicar o extender X-Tree en ScienceWorld usando el script `sciworld/scripts/run_opsd.sh` del repositorio.
- Evaluacion comparativa de metodos de memoria estructurada: el modelo es un control util frente a baselines sin banco de habilidades, porque su receta esta completamente especificada (c = 0.01, beta = 5, 100 pasos GRPO, 8 rollouts).
- Agentes en laboratorios simulados: ejecutar tareas de mezcla, calefaccion, uso de instrumentos o secuencias experimentales en ScienceWorld dentro de pipelines de investigacion.
- Entrenamiento de estudiante-profesor: extraer el par profesor/alumno para destilar nuevas habilidades sin reentrenar la base completa.
- Despliegue ligero en entornos con limites de memoria: los 3.085 millones de parametros y los 6.2 GB en safetensors permiten prototipos en una unica GPU de consumo, frente a alternativas de 7B o mayores.
- Reproduccion de resultados del articulo: scripts de evaluacion sobre folds G0/G1 permiten verificar el rendimiento declarado del modelo.
- Base para experimentos de generalizacion a nuevas variaciones: el fold G1 (tipos vistos con variaciones nuevas) lo hace util para medir sobreajuste frente a generalizacion en tareas de ciencia.

## Benchmarks y rendimiento
No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card describe solo el protocolo de evaluacion (ScienceWorld sobre RLVMR, folds G0 y G1, maximo 30 acciones, exito con task score 100) y la orden de ejecucion, pero no los valores obtenidos.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible como valor publicado; por tamano y formato (3.085 millones de parametros en safetensors, 6.2 GB de repo) se puede inferir una demanda de memoria en torno a 6-7 GB en FP16/BF16, sin datos de cuantizacion documentados.
- GPU recomendadas: no especificadas por el autor; la escala del modelo encaja en RTX 3090/4090, L4, A10, A100 40/80 GB o H100, sin magnitudes de latencia publicadas.
- Compatibilidad con GPU de consumo: si, atendiendo al tamano de pesos, aunque no hay confirmacion en la model card.
- Opciones de despliegue: transformers (libreria principal declarada), text-generation-inference y endpoints compatibles (etiquetas del Hub). No se mencionan llama.cpp, Ollama ni vLLM en la informacion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros totales | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| X-Tree-ScienceWorld-OPSD-3B | 3.085.938.688 | no disponible | Agente ScienceWorld (RLVMR) | qwen-research | Hugging Face (139 descargas, 0 likes) |
| Qwen/Qwen2.5-3B-Instruct (base) | no disponible en la ficha | no disponible | Chat general multilingue | qwen-research | Hugging Face |
| Agentes ScienceWorld RLVMR baseline | no disponible | no disponible | Agente ScienceWorld | no disponible | no disponible |

No hay datos numericos de rendimiento publicados para el modelo ni para la comparativa en la informacion suministrada.

## Limitaciones y advertencias
- Especializacion estrecha: el ajuste esta orientado a ScienceWorld sobre el prompt RLVMR; fuera de ese entorno el comportamiento esperado es el del base Qwen2.5-3B-Instruct, sin mejoras documentadas.
- Idioma: solo se declara ingles; el castellano no esta soportado oficialmente.
- Licencia restrictiva: la etiqueta `license: other` remite a qwen-research (Qwen2.5-3B-Instruct), por lo que el uso comercial queda condicionado por esa licencia y requiere revision legal.
- Riesgo de alucinacion: no hay evaluaciones de fidelidad o seguridad; como agente en tareas scientistas, los errores de accion pueden traducirse en fallos secuenciales.
- Fallos en acciones: el limite de 30 acciones por episodio y la necesidad de seguir procedimientos experimentales hacen que errores tempranos comprometan el exito, sin metricas de robustez publicadas.
- Sin cartas de cuantizacion: no hay pesos GGUF, AWQ ni GPTQ documentados, lo que complica el despliegue en herramientas como llama.cpp u Ollama.
- Reproducibilidad: depende de RLVMR y de los scripts del repositorio externo; el fold evaluado (G0/G1) corresponde a tipos vistos, no a generalizacion a tipos no vistos.
- Repositorio con poca traccion (139 descargas, 0 likes) y actualizacion reciente; el ecosistema de soporte puede ser limitado.

## Enlaces
- Hugging Face: https://huggingface.co/sitao/X-Tree-ScienceWorld-OPSD-3B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Articulo (arXiv): https://arxiv.org/abs/2609.32993
- Pagina del paper en HF: https://huggingface.co/papers/2609.32993
- Codigo: https://github.com/sitaocheng/X-Tree
- Pagina del proyecto: https://sitaocheng.github.io/xtree/
- Dataset X-Tree: https://huggingface.co/datasets/sitao/X-Tree
