# patrickamadeus/alfworld_Llama-3.2-3B_SRreal_bs16_ILSR.2500.5234

## Resumen

alfworld_Llama-3.2-3B_SRreal_bs16_ILSR.2500.5234 es un ajuste fino completo (full fine-tune) de meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus para actuar como agente en el entorno ALFWorld, un benchmark de tareas de manipulacion de objetos en texto basado en TextWorld. El modelo no es un asistente generalista: esta especializado en resolver episodios de ALFWorld mediante razonamiento multi-paso y llamadas a acciones del entorno.

El entrenamiento sigue el metodo "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558) y combina 21.335 filas de trayectorias expertas con 20.537 filas de reflexiones generadas por el propio modelo base a partir de resultados reales de acciones alternativas. Los pesos publicados corresponden a la actualizacion 2.500 de un calendario de 5.234, es decir, aproximadamente 0,96 epocas sobre 41.872 filas de entrenamiento.

La relevancia de esta ficha es acotada: se trata de un checkpoint intermedio de investigacion, con 41 descargas y sin pipeline declarado, orientado a reproducir experimentos de agentes con experiencia temprana. Su interes tecnico esta en el protocolo de generacion de reflexiones y en la tasa de exito reportada del 75,8% sobre 128 episodios de validacion, no en su uso como modelo conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 (3,6 mil millones) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento); contexto nativo de Llama 3.2 3B: 131.072 tokens |
| Tipos de cuantizacion | no disponible en la model card; al ser pesos safetensors en bf16, admite cuantizacion posterior a GGUF/AWQ/GPTQ con herramientas externas |
| Idiomas soportados | no disponible (hereda el perfil multilingue de Llama 3.2, sin evaluacion especifica) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only denso con atencion por grupos (GQA) y RoPE, y se somete a un ajuste fino supervisado de todos los parametros con LlamaFactory en bf16 y gradient checkpointing. El entrenamiento se ejecuto en 4 GPU A100 de 40 GB con DeepSpeed ZeRO-2 en paralelo de datos, optimizador paged AdamW de 8 bits, tasa de aprendizaje 1e-05 con calendario coseno y 3% de warmup, semilla 0, lote de 16 filas por actualizacion (4 por GPU) y longitud maxima de 4.096 tokens. La funcion de perdida se aplica a cada turno del asistente, de modo que en las filas multi-turno todas las respuestas son objetivo.

El dato mas distintivo es la construccion del corpus de reflexiones. Para cada estado experto, el modelo base propuso acciones alternativas, cada una se ejecuto en el entorno y el modelo escribio cinco reflexiones con el prompt de la seccion 4.3 del paper. Una reflexion se conservaba si era completa, evitaba las palabras prohibidas del release y llevaba al mismo modelo a la accion experta; se usaba la primera valida y se descartaba el estado si ninguna lo era. El resultado son 20.537 filas de reflexion que se mezclan con las 21.335 filas expertas de los walkthroughs dorados de ALFWorld. No se documento ninguna innovacion arquitectonica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto y razonamiento secuencial orientado a la resolucion de tareas de manipulacion de objetos en ALFWorld.
- Emision de acciones del entorno en el formato esperado por ALFWorld (comandos de navegacion y manipulacion).
- Razonamiento multi-paso con planificacion implicita a lo largo de hasta 50 pasos por episodio.
- Autoreflexion: el modelo fue entrenado con reflexiones generadas por si mismo sobre resultados reales de acciones alternativas.
- Soporte de conversaciones multi-turno dentro de un episodio (cada respuesta es objetivo de entrenamiento).
- Herencia de las capacidades del modelo base Llama-3.2-3B-Instruct (generacion general, codigo basico, multilingue), aunque no se han evaluado ni garantizado tras el ajuste.
- No se documenta soporte de tool calling generico, vision ni audio.

## Casos de uso

- Investigacion en aprendizaje de agentes: reproducir el experimento de "early experience" comparando este checkpoint con el modelo base sin ajustar sobre los mismos 128 episodios de validacion.
- Evaluacion de agentes en entornos textuales: usar el modelo como politica base en ALFWorld para medir tasas de exito, numero de pasos y tipos de fallo.
- Generacion de datos de reflexion: emplear el modelo para producir reflexiones sobre trayectorias y filtrarlas con el mismo criterio del autor (completitud, palabras prohibidas, convergencia a la accion experta).
- Estudio de ajuste fino completo en modelos pequenos: analizar el efecto de 2.500 actualizaciones sobre un modelo de 3,6 mil millones de parametros con un presupuesto de 4 GPU A100.
- Linea base para comparativas de metodos de agente: confrontar este checkpoint con variantes de RL, imitacion pura o prompting few-shot en el mismo benchmark.
- Prototipado de entornos TextWorld personalizados: adaptar el formato de acciones para probar la transferibilidad del ajuste a dominios similares.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Condiciones |
|---|---|---|---|
| ALFWorld valid_seen | Tasa de exito | 75,8% | 128 episodios, maximo 50 pasos, temperatura 0,4, top-p 1,0, semillas de worker 1000+ |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor advierte que no existe conjunto de validacion separado: los checkpoints se comparan sobre el mismo conjunto de test, por lo que la puntuacion del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 9 y 12 GB para contextos de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB.
- GPU recomendadas: A100 40 GB u H100 para reproducir el entrenamiento; para inferencia basta una RTX 4090 (24 GB) o incluso una RTX 3060 de 12 GB en bf16 con contexto reducido.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 4 u 8 bits, y en 12 GB o mas en bf16.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama tras convertir los pesos a GGUF; el autor no documenta ninguna integracion especifica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (alfworld_Llama-3.2-3B_SRreal_bs16_ILSR.2500.5234) | 3,6 B | 4.096 tokens en entrenamiento | 75,8% exito en valid_seen (128 episodios) | llama3.2 | Hugging Face, 41 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2 B | 131.072 tokens | no disponible en la informacion proporcionada | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de agente ALFWorld de la literatura (p. ej. variantes del paper arXiv 2510.08558) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de terceros en la informacion proporcionada; la comparacion con el modelo base requeriria ejecutar la misma evaluacion, que el autor no reporta.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde a la actualizacion 2.500 de 5.234, por lo que no representa el resultado final del calendario de entrenamiento.
- Sin conjunto de validacion independiente: la tasa del 75,8% es optimista al haberse seleccionado el mejor checkpoint sobre el mismo test.
- Especializacion estrecha: el ajuste esta orientado a ALFWorld y puede degradar el comportamiento conversacional general del modelo base.
- Riesgo de alucinacion de acciones: el modelo puede emitir comandos no validos en el entorno, lo que provoca fallos de episodio.
- Sesgos: no documentados por el autor; se heredan los del corpus de Llama 3.2 y los de los walkthroughs de ALFWorld.
- Idiomas: no se declara evaluacion multilingue; el entrenamiento se realizo sobre texto en ingles del benchmark.
- Licencia llama3.2: el uso comercial esta sujeto a la Llama 3.2 Community License, con obligaciones de atribucion y restricciones de uso aceptable; conviene revisar los terminos antes de cualquier despliegue productivo.
- Sin estado del optimizador: solo se publican pesos, lo que impide reanudar el entrenamiento desde este punto.
- Sin pipeline declarado ni demo: no hay inferencia lista para usar; el integrador debe construir el bucle de agente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRreal_bs16_ILSR.2500.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper del metodo (Agent Learning via Early Experience): https://arxiv.org/abs/2510.08558
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Benchmark ALFWorld: https://alfworld.github.io/
