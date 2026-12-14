# patrickamadeus/tauretail_Llama-3.2-3B_SRreal_bs16-s1_ILSR.500.952

## Resumen

tauretail_Llama-3.2-3B_SRreal_bs16-s1_ILSR.500.952 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. No se trata de un modelo generalista nuevo, sino de un checkpoint intermedio de un experimento de investigacion centrado en el benchmark tau-bench retail, un entorno de evaluacion de agentes conversacionales que deben resolver tareas de atencion al cliente en el dominio del comercio minorista.

El modelo se entrena con LlamaFactory mediante SFT (supervised fine-tuning) sobre una mezcla de trayectorias de agente expertas y filas de auto-reflexion generadas por el propio Llama-3.2-3B-Instruct. El checkpoint publicado corresponde al paso 500 de un schedule de 952 pasos, es decir, aproximadamente 1,05 epocas sobre 7.612 filas. La nomenclatura del repositorio codifica el brazo experimental (SRreal), el tamano de batch efectivo (16 filas por paso) y la etapa de entrenamiento (ILSR).

Es relevante para investigadores que trabajen en agentes conversacionales, evaluacion con tau-bench y tecnicas de self-reflection aplicadas a modelos pequenos de 3B parametros. No es un modelo pensado para uso general en produccion: es un artefacto de investigacion con pesos unicamente (sin estado del optimizador) y un rendimiento declarado de 26,1 de exito en tau-bench retail.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (max length de entrenamiento); contexto nativo de Llama 3.2 3B no disponible en la informacion |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only de 3.606.752.256 parametros. El ajuste es un full fine-tune (no LoRA ni adaptadores) realizado con LlamaFactory SFT, con learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precision bf16, optimizador paged AdamW 8-bit, longitud maxima de 4.096 tokens y semilla 1.

El conjunto de entrenamiento de la etapa ILSR combina dos fuentes: 4.838 trayectorias de agente del benchmark APIGen-MT-5k en el dominio retail (semilla 0), limpiadas y reproducidas en tau-bench, con una fila por respuesta del agente; y 2.774 filas de reflexion generadas por el propio Llama-3.2-3B-Instruct a partir de las alternativas del modelo base y sus resultados reales, filtradas con el modelo base. En total son 7.612 filas barajadas conjuntamente. El brazo experimental SRreal se define como self-reflection con reflexiones escritas por el propio Llama-3.2-3B (prompt B.1 del paper de referencia). El checkpoint publicado es el paso 500 de 952, lo que equivale a 1,05 epocas.

No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. La innovacion metodologica principal es la mezcla de trayectorias expertas con reflexiones autogeneradas y filtradas, evaluada sobre tau-bench.

## Capacidades

- Generacion de texto y conversacion multi-turno en el dominio de atencion al cliente retail.
- Ejecucion de tareas de agente en tau-bench retail: el modelo actua como agente que interactua con un cliente simulado y con herramientas del entorno.
- Razonamiento paso a paso dentro de un bucle de agente de hasta 30 pasos.
- Capacidad de auto-reflexion inducida por entrenamiento: el modelo ha sido ajustado con filas de reflexion, aunque no se documenta un modo de pensamiento explicito en inferencia.
- Soporte de tool calling: implicito en el entorno tau-bench, si bien la model card no detalla el formato exacto de function calling.
- Capacidades multilingues: no disponibles en la informacion.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Investigacion en agentes conversacionales: el modelo sirve como punto de comparacion en experimentos con tau-bench retail, permitiendo medir el efecto de la mezcla de trayectorias expertas y reflexiones autogeneradas frente al Llama-3.2-3B-Instruct base.
- Reproduccion de experimentos de self-reflection: investigadores pueden reentrenar o continuar el schedule desde este checkpoint para estudiar la evolucion del rendimiento entre el paso 500 y el 952.
- Prototipado de agentes de atencion al cliente en comercio minorista: con 3B parametros y contexto de 4.096 tokens, es adecuado para entornos de bajo coste donde se simulan conversaciones de devoluciones, cambios o consultas de pedidos.
- Evaluacion de pipelines de agente: al estar entrenado sobre trayectorias reproducidas en tau-bench, se puede integrar en arneses de evaluacion para comparar politicas de agente con cliente simulado (Qwen3.8-27B-FP8 en la configuracion declarada).
- Estudio de ajuste fino completo en modelos pequenos: sirve para analizar el coste y el rendimiento de full fine-tuning frente a LoRA en tareas de agente con datos limitados (7.612 filas).
- Base para destilacion o merging: al ser un checkpoint intermedio con licencia llama3.2, puede emplearse como punto de partida en experimentos de destilacion de trayectorias hacia modelos menores o de fusion con otros ajustes del mismo modelo base.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| tau-bench retail (115 tareas de test, 4 trials, 30 pasos de agente, temperatura 0, cliente Qwen3.8-27B-FP8) | exito (pass^1, pass^4) | 26,1 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales, ni comparaciones numericas con el modelo base en tau-bench.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 10-12 GB para contexto completo de 4.096 tokens.
- Cuantizacion a 8 bits: alrededor de 4 GB de pesos; a 4 bits: alrededor de 2 GB, aunque no se publican variantes GGUF oficiales.
- GPU recomendadas: A100, H100 o L40S para evaluacion por lotes y entrenamiento; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y RTX 3090 (24 GB) sin problema en bf16; en GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080) es viable con contexto reducido o cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama (estos ultimos requieren conversion a GGUF, no publicada), y transformers con LlamaFactory para evaluacion.
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | tau-bench retail | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tauretail_Llama-3.2-3B_SRreal (este) | 3,6B | 4.096 (entrenamiento) | 26,1 exito | llama3.2 | Hugging Face, 24 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128k (nativo) | no disponible en esta ficha | llama3.2 | Hugging Face, ampliamente disponible |
| Qwen2.5-3B-Instruct | 3,1B | 32k | no disponible | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128k | no disponible | MIT | Hugging Face |

La comparacion con alternativas en tau-bench retail no puede completarse porque la informacion proporcionada solo incluye el resultado de este checkpoint. La principal diferencia frente al modelo base es el ajuste especifico en trayectorias de agente retail y la inclusion de filas de reflexion; el contexto de entrenamiento (4.096 tokens) es notablemente inferior al contexto nativo de Llama 3.2 3B.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 500 de 952), no un modelo final; el rendimiento puede mejorar o degradarse al completar el schedule.
- Solo se publican pesos; el estado del optimizador y el configuracion exacta de entrenamiento quedan en la maquina del autor, lo que limita la reproducibilidad completa sin acceso al repositorio de GitHub referenciado.
- El rendimiento declarado (26,1 de exito en tau-bench retail) es bajo en terminos absolutos y se ha medido con un cliente simulado concreto (Qwen3.8-27B-FP8) y una configuracion especifica (4 trials, 30 pasos, temperatura 0); no es extrapolable a otros entornos.
- Dominio muy estrecho: entrenado exclusivamente para retail en tau-bench; su comportamiento fuera de ese dominio no esta documentado y probablemente sea deficiente.
- Contexto de entrenamiento limitado a 4.096 tokens, inferior al contexto nativo de Llama 3.2 3B, lo que puede degradar tareas que requieran ventanas largas.
- Idiomas soportados no documentados; se desconoce el comportamiento multilingue.
- Riesgo de alucinacion y de sobreajuste a las trayectorias de APIGen-MT-5k y a las reflexiones autogeneradas por el modelo base.
- Licencia llama3.2: el uso comercial esta sujeto a los terminos de la licencia de Meta para Llama 3.2, que incluyen restricciones de escala (usuarios con mas de 700 millones de usuarios mensuales requieren licencia adicional) y politicas de uso aceptable.
- No hay variantes cuantizadas publicadas (GGUF, AWQ, GPTQ), lo que complica el despliegue en entornos de bajo consumo.
- Modelo con 0 likes y 24 descargas: no cuenta con validacion de la comunidad ni con reportes independientes de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/tauretail_Llama-3.2-3B_SRreal_bs16-s1_ILSR.500.952
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience
- LlamaFactory: https://github.com/hiyouga/LLaMA-Factory
- tau-bench: https://github.com/sierra-research/tau-bench
- APIGen-MT: no disponible enlace directo en la informacion proporcionada
