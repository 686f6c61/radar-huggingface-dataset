# patrickamadeus/alfworld_Llama-3.2-3B_IL_bs16_IL.5000.5234

## Resumen

alfworld_Llama-3.2-3B_IL_bs16_IL.5000.5234 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct orientado a actuar como agente en ALFWorld, un entorno de texto con tareas de manipulacion domestica (buscar objetos, moverlos, examinarlos y combinarlos). Lo publica el usuario patrickamadeus en Hugging Face y se enmarca en el metodo "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), usando el conjunto de datos osunlp/early-experience. El modelo aprende por imitacion sobre las trayectorias expertas (gold walkthroughs) que acompanan a los juegos de entrenamiento de ALFWorld.

Se trata de un transformer decoder-only de 3.606.752.256 parametros (3B de la familia Llama 3.2 Instruct), sin mezcla de expertos, con ventana de contexto de 4.096 tokens segun la configuracion de entrenamiento. El checkpoint publicado corresponde a la actualizacion 5.000 de un calendario de 5.234 actualizaciones, es decir, 3,75 epocas sobre 21.335 filas de entrenamiento. Se distribuye unicamente como pesos en safetensors (7,2 GB de repositorio), sin estado del optimizador.

Su relevancia es acotada y experimental: no es un modelo de proposito general, sino un artefacto de investigacion para estudiar como el ajuste por imitacion sobre experiencias expertas mejora la tasa de exito de agentes en entornos textuales. El autor reporta una tasa de exito del 78,9 % en 128 episodios del split valid_seen de ALFWorld, aunque sin conjunto de validacion separado, por lo que la cifra es optimista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no se han publicado variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (el modelo base soporta varios idiomas, pero la model card no lo declara y el ajuste es sobre texto en ingles de ALFWorld) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atencion causal estandar, sin innovaciones de atencion lineal ni estado recurrente. El ajuste es completo (todos los parametros), en bf16, con gradient checkpointing, sobre 4 x A100 de 40 GB en paralelo de datos con DeepSpeed ZeRO-2. El optimizador es paged AdamW de 8 bits con learning rate 1e-05, calendario coseno con 3 % de warmup y semilla 0. El lote es de 16 filas por actualizacion (4 por GPU) con longitud maxima de 4.096 tokens, y la perdida se calcula sobre todos los turnos del asistente de cada fila (las filas multiturno tienen como objetivo cada respuesta).

Los datos son las filas expertas de los juegos de entrenamiento de ALFWorld publicados en osunlp/early-experience (carpeta alfworld/), derivadas de los recorridos oro integrados en los propios juegos: 21.335 filas, equivalentes a 3,75 epocas en el calendario de 5.234 actualizaciones. El checkpoint publicado esta en la actualizacion 5.000. La evaluacion se hizo sobre 128 episodios del split valid_seen de ALFWorld, muestreados como en la validacion de verl-agent (semillas de worker 1000+), con un maximo de 50 pasos, temperatura 0,4 y top-p 1,0. No hay conjunto de validacion separado del de test, de modo que la seleccion de checkpoint se hizo sobre el mismo conjunto que se reporta.

## Capacidades

- Generacion de texto y razonamiento paso a paso dentro de entornos textuales, heredada del modelo base Llama 3.2 3B Instruct.
- Planificacion de acciones de agente en ALFWorld: navegar entre ubicaciones, localizar objetos, recogerlos, examinarlos, calentarlos, enfriarlos, limpiarlos y depositarlos.
- Seguimiento de instrucciones multiturno: el entrenamiento cubre todos los turnos del asistente, no solo la respuesta final.
- Formato de accion textual propio de ALFWorld (comandos como go to, take, put, examine), aprendido por imitacion de las trayectorias expertas.
- Capacidad de tool calling / function calling: no documentada en la model card; el modelo base la soporta parcialmente, pero el ajuste no la refuerza.
- Razonamiento multi-paso y agentes: si, es su proposito principal, con horizonte de hasta 50 pasos en la evaluacion.
- Capacidades multilingues: no documentadas; el ajuste se realiza sobre texto en ingles de ALFWorld.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion en aprendizaje de agentes: servir como linea base de imitacion sobre experiencias expertas para comparar con metodos de RL o de "early experience" en ALFWorld, usando la tasa de exito como metrica.
- Evaluacion de generalizacion en entornos textuales: ejecutar el modelo sobre los splits valid_seen y valid_unseen de ALFWorld para medir la brecha entre juegos vistos y no vistos.
- Destilacion de politicas expertas: emplear las trayectorias generadas por este modelo como datos sinteticos para entrenar agentes mas pequenos o para aumentar el conjunto de experiencias.
- Reproducibilidad de experimentos: al publicarse los pesos exactos de la actualizacion 5.000, permite reproducir el resultado del 78,9 % con la configuracion de evaluacion descrita (temperatura 0,4, top-p 1,0, 50 pasos).
- Estudio de sobreajuste en agentes: comparar checkpoints intermedios (cada 500 actualizaciones) para analizar como evoluciona la tasa de exito con las epocas.
- Prototipado de asistentes de manipulacion simbolica: como paso previo a entornos mas realistas, el modelo demuestra el formato de interaccion accion-observacion que luego se traslada a robots o simuladores.
- Docencia: ejemplo didactico de ajuste fino completo con LlamaFactory y DeepSpeed ZeRO-2 sobre un conjunto de datos de agentes de 21.335 filas.

## Benchmarks y rendimiento

| Benchmark | Resultado | Configuracion |
|---|---|---|
| ALFWorld valid_seen (128 episodios) | 78,9 % de tasa de exito | maximo 50 pasos, temperatura 0,4, top-p 1,0, checkpoint 5.000/5.234 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de proposito general en la informacion disponible. La cifra de ALFWorld es optimista segun el propio autor, porque el checkpoint se selecciono sobre el mismo conjunto que se reporta y no existe validacion separada.

## Requisitos de hardware

- VRAM estimada en bf16: unos 7,2 GB solo para los pesos, mas overhead de activaciones y cache KV; en la practica, 10-12 GB para inferencia con contexto de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: unos 3,6-4 GB de pesos; en 4 bits, unos 2 GB.
- GPU de datacenter: A100 40 GB o 80 GB, H100, L40S; el entrenamiento se realizo con 4 x A100 40 GB.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 sin problemas, y en RTX 3090, 4080 o 4070 Ti en cuantizacion de 8 o 4 bits.
- Opciones de despliegue: vLLM y TGI para servicio en bf16; llama.cpp u Ollama si se generan cuantizaciones GGUF a partir de los pesos safetensors (no publicadas por el autor); el propio entorno ALFWorld requiere un servidor de inferencia compatible con la API de chat.
- Latencia y throughput: no disponibles. Al ser un modelo de 3B, se espera un throughput alto en A100/H100, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_IL_bs16_IL.5000.5234 | 3,6 B | 4.096 | Agente ALFWorld (imitacion) | llama3.2 | Hugging Face, 37 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K | Proposito general, chat | llama3.2 | Hugging Face, ampliamente disponible |
| Agentes ALFWorld basados en RL (por ejemplo, los de verl-agent) | variable | variable | Agente ALFWorld | variable | Repositorios de investigacion |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada. La comparacion con el modelo base es estructural: el ajuste reduce el contexto efectivo a 4.096 tokens y especializa el comportamiento en ALFWorld a costa de capacidades generales.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta ajustado para el formato de acciones de ALFWorld; fuera de ese entorno su comportamiento no esta caracterizado y probablemente degrade sus capacidades generales respecto al modelo base.
- Evaluacion optimista: el checkpoint se selecciono sobre el mismo conjunto de test (valid_seen, 128 episodios) sin validacion separada, por lo que el 78,9 % no es una estimacion insesgada.
- Muestra de evaluacion pequena: 128 episodios implican un error de muestreo apreciable en la tasa de exito.
- Sesgos: no documentados por el autor; hereda los sesgos del modelo base Llama 3.2, aunque el ajuste sobre texto de ALFWorld reduce su exposicion.
- Alucinacion: en entornos de agente, el riesgo se manifiesta como acciones invalidas o bucles; no se han publicado analisis de modos de fallo.
- Contexto limitado a 4.096 tokens, muy por debajo de los 128 K del modelo base; las trayectorias largas pueden truncarse.
- Idioma: el ajuste se realiza sobre texto en ingles de ALFWorld; el rendimiento en castellano no esta documentado.
- Licencia llama3.2: el uso comercial esta sujeto a la Llama 3.2 Community License, con obligaciones de atribucion ("Built with Llama") y restricciones de la licencia de Meta; conviene revisar los terminos antes de un despliegue en produccion.
- Sin estado del optimizador ni cuantizaciones publicadas: no se puede reanudar el entrenamiento desde el checkpoint ni desplegar directamente en formatos ligeros sin conversion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IL_bs16_IL.5000.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper del metodo: Agent Learning via Early Experience (Zhang et al.), https://arxiv.org/abs/2510.08558
- Conjunto de datos: https://huggingface.co/datasets/osunlp/early-experience
- ALFWorld: https://alfworld.github.io/
- LlamaFactory: https://github.com/hiyouga/LLaMA-Factory
- verl-agent: https://github.com/langfengQ/verl-agent
