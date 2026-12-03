# patrickamadeus/alfworld_Llama-3.2-3B_SRreal_bs16_ILSR.1500.5234

## Resumen

alfworld_Llama-3.2-3B_SRreal_bs16_ILSR.1500.5234 es un ajuste fino completo del modelo meta-llama/Llama-3.2-3B-Instruct orientado a actuar como agente en el entorno ALFWorld, un banco de pruebas de tareas de manipulacion de objetos en texto basado en TextWorld. Lo desarrolla el usuario de Hugging Face patrickamadeus y se enmarca en la metodologia "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), que combina datos expertos con reflexiones autogeneradas por el propio modelo base a partir de resultados reales de acciones alternativas ejecutadas en el entorno.

El modelo parte de la arquitectura Llama 3.2 de 3.606.752.256 parametros (3B) con ventana de contexto nativa de 128.000 tokens en la familia Llama 3.2, aunque el entrenamiento se realizo con longitud maxima de 4.096 tokens. Se trata de un checkpoint intermedio: la actualizacion 1.500 de una programacion de 5.234 actualizaciones, equivalente a 0,57 epocas sobre 41.872 filas de entrenamiento. El autor publica solo los pesos, sin estado del optimizador, lo que limita su uso para reanudar el entrenamiento.

Su relevancia es acotada y experimental: no es un modelo de proposito general, sino un artefacto de investigacion para estudiar como el aprendizaje por experiencia temprana mejora la tasa de exito de agentes en tareas de planificacion y navegacion de entornos. El unico resultado reportado es una tasa de exito del 75,8% sobre 128 episodios de la particion valid_seen de ALFWorld, sin conjunto de validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; entrenado con maximo de 4.096 tokens |
| Tipos de cuantizacion | no disponible (el repositorio solo contiene safetensors en bf16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) completo de Llama-3.2-3B-Instruct, un transformer decoder-only denso con atencion causal estandar, sin mecanismos de mezcla de expertos ni atencion lineal. El entrenamiento se realizo con LlamaFactory en bf16, con gradient checkpointing, sobre 4 GPU A100 de 40 GB con DeepSpeed ZeRO-2 en paralelo de datos. Se uso el optimizador paged AdamW de 8 bits con tasa de aprendizaje 1e-05, programacion coseno con 3% de calentamiento y semilla 0. El lote fue de 16 filas por actualizacion (4 por GPU) con longitud maxima de 4.096 tokens, y la perdida se calculo sobre cada turno del asistente en filas multiturno.

El conjunto de entrenamiento combina 21.335 filas expertas extraidas de las partidas de entrenamiento de ALFWorld (osunlp/early-experience, subcarpeta alfworld), derivadas de las soluciones doradas integradas en las partidas, con 20.537 filas de reflexion generadas por el propio modelo base. Para generar estas reflexiones, para cada estado experto el modelo propuso acciones alternativas, cada una se ejecuto en el entorno y el modelo escribio cinco reflexiones con el prompt de la seccion 4.3 del articulo; una reflexion se conservaba si era completa, evitaba las palabras prohibidas del release y llevaba al mismo modelo a la accion experta, usando la primera valida y descartando estados sin ninguna. El checkpoint publicado corresponde a la actualizacion 1.500 de 5.234, es decir, 0,57 epocas sobre las 41.872 filas totales.

## Capacidades

- Generacion de texto y razonamiento paso a paso en el dominio de tareas de ALFWorld: localizar objetos, navegar entre habitaciones, transformar objetos (calentar, enfriar, limpiar) y depositarlos en receptaculos.
- Planificacion de acciones multi-paso en episodios de hasta 50 pasos, con formato de acciones textuales propio del entorno TextWorld.
- Seguimiento de instrucciones en lenguaje natural que describen objetivos compuestos.
- Capacidad de reflexion sobre acciones alternativas, heredada del proceso de generacion de datos, que puede emplearse para justificar decisiones.
- No se documenta soporte de tool calling ni function calling en el entorno de ejecucion.
- No se documenta soporte de agentes genericos fuera de ALFWorld.
- Capacidades multilingues: no disponibles; el modelo base Llama 3.2 soporta varios idiomas, pero no hay evaluacion en este ajuste.
- No dispone de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Investigacion en aprendizaje por refuerzo y agentes: servir como linea base o punto de comparacion para estudiar el efecto de las reflexiones autogeneradas frente a entrenamiento solo con datos expertos, dado que el autor publica checkpoints intermedios con la misma receta.
- Evaluacion de agentes en entornos textuales: ejecutar el modelo sobre la particion valid_seen de ALFWorld con los mismos parametros de decodificacion reportados (temperatura 0,4, top-p 1,0, maximo 50 pasos) para reproducir la tasa de exito del 75,8%.
- Generacion de trayectorias sinteticas: usar el modelo para producir episodios de interaccion en ALFWorld que alimenten posteriores procesos de destilacion o filtrado de datos.
- Estudio de robustez ante acciones invalidas: analizar como el modelo recupera el estado tras comandos rechazados por el entorno, gracias a las filas de reflexion incluidas en el entrenamiento.
- Docencia y demostraciones de agentes LLM: el tamano de 3B permite desplegarlo en una unica GPU para clases o talleres sobre planificacion con modelos de lenguaje.
- Analisis de contaminacion de datos: comparar el rendimiento en partidas vistas frente a no vistas, dado que el autor advierte que el checkpoint se selecciono sobre el mismo conjunto de prueba.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| ALFWorld valid_seen (128 episodios) | Tasa de exito | 75,8% |

No se han publicado otros resultados de benchmarks en la informacion disponible. El autor advierte que no existe conjunto de validacion separado y que el checkpoint se eligio comparando sobre el mismo conjunto de prueba, por lo que la cifra es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas activaciones y cache KV; en la practica, entre 8 y 10 GB para secuencias de 4.096 tokens.
- En cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits: alrededor de 2 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: A100 40 GB u H100 para reproducir el entrenamiento; para inferencia, RTX 4090, RTX 3090, L40S o A10G son suficientes.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en bf16, y en 6-8 GB con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama requieren conversion previa a los formatos respectivos, ya que el repositorio solo contiene safetensors; transformers con PyTorch es la via directa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (alfworld_Llama-3.2-3B_SRreal) | 3,6B | 128k (entrenado a 4k) | 75,8% en valid_seen | llama3.2 | Pesos safetensors en HF |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | no disponible en ALFWorld sin ajuste | llama3.2 | Pesos oficiales en HF |
| Modelos de la familia early-experience de osunlp | no disponible | no disponible | no disponible | no disponible | Dataset y recetas en osunlp/early-experience |

No se dispone de datos publicados de otros ajustes comparables en ALFWorld dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde a la actualizacion 1.500 de 5.234, por lo que no representa el modelo final de la programacion de entrenamiento.
- Sin estado del optimizador: no es posible reanudar el entrenamiento desde este repositorio.
- Seleccion optimista: el checkpoint se eligio sobre el mismo conjunto de prueba (valid_seen), sin validacion independiente, lo que infla la metrica reportada.
- Dominio muy restringido: el modelo esta especializado en ALFWorld y no se ha evaluado en tareas generales de texto, codigo o matematicas; su uso fuera del entorno probablemente degrade su calidad.
- Riesgo de alucinacion de acciones: puede emitir comandos no validos en el entorno, aunque las filas de reflexion deberian mitigarlo parcialmente.
- Idiomas: no hay evaluacion multilingue; se desconoce el comportamiento fuera del ingles.
- Licencia llama3.2: el uso comercial esta sujeto a la Llama 3.2 Community License, que incluye restricciones de escala (clausula de 700 millones de usuarios mensuales) y obligaciones de atribucion.
- Sin versiones cuantizadas oficiales: cualquier despliegue en llama.cpp u Ollama requiere conversion y validacion propias.
- Sesgos: no documentados por el autor; hereda los del modelo base Llama 3.2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRreal_bs16_ILSR.1500.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Articulo de referencia (Agent Learning via Early Experience): https://arxiv.org/abs/2510.08558
- Dataset osunlp/early-experience: https://huggingface.co/datasets/osunlp/early-experience
- ALFWorld (entorno y benchmark): https://alfworld.github.io/
