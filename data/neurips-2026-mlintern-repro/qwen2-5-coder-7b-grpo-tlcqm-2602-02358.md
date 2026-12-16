# Neurips-2026-MLIntern-Repro/qwen2.5-coder-7b-grpo-tlcqm-2602.02358

## Resumen

Este repositorio contiene un adaptador LoRA de PEFT entrenado mediante GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen/Qwen2.5-Coder-7B-Instruct. Lo publica la organizacion Neurips-2026-MLIntern-Repro como artefacto de reproducibilidad asociado al articulo arXiv:2602.02358v2, titulado *Transfer Learning Through Conditional Quantile Matching* (TLCQM). El adaptador se entrena con TRL `GRPOTrainer` durante 40 pasos sobre una GPU Modal A100-80GB contra un servidor OpenEnv alojado en Maritime.

El objetivo concreto es adaptar el modelo para que genere, a partir de una especificacion cientifica, un modulo Python autocontenido basado en NumPy y SciPy que implemente cuatro rutinas estadisticas de transferencia de aprendizaje: `conditional_crps_loss_and_grad`, `conditional_crps_estimate`, `kernel_mean_matching` y `calibrate_and_diagnose`. Se trata, por tanto, de un artefacto de investigacion sobre RL aplicado a codigo cientifico, no de un modelo de proposito general.

Su relevancia radica en que documenta de forma transparente un bucle completo de post-entrenamiento con RL (GRPO + LoRA + verificador remoto + sandbox) y expone sus limitaciones: tras 40 pasos de GRPO de un solo turno, la evaluacion estricta en el conjunto de validacion held-out se mantiene en `r_eval = 0.0000`. El repositorio ocupa 0,3 GB y acumula 40 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-7B-Instruct) con adaptador LoRA de PEFT (`r=32`, `lora_alpha=64`, `lora_dropout=0.05`) sobre `q/k/v/o/gate/up/down_proj` |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base Qwen2.5-Coder-7B-Instruct tiene 7B; el adaptador LoRA anade un subconjunto no especificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA), libreria `peft` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen2.5-Coder-7B-Instruct, un transformer decoder-only orientado a codigo. El entrenamiento emplea GRPO (Group Relative Policy Optimization) mediante el `GRPOTrainer` de TRL, con un adaptador LoRA de rango 32 y alpha 64, dropout 0,05, aplicado a las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. Se ejecutaron 40 pasos de entrenamiento sobre una A100-80GB en Modal.

El bucle de RL conecta el `GRPOTrainer` con un servidor OpenEnv alojado en Maritime mediante WebSocket (`openenv-2602-02358-tlcqm`), que actua como verificador, y con sandboxes CPU de Harbor 1.4 en Modal (`harbor-2602-02358-tlcqm`) para ejecutar el codigo generado de forma aislada y sin red. La recompensa proviene de un verificador numerico multi-funcion con ocho puertas de evaluacion (sintaxis, cumplimiento de API, correccion numerica y sub-puertas binarias). No se menciona en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO adicionales.

## Capacidades

- Generacion de codigo Python cientifico autocontenido usando solo NumPy, SciPy y la biblioteca estandar.
- Implementacion de rutinas estadisticas especificas del articulo TLCQM: perdida CRPS condicional con gradiente analitico, calibracion de cuantiles condicionales con restriccion de bola l1, pesos de importancia por Kernel Mean Matching (KMM) acotados, y calibracion y diagnostico condicional inverso (apendice C.3).
- Generacion de candidatos sintacticamente validos y realistas para pruebas de estres de verificadores automaticos (incluye casos limite como errores de broadcasting de NumPy y bucles de optimizacion lentos).
- Capacidad de conversacion y plantillas de chat heredadas del modelo base (`apply_chat_template`).
- Punto de partida (warm start) para continuar entrenamiento GRPO con mayor longitud de generacion (3.072-4.096 tokens), grupos de rollout mayores o ejecucion multi-turno con retroalimentacion de trazas.
- No se documenta en la informacion proporcionada soporte de tool calling, razonamiento multi-paso, vision, audio ni capacidades multilingues especificas.

## Casos de uso

- Reproducibilidad de un bucle completo de RL post-entrenamiento: permite verificar de extremo a extremo la conexion entre TRL `GRPOTrainer` en GPU Modal, el servidor OpenEnv de Maritime por WebSocket y los sandboxes CPU de Harbor 1.4 en Modal, usando el dataset `harbor-2602-02358-tlcqm` como fuente de tareas.
- Investigacion en modelado de recompensas (reward shaping) para codigo cientifico: sirve para estudiar por que el GRPO de un solo turno se estanca en verificadores numericos multi-funcion (la conformidad sintactica y de API sube de 6/8 a 7/8 mientras los errores de broadcasting y las sub-puertas binarias mantienen `r_eval = 0.0000`).
- Punto de partida para ejecuciones GRPO mas largas o multi-turno: el adaptador puede reanudarse con `max_completion_length` de 3.072-4.096 tokens, grupos de rollout mayores o retroalimentacion multi-turno de `step()`.
- Pruebas de estres de verificadores automaticos: el modelo genera candidatos de codigo cientifico realistas y sintacticamente validos que permiten probar timeouts de sandbox, limites `RLIMIT_AS` y listas de permitidos de importaciones por AST.
- Evaluacion de pipelines de calificacion locales: el codigo generado puede puntuarse contra las ocho puertas del verificador oficial con `scripts/local_grade.py` o en un sandbox Modal sin red mediante Harbor.
- Estudio de transferencia de aprendizaje estadistico: como generador de implementaciones de referencia (no verificadas) de las cuatro rutinas TLCQM para comparar con el solver oraculo `tasks/tlcqm-crps/solution/tlcqm_solver.py`.

## Benchmarks y rendimiento

Los unicos datos de evaluacion presentes en la informacion proporcionada son los siguientes, extraidos de la model card:

| Metrica | Resultado |
|---|---|
| Cumplimiento de sintaxis/API tras 40 pasos de GRPO | 6/8 -> 7/8 |
| Evaluacion estricta held-out (`r_eval`) | 0.0000 |
| Pasos de entrenamiento | 40 (GRPO, un solo turno) |
| Hardware de entrenamiento | Modal A100-80GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al cargar el modelo base Qwen2.5-Coder-7B-Instruct en `bfloat16` con `device_map="auto"` se requiere aproximadamente el peso del modelo base mas el adaptador LoRA (0,3 GB en disco). El ejemplo de la model card usa `torch_dtype=torch.bfloat16`.
- GPU recomendadas: el entrenamiento se realizo en A100-80GB. Para inferencia, el modelo base de 7B en bfloat16 cabe en GPUs consumer de gama alta (por ejemplo, RTX 4090 de 24 GB) y en GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: si, siempre que se disponga de VRAM suficiente para el modelo base de 7B en bfloat16 o en cuantizacion (no se documentan recetas de cuantizacion especificas para el adaptador).
- Opciones de despliegue: carga mediante `peft.PeftModel.from_pretrained` sobre el modelo base con `transformers`; el ejemplo de la model card usa `transformers` + `peft`. No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-Coder-7B-Instruct + LoRA GRPO TLCQM) | Base 7B + LoRA (r=32) | No disponible | RL post-entrenamiento para codigo cientifico TLCQM | Apache 2.0 | Hugging Face, 40 descargas |
| Qwen/Qwen2.5-Coder-7B-Instruct (modelo base) | 7B | No disponible en la informacion proporcionada | Modelo de codigo instruct de proposito general | Apache 2.0 | Hugging Face |
| Solver oraculo `tlcqm_solver.py` (dataset `harbor-2602-02358-tlcqm`) | No aplica (codigo de referencia) | No aplica | Implementacion verificada de las rutinas TLCQM | No disponible | Dataset en Hugging Face |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para establecer una comparativa cuantitativa con otros adaptadores GRPO o modelos de codigo de tamano similar.

## Limitaciones y advertencias

- No es un solver estadistico listo para produccion: tras 40 pasos de GRPO de un solo turno, la evaluacion estricta held-out permanece en `r_eval = 0.0000`. Para una implementacion verificada de TLCQM debe usarse el solver oraculo del dataset `harbor-2602-02358-tlcqm`.
- El entrenamiento es corto (40 pasos) y de un solo turno; el modelo puede generar codigo sintacticamente valido pero numericamente incorrecto, con errores de broadcasting de NumPy o bucles de optimizacion lentos.
- Riesgo de alucinacion en APIs y firmas de funciones: el adaptador esta especializado en un conjunto muy reducido de cuatro funciones; fuera de ese dominio su comportamiento no esta caracterizado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada; los idiomas soportados no se detallan.
- Restricciones de licencia: Apache 2.0, lo que permite uso comercial del adaptador, pero el uso debe respetar tambien la licencia del modelo base Qwen2.5-Coder-7B-Instruct.
- Caveat de produccion: el adaptador depende de la version exacta del modelo base y de la libreria `peft`; la carga requiere descargar el modelo base completo (7B) ademas del adaptador de 0,3 GB.
- El repositorio tiene muy poca traccion (40 descargas, 0 likes) y fecha de creacion en 2026; debe tratarse como artefacto de investigacion, no como modelo validado en produccion.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Neurips-2026-MLIntern-Repro/qwen2.5-coder-7b-grpo-tlcqm-2602.02358
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Dataset y entorno Harbor: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/harbor-2602-02358-tlcqm
- Articulo arXiv: https://arxiv.org/abs/2602.02358v2
