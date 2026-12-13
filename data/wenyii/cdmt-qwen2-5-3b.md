# wenyii/cdmt-qwen2.5-3b

## Resumen

cdmt-qwen2.5-3b es un ajuste fino (fine-tune) del modelo Qwen2.5-3B-Instruct desarrollado por el usuario wenyii, orientado especificamente al uso de herramientas (tool-use) y al post-entrenamiento. El modelo parte de la base instructiva de Qwen2.5, una arquitectura transformer densa de 3.000 millones de parametros, y se entrena mediante una combinacion de SFT (supervised fine-tuning), GRPO (Group Relative Policy Optimization) y destilacion on-policy, segun las etiquetas del repositorio.

El objetivo declarado es mejorar la capacidad del modelo para invocar funciones y herramientas de forma fiable, un requisito habitual en pipelines de agentes y automatizacion. Al estar construido sobre Qwen2.5-3B-Instruct, hereda la ventana de contexto de 32.768 tokens y el tokenizador multilingue de la familia Qwen2.5, aunque el proceso de post-entrenamiento puede haber alterado parte de esas capacidades.

La relevancia de este modelo es limitada y debe valorarse con cautela: el repositorio tiene cero descargas y cero likes, el acceso esta restringido (gated) y el tamano del repo es de 283,9 GB, lo que sugiere la presencia de multiples checkpoints o artefactos de entrenamiento ademas de los pesos finales. La informacion publica disponible es escasa y no se han publicado resultados de benchmarks ni una model card detallada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen2.5-3B-Instruct) |
| Parametros totales | 3.000 millones (aproximado, segun modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun modelo base; no confirmado tras el fine-tune) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se listan GGUF ni cuantizaciones) |
| Idiomas soportados | no disponibles (el modelo base Qwen2.5 soporta multiples idiomas, pero no se confirma para este fine-tune) |
| Licencia | qwen-research (licencia de investigacion de Qwen) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 283,9 GB |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Libreria | transformers |
| Modelo base | Qwen/Qwen2.5-3B-Instruct |
| Fecha de creacion | 2026-11-19 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-3B-Instruct: un transformer decoder-only denso con atencion por grupos (GQA), activacion SwiGLU y normalizacion RMSNorm, con 3.000 millones de parametros y una ventana de contexto nativa de 32.768 tokens. Sobre esta base, el autor aplica un pipeline de post-entrenamiento en tres fases segun las etiquetas: SFT para adaptar el comportamiento al uso de herramientas, GRPO como algoritmo de optimizacion por refuerzo para refinar la politica, y destilacion on-policy para transferir conocimiento de un modelo profesor o de trayectorias generadas por el propio modelo.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el numero de tokens utilizados ni los hiperparametros del proceso de RL. Tampoco se detalla si hubo una fase de DPO o de RLHF adicional. La innovacion tecnica declarada es el uso combinado de GRPO y destilacion on-policy aplicado a un modelo pequeno (3B) para tool-use, una combinacion poco frecuente en modelos de este tamano y que podria mejorar la tasa de exito en invocacion de funciones frente al modelo base.

## Capacidades

- Generacion de texto y razonamiento general, heredados de Qwen2.5-3B-Instruct.
- Tool calling / function calling: capacidad reforzada mediante SFT y GRPO, segun las etiquetas del repositorio.
- Razonamiento multi-paso orientado a agentes, presumiblemente entrenado con trayectorias de tool-use.
- Generacion de codigo y matematicas basicas (capacidad heredada del modelo base, no verificada tras el fine-tune).
- Capacidades multilingues heredadas del tokenizador Qwen2.5, aunque no confirmadas para este ajuste.
- No se declara soporte de vision, audio ni modo thinking explicito.
- No se confirma si conserva el modo de razonamiento o las etiquetas think del modelo base.

## Casos de uso

- Agentes de automatizacion de tareas: el modelo puede invocar APIs y funciones externas de forma estructurada, lo que lo hace adecuado para orquestadores de agentes que necesitan llamadas a herramientas con argumentos JSON.
- Asistentes de linea de comandos: integrado en herramientas CLI que requieren interpretar peticiones en lenguaje natural y traducirlas a comandos o llamadas a funciones del sistema.
- Extraccion de datos estructurados: uso de function calling para convertir texto libre en esquemas JSON validos en pipelines de ingestion de datos.
- Automatizacion de soporte tecnico: gestion de conversaciones multi-turno con invocacion de herramientas de consulta (estado de pedidos, tickets) gracias a la ventana de contexto de 32K tokens.
- Prototipado de agentes en entornos de investigacion: al ser un modelo de 3B, permite iterar rapidamente en laboratorios con recursos limitados y comparar estrategias de tool-use.
- Evaluacion de tecnicas de post-entrenamiento: util como referencia para estudiar el efecto de GRPO y destilacion on-policy en modelos pequenos, dado que el autor publica el pipeline.
- Generacion de codigo asistida en entornos con restricciones de VRAM: su tamano permite desplegarlo en GPUs de consumo para tareas de autocompletado o generacion de scripts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 6-7 GB para los pesos, mas overhead de activaciones y KV cache (estimacion para 3B parametros).
- VRAM estimada en cuantizacion 8 bits: aproximadamente 3-4 GB.
- VRAM estimada en cuantizacion 4 bits: aproximadamente 2-3 GB.
- GPU recomendadas: A100 40GB o H100 para entrenamiento o inferencia de alta concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion 4/8 bits; en FP16 requiere al menos 8-12 GB.
- Opciones de despliegue: transformers (libreria declarada), vLLM, TGI y llama.cpp/Ollama si se generan cuantizaciones GGUF (no disponibles en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cdmt-qwen2.5-3b | 3B | 32K (heredado) | Tool-use con SFT + GRPO + destilacion on-policy | qwen-research | Gated, 0 descargas |
| Qwen2.5-3B-Instruct | 3B | 32K | Instruct generalista | qwen-research | Publico, ampliamente usado |
| Llama-3.2-3B-Instruct | 3B | 128K | Instruct generalista | Llama 3.2 Community License | Publico |
| Phi-3.5-mini-instruct | 3,8B | 128K | Instruct generalista | MIT | Publico |

La comparativa se limita a parametros y contexto, ya que no hay datos de rendimiento publicados para cdmt-qwen2.5-3b. Frente a Qwen2.5-3B-Instruct, la diferencia declarada es el enfasis en tool-use; frente a Llama-3.2-3B y Phi-3.5-mini, la ventaja potencial es el entrenamiento especifico en invocacion de funciones, aunque sin benchmarks no puede confirmarse.

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluaciones independientes; el rendimiento real en tool-use es desconocido.
- El acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar.
- La licencia qwen-research puede imponer restricciones al uso comercial; debe revisarse antes de desplegar en produccion.
- El tamano del repositorio (283,9 GB) sugiere la inclusion de checkpoints intermedios o artefactos de entrenamiento, lo que complica la descarga y el despliegue selectivo.
- Riesgo de alucinacion inherente a los modelos de 3B, especialmente en razonamiento multi-paso y generacion de argumentos de funciones.
- No se confirma la conservacion de las capacidades multilingues ni del modo de razonamiento del modelo base tras el fine-tune.
- Sesgos conocidos: no documentados; se heredan los del modelo base Qwen2.5, no auditados en este ajuste.
- Cero descargas y cero likes: no hay evidencia de uso en la comunidad ni validacion externa.
- La fecha de creacion (2026) y la ausencia de documentacion detallada aconsejan tratarlo como un experimento de investigacion, no como un modelo listo para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wenyii/cdmt-qwen2.5-3b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Paper de GRPO (DeepSeekMath): https://arxiv.org/abs/2402.03300
- No se han encontrado papers, blogs ni demos adicionales especificos de este modelo en la informacion disponible.
