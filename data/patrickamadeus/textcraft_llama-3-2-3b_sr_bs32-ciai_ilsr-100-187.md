# patrickamadeus/textcraft_Llama-3.2-3B_SR_bs32-ciai_ILSR.100.187

## Resumen

textcraft_Llama-3.2-3B_SR_bs32-ciai_ILSR.100.187 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus para la tarea TextCraft, un entorno de agentes basado en texto en el que el modelo debe fabricar objetos de Minecraft combinando ingredientes mediante comandos. El modelo forma parte del marco metodologico "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558) y se entrena con las filas publicadas del dataset osunlp/early-experience, mezclando trayectorias expertas de AgentTraj-L con filas de autorreflexion generadas por el propio modelo.

Se trata de un checkpoint intermedio: corresponde a la actualizacion 100 de un calendario de 187 actualizaciones, es decir, aproximadamente 0,54 epocas sobre 5.967 filas de entrenamiento. El autor reporta una tasa de exito del 42,4% en 170 objetivos de test reservados, sin trayectoria de entrenamiento asociada. El repositorio contiene unicamente los pesos en formato safetensors (7,2 GB), sin estado del optimizador.

Su relevancia es acotada: no es un modelo de proposito general, sino una pieza de investigacion reproducible sobre aprendizaje de agentes con experiencia temprana, util para quienes estudian SFT de modelos pequenos en entornos de planificacion y uso de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, derivado de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 (3,6 mil millones) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens en entrenamiento; contexto nativo del modelo base no detallado en la informacion disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible (heredados del modelo base, no declarados en la model card) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Framework de entrenamiento | LlamaFactory (SFT, parametros completos, bf16, gradient checkpointing) |
| Hardware de entrenamiento | 4 x A100 40 GB, DeepSpeed ZeRO-2 |
| Optimizador | paged AdamW 8-bit, lr 5e-06, cosine con 3% warmup, seed 0 |
| Batch | 32 filas por actualizacion (8 por GPU) |
| Checkpoint | actualizacion 100 de 187 (0,54 epocas sobre 5.967 filas) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Llama-3.2-3B-Instruct: un transformer decoder-only denso de 3,6 mil millones de parametros, sin mezcla de expertos ni mecanismos alternativos como SSM o atencion lineal. El ajuste es un SFT completo (todos los parametros, sin LoRA) en bf16 con gradient checkpointing, ejecutado con LlamaFactory sobre 4 GPU A100 de 40 GB con DeepSpeed ZeRO-2 en paralelo de datos. La perdida se calcula sobre cada turno del asistente en las filas multiturno, de modo que todas las respuestas son objetivos de entrenamiento.

Los datos provienen del release osunlp/early-experience, carpeta textcraft: 374 trayectorias expertas de AgentTraj-L, una fila de entrenamiento por paso, lo que suma 2.992 pasos expertos y 2.975 filas de autorreflexion del propio release. El conjunto total son 5.967 filas con longitud maxima de 4.096 tokens. La innovacion metodologica no reside en el modelo sino en el regimen de entrenamiento: mezclar reflexiones autogeneradas con trayectorias expertas dentro de un esquema de "early experience". No se documenta RLHF ni DPO en esta ficha; el proceso es exclusivamente SFT supervisado.

## Capacidades

- Generacion de texto y razonamiento secuencial en el dominio del entorno TextCraft (planificacion de recetas y comandos de fabricacion).
- Uso de herramientas mediante comandos estructurados del simulador TextCraft.
- Razonamiento multi-paso y ejecucion de episodios de agente de hasta 20 rondas.
- Autorreflexion: el entrenamiento incluye filas de reflexion, por lo que el modelo esta expuesto a ese formato, aunque la model card no detalla un modo de pensamiento explicito.
- Capacidades generales heredadas de Llama-3.2-3B-Instruct (generacion, codigo basico, matematicas elementales, multilingueismo), no evaluadas ni garantizadas tras el ajuste.
- No se declaran capacidades de vision, audio ni tool calling generico fuera del entorno de entrenamiento.

## Casos de uso

- Investigacion en aprendizaje de agentes: reproducir el experimento de "early experience" sobre TextCraft comparando este checkpoint con el modelo base y con otras actualizaciones del mismo calendario.
- Evaluacion de SFT completo en modelos de 3B: servir como punto de referencia para medir cuanto mejora un ajuste denso frente a alternativas con LoRA en tareas de planificacion.
- Estudio de autorreflexion: analizar como influye la mezcla de filas de reflexion propias con trayectorias expertas en la tasa de exito (42,4% reportada).
- Simulacion de entornos de fabricacion: usar el modelo como agente en variantes del simulador TextCraft para generar trayectorias sinteticas que alimenten posteriores iteraciones de entrenamiento.
- Docencia y divulgacion: ejemplo compacto y ejecutable en una sola GPU para explicar pipelines de SFT con LlamaFactory y DeepSpeed.
- Analisis de robustez de agentes: probar el modelo con objetivos fuera de distribucion para estudiar fallos de planificacion y alucinacion de comandos.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Tasa de exito en TextCraft | 42,4% | 170 objetivos reservados, 1 episodio por objetivo, maximo 20 rondas, temperatura 0,4, top-p 1,0 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar, ni comparaciones numericas con modelos alternativos. El autor advierte que no existe conjunto de validacion separado y que los checkpoints se comparan sobre el mismo conjunto de test, por lo que la cifra del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7-8 GB para los pesos mas activaciones y cache KV con contexto de 4.096 tokens; con cuantizacion a 8 bits, aproximadamente 4-5 GB; a 4 bits, en torno a 2,5-3 GB (estimaciones a partir del tamano de parametros, no publicadas por el autor).
- GPU recomendadas: A100 40 GB o H100 para entrenamiento y evaluacion a escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16 o fp16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16 y en tarjetas con 6 GB o mas si se cuantiza.
- Opciones de despliegue: vLLM, TGI o llama.cpp/Ollama previa conversion a GGUF (no se distribuye GGUF oficial); el repositorio solo incluye safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_SR_bs32-ciai_ILSR.100.187 | 3,6B | 4.096 (entrenamiento) | 42,4% en TextCraft (170 objetivos) | llama3.2 | Hugging Face, safetensors |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128K (nativo del base, no verificado aqui) | no evaluado en TextCraft en esta informacion | llama3.2 | Hugging Face, safetensors y GGUF |
| Otros checkpoints del mismo autor (bs16-ciai, otras actualizaciones) | 3,6B | 4.096 | no disponible | llama3.2 | Hugging Face |

No se dispone de datos de benchmarks comparables de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta ajustado exclusivamente para TextCraft; su rendimiento en tareas generales puede degradarse respecto al base y no ha sido evaluado.
- Sin conjunto de validacion: la tasa de exito del 42,4% es optimista porque los checkpoints se seleccionan sobre el mismo test.
- Checkpoint intermedio: corresponde a la actualizacion 100 de 187; no es el modelo final del calendario.
- Riesgo de alucinacion de comandos e ingredientes fuera del vocabulario del simulador, especialmente con objetivos no vistos.
- Sesgos: no documentados por el autor; se heredan los del modelo base y los del dataset de trayectorias.
- Idiomas: no declarados; el entrenamiento es en ingles dentro del entorno TextCraft.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribucion; revisar los terminos de la Llama 3.2 Community License antes de cualquier despliegue productivo.
- Solo se publican pesos: no hay estado del optimizador, tokenizer propio ni configuracion de inferencia empaquetada.
- Fecha de creacion del repositorio (2026-12-02) y numero de descargas (32) indican un uso muy limitado y poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_SR_bs32-ciai_ILSR.100.187
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Paper de referencia: Zhang et al., "Agent Learning via Early Experience", arXiv 2510.08558 (https://arxiv.org/abs/2510.08558)
- Framework de entrenamiento: https://github.com/hiyouga/LLaMA-Factory
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
