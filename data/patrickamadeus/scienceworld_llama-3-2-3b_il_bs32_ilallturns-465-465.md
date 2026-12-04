# patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32_ILallturns.465.465

## Resumen

scienceworld_Llama-3.2-3B_IL_bs32_ILallturns.465.465 es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio de un entrenamiento de 465 pasos, con batch size 32, realizado sobre el conjunto de datos ScienceWorld, un entorno de texto orientado a tareas cientificas interactivas. El nombre del repositorio codifica los hiperparametros principales: rama "IL" (probablemente imitation learning), batch size 32 y "allturns" (uso de todos los turnos de cada episodio).

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 3B Instruct, con 3.606.752.256 parametros segun los pesos en safetensors. No se trata de un modelo de proposito general nuevo, sino de un artefacto de investigacion: el autor indica explicitamente que solo se publican los pesos, mientras que el estado del optimizador permanece en la maquina de entrenamiento, y que la carpeta `resume/` contiene la configuracion exacta, los hashes del dataset y el commit de git.

Su relevancia es limitada fuera del contexto de investigacion en agentes y aprendizaje por imitacion. Con una sola descarga y cero likes en el momento de la consulta, es un checkpoint de reproducibilidad para el proyecto github.com/patrickamadeus/imagined-experience, no un modelo pensado para despliegue en produccion. Aun asi, resulta util para quien quiera reproducir o inspeccionar experimentos de ajuste fino sobre Llama 3.2 3B en tareas de razonamiento cientifico interactivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), segun modelo base |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; no especificada en la informacion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only de la familia Llama 3.2 con 3.606.752.256 parametros. El ajuste fino se realizo durante 465 pasos con batch size 32, en la rama "IL" (probablemente imitation learning) del repositorio github.com/patrickamadeus/imagined-experience, bajo la ejecucion NR_RUN=srrswil y la rama de codigo repro/srreal. El nombre "ILallturns" sugiere que el entrenamiento utilizo todos los turnos de los episodios de ScienceWorld, un entorno de texto con tareas cientificas interactivas.

No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO adicionales. El autor solo publica los pesos del checkpoint final del schedule (paso 465 de 465); el estado del optimizador no se incluye. La carpeta `resume/` del repositorio contiene la configuracion exacta de entrenamiento, los hashes del dataset y el commit de git, lo que permite la reproducibilidad del experimento. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento en el dominio de tareas cientificas interactivas de ScienceWorld, heredado del ajuste fino.
- Razonamiento multi-turno: el sufijo "allturns" indica entrenamiento sobre todos los turnos de cada episodio, lo que sugiere capacidad para mantener interacciones prolongadas.
- Capacidades heredadas del modelo base Llama 3.2 3B Instruct: generacion de texto, codigo y matematicas basicas, aunque no se documentan explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y multi-step reasoning: plausible por el dominio de entrenamiento (ScienceWorld), pero no documentado formalmente.
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Investigacion en aprendizaje por imitacion para agentes: el checkpoint permite reproducir los experimentos del proyecto imagined-experience y comparar el rendimiento en el paso 465 frente a otros checkpoints del mismo schedule.
- Evaluacion de agentes en ScienceWorld: sirve como politica entrenada para resolver tareas cientificas interactivas del entorno, midiendo la tasa de exito en episodios multi-turno.
- Analisis de ajuste fino sobre Llama 3.2 3B: util para estudiar como evoluciona el comportamiento del modelo base tras 465 pasos de entrenamiento supervisado en un dominio concreto.
- Reproducibilidad de experimentos: junto con la carpeta `resume/` (configuracion, hashes de dataset y commit), permite replicar el entrenamiento en otra maquina.
- Punto de partida para nuevos ajustes: al ser un checkpoint intermedio, puede servir como inicializacion para experimentos posteriores en dominios de razonamiento cientifico.
- Docencia y formacion: ejemplo practico de pipeline de fine-tuning sobre un modelo Llama 3.2 3B con licencia llama3.2, util en cursos de IA open source.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,2 GB en fp16 (tamano del repo en safetensors); en cuantizacion de 8 bits alrededor de 4 GB, y en 4 bits alrededor de 2,5 GB (estimaciones a partir del numero de parametros, no confirmadas por el autor).
- GPU recomendadas: A100, H100 o L40S para inferencia en fp16 sin cuantizar; RTX 4090 o RTX 3090 para fp16 con margen suficiente.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM usando cuantizacion de 8 o 4 bits (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 3070).
- Opciones de despliegue: vLLM, llama.cpp, Ollama, TGI o transformers, siempre que se conviertan los pesos safetensors a GGUF para llama.cpp/Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_IL_bs32_ILallturns.465.465 | 3,6 B | no disponible | llama3.2 | Hugging Face (1 descarga) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K tokens (segun model card oficial) | llama3.2 | Hugging Face (ampliamente disponible) |
| Qwen2.5-3B-Instruct | 3,1 B | 32 K tokens (segun model card oficial) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128 K tokens (segun model card oficial) | MIT | Hugging Face |

La comparativa se basa en caracteristicas conocidas de los modelos alternativos; no se dispone de datos de rendimiento del modelo objeto de esta ficha para comparar benchmarks.

## Limitaciones y advertencias

- Es un checkpoint de investigacion con una sola descarga y cero likes: no hay evidencia de validacion externa ni de uso en produccion.
- Solo se publican los pesos; el estado del optimizador no esta incluido, lo que limita la reanudacion exacta del entrenamiento sin la configuracion de `resume/`.
- No se documentan sesgos conocidos, pero al derivar de Llama 3.2 3B Instruct hereda los sesgos del modelo base.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en dominios cientificos interactivos el riesgo puede ser relevante.
- Limitaciones de contexto e idioma: no documentadas; se desconoce si el ajuste fino degrada el multilingueismo del modelo base.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial y requiere cumplir la politica de uso aceptable de Meta; conviene revisar los terminos antes de cualquier despliegue.
- Caveat para produccion: el entrenamiento se realizo con un schedule corto (465 pasos) y un unico dataset (ScienceWorld), por lo que el rendimiento fuera de ese dominio no esta garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32_ILallturns.465.465
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
