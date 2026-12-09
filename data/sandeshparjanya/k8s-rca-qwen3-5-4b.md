# Sandeshparjanya/k8s-rca-qwen3.5-4b

## Resumen

k8s-rca-qwen3.5-4b es un adaptador LoRA desarrollado por Sandeshparjanya sobre el modelo base Qwen/Qwen3.5-4B. Su proposito es el diagnostico automatizado de fallos en pods de Kubernetes: recibe un paquete de diagnostico (salida de `kubectl get pod`, eventos y logs del contenedor) y devuelve un objeto JSON estricto con una categoria de causa raiz entre 15 posibles, una explicacion breve citando la evidencia y un comando o cambio de YAML como propuesta de solucion. El modelo esta pensado para uso asistencial por parte de equipos SRE y platform engineering, con la ventaja de poder ejecutarse localmente para que los logs no salgan de la red corporativa.

El adaptador se publica bajo licencia Apache 2.0, ocupa 0.4 GB en el repositorio y esta orientado exclusivamente al idioma ingles. Segun el autor, alcanza un 100% de precision de categoria en dos examenes internos de capturas reales de laboratorio (150 y 57 casos), frente al 92.0% y 84.2% del modelo base sin entrenar con el mismo prompt. Existe tambien una variante menor sobre Qwen3.5-2B y una version cuantizada en GGUF Q4_K_M lista para Ollama y llama.cpp.

La relevancia del modelo radica en su especializacion: no es un modelo generalista, sino un componente de triaje para un dominio muy concreto (fallos de un unico pod), lo que permite integrarlo en herramientas de CLI o en flujos de guardia sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen3.5-4B) |
| Parametros totales | No disponible (el adaptador LoRA ocupa 0.4 GB; el modelo base Qwen3.5-4B no detalla parametros en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M disponible en el repositorio GGUF (2.7 GB); el adaptador PEFT se distribuye en safetensors |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF Q4_K_M (version cuantizada) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) entrenado mediante la libreria PEFT sobre el modelo base Qwen/Qwen3.5-4B, un transformer decoder-only de la familia Qwen3.5. El adaptador se publica con claves de texto (`base_model.model.model.layers.*`) para que cargue directamente sobre `AutoModelForCausalLM`. El autor advierte que la descarga original de la plataforma Adaption requiere ejecutar `scripts/adaption/fix_adapter_keys.py` para que PEFT no ignore silenciosamente los pesos LoRA.

El entrenamiento se realizo sobre el dataset `Sandeshparjanya/k8s-pod-failure-rca`, generado a partir de capturas de laboratorio con el script `scripts/lab/capture.sh`. El prompt de entrenamiento es fijo: una instruccion de sistema que enumera las 15 categorias, seguida del paquete de diagnostico y la marca `JSON:`. El modelo se entreno con el modo thinking desactivado (`enable_thinking=False`) y se evalua con decodificacion greedy. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto especializada en diagnostico de fallos de pods de Kubernetes.
- Clasificacion en 15 categorias de causa raiz: `image_not_found`, `image_pull_auth`, `oom_killed`, `app_crash_startup`, `missing_config_ref`, `bad_command`, `liveness_probe_failure`, `readiness_probe_failure`, `insufficient_resources`, `scheduling_constraints`, `volume_mount_failure`, `permission_denied`, `dependency_unreachable`, `init_container_failure`, `ephemeral_storage_eviction`.
- Salida estructurada en JSON estricto con tres campos: `category`, `root_cause` y `fix`.
- Capacidad de citar evidencia de los logs y eventos para justificar la causa raiz.
- Generacion de comandos `kubectl` o cambios de YAML como propuesta de solucion.
- Uso local y offline, sin envio de logs a servicios externos.
- Soporte de despliegue via transformers + PEFT, Ollama, llama.cpp y CLI propia.
- No soporta tool calling ni function calling de forma nativa.
- No soporta agentes ni razonamiento multi-paso mas alla del formato fijo de prompt-respuesta.
- Capacidades multilingues limitadas al ingles; no se entreno para logs en otros idiomas.
- No dispone de vision ni audio.

## Casos de uso

- Triaje asistencial en guardias SRE: ante un pod en estado `CrashLoopBackOff` o `Pending`, el modelo recibe el bundle generado por `capture.sh` y devuelve la categoria probable y un primer comando de verificacion, acelerando la identificacion del problema antes de que un ingeniero revise manualmente los logs.
- Analisis offline en entornos air-gapped: al ejecutarse con Ollama o llama.cpp sobre un GGUF Q4_K_M de 2.7 GB, permite diagnosticar pods en clusters sin salida a internet, manteniendo los logs dentro del perimetro de seguridad.
- Formacion de ingenieros junior: el campo `root_cause` cita la evidencia concreta de los eventos y logs, lo que sirve como material didactico para entender patrones de fallo como `OOMKilled` por limites mal configurados o `image_pull_auth` por secrets ausentes.
- Integracion en pipelines de CI/CD como paso de validacion pre-despliegue: dado un pod que falla en un entorno de staging, el modelo puede clasificar el fallo y bloquear el despliegue con un mensaje estructurado en JSON.
- Automatizacion de la recoleccion de metricas de fallos: el JSON de salida permite agregar categorias de causa raiz en dashboards o sistemas de ticketing, facilitando el analisis de tendencias por tipo de fallo.
- Asistente en CLI para platform engineers: el script `tools/k8s_rca.py` integra la recoleccion del bundle con `kubectl`, la construccion del prompt y la impresion de la respuesta, de modo que un ingeniero puede obtener un diagnostico en un solo comando.
- Documentacion post-incidente: la salida estructurada sirve como borrador de post-mortem, con la causa raiz y la correccion propuesta ya redactadas para revision humana.

## Benchmarks y rendimiento

Los unicos datos disponibles son los examenes internos reportados por el autor sobre capturas de laboratorio de un cluster de un solo nodo. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Modelo | Exam v1 (150 casos) | Exam v2 (57 casos) |
|---|---|---|
| k8s-rca-qwen3.5-4b (adaptador, bf16) | 100% | 100% |
| k8s-rca-qwen3.5-4b GGUF Q4_K_M | 98.7% | 96.5% |
| Qwen3.5-4B sin entrenar (mismo prompt) | 92.0% | 84.2% |
| k8s-rca-qwen3.5-2b (variante menor) | 92.0% | 93.0% |

El autor advierte que los examenes son pequenos y provienen de un unico cluster de laboratorio, por lo que la precision del 100% no debe extrapolarse sin validacion adicional.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador PEFT en bf16 requiere cargar el modelo base Qwen3.5-4B, lo que tipicamente supone entre 8 y 10 GB de VRAM en funcion de la precision y del overhead de activaciones. La version GGUF Q4_K_M ocupa 2.7 GB en disco y puede ejecutarse en CPU o en GPU con muy poca VRAM.
- GPU recomendadas: A100 o H100 para inferencia en bf16 con mayor throughput; RTX 4090 o RTX 3090 para uso en bf16 con comodidad; GPUs consumer con 8 GB o menos pueden usar la version GGUF Q4_K_M.
- Cabe en GPU consumer: si, mediante la version GGUF Q4_K_M en Ollama o llama.cpp, incluso en equipos sin GPU dedicada.
- Opciones de despliegue: transformers + PEFT, Ollama, llama.cpp (`llama-server` con `--jinja` y `--chat-template-kwargs '{"enable_thinking":false}'`), y la CLI `tools/k8s_rca.py` con backends `ollama` o `hf`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma categoria (diagnostico de fallos de Kubernetes) en la informacion proporcionada. La unica comparacion documentada es con el modelo base sin entrenar y con la variante menor del mismo autor.

| Modelo | Parametros | Contexto | Exam v1 | Exam v2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| k8s-rca-qwen3.5-4b | No disponible | No disponible | 100% | 100% | Apache 2.0 | Hugging Face (adaptador + GGUF) |
| k8s-rca-qwen3.5-2b | No disponible | No disponible | 92.0% | 93.0% | No disponible | Hugging Face |
| Qwen3.5-4B sin entrenar | No disponible | No disponible | 92.0% | 84.2% | No disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo esta disenado exclusivamente para triaje asistencial; no debe usarse para remediacion autonoma. El autor advierte explicitamente de no canalizar el campo `fix` directamente a `kubectl` o a pipelines de CI sin verificacion humana.
- Fuera de alcance: fallos que no sean de un unico pod (nodos, politicas de red, plano de control, caidas multi-pod), logs en idiomas distintos del ingles y cualquier problema que no encaje en las 15 categorias predefinidas.
- El modelo debe elegir obligatoriamente una de las 15 categorias, lo que puede forzar clasificaciones incorrectas cuando el fallo real no corresponde a ninguna.
- Riesgo de alucinacion en el campo `root_cause` y en el comando `fix`, especialmente si el bundle de diagnostico es incompleto o ambiguo.
- Los examenes de evaluacion son pequenos (150 y 57 casos) y provienen de un unico cluster de laboratorio de un solo nodo, por lo que la precision del 100% no es representativa de entornos de produccion diversos.
- La cuantizacion Q4_K_M reduce la precision (98.7% y 96.5% en los examenes) respecto al adaptador en bf16.
- El adaptador requiere construirse con el prompt exacto de `build_prompt`; usar otro formato degrada el rendimiento.
- La descarga original de la plataforma Adaption necesita el script `fix_adapter_keys.py` para que PEFT cargue los pesos LoRA correctamente.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene sus propias condiciones que deben verificarse por separado.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/Sandeshparjanya/k8s-rca-qwen3.5-4b
- Hugging Face (GGUF): https://huggingface.co/Sandeshparjanya/k8s-rca-qwen3.5-4b-GGUF
- Hugging Face (variante 2B): https://huggingface.co/Sandeshparjanya/k8s-rca-qwen3.5-2b
- Hugging Face (dataset): https://huggingface.co/Sandeshparjanya/k8s-pod-failure-rca
- Repositorio GitHub del proyecto: https://github.com/sandeshparjanya/adaption-k8s-rca
- CLI del proyecto: https://github.com/sandeshparjanya/adaption-k8s-rca/blob/main/tools/k8s_rca.py
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
