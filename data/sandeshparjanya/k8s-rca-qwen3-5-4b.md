# Sandeshparjanya/k8s-rca-qwen3.5-4b

## Resumen

k8s-rca-qwen3.5-4b es un adaptador LoRA (Low-Rank Adaptation) desarrollado por Sandeshparjanya sobre el modelo base Qwen/Qwen3.5-4B. Su proposito es el analisis de causa raiz (root-cause analysis, RCA) de fallos en pods de Kubernetes: recibe un paquete de diagnostico de un pod que falla (estado de kubectl, eventos y logs) y devuelve un objeto JSON estricto con una de 15 categorias de causa raiz, una explicacion breve citando la evidencia y una correccion concreta. El adaptador es pequeno y puede ejecutarse en local, de modo que los logs de los pods no tienen que salir de la red del operador.

El modelo se enmarca en el reto "Adaptive Intelligence Challenge" de Adaption y esta orientado a triaje asistido para equipos SRE y de plataforma. La relevancia actual reside en su enfoque de privacidad (inferencia local/offline) y en su formato de salida estrictamente estructurado, que facilita la integracion en herramientas de diagnostico. Segun el autor, alcanza un 100 % de exactitud de categoria en sus examenes internos de laboratorio, frente al 92,0 % y 84,2 % del Qwen3.5-4B sin entrenar con el mismo prompt.

Existe tambien una variante menor entrenada sobre Qwen3.5-2B y una version cuantizada en GGUF Q4_K_M (2,7 GB) lista para Ollama y llama.cpp. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3.5-4B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen3.5-4B tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | Q4_K_M (GGUF publicado); bfloat16 en el adaptador original |
| Idiomas soportados | en (solo ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre Qwen/Qwen3.5-4B, un transformer decoder-only. El adaptador liberado utiliza claves de solo texto (`base_model.model.model.layers.*`), de modo que carga sobre `AutoModelForCausalLM`. El autor advierte que, si se carga la descarga cruda de Adaption, PEFT ignora silenciosamente los pesos LoRA a menos que se ejecute `scripts/adaption/fix_adapter_keys.py`.

El entrenamiento se realizo sobre el dataset `Sandeshparjanya/k8s-pod-failure-rca`, generado a partir de capturas reales de un cluster de laboratorio de un solo nodo. El prompt de entrada es fijo y se construye con `scripts.prompt.build_prompt`: una instruccion de sistema que enumera las 15 categorias, seguida del paquete de diagnostico y del token `JSON:`. La generacion reportada uso decodificacion greedy y el modelo base debe invocarse con el chat template y el modo de razonamiento desactivado (`enable_thinking=False`). No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Analisis de causa raiz de fallos de pods de Kubernetes a partir de estado, eventos y logs.
- Clasificacion en 15 categorias: `image_not_found`, `image_pull_auth`, `oom_killed`, `app_crash_startup`, `missing_config_ref`, `bad_command`, `liveness_probe_failure`, `readiness_probe_failure`, `insufficient_resources`, `scheduling_constraints`, `volume_mount_failure`, `permission_denied`, `dependency_unreachable`, `init_container_failure`, `ephemeral_storage_eviction`.
- Generacion de salida JSON estricta con categoria, causa raiz y correccion concreta (comando kubectl o cambio de YAML).
- Generacion de texto conversacional (pipeline text-generation) en ingles.
- Uso local y offline: CLI, Ollama o transformers.
- Capacidades multilingues: solo ingles (los logs en otros idiomas quedan fuera de alcance).
- No dispone de vision, audio, tool calling ni modo de razonamiento extendido segun la informacion disponible.

## Casos de uso

- Triaje asistido de pods que fallan: dado el paquete de diagnostico de un pod, el modelo sugiere la categoria de causa raiz y una primera correccion, acelerando la respuesta del SRE.
- Diagnostico con privacidad de logs: al ejecutarse en local (Ollama o transformers), los logs de produccion no salen de la red del operador, lo que encaja con entornos regulados.
- Formacion de estudiantes y SRE junior: el modelo explica la causa raiz citando la evidencia, lo que sirve como material didactico sobre patrones de fallo en Kubernetes.
- Integracion en CLI de operaciones: el script `tools/k8s_rca.py` recoge el bundle con kubectl y muestra categoria, causa raiz y correccion, integrable en flujos de guardia.
- Analisis offline de capturas previas: con `--bundle-file` y `--json` se pueden procesar bundles guardados sin conexion para auditoria posterior.
- Automatizacion de informes de incidentes: la salida JSON estricta permite agregar diagnosticos de multiples pods en paneles o tickets sin postprocesado complejo.
- Despliegue en hardware modesto: la variante GGUF Q4_K_M (2,7 GB) permite ejecutar el diagnostico en estaciones de trabajo sin GPU dedicada.

## Benchmarks y rendimiento

| Examen | k8s-rca-4b-v2 (adaptador) | Qwen3.5-4B sin entrenar | GGUF Q4_K_M |
|---|---|---|---|
| Exam v1 (150 casos) | 100 % exactitud de categoria | 92,0 % | 98,7 % |
| Exam v2 (57 casos mas dificiles) | 100 % | 84,2 % | 96,5 % |

El autor advierte que los examenes son pequenos y provienen de un cluster de laboratorio de un solo nodo. La variante sobre Qwen3.5-2B obtiene 92,0 % en exam v1 y 93,0 % en exam v2.

## Requisitos de hardware

- Inferencia en bfloat16 con el adaptador: requiere cargar el modelo base Qwen3.5-4B (~8 GB en bf16) mas el adaptador; se recomienda GPU con al menos 10-12 GB de VRAM.
- GGUF Q4_K_M: 2,7 GB, apto para CPU y para GPU consumer con 4-6 GB de VRAM.
- GPU recomendadas: A100, H100 o RTX 4090 para bf16; cualquier GPU consumer con 6 GB o mas para la version cuantizada.
- Cabe en GPU consumer: si, especialmente con la cuantizacion Q4_K_M.
- Opciones de despliegue: transformers + PEFT, Ollama, llama.cpp (`llama-server` con `--jinja`), CLI propia.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (exam v1 / v2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| k8s-rca-qwen3.5-4b (este) | 4B (base) + LoRA | no disponible | 100 % / 100 % | apache-2.0 | HF (adaptador y GGUF) |
| k8s-rca-qwen3.5-2b | 2B (base) + LoRA | no disponible | 92,0 % / 93,0 % | apache-2.0 | HF |
| Qwen3.5-4B sin entrenar | 4B | no disponible | 92,0 % / 84,2 % | no disponible | HF |

No se dispone de otros modelos comparables de RCA de Kubernetes en la informacion proporcionada.

## Limitaciones y advertencias

- No apto para remediacion autonoma: el campo `fix` no debe canalizarse directamente a kubectl ni a CI; un humano debe verificar cada correccion.
- Fuera de alcance: fallos que no sean de un unico pod (nodo, network-policy, control-plane, caidas multi-pod).
- Solo admite logs en ingles y debe elegir obligatoriamente una de las 15 categorias, aunque el fallo no encaje en ninguna.
- Los examenes de evaluacion son pequenos y provienen de un cluster de laboratorio de un solo nodo, por lo que la exactitud del 100 % puede no generalizar a entornos reales.
- Riesgo de alucinacion en la evidencia citada y en los comandos de correccion sugeridos.
- El adaptador crudo de Adaption requiere `fix_adapter_keys.py`; de lo contrario, PEFT ignora los pesos LoRA.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3.5-4B.
- No se detallan sesgos conocidos ni el numero de tokens de entrenamiento.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/Sandeshparjanya/k8s-rca-qwen3.5-4b
- Hugging Face (GGUF): https://huggingface.co/Sandeshparjanya/k8s-rca-qwen3.5-4b-GGUF
- Hugging Face (variante 2B): https://huggingface.co/Sandeshparjanya/k8s-rca-qwen3.5-2b
- Dataset: https://huggingface.co/datasets/Sandeshparjanya/k8s-pod-failure-rca
- Repositorio de codigo: https://github.com/sandeshparjanya/adaption-k8s-rca
- CLI: https://github.com/sandeshparjanya/adaption-k8s-rca/blob/main/tools/k8s_rca.py
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
