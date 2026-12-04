# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16_ILSR.3500.5308

## Resumen

`alfworld_Llama-3.2-3B_SRq38_bs16_ILSR.3500.5308` es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario patrickamadeus, orientado especificamente a la resolucion de tareas de manipulacion de objetos y navegacion en entornos textuales del benchmark ALFWorld. No se trata de un modelo de proposito general, sino de un agente especializado entrenado para actuar dentro del bucle de decision de ALFWorld, donde debe emitir comandos validos (`go to`, `take`, `put`, `examine`, etc.) a partir de observaciones en lenguaje natural.

El modelo parte de la arquitectura Llama 3.2 (transformer decoder-only denso, 3.606.752.256 parametros reales segun los tensores en safetensors) y se entrena mediante supervisicion completa con LlamaFactory, bf16 y DeepSpeed ZeRO-2, sobre 42.457 filas que combinan 21.335 trayectorias expertas de los juegos de entrenamiento de ALFWorld y 21.122 filas de reflexion generadas por Qwen3.8-27B a partir de resultados reales de acciones alternativas del modelo base. El checkpoint publicado corresponde a la actualizacion 3.500 de un calendario de 5.308 (1,32 epocas), sin estado del optimizador.

Su relevancia es acotada pero clara para la comunidad de investigacion en agentes: materializa el metodo "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558) sobre un modelo pequeno, con un 82,8% de tasa de exito reportada en 128 episodios de `valid_seen`. Es un artefacto de investigacion reproducible, no un modelo listo para produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento); contexto nativo de Llama 3.2: no disponible en la informacion |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (hereda los de Llama 3.2-Instruct, pero no se documenta) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (repo de 7,2 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (todos los parametros, sin LoRA) de Llama-3.2-3B-Instruct, un transformer decoder-only denso con atencion causal estandar. El entrenamiento se realizo con LlamaFactory en bf16 con gradient checkpointing sobre 4 x A100 de 40 GB con DeepSpeed ZeRO-2 en paralelismo de datos, optimizador paged AdamW de 8 bits, learning rate 1e-05, calendario coseno con 3% de warmup, semilla 0, batch de 16 filas por actualizacion (4 por GPU) y longitud maxima de 4.096 tokens. La perdida se calcula sobre cada turno del asistente en filas multiturno, de modo que cada respuesta intermedia es objetivo de entrenamiento.

El dataset combina dos fuentes: 21.335 filas expertas derivadas de los walkthroughs dorados incluidos en los juegos de entrenamiento de ALFWorld (repositorio `osunlp/early-experience`, carpeta `alfworld/`) y 21.122 filas de reflexion. Estas ultimas se generaron con Qwen3.8-27B (modo thinking desactivado) siguiendo el prompt de la seccion 4.3 del paper: para cada estado experto, el modelo base propuso acciones alternativas, cada una se ejecuto en el entorno y se escribieron tres reflexiones; se conservo la primera que resulto completa, sin palabras prohibidas del release y que llevaba al modelo base a la accion experta, descartando los estados sin ninguna valida. El checkpoint publicado corresponde a la actualizacion 3.500 de 5.308 (1,32 epocas sobre las 42.457 filas), sin incluir el estado del optimizador.

## Capacidades

- Generacion de comandos de accion para ALFWorld: produce acciones validas del espacio de acciones del entorno (`go to`, `take`, `put`, `open`, `heat`, `clean`, etc.) condicionadas a la observacion textual.
- Razonamiento de varios pasos dentro de un episodio: el entrenamiento multiturno con perdida en cada turno le permite encadenar decenas de acciones coherentes con un objetivo.
- Aprendizaje por experiencia temprana: incorpora reflexiones sobre consecuencias reales de acciones alternativas, lo que le permite corregir trayectorias erroneas.
- Capacidades heredadas de Llama-3.2-3B-Instruct (generacion de texto general, codigo basico, matematicas simples): presentes pero degradadas por el ajuste fino especializado, no evaluadas en la informacion disponible.
- Soporte de tool calling / function calling: no documentado en la model card; no se puede afirmar que se conserve tras el ajuste fino.
- Soporte de agentes y razonamiento multi-paso: si, pero restringido al bucle de ALFWorld; no hay evidencia de generalizacion a otros entornos.
- Capacidades multilingues: no documentadas.
- Capacidades especiales: no se mencionan vision, audio ni modo thinking.

## Casos de uso

- Investigacion en aprendizaje de agentes: usar el checkpoint como linea base reproducible para comparar variantes de "early experience" (por ejemplo, cambiar el generador de reflexiones o el filtrado) sobre el mismo split `valid_seen`.
- Evaluacion de metodos de destilacion de reflexiones: el par de datasets (experto + reflexiones de Qwen3.8-27B) permite aislar la contribucion de las reflexiones frente al entrenamiento solo con walkthroughs dorados.
- Generacion de datos sinteticos de agente: ejecutar el modelo en ALFWorld para producir trayectorias adicionales que alimenten un segundo ciclo de entrenamiento o un filtro de calidad.
- Estudio de sobreajuste en entornos sinteticos: con solo 1,32 epocas y sin conjunto de validacion separado, el checkpoint es util para medir cuanto se infla la metrica al seleccionar sobre el mismo test.
- Prototipado de agentes textuales en laboratorio: sirve como referencia de que un modelo de 3B puede alcanzar un 82,8% en `valid_seen` con datos de calidad, informando decisiones de tamano para proyectos de agentes.
- Analisis de robustez ante instrucciones: comparar su comportamiento en ALFWorld con el del Llama-3.2-3B-Instruct original para medir la perdida de capacidades generales tras el ajuste fino.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Condiciones |
|---|---|---|---|
| ALFWorld `valid_seen` | Tasa de exito | 82,8% | 128 episodios, maximo 50 pasos, temperatura 0,4, top-p 1,0, semillas de worker 1000+ |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K ni otros) en la informacion disponible. La cifra de 82,8% es optimista segun el propio autor, porque los checkpoints se compararon sobre el mismo conjunto de test sin validacion separada.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica unos 9-12 GB para contextos de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: unos 4 GB de pesos; en 4 bits, unos 2,5 GB; no se publican variantes cuantizadas oficiales, habria que generarlas.
- GPU recomendadas: A100 40GB u H100 para reproducir el entrenamiento y para inferencia con vLLM a batch alto; RTX 4090 (24 GB) suficiente para inferencia en bf16 con contexto completo.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en bf16 y en tarjetas de 8-12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: vLLM o TGI para servido con throughput; llama.cpp u Ollama tras convertir los pesos a GGUF; transformers con `device_map` para prototipos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ALFWorld `valid_seen` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (alfworld_Llama-3.2-3B, update 3.500) | 3,6B | 4.096 (entrenamiento) | 82,8% (128 episodios, seleccion sobre el mismo test) | llama3.2 | Hugging Face, pesos safetensors |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | no disponible en la informacion | no disponible | llama3.2 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de resultados de otros modelos de agente sobre ALFWorld para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Especializacion extrema: el ajuste fino esta disenado para ALFWorld; su utilidad fuera de ese entorno (chat general, codigo, tool calling) no esta evaluada y probablemente sea inferior a la del modelo base.
- Metrica optimista: no hay conjunto de validacion separado; los checkpoints se compararon sobre el mismo `valid_seen` de 128 episodios, por lo que el 82,8% esta sesgado al alza.
- Checkpoint intermedio: los pesos corresponden a la actualizacion 3.500 de 5.308, no al final del calendario; el autor no indica que sea el mejor checkpoint de la serie.
- Sin estado del optimizador: no se puede reanudar el entrenamiento desde este repositorio tal cual.
- Riesgo de alucinacion: como todo modelo de 3B, puede emitir comandos fuera del espacio de acciones valido o inventar objetos; en ALFWorld esto se traduce en pasos fallidos.
- Sesgos: no documentados; hereda los del corpus de Llama 3.2 y los del generador de reflexiones (Qwen3.8-27B), sin analisis de sesgo publicado.
- Idiomas: no documentados; el entrenamiento es en ingles (ALFWorld), por lo que el rendimiento en castellano no esta garantizado.
- Licencia llama3.2: impone restricciones de uso (politica de uso aceptable de Meta, obligaciones de atribucion "Built with Llama", umbral de 700 millones de usuarios mensuales para licencia adicional); revisar antes de uso comercial.
- Procedencia: repositorio de un autor individual con 28 descargas y 0 likes; no hay validacion independiente de los resultados.
- Fecha de creacion inusual (2026-12-02) en los metadatos: conviene verificar la integridad del repositorio antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16_ILSR.3500.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper del metodo (Agent Learning via Early Experience): https://arxiv.org/abs/2510.08558
- Dataset de entrenamiento (osunlp/early-experience): https://huggingface.co/datasets/osunlp/early-experience
- Dataset de reflexiones (patrickamadeus/early-experience-srr_Qwen3.8-27B): https://huggingface.co/datasets/patrickamadeus/early-experience-srr_Qwen3.8-27B
