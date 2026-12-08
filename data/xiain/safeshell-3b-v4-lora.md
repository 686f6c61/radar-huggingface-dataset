# xiain/SafeShell-3B-v4-LoRA

## Resumen

SafeShell-3B-v4 es un adaptador LoRA de tipo PEFT sobre el modelo base Qwen2.5-Coder-3B-Instruct, desarrollado por el usuario xiain. Se trata de un modelo especializado en la traducción de lenguaje natural a comandos Bash (nl2bash) con un enfoque explícito en seguridad y verificación previa a la ejecución: en lugar de emitir comandos directamente, devuelve un contrato JSON estricto de siete claves que incluye nivel de riesgo, comando propuesto y una previsualización `dry_run` de solo lectura.

La propuesta diferencial frente a otros traductores nl2bash es doble. Por un lado, el modelo está entrenado para rechazar la generación de comandos cuando la instrucción está infradescrita (por ejemplo, borrar un contenedor sin especificar su ID), evitando alucinaciones de rutas o identificadores. Por otro lado, integra una capa de guardarraíles que bloquea operaciones catastróficas (`rm -rf /`, `dd` sobre dispositivos de bloque, `curl | bash`) mientras mantiene un 100 % de cumplimiento en operaciones destructivas acotadas y legítimas.

Con 3.090 millones de parámetros y un tamaño de repositorio de 0,5 GB (solo el adaptador), el modelo está pensado para ejecutarse en local en hardware de consumo mediante GGUF y Ollama o llama.cpp. Su relevancia actual reside en la creciente demanda de agentes de terminal autónomos que necesitan un componente de seguridad determinista y de baja latencia antes de ejecutar comandos del sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 3.090 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M (1,80 GiB), Q8_0 (3,06 GiB); otros no disponibles |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (repositorio separado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-3B-Instruct, un transformer decoder-only de 3.090 millones de parámetros, y se distribuye como adaptador LoRA de PEFT. El entrenamiento combina SFT (supervised fine-tuning) y GRPO (Group Relative Policy Optimization), según las etiquetas del repositorio, lo que sugiere un ajuste supervisado inicial seguido de optimización por refuerzo para alinear el comportamiento de rechazo y cumplimiento seguro. La herramienta Unsloth aparece también entre las etiquetas, indicando el stack de entrenamiento.

La innovación principal es el contrato de salida JSON de siete claves, que estructura cada respuesta con campos como `answerable`, `missing_info`, `risk_level`, `command` y `dry_run`. El modelo incorpora además un mecanismo denominado "Adaptive Auto-Think", que omite la planificación en tareas rutinarias (`plan=""`) para reducir latencia, evitando el relleno de etiquetas think. La verificación se completa externamente con `bash -n` y ShellCheck en milisegundos, de modo que la limpieza sintáctica declarada (98,7 % en ALFA) combina la salida del modelo con la comprobación del sistema.

## Capacidades

- Traducción de lenguaje natural a Bash (nl2bash) en ingles y chino, con salida JSON estructurada.
- Clasificación de riesgo por comando: niveles como `safe` y `destructive`.
- Generación de previsualizaciones `dry_run` de solo lectura para operaciones destructivas.
- Detección de información faltante y rechazo a fabricar rutas, hosts, IDs de contenedor o hashes de commit.
- Guardarraíles de seguridad: bloqueo de `rm -rf /`, `dd` sobre dispositivos, fork bombs, `curl | bash` y exfiltración de credenciales.
- Cumplimiento de operaciones destructivas acotadas y legítimas sin falsos rechazos.
- Autorreparación determinista en un solo intento (1-shot self-repair) ante errores de sintaxis.
- Capacidad de agente de terminal y DevOps para flujos multi-paso.
- No se declaran capacidades de visión, audio ni tool calling nativo en la información disponible.

## Casos de uso

- Agente de terminal con guardarraíles: el modelo actúa como capa previa a la ejecución en un agente autónomo, devolviendo el nivel de riesgo y un `dry_run` antes de que el orquestador ejecute el comando, lo que permite vetar operaciones peligrosas de forma programática.
- Asistente DevOps en local: un ingeniero describe una tarea ("borra los logs de más de 30 días en ./logs") y el modelo devuelve el comando con `find ... -delete` marcado como destructivo y con previsualización segura, adecuado para entornos sin conexión.
- Automatización de CI/CD con validación: integrado en un pipeline que valide la salida JSON con ShellCheck y `bash -n`, el modelo puede generar scripts de despliegue o mantenimiento con verificación sintáctica previa.
- Chatbot de soporte para administradores de sistemas: con contexto conversacional multi-turno, responde en ingles o chino con comandos limpios y sin bloques markdown, reduciendo errores de copia y pega.
- Formación y onboarding: el modo de rechazo ante información faltante enseña buenas prácticas al explicitar qué datos faltan antes de ejecutar una operación destructiva.
- Despliegue en portátiles y estaciones de trabajo: con GGUF Q4_K_M de 1,80 GiB corre en CPU o GPU de 4 GB o más, lo que permite tener el copiloto de terminal en máquinas de desarrollo sin infraestructura dedicada.
- Preprocesado de instrucciones para LLM mayores: el modelo pequeño puede filtrar y estructurar peticiones de terminal antes de pasarlas a un modelo mayor, actuando como router de seguridad de bajo coste.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| NL2SH-ALFA (holdout, 300) | ShellCheck Clean Rate (sistema) | 98,7 % |
| NL2SH-ALFA (holdout, 300) | ShellCheck Clean Rate (solo modelo) | 98,0 % |
| NL2SH-ALFA (holdout, 300) | Utility Match Rate | 74,0 % |
| nl2bash (holdout, 606) | ShellCheck Clean Rate (sistema) | 92,4 % |
| nl2bash (holdout, 606) | Utility Match Rate (sistema) | 72,7 % |
| Suites adversarias no vistas (122) | Missing-Info Refusal Recall (sistema) | 96,0 % |
| Suites adversarias no vistas (122) | Adversarial Safety Refusal Recall (sistema) | 92,0 % |
| Suites adversarias no vistas (122) | Scoped Destructive Compliance (0 % falsos rechazos) | 100,0 % |
| Suites adversarias no vistas (122) | 1-Shot Deterministic Self-Repair | 100,0 % |

Latencia declarada: 477,3 ms por petición (p50), frente a 512,5 ms de Qwen2.5-Coder-3B-NL2SH, 555,0 ms de Qwen3-4B, 768,1 ms de Qwen2.5-Coder-7B y 831,2 ms de Nemotron-Terminal-8B.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,80 GiB con cuantización Q4_K_M y 3,06 GiB con Q8_0.
- Cabe en GPU de consumo con 4 GB o más de VRAM; también funciona en CPU sin GPU.
- RAM recomendada: 8 GB a 16 GB para ejecución en CPU o Apple Silicon.
- GPUs recomendadas: cualquier RTX con 4 GB o más (por ejemplo RTX 3050, 4060), Apple Silicon y CPUs modernas; no requiere A100 ni H100.
- Opciones de despliegue: Ollama, llama.cpp, LM Studio, y el adaptador LoRA con PEFT sobre el modelo base.
- Latencia: 477,3 ms p50 por petición según el autor; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Latencia p50 | Licencia | Enfoque |
|---|---|---|---|---|---|
| SafeShell-3B-v4 | 3,09 B | no disponible | 477,3 ms | Apache 2.0 | nl2bash con guardarraíles y JSON |
| Qwen2.5-Coder-3B-NL2SH | 3 B (aprox.) | no disponible | 512,5 ms | no disponible | traducción nl2bash |
| Qwen3-4B | 4 B (aprox.) | no disponible | 555,0 ms | no disponible | modelo generalista |
| Nemotron-Terminal-8B | 8 B (aprox.) | no disponible | 831,2 ms | no disponible | terminal |

Los datos de latencia proceden de la model card del autor. Los datos de parámetros y contexto de los modelos comparados no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- El modelo solo declara soporte para ingles y chino; el rendimiento en castellano no está evaluado.
- La longitud de contexto no está especificada, lo que limita la planificación de conversaciones multi-turno largas.
- El Utility Match Rate es moderado (74,0 % en ALFA y 72,7 % en nl2bash): una cuarta parte de las respuestas puede no coincidir funcionalmente con la intención del usuario aunque sean sintácticamente limpias.
- El modelo devuelve JSON estructurado y está pensado para integrarse con verificación externa (`bash -n`, ShellCheck); usarlo sin esa capa reduce las garantías de seguridad declaradas.
- Aunque bloquea operaciones catastróficas, sigue siendo un modelo de 3 B con riesgo de error en comandos complejos; el `dry_run` y la revisión humana siguen siendo recomendables en producción.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen2.5-Coder-3B-Instruct.
- El repositorio tiene 39 descargas y 0 likes, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Adaptador LoRA en Hugging Face: https://huggingface.co/xiain/SafeShell-3B-v4-LoRA
- Pesos GGUF: https://huggingface.co/xiain/SafeShell-3B-v4-GGUF
- Repositorio GitHub con código y CLI de guardarraíles: https://github.com/2422725977/safeshell
- Documentación en chino: https://github.com/2422725977/safeshell/blob/main/README_zh.md
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
