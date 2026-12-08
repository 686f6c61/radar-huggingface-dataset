# Sandeshparjanya/k8s-rca-qwen3.5-4b-GGUF

## Resumen

k8s-rca Qwen3.5-4B (GGUF, Q4_K_M) es una versión cuantizada y fusionada de un fine-tuning LoRA sobre Qwen3.5-4B, especializada en diagnóstico de causa raíz (RCA) de fallos en pods de Kubernetes. El modelo recibe un paquete de fallo compuesto por el estado del pod, los eventos del clúster y los logs del contenedor, y devuelve un objeto JSON con tres campos: `category`, `root_cause` y `fix`, cubriendo 15 categorías de fallo. Lo desarrolla Sandesh Parjanya en el marco del "Adaptive Intelligence Challenge" de Adaption, y se distribuye con licencia Apache 2.0.

El interés práctico del modelo reside en su especialización estrecha y su tamaño reducido: 4.205.751.296 parámetros en el checkpoint original, empaquetados en un GGUF de 2,7 GB con cuantización Q4_K_M. Frente al modelo base sin entrenar, que obtiene un 92,0% en el examen v1 y un 84,2% en el v2, esta versión alcanza un 98,7% y un 96,5% respectivamente, lo que demuestra que el fine-tuning aporta una mejora sustancial en la tarea concreta de triaje de fallos.

La relevancia actual viene de su facilidad de despliegue: al ser un GGUF compatible con Ollama y llama.cpp, puede ejecutarse en hardware de consumo (un Mac con Apple Silicon, por ejemplo) sin necesidad de GPU de datacenter. Está pensado como herramienta de triaje asistido, no como sistema autónomo de remediación: la propia model card advierte que las correcciones propuestas deben verificarse antes de aplicarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B, fine-tuning LoRA fusionado) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens en la configuracion de llama.cpp documentada |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repo) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 2,7 GB); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer denso de aproximadamente 4.200 millones de parámetros. Sobre esa base se aplicó un fine-tuning con LoRA mediante la herramienta Adaption AutoScientist, orientado a una tarea de extracción estructurada: dado un bundle de fallo de Kubernetes, generar un JSON con categoría, causa raíz y corrección. El adaptador resultante se fusionó con los pesos base y posteriormente se cuantizó a Q4_K_M para producir este GGUF.

Los datos de entrenamiento provienen del dataset `Sandeshparjanya/k8s-pod-failure-rca`, compuesto por capturas reales de un clúster k3s de laboratorio de un solo nodo. La evaluación se realizó sobre dos exámenes held-out nunca vistos en entrenamiento: un examen v1 de 150 casos y un examen v2 "hard" de 57 casos. El número exacto de tokens de entrenamiento, la composición detallada del dataset y si hubo etapas de RLHF o DPO no están disponibles en la información proporcionada. Como innovación destacable, el `Modelfile` y la invocación de llama.cpp desactivan el modo de razonamiento de Qwen3.5 (bloque think vacío) y fijan temperatura 0 para reproducir las condiciones de evaluación.

## Capacidades

- Generación de texto especializada en diagnóstico de fallos de Kubernetes: interpreta estado de pod, eventos y logs para producir un JSON con `category`, `root_cause` y `fix`.
- Clasificación en 15 categorías de fallo de pods (el listado completo no está disponible en la información proporcionada).
- Salida estructurada en JSON, adecuada para integración en pipelines automatizados de triaje.
- Razonamiento de un solo paso orientado a diagnóstico; el modo de pensamiento de Qwen3.5 está desactivado por diseño en la configuración recomendada.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Triaje automatizado en guardias de SRE: ante una alerta de pod en CrashLoopBackOff, el modelo recibe el bundle de estado, eventos y logs y devuelve una categoría y una causa raíz probable, reduciendo el tiempo inicial de diagnóstico del ingeniero de guardia.
- Enriquecimiento de alertas en sistemas de observabilidad: integrado como paso previo a la notificación (por ejemplo, en un webhook de Alertmanager), añade al mensaje de alerta un campo con la categoría y la corrección sugerida, de modo que el receptor llega con contexto.
- Asistente en chatbots internos de plataforma: desplegado con Ollama, responde a preguntas del tipo "¿por qué falla este pod?" a partir del bundle pegado por el desarrollador, con una latencia baja gracias a su tamaño de 4B y cuantización Q4_K_M.
- Clasificación y agrupación de incidentes: al devolver una categoría entre 15, permite agregar fallos históricos por tipo y construir métricas de recurrencia o dashboards de causas más frecuentes.
- Documentación de postmortems asistida: el campo `root_cause` sirve como borrador inicial que el equipo revisa y amplía, acelerando la redacción de postmortems tras un incidente.
- Formación de equipos junior: en entornos de laboratorio o sandbox, el modelo actúa como tutor que explica la causa de fallos simulados en un clúster k3s, con la advertencia de verificar siempre las correcciones propuestas.
- Pre-filtro en pipelines de CI/CD de plataforma: antes de escalar un fallo de despliegue a un humano, el modelo clasifica el bundle y descarta causas triviales, reduciendo el ruido en el canal de incidencias.

## Benchmarks y rendimiento

| Build | Tamano | Exam v1 (150 casos) | Exam v2 hard held-out (57 casos) |
|---|---|---|---|
| Full precision (adapter) | 8,4 GB | 100% | 100% |
| Este GGUF, Q4_K_M | 2,7 GB | 98,7% | 96,5% |
| Qwen3.5-4B sin entrenar (referencia) | no disponible | 92,0% | 84,2% |

Verificación adicional en Apple Silicon con llama.cpp y Metal: 94,7% en el examen v2. La model card advierte que los casos límite pueden cambiar con distintas numericas de GPU/CPU, con una variación esperada de ±1-2 puntos según el hardware. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,7 GB de pesos en Q4_K_M más overhead de contexto; con 8192 tokens de contexto conviene reservar entre 4 y 5 GB.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM; una RTX 3060, RTX 4060 o superior es suficiente. En datacenter, A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más; también se ha verificado en Apple Silicon con Metal.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja` y `--chat-template-kwargs '{"enable_thinking":false}'`), Ollama (mediante `ollama create` con el `Modelfile` incluido). No se documenta soporte de vLLM ni TGI para este GGUF en la información disponible.
- Latencia y throughput: no disponibles de forma numérica; la model card solo indica que el modelo se ejecuta en un Mac con Apple Silicon y que el examen v2 se completó con un 94,7% de acierto en ese hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| k8s-rca Qwen3.5-4B GGUF Q4_K_M | 4,2 B | 8192 (config. documentada) | 96,5% exam v2 / 98,7% exam v1 | Apache 2.0 | GGUF en HF, Ollama, llama.cpp |
| Qwen3.5-4B sin entrenar | 4,2 B | no disponible | 84,2% exam v2 / 92,0% exam v1 | Apache 2.0 | safetensors en HF |
| k8s-rca Qwen3.5-4B full precision (adapter) | 4,2 B | no disponible | 100% exam v2 / 100% exam v1 | Apache 2.0 | safetensors en HF |

No se dispone de datos de otros modelos especializados en RCA de Kubernetes en la información proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Herramienta de triaje asistido: la model card indica explícitamente que las correcciones propuestas deben verificarse antes de aplicarse; no debe usarse para remediación autónoma.
- Sesgo de dominio: entrenado exclusivamente con capturas de un clúster k3s de laboratorio de un solo nodo; su comportamiento en clústeres gestionados (EKS, GKE, AKS) o configuraciones multi-nodo no está validado.
- Solo inglés: la model card declara únicamente el idioma inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- Riesgo de alucinación: aunque la tarea es de extracción estructurada, el modelo puede generar causas raíz o correcciones plausibles pero incorrectas, especialmente en casos límite; la variación de ±1-2 puntos entre hardware sugiere sensibilidad a la numerica.
- Modo de pensamiento desactivado: la configuración recomendada vacía el bloque think; usarlo con pensamiento activo puede alterar el formato de salida JSON y los resultados de evaluación.
- Cobertura limitada a 15 categorías de fallo: los fallos fuera de ese conjunto pueden clasificarse erróneamente.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.5-4B y del dataset asociado antes de un despliegue en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Sandeshparjanya/k8s-rca-qwen3.5-4b-GGUF
- Modelo base (fine-tuning): https://huggingface.co/Sandeshparjanya/k8s-rca-qwen3.5-4b
- Dataset: https://huggingface.co/datasets/Sandeshparjanya/k8s-pod-failure-rca
- Código (laboratorio, pipeline de datos, exámenes, evaluación, CLI): https://github.com/sandeshparjanya/adaption-k8s-rca
