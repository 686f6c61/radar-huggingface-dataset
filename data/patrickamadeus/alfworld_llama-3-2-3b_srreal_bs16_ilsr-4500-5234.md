# patrickamadeus/alfworld_Llama-3.2-3B_SRreal_bs16_ILSR.4500.5234

## Resumen

alfworld_Llama-3.2-3B_SRreal_bs16_ILSR.4500.5234 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct orientado a actuar como agente en ALFWorld, un entorno de texto con tareas de manipulacion domestica (localizar objetos, moverlos, encender aparatos) que exige razonamiento secuencial y planificacion. Lo publica el usuario patrickamadeus, no un laboratorio institucional, y sigue el metodo "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), que combina trayectorias expertas con reflexiones autogeneradas por el propio modelo base a partir de resultados reales de acciones alternativas ejecutadas en el entorno.

El modelo no es un asistente general: es un especialista en el bucle de decision de ALFWorld. Sobre la base Llama 3.2 3B Instruct (3.606.752.256 parametros reales en safetensors) se ha entrenado con 41.872 filas (21.335 expertas y 20.537 de reflexion) durante 4.500 de las 5.234 actualizaciones previstas, es decir, 1,72 epocas. El checkpoint reporta una tasa de exito del 81,2% en 128 episodios de validacion seen.

Su relevancia es metodologica: demuestra que un modelo de 3B, con un ajuste supervisado estandar y datos sinteticos de reflexion filtrados por ejecucion real, alcanza un rendimiento alto en un benchmark de agentes. Es util para quien investigue entrenamiento de agentes con experiencia temprana, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento); contexto nativo de Llama 3.2 3B Instruct: no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no hay GGUF en el repo) |
| Idiomas soportados | no disponible (hereda los de Llama 3.2 3B Instruct; el entrenamiento es en ingles por el entorno ALFWorld) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (repo de 7,2 GB) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct sin modificaciones estructurales: un transformer decoder-only denso con atencion por grupos (GQA) y tokenizador BPE de Llama 3. El ajuste es completo (todos los parametros), en bf16 con gradient checkpointing, mediante LlamaFactory en modo supervisado. Se ejecuto en 4 x A100 40GB con DeepSpeed ZeRO-2 en paralelo de datos, optimizador paged AdamW 8-bit, learning rate 1e-05 con schedule coseno y 3% de warmup, semilla 0, batch de 16 filas por actualizacion (4 por GPU) y longitud maxima de 4.096 tokens.

El dato diferencial esta en el dataset. Las filas expertas provienen de los walkthroughs dorados de los juegos de entrenamiento de ALFWorld incluidos en osunlp/early-experience (21.335 filas). Las 20.537 filas de reflexion se generaron asi: para cada estado experto, el modelo base propuso acciones alternativas, cada una se ejecuto en el entorno y el modelo base escribio 5 reflexiones con el prompt de la seccion 4.3 del paper; se conservo una reflexion solo si era completa, evitaba las palabras prohibidas del release y llevaba al mismo modelo a elegir la accion experta. La perdida se calcula sobre todos los turnos del asistente, de modo que en filas multiturno cada respuesta es objetivo. No se incluye el estado del optimizador, solo los pesos.

## Capacidades

- Generacion de texto y razonamiento secuencial dentro de episodios de ALFWorld (hasta 50 pasos por episodio en la evaluacion).
- Seleccion de acciones de texto en un espacio discreto (ir a, coger, examinar, abrir, encender, limpiar, calentar, enfriar, usar, inventario).
- Planificacion multi-paso con memoria del historial de observaciones dentro de la ventana de 4.096 tokens.
- Capacidad de reflexion sobre resultados de acciones alternativas (entrenada explicitamente con ese tipo de datos).
- Soporte de tool calling / function calling: no disponible como capacidad declarada; el modelo emite acciones en el formato del entorno ALFWorld, no en un protocolo de function calling generico.
- Soporte de agentes: si, es su proposito principal, pero limitado al bucle observacion-accion de ALFWorld.
- Capacidades multilingues: no disponibles como capacidad entrenada; el entrenamiento es en ingles.
- Capacidades especiales (vision, audio, modo thinking explicito): no disponibles.

## Casos de uso

- Investigacion en aprendizaje de agentes: usar el checkpoint como referencia reproducible del metodo Early Experience con Llama 3.2 3B, comparando la curva de checkpoints cada 500 actualizaciones para estudiar el efecto de las reflexiones autogeneradas.
- Baseline en ALFWorld: evaluar variantes de prompt, temperatura o numero de pasos contra este modelo, que reporta 81,2% de exito en validacion seen con temperatura 0,4 y top-p 1,0.
- Generacion de datos de agente: emplear el modelo para producir trayectorias candidatas en ALFWorld que luego se filtren por ejecucion real, replicando el pipeline de reflexion del paper.
- Estudio de destilacion de reflexiones: analizar como un modelo de 3B internaliza reflexiones escritas por si mismo y si ese sesgo mejora la seleccion de accion frente al ajuste solo con datos expertos.
- Prototipado de entornos textuales: adaptar el formato de accion a otros mundos de texto con estructura similar (inventario, localizaciones, contenedores) y medir la transferencia.
- Docencia y divulgacion: ejemplo compacto y ejecutable en una sola GPU de como se entrena un agente con SFT y datos sinteticos verificados por entorno.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| ALFWorld valid_seen (128 episodios, max. 50 pasos, temperatura 0,4, top-p 1,0) | Tasa de exito | 81,2% |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otras tareas de proposito general. El autor advierte que no existe un conjunto de validacion separado: los checkpoints se comparan sobre el mismo conjunto de test, por lo que la puntuacion del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM para inferencia en bf16 o fp16: aproximadamente 7,2 GB solo de pesos, mas cache KV y overhead; en la practica, 10-12 GB para secuencias de hasta 4.096 tokens.
- VRAM en cuantizacion de 8 bits: alrededor de 4 GB de pesos, con 6-8 GB totales estimados; en 4 bits, unos 2,5 GB de pesos. Estas cifras son estimaciones, no datos publicados por el autor.
- GPU recomendadas: A100 40GB u H100 para entrenamiento o evaluacion a gran escala; RTX 4090, RTX 3090 o A6000 suficientes para inferencia en bf16.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con holgura en bf16, y en tarjetas de 12 GB con cuantizacion.
- Opciones de despliegue: vLLM o TGI para servir en bf16; llama.cpp u Ollama requeririan convertir los pesos a GGUF, conversion no publicada en el repo. Para el bucle de agente conviene un servidor compatible con la API de OpenAI y un orquestador que ejecute las acciones en ALFWorld.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld valid_seen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRreal_bs16_ILSR.4500.5234 | 3,6B | 4.096 (entrenamiento) | 81,2% | llama3.2 | Hugging Face, 42 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | contexto nativo no disponible | no disponible (sin ajuste a ALFWorld) | llama3.2 | Hugging Face, ampliamente disponible |
| Otros checkpoints de la misma familia patrickamadeus | no disponible | no disponible | no disponible | llama3.2 | Hugging Face |

No se dispone de datos publicados en la informacion proporcionada para comparar con otros agentes de ALFWorld (por ejemplo, variantes basadas en modelos de 7B u 8B) ni con la linea ReAct o Reflexion sobre los mismos modelos base.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta entrenado para el formato de accion y observacion de ALFWorld; fuera de ese bucle su calidad como asistente general no esta medida y probablemente degrade respecto a Llama 3.2 3B Instruct.
- Evaluacion optimista: no hay conjunto de validacion separado del de test, y el checkpoint publicado es el mejor de la curva, lo que infla la cifra de 81,2%.
- Checkpoint incompleto: corresponde a la actualizacion 4.500 de 5.234; no es el modelo al final del schedule.
- Sesgos: hereda los del corpus de Llama 3.2 y los del ingles como unico idioma de entrenamiento; no se documentan evaluaciones de sesgo.
- Alucinacion: en entornos de agente el fallo tipico es proponer acciones no validas o asumir estados no observados; el filtrado por ejecucion real del entrenamiento mitiga pero no elimina este riesgo.
- Licencia: Llama 3.2 Community License impone restricciones de uso comercial, obligaciones de atribucion ("Built with Llama") y politicas de uso aceptable; revisar antes de cualquier despliegue productivo.
- Reproducibilidad: solo se publican pesos, no el estado del optimizador, lo que impide reanudar el entrenamiento exactamente.
- Idiomas: no hay evidencia de rendimiento en castellano ni en tareas multilingues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRreal_bs16_ILSR.4500.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper del metodo: Agent Learning via Early Experience (Zhang et al.), arXiv 2510.08558, https://arxiv.org/abs/2510.08558
- Dataset: osunlp/early-experience, https://huggingface.co/datasets/osunlp/early-experience
- ALFWorld: https://alfworld.github.io/
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
