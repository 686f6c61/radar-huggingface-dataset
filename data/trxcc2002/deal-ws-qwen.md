# trxcc2002/DEAL-WS-Qwen

## Resumen

DEAL-WS-Qwen es un ajuste fino del modelo base Qwen/Qwen3.5-9B desarrollado por el autor trxcc2002 (con apoyo del Shanghai Artificial Intelligence Laboratory) mediante el metodo Self-Rewarded Exploration (SRE). Se trata del ultimo checkpoint de un entrenamiento de despliegue en linea sobre el flujo de tareas DEAL-WS (Workspace Assistance), compuesto por 2.000 tareas en linea y 200 tareas de evaluacion reservadas. El modelo resuelve el problema del aprendizaje de agentes a partir de experiencia de despliegue con una unica senal de retroalimentacion externa por tarea, sin acceso a recompensas densas ni a etiquetas intermedias.

La arquitectura subyacente corresponde a Qwen3.5-9B, un transformer multimodal de tipo image-text-to-text con 9.653.104.368 parametros totales, contexto de 64K tokens y salida maxima de 8K. El ajuste se realiza con GRPO interno sobre rollouts autogenerados, anclados a una rubrica construida por el modelo inicial congelado, lo que permite mejorar la politica sin exponer la retroalimentacion externa durante la exploracion.

El modelo resulta relevante para investigadores en aprendizaje por refuerzo aplicado a agentes y para equipos que necesiten un asistente de espacio de trabajo (workspace assistance) capaz de operar con tool calling y razonamiento multi-paso en entornos de tareas reales. Su licencia Apache 2.0 y su empaquetado en safetensors facilitan la reproducibilidad y el despliegue en infraestructura propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen3.5-9B |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 64K tokens |
| Salida maxima | 8K tokens |
| Tipos de cuantizacion | no disponible (el repo publica safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (sharded, con index, tokenizer, chat template y configs de modelo/procesador) |
| Modelo base | Qwen/Qwen3.5-9B |
| Metodo de entrenamiento | Self-Rewarded Exploration (SRE) con GRPO interno |
| Dataset de despliegue | trxcc2002/DEAL-WS (2.000 tareas en linea / 200 reservadas) |
| Tamano del repo | 19,3 GB |
| Fecha de creacion | 2026-11-23 |
| Ultima actualizacion | 2026-11-30 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer multimodal que procesa entradas de imagen y texto y genera texto. Sobre esta base se aplica un proceso de aprendizaje por refuerzo en linea denominado Self-Rewarded Exploration (SRE). Durante el despliegue, el agente ejecuta un unico intento por tarea a traves del harness `nanobot` y recibe una retroalimentacion externa de resultado F_t = (u_t, c_t). SRE expande K = 7 rollouts adicionales en copias aisladas del snapshot inicial de la tarea y utiliza el modelo inicial congelado pi_theta_0 para construir una rubrica anclada a la retroalimentacion Q_t, que puntua los candidatos internos con hardgates deterministas de formato de entregable, sin exponer F_t al proceso de exploracion.

La actualizacion de parametros se realiza mediante GRPO interno sobre los rollouts autoevaluados, combinando un ancla de ground truth con 7 muestras self-rewarded. El entrenamiento es de una sola pasada sobre el flujo de 2.000 tareas, sin estado de optimizador en el paquete publicado. El checkpoint publicado corresponde al ultimo paso del despliegue en linea. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de RLHF o DPO mas alla del esquema SRE descrito.

## Capacidades

- Generacion de texto y razonamiento multi-paso orientado a tareas de espacio de trabajo.
- Procesamiento de entradas image-text-to-text (pipeline declarado en los tags del modelo).
- Tool calling y function calling, con esquemas de herramientas compatibles con la familia Qwen3.5 (flag `--model-family qwen35` en el harness de evaluacion).
- Operacion como agente en entornos con ejecucion de acciones y observacion de resultados.
- Aprendizaje continuo a partir de experiencia de despliegue con retroalimentacion unica (continual learning).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de espacio de trabajo automatizada: el modelo esta entrenado especificamente sobre el flujo DEAL-WS de tareas de workspace assistance, por lo que puede gestionar tareas operativas con entregables verificables y contexto de hasta 64K tokens.
- Agentes autonomos con tool calling: integrado en harnesses tipo `nanobot`, el modelo puede invocar herramientas, interpretar resultados y encadenar acciones multi-paso en flujos de trabajo reales.
- Investigacion en aprendizaje por refuerzo en linea: sirve como checkpoint de referencia para reproducir los experimentos de SRE descritos en el paper arXiv:2611.35765 y comparar con las variantes EvoSkill, CASCADE y REINFORCE++.
- Evaluacion de agentes en benchmarks de workspace: el modelo puede desplegarse con SGLang y evaluarse sobre las 200 tareas reservadas de DEAL-WS mediante el script `eval_deal_ws.py` del repositorio trxcc/SRE.
- Automatizacion de tareas con retroalimentacion escasa: adecuado en escenarios donde solo se dispone de una senal de exito/fracaso por intento, ya que el metodo SRE fue disenado para ese regimen.
- Prototipado de asistentes multimodales: al aceptar entradas de imagen y texto, puede emplearse en tareas que combinen capturas de pantalla o documentos escaneados con instrucciones textuales.
- Despliegue en infraestructura propia: la licencia Apache 2.0 y el empaquetado en safetensors permiten servir el modelo en clusters privados sin restricciones de uso comercial.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre DEAL-WS (ID), ClawGym-Bench (OOD), PinchBench (OOD), DEAL-RS (ID) y AARRI-Bench (OOD):

| Metodo | DEAL-WS (ID) | ClawGym-Bench (OOD) | PinchBench (OOD) | DEAL-RS (ID) | AARRI-Bench (OOD) |
|---|---:|---:|---:|---:|---:|
| Base (Qwen3.5-9B) | 57,74 | 59,28 | 79,65 | 56,04 | 45,44 |
| EvoSkill | 56,69 | 58,16 | 79,77 | 57,08 | 39,94 |
| CASCADE | 67,64 | 57,75 | 80,97 | 55,43 | 46,38 |
| REINFORCE++ | 66,21 | 62,69 | 84,22 | 59,53 | 44,90 |
| SRE (DEAL-WS-Qwen / DEAL-RS-Qwen) | 68,50 | 63,12 | 85,82 | 60,56 | 48,31 |

No se han publicado en la informacion disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16): aproximadamente 19,3 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 24 GB para contexto corto y 40-80 GB para contextos cercanos a 64K.
- GPU recomendadas: A100 80 GB o H100 80 GB para servir con contexto completo y throughput alto; A100 40 GB o L40S para contextos moderados.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 con contexto limitado, y en RTX 3090/4090 con cuantizacion (aunque el repo no publica variantes GGUF oficiales).
- Opciones de despliegue: SGLang (usado en la evaluacion oficial con `serve_frozen_model.sh`), vLLM, TGI y llama.cpp/Ollama previa conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | DEAL-WS (ID) | ClawGym-Bench (OOD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DEAL-WS-Qwen (SRE) | 9,65B | 64K | 68,50 | 63,12 | Apache 2.0 | Hugging Face |
| Qwen3.5-9B (base) | 9B (aprox.) | no disponible | 57,74 | 59,28 | no disponible | Hugging Face |
| DEAL-WS-Gemma | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| REINFORCE++ sobre Qwen3.5-9B | 9B (aprox.) | no disponible | 66,21 | 62,69 | no disponible | no disponible |

La comparativa se limita a las variantes reportadas en la model card; no se dispone de datos de benchmarks generales para contrastar con otros modelos de 9B de la competencia.

## Limitaciones y advertencias

- El modelo esta especializado en el flujo DEAL-WS de workspace assistance; su rendimiento fuera de ese dominio puede degradarse respecto al modelo base.
- Riesgo de alucinacion inherente a los modelos generativos; el esquema SRE no elimina este comportamiento en tareas abiertas.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan los del modelo base Qwen3.5-9B.
- Idiomas soportados no especificados; no se garantiza un rendimiento multilingue equivalente al del modelo base.
- La evaluacion oficial requiere un servicio juez externo (por ejemplo, gemma-4-31B-it) y una clave de API, lo que anade dependencia de infraestructura de terceros para reproducir resultados.
- El paquete publicado omite el estado del optimizador, por lo que no es posible reanudar el entrenamiento desde este checkpoint tal cual.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B y de los datasets DEAL-WS/DEAL-RS antes de desplegar en produccion.
- El numero de descargas (76) y de likes (0) es bajo, lo que sugiere poca validacion comunitaria independiente hasta la fecha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trxcc2002/DEAL-WS-Qwen
- Paper: https://arxiv.org/abs/2611.35765
- PDF del paper: https://arxiv.org/pdf/2611.35765
- Codigo: https://github.com/trxcc/SRE
- Coleccion HF: https://huggingface.co/collections/trxcc2002/sre-deal
- Dataset DEAL-WS: https://huggingface.co/datasets/trxcc2002/DEAL-WS
- Dataset DEAL-RS: https://huggingface.co/datasets/trxcc2002/DEAL-RS
- Checkpoint DEAL-RS-Gemma: https://huggingface.co/trxcc2002/DEAL-RS-Gemma
- Checkpoint DEAL-WS-Gemma: https://huggingface.co/trxcc2002/DEAL-WS-Gemma
- Checkpoint DEAL-RS-Qwen: https://huggingface.co/trxcc2002/DEAL-RS-Qwen
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
