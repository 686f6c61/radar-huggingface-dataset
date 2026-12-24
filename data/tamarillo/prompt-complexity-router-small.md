# Tamarillo/prompt-complexity-router-small

## Resumen

`Tamarillo/prompt-complexity-router-small` es un clasificador de texto basado en ModernBERT (concretamente en el modelo multilingue `jhu-clsp/mmBERT-small`) disenado para enrutar prompts de LLM segun su complejidad. Lo publica el proyecto Tamarillo bajo licencia Apache-2.0 y resuelve un problema de costes en produccion: decidir en milisegundos si una consulta debe enviarse a un modelo barato (por ejemplo, `gpt-4o-mini`) o a uno de razonamiento avanzado (por ejemplo, `o3-mini`), en lugar de usar siempre el modelo mas caro.

El modelo tiene 140.642.691 parametros, un contexto de 2.048 tokens (con RoPE extendido a 8K) y soporte para 16 idiomas, entre ellos el espanol. Su valor practico esta en el coste de inferencia: la version cuantizada en ONNX (Gather-INT8) ocupa 255,9 MB y procesa 64 tokens en unos 27,3 ms en CPU, lo que permite ejecutarlo como paso previo en cualquier pipeline sin GPU dedicada. Es relevante ahora porque la practica de enrutamiento tipo RouteLLM se ha convertido en una tecnica estandar de optimizacion de costes en agentes y aplicaciones multi-modelo.

El repositorio incluye pesos en `safetensors` y `onnx`, y el autor proporciona integraciones directas con `transformers`, `onnxruntime`, `Transformers.js` y un drop-in de una linea para `lm-sys/RouteLLM`. El modelo clasifica prompts en tres niveles de complejidad (simple, medio y fuerte) y expone una puntuacion de probabilidad que se puede calibrar con umbrales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (mmBERT, encoder transformer bidireccional) |
| Parametros totales | 140.642.691 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (RoPE extendido a 8K segun el autor) |
| Tipos de cuantizacion | ONNX Gather-INT8 (`onnx/model_quantized.onnx`, 255,9 MB); pesos `safetensors` sin cuantizar en el repo |
| Idiomas soportados | en, zh, es, fr, de, ru, pl, ja, ko, pt, it, ar, tr, nl, th, hi |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, onnx |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-small`, un encoder transformer de la familia ModernBERT optimizado para multimodalidad linguistica y secuencias largas de hasta 8K tokens, adaptado aqui para clasificacion de secuencias (`AutoModelForSequenceClassification`). Se utiliza con una cabeza de clasificacion de tres clases que representa el nivel de complejidad del prompt y una puntuacion derivada de probabilidades (`S = p[0] + 0.5 * p[1]`, segun los ejemplos de la model card).

El autor documenta un entrenamiento por destilacion, segun las etiquetas del repositorio (`distillation`), sobre un dataset propio (`Tamarillo/prompt-routing-complexity-2026`). Ademas, el repositorio referencia conjuntos de datos de arena y comparativas entre modelos: `lmarena-ai/arena-human-preference-140k`, `lmarena-ai/arena-human-preference-55k`, `routellm/gpt4_judge_battles` y `withmartian/routerbench`, asi como datasets de matematicas (`qwedsacf/competition_math`), generacion de codigo (`google-research-datasets/mbpp`) y resumen de textos legales (`FiscalNote/billsum`). No se detallan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; el modelo es un clasificador, por lo que esos procesos no son directamente aplicables.

## Capacidades

- Clasificacion de prompts en tres niveles de complejidad (simple, medio, fuerte) con puntuacion de probabilidad y confianza.
- Enrutamiento de peticiones entre modelos de distintos costes (integracion con `lm-sys/RouteLLM` como `BERTRouter`).
- Soporte multilingue en 16 idiomas, con espanol incluido.
- Ejecucion en varios entornos: Python con `transformers`, `onnxruntime`, `Transformers.js` y WASM en navegador.
- Inferencia en CPU con baja latencia (27,3 ms a 64 tokens en la variante INT8).
- Integracion como paso de observabilidad y control de costes en agentes (`agent-observability`, `cost-optimization`).
- Distincion de tareas del prompt que implican razonamiento, codigo, matematicas o resumen, segun los datasets de entrenamiento referenciados.

## Casos de uso

- Enrutamiento de peticiones en produccion: anteponer el modelo a un gate de LLM para decidir si un prompt se envia a un modelo economico o a uno de razonamiento, reduciendo costes sin degradar la calidad en tareas simples.
- Control de costes en agentes multi-paso: clasificar cada subconsulta de un agente antes de llamar al LLM, reservando los modelos caros solo para pasos que lo requieran.
- Observabilidad y telemetria de prompts: registrar la distribucion de complejidad de las consultas para detectar cambios en el trafico y ajustar la politica de enrutamiento.
- Uso en navegador o edge: desplegar la version WASM/INT8 en el cliente para clasificar prompts antes de enviarlos a un backend y evitar peticiones innecesarias a modelos grandes.
- Modracion previa al enrutamiento: combinar la clasificacion de complejidad con reglas de coste y seguridad para decidir el modelo y aplicar guardarrailes.
- Optimizacion de pipelines de evaluacion: el modelo es el mismo que usa RouteLLM como parte de la familia de modelos, lo que facilita comparar politicas de enrutamiento en benchmarks como `routerbench`.
- Clasificacion de tareas tecnicas: identificar prompts que involucran codigo o matematicas (por ejemplo, en un asistente de desarrollo) para derivarlos a modelos especializados.
- Resumen y triaje de documentos largos: el contexto de 2.048 tokens permite clasificar la primera parte de correos, tickets o resumenes legales antes de decidir el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio menciona integracion con RouteLLM y un valor de calibracion (`win_rate >= 0.29`, aproximadamente el 50% del presupuesto de referencia en `calibration.json`), pero no se aportan tablas comparativas de MMLU, HumanEval, GSM8K ni metricas equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia en `safetensors` (FP32/BF16): en torno a 0,6 GB de pesos, sin necesidad de GPU; el modelo es pequeño y cabe holgadamente en cualquiera.
- Version ONNX Gather-INT8: 255,9 MB de disco y ejecucion en CPU.
- GPU recomendadas: no requiere GPU; en CPU se ha medido 27,3 ms a 64 tokens. En GPU podria desplegarse en cualquier tarjeta consumer (por ejemplo, RTX 30/40) o en A100/H100 si se integra en un pipeline conjunto con el LLM enrutado.
- Cabe en cualquier GPU consumer, y tambien en entornos sin GPU (CPU, edge, navegador con WASM).
- Opciones de despliegue: `transformers`, `onnxruntime`, `Transformers.js`, `text-embeddings-inference`, y enrutadores RouteLLM; el SDK `tamarillo-guardrails` ofrece un cliente con backend ONNX.
- Latencia: 27,3 ms a 64 tokens en CPU con `onnx/model_quantized.onnx`. No se indican cifras de throughput. Se recomienda no superar 2.048 tokens por secuencia, aunque el autor menciona 8K con RoPE.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/prompt-complexity-router-small | 140,6 M | 2.048 (8K RoPE) | Clasificador de complejidad para enrutamiento | Apache-2.0 | Hugging Face, ONNX, WASM |
| lm-sys/RouteLLM (routers) | Segun router (BERT, matrix factorization, etc.) | Segun router | Enrutamiento entre modelos fuerte/debil | MIT (repositorio RouteLLM) | GitHub y Hugging Face, integrable con este modelo |
| Modelos de clasificacion BERT-base multilingues | 100-180 M | 512 | Clasificacion generica de texto | Apache-2.0 / MIT variable | Hugging Face |

La comparativa directa con benchmarks no esta disponible en la informacion proporcionada. Frente a los clasificadores BERT-base genericos, este modelo se distingue por el contexto ampliado (2.048 tokens frente a 512), la integracion directa en RouteLLM y la disponibilidad de versiones ONNX/WASM para inferencia en CPU y navegador.

## Limitaciones y advertencias

- El modelo es un clasificador de complejidad, no un generador: no responde consultas ni razona sobre el contenido mas alla de clasificarlo.
- Puede heredar sesgos del modelo base `jhu-clsp/mmBERT-small` y de los datasets de arena y comparativas usados en el entrenamiento.
- Riesgo de alucinacion no aplica directamente en sentido generativo, pero si el riesgo de clasificacion errónea: prompts ambiguos o mixtos pueden asignarse a una clase incorrecta y provocar enrutamientos suboptimos o costes elevados.
- Las etiquetas de complejidad dependen de las definiciones y los datos de destino (dataset propietario y comparativas de modelos); pueden no transferirse a dominios muy especificos sin recalibrar umbrales.
- Aunque se declaran 16 idiomas, no se detalla la calidad por idioma; el espanol esta incluido en la lista, pero no hay evaluaciones publicadas.
- La longitud de contexto es de 2.048 tokens (8K con RoPE segun el autor); prompts mas largos se truncaran y perderan informacion.
- La model card no especifica condiciones adicionales al uso comercial aparte de la licencia Apache-2.0; se recomienda revisar los terminos del modelo base mmBERT-small y de los datasets empleados (algunos, como los de LMArena, tienen condiciones propias).
- El SDK propietario `tamarillo-guardrails` facilita el uso, pero es una dependencia adicional del proveedor; para produccion conviene validar la version y la reproducibilidad del pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/prompt-complexity-router-small
- Demo WASM en Spaces: https://huggingface.co/spaces/Tamarillo/prompt-complexity-router-demo
- Paquete PyPI: https://pypi.org/project/tamarillo-guardrails/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de entrenamiento: https://huggingface.co/datasets/Tamarillo/prompt-routing-complexity-2026
- Repositorio RouteLLM (integracion BERTRouter): https://github.com/lm-sys/RouteLLM
