# PGRG/Ling-3.0-tiny-KK-Joint-step100

## Resumen

Ling-3.0-tiny-KK-Joint-step100 es un ajuste fino (fine-tune) del modelo base inclusionAI/Ling-3.0-tiny, publicado por el usuario PGRG en Hugging Face. Se trata de un experimento academico centrado en la tarea logica conocida como "Knights and Knaves" (caballeros y ladrones), en la que el modelo debe inferir la identidad de hablantes a partir de sus declaraciones.

El ajuste emplea un esquema poco habitual: los gradientes del prompt y de la respuesta comparten un unico optimizador Adam, entrenado durante 100 pasos con una tasa de aprendizaje de 1e-6 y semilla 42. El autor reporta una precision en dominio del 91,43% promediada sobre tres semillas de evaluacion.

El modelo conserva la arquitectura hibrida bailing_hybrid del base, con 7.893.392.800 parametros en pesos completos y un repositorio de 15,8 GB. Su relevancia es principalmente metodologica: sirve como referencia reproducible para estudiar co-entrenamiento de prompts y respuestas en tareas de razonamiento logico, no como un modelo generalista de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_hybrid (hibrida, segun el tag del Hub; detalles internos no disponibles) |
| Parametros totales | 7.893.392.800 (~7,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16, con 59 tensores conservados en FP32) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (indexado en shards en la raiz y ficheros `rank_shards/rank-{0..3}.safetensors` con tensores disjuntos) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base inclusionAI/Ling-3.0-tiny, etiquetada en el Hub como `bailing_hybrid` y cargada mediante `trust_remote_code` sobre la revision fijada `9a98e35fe1c9ee255f78dd64771c7ae15a799481`. El autor indica que todos los tensores conservan sus nombres, formas y tipos originales, y que la raiz reorganiza los pesos en cuatro shards estandar de Transformers, manteniendo ademas los ficheros originales por rank. No se detalla la composicion interna de la arquitectura hibrida (proporcion de atencion, capas recurrentes o MoE) en la informacion disponible.

El entrenamiento corresponde a una unica etapa de ajuste sobre el conjunto de datos "Knights and Knaves": 100 pasos, learning rate de 1e-6, semilla 42, con un optimizador Adam compartido entre los gradientes de prompt y de respuesta ("Prompt and response gradients share one Adam optimizer"). No se reporta el numero de tokens vistos, la composicion del dataset, ni si hubo fases de RLHF o DPO. La precision de inferencia es BF16, preservando 59 tensores en FP32. El autor publica digests SHA256 en `checksums.json` para verificacion de integridad.

## Capacidades

- Generacion de texto autoregresiva en el pipeline `text-generation`, con tag adicional `conversational`.
- Razonamiento logico restringido al dominio de Knights and Knaves (deduccion de identidades a partir de declaraciones), con una precision en dominio reportada del 91,43% sobre tres semillas de evaluacion.
- Capacidad conversacional generica heredada del modelo base, sin garantias cuantificadas en esta ficha.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el Hub no declara idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- El modelo se distribuye exclusivamente para inferencia; el autor no recomienda ni documenta su uso para reentrenamiento adicional.

## Casos de uso

- Evaluacion academica de esquemas de co-entrenamiento: el modelo permite reproducir el experimento de Adam compartido entre gradientes de prompt y respuesta, con semilla, learning rate y numero de pasos documentados, para comparar frente a esquemas de optimizacion separados.
- Investigacion en razonamiento simbolico: util como punto de partida para estudiar como un ajuste de solo 100 pasos sobre ~7,9 B parametros eleva la precision en una tarea logica acotada hasta el 91,43%.
- Generacion de conjuntos de datos sinteticos de Knights and Knaves: el modelo puede etiquetar o completar nuevos acertijos del dominio para ampliar bancos de evaluacion.
- Validacion de pipelines de carga de pesos fragmentados: los ficheros `rank_shards/` con tensores disjuntos y los checksums SHA256 sirven como caso de prueba para herramientas de carga y verificacion de safetensors.
- Comparacion de precision BF16 con tensores FP32 preservados: permite medir el impacto de mantener 59 tensores en FP32 frente a una conversion completa a BF16 en tareas de razonamiento.
- Estudio de degradacion fuera de dominio: al tratarse de un ajuste muy breve y monotematico, es un sujeto adecuado para medir catastrophic forgetting respecto al base inclusionAI/Ling-3.0-tiny en tareas generales.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Precision en dominio (Knights and Knaves) | 91,43% | Media de tres semillas de evaluacion |
| MMLU, HumanEval, GSM8K u otros benchmarks publicos | no disponible | No se han publicado resultados en la informacion disponible |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 16 GB solo para pesos (7,89 B x 2 bytes), mas cache KV y activaciones; con sharding en cuatro rangos el modelo se reparte entre dispositivos, pero no se documenta la configuracion de tensor parallelism empleada.
- GPU recomendadas: no disponible. Por volumen de pesos, el modelo no cabe en GPU de consumo de 8-12 GB en BF16; encajaria en una RTX 4090 de 24 GB solo si la cache KV y las activaciones caben en el margen restante, extremo no verificado en la informacion disponible.
- Opciones de despliegue: la model card solo documenta carga mediante `transformers` con `trust_remote_code` sobre la revision fijada del base y `safetensors.torch.load_file`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y no se ofrecen pesos GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PGRG/Ling-3.0-tiny-KK-Joint-step100 | 7,89 B | no disponible | 91,43% en Knights and Knaves (3 semillas) | MIT | Hub, 0 descargas, 0 likes |
| inclusionAI/Ling-3.0-tiny (base) | 7,89 B (heredados) | no disponible | no disponible en esta ficha | no disponible | Hub |
| Alternativas de ~7-8 B en tareas logicas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks del modelo base ni de terceros comparables en la informacion proporcionada, por lo que la comparativa cuantitativa queda limitada al ajuste frente a su propio base.

## Limitaciones y advertencias

- El ajuste es monotematico (Knights and Knaves) y de solo 100 pasos; es previsible degradation en tareas generales fuera de dominio, aunque no se cuantifica.
- Riesgo de alucinacion en generacion abierta: no hay evaluaciones de fidelidad fuera del dominio de entrenamiento.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no declarados en el Hub; no se garantiza calidad multilingue.
- Longitud de contexto: no disponible en la informacion proporcionada.
- Para cargar el modelo es necesario `trust_remote_code=True` sobre la revision fijada del base `9a98e35fe1c9ee255f78dd64771c7ae15a799481`; el repositorio no aloja codigo Python propio, por lo que la seguridad depende del codigo remoto del base. Conviene auditar dicho codigo antes de habilitarlo.
- La licencia MIT permite uso comercial, pero el modelo se publica exclusivamente para inferencia; no hay documentacion sobre derechos ni efectos de un reentrenamiento adicional.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-25: no existe validacion independiente de la precision reportada del 91,43%.
- No se ofrecen pesos cuantizados (GGUF, AWQ, GPTQ) ni configuraciones listas para servidores de inferencia de alto rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/PGRG/Ling-3.0-tiny-KK-Joint-step100
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Revision fijada del base: 9a98e35fe1c9ee255f78dd64771c7ae15a799481
- Fichero de integridad citado en la model card: `checksums.json` (en el repositorio)
- Papers, blogs, repos y demos adicionales: no disponible en la informacion proporcionada
