# olli3sftwrkzz/Qwen4-Decide-35B

## Resumen

Qwen4-Decide-35B es un adaptador LoRA sobre el modelo base Qwen/Qwen4-35B-A3B (una arquitectura MoE de 35B parámetros totales y 3B activos) desarrollado por el usuario olli3sftwrkzz. El modelo está especializado en la resolución de decisiones tipadas: dado un estado de aplicación, devuelve una distribución de probabilidad calibrada sobre todas las opciones permitidas para cinco preguntas predefinidas por caso. La innovación principal es que no genera tokens: en un único forward pass, veinte cabezas lineales de lectura convierten el vector oculto de cada pregunta en una distribución, eliminando los fallos de parseo y garantizando que cada caso produzca las cinco respuestas por construcción.

El adaptador se entrena sobre el split de entrenamiento del benchmark LocalLLaMA/typed-decisions y alcanza una precisión de 0,8165 en el split de test, superando todas las entradas zero-shot publicadas (0,791) y quedando por debajo de la mejor entrada ajustada sobre el mismo split (0,8305). Con 109 ms por caso en batch 16 sobre una RTX PRO 6000, ofrece una relación precisión-latencia cinco veces mejor que el mismo modelo base con generación de tokens. El modelo cubre cuatro flujos de trabajo: observabilidad de trazas de agentes, atención al cliente, procesamiento de facturas e incidentes de seguridad.

La relevancia actual radica en su enfoque de inferencia estructurada sin generación autoregresiva, que lo hace adecuado para sistemas de decisión en producción donde la latencia y la consistencia del formato son críticas. El adaptador se distribuye con licencia Apache 2.0 y un tamaño de repositorio de 0,1 GB, aunque requiere cargar el checkpoint base de 113,6 GB para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) sobre transformer, con adaptador LoRA y veinte cabezas lineales de lectura |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B); adaptador LoRA con r=64, alpha=128 |
| Parametros activos | 3B (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors), bank.pt, adapter_config.json, groups.json, calibration.json, decision_bank.py |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura MoE de 35B parámetros totales y 3B activos. Sobre él se aplica un adaptador LoRA (r=64, alpha=128) en las proyecciones q/k/v/o, junto con veinte cabezas lineales de lectura que transforman un vector oculto de dimensión 2048 en una distribución de 8 opciones por pregunta. El adaptador y las cabezas se entrenan conjuntamente con una función de pérdida que combina KL(gold ‖ softmax(head)) + 0,5 · CE(argmax), durante 429 pasos, 3 épocas, batch 4 con acumulación de gradiente 2, learning rate 1e-4 para el adaptador y 1e-3 para las cabezas, en bf16 y sin dropout en el adaptador. El checkpoint base de 113,6 GB se carga con la tabla n-gram de 20,5B parámetros en RAM del host, ocupando aproximadamente 71 GB de una tarjeta de 96 GB.

La innovación técnica principal es la eliminación de la generación autoregresiva: el modelo no escribe JSON ni texto; en un solo forward pass, el vector oculto en el token marcador de cada pregunta se proyecta directamente a una distribución de probabilidad sobre las opciones permitidas. Esto elimina los fallos de parseo y garantiza que las cinco preguntas de cada caso se respondan por construcción. El punto de operación servido minimiza KL y Brier en el split de desarrollo, aplicando una temperatura calibrada por pregunta; existe una temperatura óptima para ECE pero aplana las distribuciones hasta hacerlas inútiles (KL 0,41), por lo que se reporta su coste en ECE en lugar de ocultarlo.

## Capacidades

- Toma de decisiones tipadas: devuelve una distribución de probabilidad calibrada sobre todas las opciones permitidas para cinco preguntas por caso.
- Cuatro flujos de trabajo predefinidos: agent_trace_observability (action, needs_review, outcome, risk, urgency), customer_service (action, category, churn_risk, needs_human, urgency), invoice_processing (discrepancy_severity, disposition, duplicate, matches_order, urgency) y security_incidents (credential_compromise, disposition, severity, true_positive, urgency).
- Inferencia en un solo forward pass sin generación de tokens: no hay riesgo de fallos de parseo ni de formato.
- Calibración de probabilidades: incluye temperaturas ajustadas por pregunta en el split de desarrollo y la opción de usar la cabeza sin temperar (calibrated=False).
- Extensibilidad a nuevos flujos de trabajo: requiere expresar las preguntas en el mismo esquema y unos cientos de casos etiquetados; las veinte cabezas están vinculadas a estas claves.
- Procesamiento por lotes: 109 ms por caso en batch 16 y 267 ms para un caso individual en una RTX PRO 6000.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido convencional; su función es la clasificación probabilística estructurada.
- Capacidades multimodales del modelo base no aprovechadas: el modelo base es multimodal y su torre de visión se carga, pero no se entrenó con datos visuales.

## Casos de uso

- Clasificación de urgencia en atención al cliente: el modelo recibe el estado de la conversación y devuelve una distribución calibrada sobre urgencia (low, medium, high, critical) y riesgo de churn, permitiendo priorizar tickets con una latencia de 109 ms por caso en batch.
- Enrutamiento de acciones en atención al cliente: dado el estado de la aplicación, el modelo predice la acción recomendada (action) y si requiere intervención humana (needs_human), integrándose en un sistema de ticketing para asignar recursos automáticamente.
- Detección de anomalías en facturas: el modelo evalúa si una factura es duplicada (duplicate), si coincide con el pedido (matches_order) y la severidad de la discrepancia (discrepancy_severity), devolviendo probabilidades calibradas que permiten umbrales de revisión manual.
- Triaje de incidentes de seguridad: clasifica si hay compromiso de credenciales (credential_compromise), la severidad (severity) y si es un verdadero positivo (true_positive), con distribución de probabilidad que facilita la priorización de alertas en un SOC.
- Observabilidad de trazas de agentes: analiza el estado de una traza de agente y predice el resultado (outcome), el riesgo (risk) y la urgencia (urgency), útil para sistemas de monitorización de agentes autónomos en producción.
- Decisión con umbrales de confianza: al devolver distribuciones calibradas en lugar de etiquetas duras, el modelo permite establecer umbrales de confianza para derivar casos ambiguos a revisión humana, reduciendo falsos positivos en pipelines automatizados.
- Evaluación de riesgo en procesos de negocio: la capacidad de calibrar probabilidades por pregunta permite usar el modelo en sistemas de scoring donde se requiere una medida de incertidumbre, no solo una predicción puntual.

## Benchmarks y rendimiento

Resultados en el split de test oficial del benchmark LocalLLaMA/typed-decisions (1.140 casos de entrenamiento, 60 de desarrollo, 400 de test; 4 flujos × 5 preguntas = 2.000 decisiones):

| Sistema | Accuracy | KL(gold‖pred) | Brier | ECE | ms/caso |
|---|---|---|---|---|---|
| Checkpoint base, generación zero-shot | 0,2967 | 0,4057 | 0,2055 | 0,0033 | 1079 |
| LoRA generación | 0,7810 | 0,2313 | 0,0689 | 0,0854 | 890 |
| Sonda lineal con backbone congelado | 0,7080 | 0,2375 | 0,0988 | 0,0785 | 110 |
| Este adaptador, raw | 0,8165 | 0,1013 | 0,0537 | 0,1076 | 109 |
| Este adaptador, + temperatura | 0,8165 | 0,0912 | 0,0485 | 0,1270 | 109 |

Barras publicadas en el mismo split: 0,791 mejor checkpoint zero-shot, 0,8305 mejor checkpoint ajustado sobre su propio split de entrenamiento, 0,749 Liquid d3, 0,700 JEV-35B.

Precisión por flujo de trabajo en test: customer_service 0,856, invoice_processing 0,846, security_incidents 0,792, agent_trace_observability 0,772.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint base de 113,6 GB se carga con la tabla n-gram de 20,5B parámetros en RAM del host, ocupando aproximadamente 71 GB de una tarjeta de 96 GB. El adaptador LoRA y las cabezas añaden un tamaño de repositorio de 0,1 GB.
- GPU recomendadas: RTX PRO 6000 (96 GB) para el punto de operación medido; cualquier GPU con al menos 71 GB de VRAM disponible para el checkpoint base en bfloat16.
- No cabe en GPU de consumo convencionales (RTX 4090 con 24 GB, RTX 3090 con 24 GB) sin cuantización del modelo base, para la cual no se proporcionan datos.
- Opciones de despliegue: la model card proporciona un ejemplo de uso con transformers, peft y el módulo decision_bank.py; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 109 ms por caso en batch 16 y 267 ms para un caso individual en una RTX PRO 6000. La tabla n-gram se lee desde memoria del host por PCIe, lo que es adecuado para una sola GPU pero no para un diseño de servicio escalado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy en typed-decisions | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-Decide-35B (este adaptador) | 35B totales, 3B activos | no disponible | 0,8165 | Apache 2.0 | Hugging Face |
| Mejor checkpoint zero-shot publicado | no disponible | no disponible | 0,791 | no disponible | no disponible |
| Mejor checkpoint ajustado en su propio split | no disponible | no disponible | 0,8305 | no disponible | no disponible |
| Liquid d3 | no disponible | no disponible | 0,749 | no disponible | no disponible |
| JEV-35B | no disponible | no disponible | 0,700 | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado sobre el split de entrenamiento del benchmark: la precisión de 0,8165 supera todas las entradas zero-shot publicadas pero queda por debajo de la mejor entrada ajustada sobre el mismo split (0,8305), lo que indica un posible sobreajuste al conjunto de evaluación.
- No es el Artificial Analysis Decision Index v2.1: esa evaluación se ejecuta de forma privada y no puede reproducirse localmente; este es el split abierto de Typed Decisions.
- El split de desarrollo tiene solo 60 casos: las temperaturas ajustadas conllevan ruido real y la calibración puede no generalizar bien.
- Solo texto en la práctica: el modelo base es multimodal y su torre de visión se carga, pero no existe datos visuales de decisión en el benchmark, por lo que no se entrenó nada visual.
- Se probaron nueve sistemas y cuatro perdieron: profundidades de sonda apiladas, una lectura en la capa 29, un ensemble de dos semillas (+0,001 por 2× cómputo) y una cascada de generador rindieron peor y no se distribuyen.
- Latencia en una sola tarjeta: la tabla n-gram se lee desde memoria del host por PCIe, lo que es adecuado para una GPU pero no para un diseño de servicio escalado.
- Las veinte cabezas están vinculadas a las claves de los cuatro flujos de trabajo predefinidos; un nuevo flujo requiere reentrenamiento con datos etiquetados.
- Riesgo de alucinación: no aplica en el sentido convencional, ya que el modelo no genera texto libre, pero las distribuciones de probabilidad pueden estar mal calibradas en dominios fuera de los flujos entrenados.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener sus propias condiciones que deben verificarse.

## Enlaces

- Hugging Face: https://huggingface.co/olli3sftwrkzz/Qwen4-Decide-35B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
