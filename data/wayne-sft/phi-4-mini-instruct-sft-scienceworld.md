# wayne-SFT/Phi-4-mini-instruct-SFT-ScienceWorld

## Resumen

Phi-4-mini-instruct-SFT-ScienceWorld es un checkpoint de ajuste fino supervisado (SFT) del modelo Phi-4-mini-instruct de Microsoft, publicado por el usuario wayne-SFT. No se trata de un modelo final orientado a produccion, sino de un punto de partida deliberadamente temprano para experimentos de aprendizaje por refuerzo (RL) en el entorno ScienceWorld. El autor detiene el entrenamiento en el paso 145 de un calendario de 489 pasos para obtener una politica con una tasa de exito de validacion moderada, situada en una banda prefijada del 20-30 %, en lugar de partir de un modelo saturado.

El modelo hereda la arquitectura Phi-3/Phi-4-mini de Microsoft, con aproximadamente 3.836 millones de parametros, y se ha entrenado mediante clonacion de comportamiento sobre 10.457 pares (prompt, respuesta) del conjunto `sw_sft_v3_hash2`. La relevancia de esta ficha es acotada: sirve como referencia para investigadores que trabajan en agentes LLM dentro de entornos simulados y quieran reproducir o comparar arranques de RL, no como modelo de proposito general.

La licencia es MIT y los pesos se distribuyen en safetensors en F32, sin conversion, tal como los guardo el entrenador. El checkpoint alcanza una tasa de exito del 23,33 % en el split `dev` de ScienceWorld (419 de 1796 variaciones) con semilla de muestreo 0, pendiente de confirmacion con semillas adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Phi-3/Phi-4-mini, clases nativas de transformers) |
| Parametros totales | 3.836.021.760 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (longitud maxima de secuencia en entrenamiento: 1792 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en F32) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (195 tensores, F32) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/Phi-4-mini-instruct` (revision `cfbefacb99257ffa30c83adab238a50856ac3083`) y conserva su arquitectura transformer decoder-only con clases nativas de transformers; el autor elimino `config.auto_map` y omitio los ficheros de codigo remoto (`configuration_phi3.py`, `modeling_phi3.py`, `sample_finetune.py`). El ajuste es de parametros completos (full-parameter SFT) mediante clonacion de comportamiento sobre pares (prompt, respuesta), usando el entrenador `fsdp_sft_trainer` de verl (commit `20bd331`, fsdp2) sobre una unica GPU con micro-batch de 4.

El conjunto de datos `sw_sft_v3_hash2` contiene 10.457 filas de ScienceWorld. El calendario completo preveia 3 epocas (489 pasos optimizador, batch global de 64 filas por paso, longitud maxima de 1792 tokens), con optimizador AdamW, learning rate pico de 1e-05, betas [0.9, 0.95], weight decay 0.01, gradient clipping 1 y schedule cosine con warm-up lineal del 10 % (48 pasos). El checkpoint publicado corresponde al paso 145 (0,89 epocas), detenido de forma intencionada con la salida temprana del entrenador; el schedule de learning rate no se acorto, por lo que cada actualizacion hasta el paso 145 es la del run completo. La semilla de entrenamiento fue 1.

## Capacidades

- Generacion de texto conversacional y razonamiento de varios turnos, heredados del modelo base Phi-4-mini-instruct.
- Ejecucion de tareas de agente en el entorno ScienceWorld: el modelo recibe observaciones y produce acciones textuales dentro de episodios de hasta 200 acciones.
- Clonacion de comportamiento sobre trayectorias expertas: imita la politica reflejada en los pares (prompt, respuesta) de `sw_sft_v3_hash2`.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada para este checkpoint.
- Razonamiento multi-paso y planificacion: limitado al dominio ScienceWorld; no se documentan capacidades generales de agente fuera de ese entorno.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Investigacion en aprendizaje por refuerzo para agentes: el checkpoint sirve como politica inicial en experimentos de RL sobre ScienceWorld, ya que su tasa de exito del 23,33 % deja margen de mejora sin partir de un modelo saturado.
- Reproducibilidad de estudios de SFT: permite replicar el arranque exacto del run descrito (paso 145, semilla 1) y comparar contra los otros puntos de partida de la tabla del autor.
- Comparativa de modelos base en entornos simulados: al existir checkpoints equivalentes para Llama-3.2-3B-Instruct y Llama-3.1-8B-Instruct en ALFWorld, WebShop y ScienceWorld, se puede evaluar el efecto del modelo base sobre la tasa de exito inicial.
- Analisis de curvas de aprendizaje: el autor documenta la tasa de exito en los pasos 145 (23,33 %) y 150 (28,62 %), lo que permite estudiar la evolucion temprana del SFT.
- Generacion de trayectorias sinteticas para ScienceWorld: el modelo puede producir secuencias de acciones etiquetadas que sirvan como datos auxiliares o negativos en entrenamientos posteriores.
- Docencia y divulgacion sobre agentes LLM: un checkpoint pequeno (3,8 B parametros) y con licencia MIT facilita demostraciones en entornos academicos sin infraestructura pesada.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son la tasa de exito en ScienceWorld (split `dev`, 1796 variaciones, episodios de hasta 200 acciones, muestreo vLLM con temperatura 0,4, top-p 1, sin top-k):

| Metrica | Resultado |
|---|---|
| Tasa de exito, semilla 0 (paso 145) | 419/1796 = 23,33 % |
| Tasa de exito, semilla 0 (paso 150) | 28,62 % |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en F32: aproximadamente 15,3 GB solo para pesos (3,836 B parametros x 4 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en BF16/FP16: unos 7,7 GB para pesos; en cuantizacion de 8 bits, alrededor de 3,8 GB; en 4 bits, unos 1,9 GB (estimaciones teoricas, no verificadas para este checkpoint).
- GPU recomendadas: A100 40 GB o H100 para F32 sin cuantizar; RTX 4090 (24 GB) o A10G (24 GB) para FP16; RTX 3090/4080 para cuantizaciones de 8 y 4 bits.
- Cabe en GPU de consumo: si, en FP16 en tarjetas de 12 GB o mas con cuantizacion, y en 4 bits en tarjetas de 8 GB.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), vLLM (usado por el autor para la evaluacion), llama.cpp/Ollama mediante conversion a GGUF (no se distribuye GGUF oficial).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

El autor publica puntos de partida equivalentes en otros entornos y modelos base. La comparacion mas directa es dentro de ScienceWorld:

| Modelo | Parametros | Pasos SFT | Epocas | Exito validacion |
|---|---|---:|---:|---|
| Phi-4-mini-instruct-SFT-ScienceWorld (este) | 3,836 B | 145 | 0,89 | 23,33 % (semilla 0) |
| Llama-3.2-3B-Instruct-SFT-ScienceWorld | ~3,2 B | 105 | 0,64 | 25,06 % (semilla 0) |

En otros entornos del mismo estudio:

| Entorno | Modelo | Pasos SFT | Exito validacion (media 3 semillas) |
|---|---|---:|---|
| ALFWorld | Llama-3.2-3B-Instruct | 18 | 13,71 % |
| ALFWorld | Phi-4-mini-instruct | 20 | 18,51 % |
| ALFWorld | Llama-3.1-8B-Instruct | 15 | 21,19 % |
| WebShop | Llama-3.2-3B-Instruct | 25 | 27,17 % |
| WebShop | Phi-4-mini-instruct | 30 | 28,87 % |
| WebShop | Llama-3.1-8B-Instruct | 23 | 24,07 % |

No se dispone de comparaciones con modelos de proposito general (por ejemplo, el propio Phi-4-mini-instruct sin ajustar) en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint deliberadamente incompleto: solo 145 de 489 pasos del calendario SFT; no es un modelo final ni un asistente de proposito general.
- Tasa de exito baja: 23,33 % en ScienceWorld, insuficiente para uso en produccion; su utilidad es exclusivamente como politica inicial de RL.
- Confirmacion pendiente: la tasa de exito solo se ha medido con semilla de muestreo 0; el autor indica que faltan semillas de confirmacion.
- Dominio restringido: entrenado unicamente sobre ScienceWorld; no se documenta comportamiento fuera de ese entorno.
- Idiomas soportados no disponibles; no se garantiza un rendimiento multilingue.
- Riesgo de alucinacion: no evaluado para este checkpoint; hereda los sesgos del modelo base Phi-4-mini-instruct, no documentados en la informacion disponible.
- Licencia MIT: permite uso comercial, pero el modelo base puede tener condiciones adicionales que conviene revisar antes de un despliegue comercial.
- Pesos en F32: el repositorio ocupa 17,8 GB, lo que encarece el almacenamiento y la carga en comparacion con versiones cuantizadas.
- Sin garantias de soporte ni mantenimiento por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wayne-SFT/Phi-4-mini-instruct-SFT-ScienceWorld
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Checkpoint equivalente en ScienceWorld con Llama-3.2-3B-Instruct: https://huggingface.co/wayne-SFT/Llama-3.2-3B-Instruct-SFT-ScienceWorld
- Checkpoint equivalente en ALFWorld con Phi-4-mini-instruct: https://huggingface.co/wayne-SFT/Phi-4-mini-instruct-SFT-ALFWorld
- Checkpoint equivalente en ALFWorld con Llama-3.2-3B-Instruct: https://huggingface.co/wayne-SFT/Llama-3.2-3B-Instruct-SFT-ALFWorld
- Checkpoint equivalente en ALFWorld con Llama-3.1-8B-Instruct: https://huggingface.co/wayne-SFT/Llama-3.1-8B-Instruct-SFT-ALFWorld
- Checkpoint equivalente en WebShop con Phi-4-mini-instruct: https://huggingface.co/wayne-SFT/Phi-4-mini-instruct-SFT-WebShop
- Checkpoint equivalente en WebShop con Llama-3.2-3B-Instruct: https://huggingface.co/wayne-SFT/Llama-3.2-3B-Instruct-SFT-WebShop
- Checkpoint equivalente en WebShop con Llama-3.1-8B-Instruct: https://huggingface.co/wayne-SFT/Llama-3.1-8B-Instruct-SFT-WebShop
