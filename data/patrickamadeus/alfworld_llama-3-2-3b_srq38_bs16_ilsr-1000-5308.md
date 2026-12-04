# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16_ILSR.1000.5308

## Resumen

`patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16_ILSR.1000.5308` es un ajuste fino completo del modelo `meta-llama/Llama-3.2-3B-Instruct` orientado a actuar como agente en el entorno ALFWorld, un banco de pruebas de tareas de manipulacion de objetos en texto. Lo publica el usuario patrickamadeus y se enmarca en el metodo "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), que combina trayectorias expertas con reflexiones generadas a partir de los resultados reales de acciones alternativas del modelo base.

El modelo no es un LLM de proposito general: es un artefacto de investigacion que demuestra como el ajuste supervisado sobre datos de agente (walkthroughs expertos mas reflexiones sinteticas) mejora la tasa de exito en ALFWorld hasta el 78,9% en el checkpoint publicado. Se trata de un checkpoint intermedio (actualizacion 1.000 de un total de 5.308), por lo que no representa el final del entrenamiento previsto.

Por su tamano (3.606.752.256 parametros) y su licencia Llama 3.2, es relevante para quienes investigan agentes de lenguaje de bajo coste, ajuste fino con LlamaFactory y generacion de datos sinteticos de reflexion. No obstante, su utilidad fuera del benchmark ALFWorld es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento; el modelo base soporta mas, pero no se documenta en esta ficha) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16) |
| Idiomas soportados | no disponible (hereda el multilingue del modelo base Llama 3.2) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only denso de 3.600 millones de parametros, y se somete a un ajuste fino completo (todos los parametros, bf16) con LlamaFactory, gradient checkpointing y DeepSpeed ZeRO-2 sobre 4 GPU A100 de 40 GB en paralelo de datos. El optimizador es paged AdamW de 8 bits, con learning rate 1e-05, schedule coseno con 3% de warmup y semilla 0. El lote es de 16 filas por actualizacion (4 por GPU) y la longitud maxima de secuencia es de 4.096 tokens. La perdida se calcula en cada turno del asistente de cada fila, incluyendo todas las respuestas en filas multiturno.

Los datos de entrenamiento suman 42.457 filas: 21.335 filas expertas extraidas de los walkthroughs dorados de los juegos de entrenamiento de ALFWorld (dataset `osunlp/early-experience`, subconjunto `alfworld/`) y 21.122 filas de reflexion generadas por Qwen3.8-27B a partir de los resultados reales de acciones alternativas propuestas por el modelo base. Cada reflexion se conserva solo si es completa, evita las palabras prohibidas del release y hace que el modelo base llegue a la accion experta; se usa la primera que cumple los criterios y se descarta el estado si ninguna lo hace. El checkpoint publicado corresponde a la actualizacion 1.000 de un schedule de 5.308 (0,38 epocas sobre las 42.457 filas) y solo incluye pesos, no el estado del optimizador.

## Capacidades

- Generacion de texto y razonamiento en el dominio de ALFWorld: interpretar observaciones textuales del entorno, planificar secuencias de acciones y emitir comandos validos.
- Toma de decisiones secuencial multi-paso en entornos de agente con hasta 50 pasos por episodio.
- Aprendizaje por experiencia temprana: el modelo ha sido entrenado para aprovechar reflexiones sobre acciones alternativas, lo que favorece la correccion de trayectorias erroneas.
- Seguimiento de instrucciones del modelo base Llama 3.2 Instruct, incluyendo formato conversacional.
- Capacidades multilingues heredadas del modelo base, aunque no se documenta su rendimiento en tareas de agente en otros idiomas.
- No se documenta soporte de tool calling, function calling, vision, audio ni modo thinking en esta ficha.

## Casos de uso

- Investigacion en aprendizaje de agentes: reproducir el experimento de "Early Experience" sobre ALFWorld y comparar la tasa de exito con la del modelo base sin ajustar (78,9% en este checkpoint frente al baseline del paper).
- Generacion de datos sinteticos de reflexion: el pipeline descrito (propuesta de acciones alternativas, ejecucion en el entorno, filtrado por exito) puede reutilizarse para crear datasets de agente en otros dominios textuales.
- Evaluacion de ajuste fino completo de bajo coste: servir como referencia de que un modelo de 3B ajustado con 4 A100 de 40 GB y bf16 puede alcanzar resultados competitivos en un benchmark de agente.
- Baseline para tecnicas de RL o DPO sobre agentes: al ser un checkpoint intermedio, permite comparar si el entrenamiento adicional mejora la tasa de exito del 78,9%.
- Estudio de estabilidad de checkpoints: dado que el autor compara checkpoints cada 500 actualizaciones sobre el mismo conjunto de test, el modelo sirve para analizar la varianza de la evaluacion.
- Docencia y divulgacion: ejemplo didactico de como se construye un agente Llama 3.2 con datos expertos y reflexiones sinteticas filtradas.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| ALFWorld `valid_seen` (128 episodios, max. 50 pasos, temperatura 0,4, top-p 1,0) | Tasa de exito | 78,9% (checkpoint 1.000) |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de proposito general. El autor advierte que no existe un conjunto de validacion separado y que los checkpoints se comparan sobre el mismo conjunto de test, por lo que la puntuacion del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos (el tamano del repo es de 7,2 GB), mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para secuencias de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (no se publican pesos cuantizados, habria que generarlos).
- GPU recomendadas: A100 40 GB u H100 para entrenamiento o inferencia en bf16 con lotes grandes; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para inferencia en bf16.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso en GPUs de 12 GB con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con `AutoModelForCausalLM`, dado que los pesos son safetensors compatibles con Llama 3.2.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRq38_bs16_ILSR.1000.5308 | 3,6B | 4.096 (entrenamiento) | Agente ALFWorld | llama3.2 | Hugging Face (31 descargas) |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128K (segun model card oficial) | Proposito general | llama3.2 | Hugging Face |
| Qwen3.8-27B (generador de reflexiones) | 27B (no confirmado) | no disponible | Generacion de texto | no disponible | no disponible |

No se dispone de datos publicados de otros ajustes de Llama 3.2 3B sobre ALFWorld en la informacion proporcionada para establecer una comparacion cuantitativa adicional.

## Limitaciones y advertencias

- El checkpoint corresponde a la actualizacion 1.000 de 5.308; no es el modelo final del schedule y su rendimiento podria diferir del de checkpoints posteriores.
- La evaluacion se realiza sobre el mismo conjunto de test usado para seleccionar checkpoint, sin validacion separada, por lo que el 78,9% es una estimacion optimista.
- El modelo esta especializado en ALFWorld; su rendimiento en tareas generales de texto, codigo o matematicas no se documenta y probablemente se degrade respecto al modelo base.
- No se documentan sesgos especificos, pero hereda los del modelo base Llama 3.2 Instruct y los del dataset de reflexiones generado por Qwen3.8-27B.
- Riesgo de alucinacion en la generacion de acciones no validas en el entorno; el autor filtra reflexiones por exito, pero el modelo desplegado puede emitir comandos fuera del espacio de acciones.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribucion; conviene revisar los terminos de la licencia Llama 3.2 antes de cualquier despliegue en produccion.
- El modelo se publica solo con pesos, sin estado del optimizador, lo que impide reanudar el entrenamiento exactamente desde este punto.
- No se documentan idiomas soportados ni cuantizaciones oficiales; el uso en produccion requeriria validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16_ILSR.1000.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper del metodo (Agent Learning via Early Experience): https://arxiv.org/abs/2510.08558
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Dataset de reflexiones: https://huggingface.co/datasets/patrickamadeus/early-experience-srr_Qwen3.8-27B
- Framework de ajuste fino (LlamaFactory): https://github.com/hiyouga/LLaMA-Factory
- Entorno ALFWorld: https://github.com/alfworld/alfworld
