# patrickamadeus/textcraft_Qwen2.5-7B_SR_bs32_ILSR.50.187

## Resumen

textcraft_Qwen2.5-7B_SR_bs32_ILSR.50.187 es un ajuste fino completo del modelo Qwen/Qwen2.5-7B-Instruct, desarrollado por el usuario patrickamadeus, orientado a tareas de agente en el entorno TextCraft. El modelo se entrena mediante aprendizaje supervisado (SFT) con LlamaFactory sobre trayectorias expertas y filas de auto-reflexion del conjunto de datos osunlp/early-experience, siguiendo el metodo "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558).

Se trata de un checkpoint intermedio: corresponde a la actualizacion 50 de un calendario de 187 actualizaciones, lo que equivale a 0,27 epocas sobre 5.967 filas de entrenamiento. La relevancia del modelo es acotada: no es un modelo de proposito general, sino un artefacto de investigacion para evaluar el efecto del auto-reflexion en agentes que operan en entornos de texto, con una tasa de exito reportada del 44,7% en el conjunto de prueba de 170 objetivos TextCraft.

La arquitectura subyacente es la de Qwen2.5-7B-Instruct (transformer denso de 7.615.616.512 parametros), con licencia Apache 2.0 y pesos en formato safetensors. El repositorio ocupa 15,2 GB y acumula 36 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-7B-Instruct como base) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento); contexto nativo de Qwen2.5-7B-Instruct no confirmado en la informacion disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en bf16/safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer denso de 7,6 mil millones de parametros, y se somete a un ajuste fino completo (todos los parametros, no LoRA) en bf16 con gradient checkpointing, usando LlamaFactory y DeepSpeed ZeRO-3 en 4 GPU A100 de 40 GB con paralelismo de datos. El optimizador es paged AdamW de 8 bits, con tasa de aprendizaje 5e-06, calendario coseno y 3% de warmup, semilla 0, lote de 32 filas por actualizacion (8 por GPU) y longitud maxima de 4.096 tokens. La perdida se calcula sobre cada turno del asistente de cada fila, de modo que en las filas multiturno cada respuesta es un objetivo.

Los datos de entrenamiento provienen del conjunto osunlp/early-experience (carpeta textcraft/): 374 trayectorias expertas de AgentTraj-L de AgentGym, una fila de entrenamiento por paso, lo que suma 2.992 pasos expertos liberados y 2.975 filas de auto-reflexion liberadas. El checkpoint corresponde a la actualizacion 50 de 187, es decir, 0,27 epocas sobre 5.967 filas. No se incluye el estado del optimizador, solo los pesos. El metodo sigue el articulo "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), que combina experiencia experta con auto-reflexion generada por el propio modelo.

## Capacidades

- Generacion de texto y razonamiento conversacional heredados de Qwen2.5-7B-Instruct.
- Ejecucion de tareas de agente en el entorno TextCraft (manipulacion de objetos y recetas en un mundo de texto).
- Razonamiento multi-paso con hasta 20 rondas por episodio en la evaluacion reportada.
- Auto-reflexion: el entrenamiento incluye filas de reflexion generadas por el propio modelo, orientadas a mejorar la planificacion.
- Soporte de tool calling / function calling: no confirmado especificamente en la informacion disponible para este ajuste.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre aprendizaje de agentes: sirve como checkpoint de referencia para estudiar el efecto del auto-reflexion frente a entrenamiento solo con trayectorias expertas en entornos de texto.
- Evaluacion de entornos TextCraft: permite reproducir la tasa de exito del 44,7% sobre los 170 objetivos reservados y comparar variantes del metodo.
- Generacion de trayectorias sinteticas: el modelo puede actuar como agente para producir nuevas trayectorias que alimenten posteriores ciclos de entrenamiento.
- Analisis de planificacion multi-paso: con episodios de hasta 20 rondas, es util para estudiar donde falla el razonamiento secuencial de un modelo de 7B en tareas de manipulacion simbolica.
- Punto de partida para ajustes posteriores: al ser un fine-tune completo de Qwen2.5-7B-Instruct, puede servir de base para otros entornos de agente con datos propios.
- Docencia y demostraciones: permite ilustrar en un entorno controlado como se comporta un agente de texto entrenado con SFT y auto-reflexion, sin depender de APIs externas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tasa de exito en TextCraft (170 objetivos reservados, 20 rondas, temperatura 0,4, top-p 1,0) | 44,7% |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor advierte que no existe conjunto de validacion separado y que los checkpoints se comparan sobre el mismo conjunto de prueba, por lo que la puntuacion del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 15-16 GB solo para pesos, mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 8-9 GB; en 4 bits, alrededor de 4-5 GB (estimaciones estandar para un modelo denso de 7,6B, no verificadas para este checkpoint).
- GPU recomendadas: A100 40 GB u H100 para bf16 sin cuantizar; RTX 4090 (24 GB) suficiente para bf16 con contexto moderado; RTX 3090/4080 (16-24 GB) viables con cuantizacion.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas usando cuantizacion de 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama (previa conversion a GGUF), Transformers con accelerate.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Qwen2.5-7B_SR_bs32_ILSR.50.187 | 7,6B | 4.096 (entrenamiento) | SFT completo + auto-reflexion (TextCraft) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | contexto nativo de Qwen2.5 (no confirmado aqui) | SFT + RLHF general | Apache 2.0 | Hugging Face |
| Modelos de agente TextCraft de osunlp/early-experience | no disponible | no disponible | trayectorias expertas y reflexion | no disponible | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada. La comparacion se limita a parametros, licencia y origen.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde a la actualizacion 50 de 187, no al modelo final del calendario de entrenamiento.
- Sin conjunto de validacion separado: la tasa de exito del 44,7% se mide sobre el mismo conjunto usado para seleccionar checkpoint, por lo que es optimista.
- Protocolo de evaluacion no estandar: el articulo de referencia no incluye TextCraft, por lo que el protocolo (20 rondas, temperatura 0,4) es propio del autor.
- Dominio muy restringido: el ajuste esta especializado en el entorno TextCraft; su rendimiento fuera de ese entorno no esta documentado.
- Riesgo de alucinacion: no evaluado en la informacion disponible; es esperable en un modelo de 7B en tareas de planificacion abierta.
- Sesgos conocidos: no documentados; hereda los del modelo base Qwen2.5-7B-Instruct.
- Idiomas: no se especifican los idiomas soportados tras el ajuste.
- Uso comercial: la licencia Apache 2.0 lo permite, pero el modelo se distribuye como artefacto de investigacion sin garantias de calidad en produccion.
- Solo se distribuyen pesos; no se incluye el estado del optimizador, lo que impide reanudar el entrenamiento exactamente desde este punto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Qwen2.5-7B_SR_bs32_ILSR.50.187
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Conjunto de datos: https://huggingface.co/datasets/osunlp/early-experience
- Articulo de referencia: Zhang et al., "Agent Learning via Early Experience", arXiv 2510.08558 (https://arxiv.org/abs/2510.08558)
- Framework de entrenamiento: LlamaFactory (https://github.com/hiyouga/LLaMA-Factory)
- Entorno AgentGym / AgentTraj-L: repositorio de AgentGym (no se dispone de URL exacta en la informacion proporcionada)
