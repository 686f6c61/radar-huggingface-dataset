# Sandeshparjanya/k8s-rca-qwen3.5-4b-GGUF

## Resumen

k8s-rca Qwen3.5-4B (GGUF, Q4_K_M) es una compilación cuantizada y fusionada del modelo Sandeshparjanya/k8s-rca-qwen3.5-4b, un ajuste fino mediante LoRA sobre Qwen3.5-4B orientado a diagnóstico de causa raíz (root cause analysis, RCA) en fallos de pods de Kubernetes. Lo desarrolla Sandesh Parjanya en el marco de la Adaption "Adaptive Intelligence Challenge", y su propósito es transformar un paquete de fallo de pod (estado del pod, eventos y logs) en una salida JSON estructurada con tres campos: `category`, `root_cause` y `fix`, cubriendo 15 categorías de fallo.

El modelo parte de una base de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) y se distribuye en formato GGUF con cuantización Q4_K_M, ocupando 2,7 GB en el repositorio. Esta compilación cuantizada conserva prácticamente todo el rendimiento del adaptador en precisión completa: 98,7% en el examen v1 (150 casos) y 96,5% en el examen v2 de retención difícil (57 casos), frente al 100% en ambos del adaptador completo.

Su relevancia práctica reside en que empaqueta una tarea de SRE muy concreta en un artefacto ligero, ejecutable con Ollama o llama.cpp, con licencia Apache 2.0 y una plantilla de chat que desactiva el modo de razonamiento de Qwen3.5 para obtener respuestas deterministas a temperatura 0. Está pensado como herramienta de triaje asistido, no como sustituto de la verificación humana de las correcciones propuestas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B), ajuste fino LoRA fusionado y cuantizado |
| Parámetros totales | 4.205.751.296 (aproximadamente 4,2 mil millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens en la configuración de llama.cpp documentada; contexto nativo de Qwen3.5-4B no disponible |
| Tipos de cuantización | Q4_K_M (GGUF) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo k8s-rca-4b-v2-Q4_K_M.gguf) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA sobre Qwen3.5-4B, una arquitectura transformer de aproximadamente 4,2 mil millones de parámetros. El adaptador se fusiona con los pesos base y el resultado se cuantiza a Q4_K_M en formato GGUF. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO; únicamente indica que el ajuste se realizó con LoRA bajo la herramienta Adaption AutoScientist.

La tarea de entrenamiento es la lectura de un paquete de fallo de pod de Kubernetes (estado, eventos y logs) y la emisión de un JSON con categoría, causa raíz y corrección, sobre 15 categorías de fallo. El dataset asociado es Sandeshparjanya/k8s-pod-failure-rca. Los exámenes de evaluación son capturas reales de un clúster k3s de laboratorio de un solo nodo, nunca usadas en entrenamiento, lo que aporta una validación de retención fuera de distribución. La plantilla de chat desactiva el bloque de razonamiento de Qwen3.5 (etiquetas think vacías) y fija temperatura 0 para igualar las condiciones de evaluación.

## Capacidades

- Generación de texto especializada en diagnóstico de causa raíz de fallos de pods de Kubernetes.
- Salida estructurada en JSON con los campos `category`, `root_cause` y `fix`.
- Clasificación sobre 15 categorías de fallo de pods.
- Interpretación conjunta de estado del pod, eventos y logs como entrada.
- Modo conversacional (tag conversational) con plantilla de chat compatible con llama.cpp y Ollama.
- Desactivación del modo de razonamiento de Qwen3.5 mediante plantilla de chat para respuestas deterministas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Capacidades especiales (visión, audio): no disponibles.

## Casos de uso

- Triaje automatizado de incidentes en clústeres Kubernetes: el modelo recibe el paquete de fallo de un pod (estado, eventos y logs) y devuelve la categoría de fallo, la causa raíz probable y una corrección sugerida, reduciendo el tiempo inicial de diagnóstico de un ingeniero de guardia.
- Integración en pipelines de alertas: al dispararse una alerta de pod en CrashLoopBackOff, un webhook puede invocar el modelo vía llama.cpp y adjuntar el JSON de RCA al ticket de incidente antes de que intervenga el equipo humano.
- Asistente en herramientas de chatops: desplegado con Ollama en el propio clúster o en una estación de trabajo, permite a los SREs consultar diagnósticos de fallos concretos en lenguaje natural con respuestas estructuradas y deterministas (temperatura 0).
- Enriquecimiento de postmortems: el JSON de categoría y causa raíz sirve como borrador inicial para documentar incidentes recurrentes y detectar patrones entre los 15 tipos de fallo cubiertos.
- Formación y simulación de SREs: con las capturas de laboratorio del dataset k8s-pod-failure-rca, el modelo puede usarse como referencia para comparar diagnósticos humanos frente a la salida del modelo en ejercicios de entrenamiento.
- Automatización de guardias en entornos de laboratorio o preproducción: al ser un GGUF de 2,7 GB, puede ejecutarse en hardware modesto junto al clúster k3s para triaje continuo sin depender de APIs externas.
- Filtrado previo en sistemas de auto-remediación: la corrección sugerida puede alimentar un paso de validación automática antes de aplicar cambios, dado que la model card advierte explícitamente que es solo triaje asistido y que las correcciones deben verificarse.

## Benchmarks y rendimiento

| Build | Tamaño | Examen v1 (150 casos) | Examen v2, retención difícil (57 casos) |
|---|---|---|---|
| Precisión completa (adaptador) | 8,4 GB | 100% | 100% |
| Este GGUF, Q4_K_M | 2,7 GB | 98,7% | 96,5% |
| Qwen3.5-4B sin entrenar (referencia) | No disponible | 92,0% | 84,2% |

Los exámenes son capturas reales de un clúster k3s de laboratorio de un solo nodo, nunca usadas en entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB para el archivo Q4_K_M de 2,7 GB, más overhead de contexto (8192 tokens configurados en el ejemplo de llama.cpp).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM; el tamaño reducido permite ejecución en CPU sin GPU dedicada.
- Cabe en GPU consumer: sí, en tarjetas con al menos 4 GB de VRAM (por ejemplo, gama RTX xx50/xx60 y superiores).
- Opciones de despliegue: Ollama (mediante Modelfile incluido) y llama.cpp (llama-server con `--jinja --chat-template-kwargs '{"enable_thinking":false}' -c 8192`). Otros motores (vLLM, TGI) no están documentados para este artefacto.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en RCA de Kubernetes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| k8s-rca Qwen3.5-4B Q4_K_M (este) | 4,2 mil millones | 8192 tokens (config. documentada) | 98,7% examen v1; 96,5% examen v2 | Apache 2.0 | GGUF en Hugging Face |
| k8s-rca Qwen3.5-4B adaptador completo | 4,2 mil millones | No disponible | 100% en ambos exámenes | Apache 2.0 | Safetensors, 8,4 GB |
| Qwen3.5-4B sin entrenar | 4,2 mil millones | No disponible | 92,0% examen v1; 84,2% examen v2 | No disponible | Modelo base |

No se dispone de datos de otros modelos especializados en RCA de Kubernetes en la información proporcionada.

## Limitaciones y advertencias

- Herramienta de triaje asistido: la model card advierte explícitamente que las correcciones sugeridas deben verificarse antes de aplicarse; no debe usarse para auto-remediación sin validación.
- Dominio muy restringido: cubre 15 categorías de fallo de pods de Kubernetes; fuera de ese ámbito su utilidad no está evaluada.
- Evaluación limitada a un clúster k3s de laboratorio de un solo nodo: el rendimiento en clústeres de producción multinodo no está validado.
- Idioma: solo inglés, según el campo `language` del repositorio.
- Riesgo de alucinación: no se documentan medidas específicas de mitigación más allá de la temperatura 0 y la desactivación del modo de razonamiento.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La cuantización Q4_K_M introduce una pérdida medible frente al adaptador completo (98,7% frente a 100% en el examen v1; 96,5% frente a 100% en el v2).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se desconoce si la licencia del modelo base Qwen3.5-4B impone condiciones adicionales; verificar antes de desplegar en producción.
- El repositorio registra 0 likes y 203 descargas, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sandeshparjanya/k8s-rca-qwen3.5-4b-GGUF
- Modelo base (adaptador): https://huggingface.co/Sandeshparjanya/k8s-rca-qwen3.5-4b
- Dataset: https://huggingface.co/datasets/Sandeshparjanya/k8s-pod-failure-rca
- Repositorio de código (laboratorio, pipeline de datos, exámenes, evaluación, CLI): https://github.com/sandeshparjanya/adaption-k8s-rca
