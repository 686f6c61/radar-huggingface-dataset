# stephen-marshal/kubeguide-coder-1.5B

## Resumen

kubeguide-coder-1.5B es un ajuste fino (LoRA fusionado) de Qwen2.5-Coder-1.5B-Instruct especializado en Kubernetes v1.37: responde preguntas sobre la documentación oficial y, de forma autónoma, llama a cuatro herramientas (`search_docs`, `validate_yaml`, `lint_yaml`, `explain_field`) para validar el YAML que genera antes de entregarlo. Lo desarrolla el usuario de Hugging Face stephen-marshal como proyecto personal de aprendizaje, sin afiliación con el proyecto Kubernetes, la CNCF ni la Linux Foundation.

El modelo resuelve un problema concreto: los asistentes genéricos de código producen manifiestos de Kubernetes plausibles pero a menudo inválidos contra el esquema de la API o contrarios a buenas prácticas (probes ausentes, límites sin definir, etiquetas `latest`, usuario root). En lugar de confiar en un bucle de reparación externo, el fine-tune aprende a invocar él mismo el validador y a corregir los errores devueltos. Con 1.5B parámetros y licencia Apache-2.0, está pensado para ejecutarse en local, incluso en CPU mediante GGUF Q8_0 (1,65 GB).

La relevancia actual es de nicho pero clara: demuestra que un modelo pequeño, bien alineado con un formato de tool calling y con herramientas deterministas, iguala el rendimiento de un bucle externo de validación y reparación sobre el modelo base, a una fracción del coste de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, ajuste fino de Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.5B (según el nombre del modelo y el modelo base; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (longitud máxima usada en entrenamiento); contexto nativo del modelo base no disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF Q8_0 (recomendado, 1,65 GB) y Q4_K_M disponibles en el repo GGUF; safetensors en fp16/bf16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers), GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct (Apache-2.0), un transformer decoder-only denso con atención causal estándar. El ajuste se realizó con LoRA de rango 16, alpha 32 y dropout 0,05 sobre todas las proyecciones de atención y MLP, durante 2 épocas, con learning rate 1e-4 (coseno, 10 pasos de warm-up), batch 1 × 4 de acumulación de gradiente, longitud máxima de 4096 tokens y precisión mixta fp16 sobre una única GPU T4. La pérdida se calcula solo sobre los turnos del asistente.

El dataset de entrenamiento es `stephen-marshal/kubeguide-coder-train` (composición y número de tokens no disponibles). El modelo se entrenó con el formato de tool calling de Qwen2.5 (`<tool_call>{json}</tool_call>`), con un system prompt propio (`system_prompt.txt`) y cuatro esquemas de herramienta (`tools.json`). Una innovación destacable del proceso: en el modelo base, las filas de embedding de `<tool_call>` y `</tool_call>` son un vector idéntico no entrenado; como LoRA no modifica los embeddings, el autor tuvo que abordar ese problema durante el ajuste (el detalle completo no está disponible en la información proporcionada). El resultado es que el modelo base nunca llama a una herramienta, mientras que el fine-tune invocó `validate_yaml` por iniciativa propia en 24 de 50 respuestas del examen y corrigió los errores devueltos.

## Capacidades

- Generación de manifiestos YAML de Kubernetes (Deployments, Services, RBAC, Ingress, almacenamiento, etc.) conformes al esquema de la API v1.37.
- Tool calling / function calling con el formato de Qwen2.5: `search_docs` (búsqueda BM25 sobre la documentación de kubernetes.io), `validate_yaml` (kubeconform `-strict` más reglas de RBAC e Ingress), `lint_yaml` (kube-linter: probes, límites, etiquetas `latest`, usuario root) y `explain_field` (equivalente offline a `kubectl explain` desde la especificación OpenAPI v1.37).
- Razonamiento multi-paso con agentes: escribe un manifiesto, lo valida, interpreta los errores y entrega la versión corregida junto con los comandos para aplicarla.
- Uso con RAG: entrenado para recibir extractos de documentación en el mensaje del usuario con el formato `Kubernetes documentation excerpts (may or may not be relevant): [1] … Question: …`.
- Resolución de dudas de troubleshooting, redes, scheduling, RBAC, almacenamiento, seguridad, kubectl y actualizaciones sobre Kubernetes v1.37.
- Conversación multi-turno con resultados de herramientas devueltos como mensajes `tool`.
- Capacidades multilingües: solo inglés.
- No dispone de visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Asistente de generación de manifiestos en el IDE: el desarrollador describe un Deployment o un Service y el modelo produce el YAML, lo valida con `validate_yaml` y `lint_yaml` y devuelve la versión corregida con los comandos `kubectl apply`. Es adecuado porque elimina la ida y vuelta manual al validador.
- Revisión de YAML en pipelines de CI/CD: integrado como paso previo al `kubectl apply`, el modelo puede señalar errores de esquema y buenas prácticas (probes, límites, `latest`, root) con explicaciones en lenguaje natural, útil para equipos con poca experiencia en Kubernetes.
- Chatbot de documentación interna con RAG: alimentado con los extractos recuperados de kubernetes.io en el formato de entrenamiento, responde preguntas de troubleshooting y networking con citas de la documentación. Su ventana de 4096 tokens es suficiente para 5 extractos más la pregunta.
- Formación y onboarding de equipos: el modelo explica campos concretos mediante `explain_field` (equivalente offline a `kubectl explain`) y muestra el ciclo completo escribir-validar-corregir, lo que sirve como tutor interactivo de la API v1.37.
- Despliegue en entornos sin GPU ni conexión: la versión GGUF Q8_0 (1,65 GB) corre en llama.cpp u Ollama sobre CPU con rendimiento equivalente al modelo completo (85% de checks superados frente a 84% en el examen del autor), adecuada para estaciones de trabajo o entornos air-gapped.
- Automatización de tareas de plataforma: como agente con las cuatro herramientas, puede generar y validar objetos RBAC o Ingress respetando reglas semánticas (por ejemplo, `apiGroups: [""]` para recursos core), reduciendo errores frecuentes en plantillas.
- Prototipado de agentes de DevOps: por su tamaño reducido y licencia permisiva, sirve como componente base para experimentar con bucles de tool calling en pipelines internos sin coste de API.

## Benchmarks y rendimiento

El autor publica un examen propio de 50 preguntas (manifiestos, troubleshooting, redes, scheduling, RBAC, almacenamiento, seguridad, kubectl y actualizaciones) nunca vistas en entrenamiento, con corrección automática contra el esquema de Kubernetes 1.37 (kubeconform `-strict`), reglas semánticas y patrones por pregunta. "Totalmente correcta" significa que pasan todas las comprobaciones de esa respuesta.

| Modelo | Configuración | Checks superados | Totalmente correctas |
|---|---|---|---|
| Qwen2.5-Coder-1.5B-Instruct | plano (mismo system prompt) | 74% | 14 / 50 |
| Qwen2.5-Coder-1.5B-Instruct | + RAG | 83% | 20 / 50 |
| Qwen2.5-Coder-1.5B-Instruct | + RAG + bucle externo de validación y reparación | 84% | 23 / 50 |
| kubeguide-coder-1.5B | + RAG + herramientas (las invoca él mismo) | 83% | 23 / 50 |
| kubeguide-coder-1.5B | + RAG + herramientas + validación obligatoria (configuración de release) | 84% | 23 / 50 |
| kubeguide-coder-1.5B Q8_0 GGUF | igual, llama.cpp en CPU | 85% | 25 / 50 |
| kubeguide-coder-1.5B Q4_K_M GGUF | igual, llama.cpp en CPU | 75% | 14 / 50 |

Notas del autor: el adaptador LoRA sin fusionar obtiene 83% y 23/50, exactamente igual que el modelo fusionado. La configuración con validación obligatoria no cambia la puntuación, pero reduce las respuestas finales con YAML inválido o sin comprobar de 8 a 3 de 50. Las 2 respuestas extra del Q8_0 GGUF están dentro del ruido entre ejecuciones con decodificación greedy en otro runtime. No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3 GB en fp16 (1.5B parámetros más overhead de contexto); el repo pesa 3,1 GB en safetensors. En GGUF Q8_0 ocupa 1,65 GB y en Q4_K_M menos aún (tamaño exacto no disponible).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM (por ejemplo, RTX 3050, RTX 4060, T4). El entrenamiento se hizo en una única T4.
- Cabe en GPU de consumo: sí, en modelos con 4 GB o más de VRAM; también en CPU con llama.cpp u Ollama usando Q8_0 (recomendado por el autor) o Q4_K_M.
- Opciones de despliegue: transformers (con `skip_special_tokens=False` para no perder las llamadas a herramientas), llama.cpp, Ollama, text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el repo). No hay demo alojada.
- Latencia y throughput: no disponibles. El autor solo indica que el Q8_0 GGUF en CPU iguala al modelo completo en el examen.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en el examen del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kubeguide-coder-1.5B | 1.5B | 4096 en entrenamiento | 83–84% checks, 23/50 (Q8_0: 85%, 25/50) | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| Qwen2.5-Coder-1.5B-Instruct | 1.5B | No disponible | 74% plano; 84% con bucle externo de reparación | Apache-2.0 | Hugging Face |
| kubeguide-coder-1.5B Q4_K_M GGUF | 1.5B | 4096 en entrenamiento | 75% checks, 14/50 | Apache-2.0 | Hugging Face (GGUF) |
| Otros modelos de código de tamaño similar (por ejemplo, familias de 1.5B–7B) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación relevante es frente a su propio modelo base: el fine-tune iguala la puntuación del base con bucle externo de validación y reparación, pero ejecuta ese bucle por sí mismo dentro del modelo.

## Limitaciones y advertencias

- El examen de evaluación lo escribió el propio autor (50 preguntas): puede estar sesgado hacia los temas y formatos del entrenamiento; no hay benchmarks independientes.
- Riesgo de alucinación en hechos sobre Kubernetes si no se le proporcionan extractos de documentación: el modelo depende de RAG para preguntas factuales y fue entrenado con un formato concreto de extractos.
- Solo inglés; no hay soporte multilingüe.
- Longitud máxima de entrenamiento de 4096 tokens: contextos más largos (muchos extractos o conversaciones extensas) pueden degradar la calidad.
- La cuantización Q4_K_M reduce drásticamente el rendimiento (75% y 14/50 frente a 85% y 25/50 del Q8_0): el autor recomienda Q8_0.
- Depende de un system prompt y un formato de tool calling específicos (`system_prompt.txt` y `tools.json` del repo); usarlo con otro formato o sin herramientas empeora los resultados.
- Con algunas versiones de transformers hay que decodificar con `skip_special_tokens=False`, o las llamadas a herramientas desaparecen del texto.
- Las herramientas (`validate_yaml`, `lint_yaml`, `explain_field`) deben ejecutarse externamente por la aplicación; el modelo no las ejecuta.
- Es un proyecto personal de aprendizaje, sin afiliación ni respaldo del proyecto Kubernetes, la CNCF o la Linux Foundation; Kubernetes es marca registrada de The Linux Foundation.
- Licencia Apache-2.0: permite uso comercial, pero sin garantías ni soporte del autor.
- Repo con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validación comunitaria inexistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stephen-marshal/kubeguide-coder-1.5B
- Versión GGUF: https://huggingface.co/stephen-marshal/kubeguide-coder-1.5B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/stephen-marshal/kubeguide-coder-train
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Documentación de Kubernetes: https://kubernetes.io/docs/
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
