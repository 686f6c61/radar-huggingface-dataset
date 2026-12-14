# Thox-ai/ThoxMini-Phi4Mini

## Resumen

ThoxMini-Phi4Mini (publicado internamente como ThoxPhi-3.8B) es un ajuste fino por LoRA fusionado sobre microsoft/Phi-4-mini-instruct, desarrollado por Thox-ai (THOX.ai). El modelo se posiciona como el asistente insignia de la linea ThoxMini y como la carga util del host para ThoxKey / ThoxBeam, con el objetivo declarado de responder preguntas sobre productos y empresa de THOX a partir de hechos canonicos, rechazar lo no publicado y detenerse en lugar de fabricar respuestas.

Tecnicamente es un transformer denso de aproximadamente 3.800 millones de parametros (heredado de Phi-4-mini), ajustado con un adaptador LoRA de rango 32 sobre el corpus de factibilidad "THOX Wave B" y fusionado en bf16. Se distribuye en pesos completos safetensors, ademas de cuantizaciones GGUF Q4_K_M y Q8_0, y un Modelfile para Ollama, lo que facilita su despliegue local en entornos de borde.

Su relevancia actual reside en dos aspectos: por un lado, es un ejemplo de ajuste fino de un modelo pequeno y eficiente de Microsoft orientado a un dominio vertical concreto (grounding factual y rechazo controlado); por otro, la model card documenta de forma inusualmente transparente el estado de evaluacion ("BASELINE ESTABLISHED — NOT PROMOTED"), con resultados parciales de sus pruebas internas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Phi-4-mini-instruct, familia phi3) |
| Parametros totales | 3.8B (segun model card) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | bf16 (pesos fusionados), GGUF Q4_K_M, GGUF Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (dos shards), GGUF, Modelfile para Ollama |

## Arquitectura y entrenamiento

El modelo parte de microsoft/Phi-4-mini-instruct, un transformer denso de la familia phi3 con aproximadamente 3.800 millones de parametros. Sobre esa base, THOX entreno un adaptador LoRA de rango 32 sobre el dataset Thox-ai/thox-factory-sft-v5 (corpus de factibilidad "THOX Wave B") y posteriormente fusiono el adaptador con los pesos base en bf16, generando el build de pesos completos que se distribuye en este repositorio. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron etapas de RLHF o DPO.

La innovacion principal no es arquitectonica sino de proceso: el ajuste esta orientado a "grounding" factual sobre un dominio concreto (productos y empresa THOX), con el objetivo explicito de que el modelo decline responder cuando el hecho no esta publicado y se detenga en lugar de divagar. La model card indica que la configuracion desplegada combina el adaptador fusionado con un system prompt de hechos de dispositivo ("grounded device-facts system prompt"), y que el modelo nunca se despliega "desnudo". El repositorio fuente del build fusionado (ThoxPhi-3.8B-Merged) se conserva como registro de construccion.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a asistencia.
- Respuesta a preguntas factuales sobre productos y empresa THOX a partir de hechos canonicos.
- Rechazo controlado: declina responder cuando la informacion no ha sido publicada por THOX.
- Enrutamiento de herramientas (tool routing): la model card menciona que el modelo gano la evaluacion interna "thinking-off retest" en completacion de tareas y enrutamiento de herramientas.
- Modo de razonamiento desactivable ("thinking-off"), evaluado explicitamente en la retest del 2026-10-28.
- Despliegue local-first: compatible con Ollama mediante Modelfile incluido, y con text-generation-inference / endpoints compatibles segun los tags.
- Capacidades multilingues: limitadas al ingles segun el campo `language` de la model card.
- No se documentan capacidades de vision, audio ni tool calling estructurado mas alla del enrutamiento mencionado.

## Casos de uso

- Asistencia de producto en dominio cerrado: el modelo responde preguntas sobre especificaciones y funciones de los dispositivos ThoxMini y ThoxKey usando hechos canonicos inyectados via system prompt, y declina cuando el dato no esta publicado, lo que reduce el riesgo de respuestas inventadas en atencion al cliente.
- Despliegue en borde y entornos con recursos limitados: con 3.8B parametros y una cuantizacion Q4_K_M de aproximadamente 2.5 GB, cabe en equipos consumer y en dispositivos con poca memoria, lo que lo hace adecuado para asistentes locales sin conexion.
- Servicio mesh para clientes ligeros: en la arquitectura ThoxKey / ThoxBeam, el host ejecuta este modelo y sirve las respuestas a clientes que no ejecutan modelo en dispositivo; es util para centralizar la inferencia y mantener coherencia de respuestas.
- Enrutamiento de herramientas en agentes: su evaluacion en tool routing lo hace apto como capa de seleccion de herramientas en flujos multi-paso donde el modelo decide que accion invocar antes de delegar en otro componente.
- Base para ajuste fino vertical adicional: al estar bajo licencia MIT y distribuirse en safetensors, sirve como punto de partida para equipos que quieran replicar el patron LoRA + fusion sobre su propio corpus factual.
- Prototipado rapido con Ollama: el Modelfile incluido permite levantar el modelo con `ollama run` en minutos, util para demos internas, pruebas de prompt engineering y validacion de la configuracion desplegada.
- Documentacion y soporte interno con rechazo de informacion no publicada: puede usarse como asistente interno que solo responde con hechos aprobados, reduciendo el riesgo de filtrar informacion no verificada.

## Benchmarks y rendimiento

Los unicos datos de evaluacion publicados en la informacion disponible son internos del autor y no comparables con benchmarks estandar:

| Evaluacion | Resultado | Notas |
|---|---|---|
| GATE49 (49 preguntas, development set) | 47/49 | Empata con el mejor de la flota; no supera |
| Flagship probe (6 prompts) | 3/6 | Por debajo del umbral de promocion (requiere 6/6) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card indica explicitamente que el modelo no ha sido promocionado a estado flagship por fallar la sonda de 6 prompts.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8 GB (3.8B parametros x 2 bytes, mas overhead de activaciones y KV cache).
- VRAM estimada en Q8_0: aproximadamente 4-5 GB.
- VRAM estimada en Q4_K_M: aproximadamente 2.5-3.5 GB, segun el tamano del fichero GGUF (2.49 GB).
- GPU recomendadas: A100 o H100 para despliegue en bf16 con throughput alto; RTX 4090, RTX 3090 o RTX 4080 para inferencia local en bf16 o Q8_0; GPUs consumer con 6-8 GB (RTX 3060, RTX 4060, Apple Silicon con memoria unificada) para Q4_K_M.
- Cabe en GPU consumer: si, en todas las cuantizaciones GGUF; en bf16 requiere al menos 8 GB de VRAM.
- Opciones de despliegue: Ollama (Modelfile incluido), llama.cpp (GGUF), vLLM y text-generation-inference (safetensors, tags `text-generation-inference` y `endpoints_compatible`), transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ThoxMini-Phi4Mini | 3.8B | No disponible | MIT | Ajuste fino LoRA fusionado sobre Phi-4-mini, orientado a dominio THOX, solo ingles |
| microsoft/Phi-4-mini-instruct | 3.8B | No disponible | MIT | Modelo base sin ajuste de dominio; capacidades generales y multilingues |
| Qwen2.5-3B-Instruct | 3.1B | 32K (segun especificaciones publicas del modelo) | Apache 2.0 | Alternativa de tamano similar con soporte multilingue amplio |
| Llama-3.2-3B-Instruct | 3.2B | 128K (segun especificaciones publicas del modelo) | Llama 3.2 Community License | Alternativa de tamano similar con contexto largo y licencia con restricciones |

La comparativa con Qwen2.5-3B y Llama-3.2-3B se basa en caracteristicas publicas generales de esos modelos; no se dispone de resultados de benchmarks comparativos directos en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de evaluacion no promocionado: la propia model card indica "BASELINE ESTABLISHED — NOT PROMOTED"; la sonda de 6 prompts solo pasa 3/6, por lo que el modelo no ha superado el criterio interno de promocion.
- Solo ingles: el campo `language` de la model card limita el soporte a ingles; no hay evidencia de capacidades multilingues.
- Riesgo de alucinacion: aunque el modelo esta disenado para declinar cuando no conoce un hecho, la model card reconoce fallos en la sonda flagship; no hay garantia de que el rechazo funcione en todos los casos.
- Dependencia del system prompt: la configuracion desplegada requiere el system prompt de hechos de dispositivo; usarlo "desnudo" (sin ese prompt) puede degradar la factualidad y aumentar la fabricacion.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al derivar de Phi-4-mini, hereda los sesgos del modelo base y del corpus de ajuste.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero el modelo base Phi-4-mini tambien es MIT, por lo que no hay conflicto de licencias conocido.
- Contexto: no se especifica la longitud de contexto en la informacion disponible; conviene verificar `config.json` antes de disenar flujos con ventanas largas.
- Datos de entrenamiento limitados: no se detalla el volumen ni la composicion del dataset thox-factory-sft-v5, lo que dificulta evaluar la cobertura y los sesgos del ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxMini-Phi4Mini
- Repositorio del build fusionado: https://huggingface.co/Thox-ai/ThoxPhi-3.8B-Merged
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Dataset de ajuste: https://huggingface.co/datasets/Thox-ai/thox-factory-sft-v5
