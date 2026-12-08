# olli3sftwrkzz/juxy-decide-35b

## Resumen

Juxy-Decide-35B es un adaptador LoRA sobre el modelo base Qwen/Qwen4-35B-A3B, desarrollado por el usuario olli3sftwrkzz, orientado a la toma de decisiones tipada con probabilidades calibradas. En lugar de generar texto libre, el modelo recibe un estado de aplicacion y devuelve, en una sola pasada forward, una distribucion de probabilidad sobre todas las opciones permitidas para cinco preguntas predefinidas por caso. La innovacion clave es que no genera tokens: veinte cabezas lineales de lectura (readout heads) transforman un vector oculto por pregunta en una distribucion, eliminando cualquier fallo de parseo y garantizando las cinco respuestas por construccion.

El adaptador se entrena sobre el checkpoint Qwen4-35B-A3B, un modelo MoE con 35B parametros totales y 20.5B activos, y logra 0.8165 de accuracy en el split de test de LocalLLaMA/typed-decisions, superando el mejor checkpoint zero-shot publicado (0.791) y quedando por debajo del mejor ajustado sobre el mismo split (0.8305). La latencia es de 109 ms por caso en batch 16 y 267 ms para un caso unico en una RTX PRO 6000.

Es relevante porque propone un patron alternativo a la generacion estructurada: en lugar de pedir JSON al modelo y validarlo, se acopla un banco de cabezas de clasificacion calibrada al backbone. El resultado es determinista en formato, rapido y medible con metricas de calibracion (KL, Brier, ECE), lo que lo hace atractivo para pipelines de decision automatizada donde el parseo fallido es inaceptable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (Qwen4-35B-A3B) con veinte cabezas lineales de lectura |
| Parametros totales | 35B (modelo base); adaptador LoRA r=64, alpha=128 sobre proyecciones q/k/v/o |
| Parametros activos | 20.5B (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16; adaptador en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, bank.pt, adapter_config.json) |

## Arquitectura y entrenamiento

El modelo combina un backbone Qwen4-35B-A3B de tipo mixture-of-experts con un adaptador LoRA de rango 64 y alpha 128 aplicado a las proyecciones q/k/v/o. Sobre el backbone se anaden veinte cabezas lineales de lectura (`weight[20,2048,8]`, `bias[20,8]`, `log_t[20]`) que mapean un vector oculto de 2048 dimensiones a una distribucion sobre un maximo de 8 opciones por pregunta. Cada cabeza esta ligada a una clave `"workflow|question"` mediante `groups.json`. El modelo no genera tokens: se toma el estado oculto final en el token marcador de respuesta y se pasa por la cabeza correspondiente.

El entrenamiento se realizo de forma conjunta sobre adaptador y cabezas con la perdida `KL(gold ‖ softmax(head)) + 0.5 · CE(argmax)`, durante 429 pasos, 3 epocas, batch 4 con acumulacion de gradiente 2, learning rate 1e-4 para el adaptador y 1e-3 para las cabezas, en bf16 y sin dropout en el adaptador. El dataset es LocalLLaMA/typed-decisions (1.140 casos de entrenamiento, 60 de dev, 400 de test; 4 workflows × 5 preguntas = 2.000 decisiones). El checkpoint de 113,6 GB se carga manteniendo la tabla n-gram de 20.5B parametros en RAM del host y el resto (~71 GB) en una unica GPU de 96 GB. La temperatura de calibracion servida es T=1.40, ajustada sobre el split de dev (60 casos, todos de `security_incidents`) y aplicada uniformemente.

## Capacidades

- Clasificacion de decisiones tipadas: devuelve una distribucion de probabilidad calibrada sobre opciones predefinidas para cinco preguntas por caso.
- Cuatro workflows soportados: `agent_trace_observability`, `customer_service`, `invoice_processing` y `security_incidents`, cada uno con cinco preguntas especificas (accion, urgencia, severidad, riesgo, etc.).
- Inferencia en una sola pasada forward sin generacion de tokens, lo que elimina fallos de parseo.
- Calibracion de probabilidades con temperatura global (T=1.40) y metricas KL, Brier y ECE reportadas.
- Capacidad de extender a nuevos workflows expresando las preguntas en el mismo esquema y anotando unos cientos de casos etiquetados.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo responde una unica decision por pregunta).
- Capacidades multilingues: no disponible.
- Capacidades especiales: modo thinking no disponible; vision no entrenada (la torre visual del base esta cargada pero no se entreno con datos de imagen).

## Casos de uso

- Triaje de incidencias de seguridad: dado el estado de un incidente, el modelo devuelve en una pasada la probabilidad de compromiso de credenciales, severidad, disposicion y urgencia, permitiendo priorizar alertas con umbrales calibrados en lugar de reglas heurísticas.
- Enrutamiento de tickets de atencion al cliente: clasifica categoria, urgencia, riesgo de churn y necesidad de intervencion humana, con distribuciones que permiten escalar solo cuando la confianza supera un umbral.
- Procesamiento de facturas: evalua si la factura coincide con el pedido, detecta duplicados, asigna severidad de discrepancia y disposicion, integrable en un pipeline de cuentas a pagar con validacion determinista de formato.
- Observabilidad de agentes: analiza trazas de agente para decidir accion, resultado, riesgo y necesidad de revision, util en sistemas de monitorizacion que necesitan decisiones rapidas y auditables.
- Moderacion y revision automatizada: al devolver distribuciones calibradas, permite fijar umbrales de confianza y derivar a revision humana los casos con alta entropia, reduciendo falsos positivos.
- Investigacion en calibracion: sirve como referencia reproducible para estudiar tecnicas de readout calibrado frente a generacion estructurada, con metricas KL, Brier y ECE documentadas.
- Despliegue de baja latencia: con 109 ms por caso en batch 16, es adecuado para servicios que procesan lotes de decisiones en tiempo casi real sobre una unica GPU.

## Benchmarks y rendimiento

Split de test oficial de LocalLLaMA/typed-decisions (400 casos, 2.000 decisiones):

| Sistema | Accuracy | KL(gold‖pred) | Brier | ECE | ms/caso |
|---|---|---|---|---|---|
| Base zero-shot generacion | 0.2967 | 0.4057 | 0.2055 | 0.0033 | 1079 |
| LoRA generacion | 0.7810 | 0.2313 | 0.0689 | 0.0854 | 890 |
| Sonda lineal sobre backbone congelado | 0.7080 | 0.2375 | 0.0988 | 0.0785 | 110 |
| Este adaptador, raw | 0.8165 | 0.1013 | 0.0537 | 0.1076 | 109 |
| Este adaptador, + temperatura | 0.8165 | 0.0779 | 0.0404 | 0.1845 | 109 |

Barras publicadas en el mismo split: 0.791 mejor checkpoint zero-shot, 0.8305 mejor checkpoint ajustado sobre su propio train split, 0.749 Liquid d3, 0.700 JEV-35B.

Accuracy por workflow en test: customer_service 0.856, invoice_processing 0.846, security_incidents 0.792, agent_trace_observability 0.772.

## Requisitos de hardware

- VRAM estimada: ~71 GB para el backbone en bf16 en una unica GPU; la tabla n-gram de 20.5B parametros se mantiene en RAM del host (checkpoint total de 113,6 GB).
- GPU recomendadas: RTX PRO 6000 (96 GB) para el punto de operacion medido; A100 80 GB o H100 80 GB quedan justos por la tabla n-gram en host y requieren verificacion.
- Cabe en GPU consumer: no, el backbone en bf16 supera la VRAM de cualquier GPU consumer actual.
- Opciones de despliegue: el ejemplo de uso emplea transformers + peft + el modulo `decision_bank.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 267 ms por caso unico y 109 ms por caso en batch 16 en una RTX PRO 6000. La lectura de la tabla n-gram por PCIe limita el despliegue a una sola GPU, no a serving escalado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy (typed-decisions) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Juxy-Decide-35B | 35B (20.5B activos) | no disponible | 0.8165 | apache-2.0 | Hugging Face |
| Base Qwen4-35B-A3B zero-shot | 35B (20.5B activos) | no disponible | 0.2967 | no disponible | Hugging Face |
| Mejor checkpoint ajustado en el split | no disponible | no disponible | 0.8305 | no disponible | no disponible |
| Liquid d3 | no disponible | no disponible | 0.749 | no disponible | no disponible |
| JEV-35B | no disponible | no disponible | 0.700 | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado sobre el split de entrenamiento del benchmark: 0.8165 supera todas las entradas zero-shot publicadas pero queda por debajo del 0.8305 del mejor ajustado sobre el mismo split.
- No es el Artificial Analysis Decision Index v2.1: esa evaluacion se ejecuta de forma privada y no es reproducible localmente; los resultados corresponden al split abierto Typed Decisions.
- El split de dev tiene solo 60 casos y pertenece a un unico workflow (`security_incidents`), por lo que la temperatura es un unico escalar ajustado ahi y aplicado uniformemente, no veinte ajustes por pregunta. La eleccion de epoca tambien se monitorizo en ese unico workflow.
- En la practica es solo texto: el base es multimodal y su torre visual esta cargada, pero no existe dato de decision con imagen en el benchmark, por lo que no se entreno nada visual.
- Las cabezas estan ligadas a claves concretas: un nuevo workflow requiere expresar sus preguntas en el mismo esquema y anadir unos cientos de casos etiquetados.
- La latencia medida es en una sola tarjeta con la tabla n-gram leida por PCIe desde RAM del host; no apto para serving escalado en multiples GPUs.
- ECE sube a 0.185 con temperatura aplicada; si se prioriza ECE sobre calidad de distribucion, usar `calibrated=False`.
- Riesgo de alucinacion: no aplica en el sentido generativo (no produce texto libre), pero las distribuciones pueden estar mal calibradas fuera de los cuatro workflows entrenados.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: apache-2.0, permite uso comercial; verificar la licencia del modelo base Qwen4-35B-A3B.

## Enlaces

- Hugging Face: https://huggingface.co/olli3sftwrkzz/juxy-decide-35b
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
