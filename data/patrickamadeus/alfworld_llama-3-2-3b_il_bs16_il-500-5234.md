# patrickamadeus/alfworld_Llama-3.2-3B_IL_bs16_IL.500.5234

## Resumen

El modelo `alfworld_Llama-3.2-3B_IL_bs16_IL.500.5234` es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` orientado a actuar como agente en el entorno ALFWorld, un benchmark de tareas de manipulacion de texto donde el agente debe navegar por habitaciones, interactuar con objetos y completar objetivos en lenguaje natural. Lo publica el usuario patrickamadeus en Hugging Face y se enmarca en el trabajo "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), usando el dataset `osunlp/early-experience`.

Se trata de un modelo de 3.606.752.256 parametros (un transformer decoder-only denso de la familia Llama 3.2) entrenado mediante aprendizaje por imitacion sobre 21.335 filas expertas extraidas de las partidas de entrenamiento de ALFWorld. El checkpoint publicado corresponde a la actualizacion 500 de un calendario de 5.234 actualizaciones, es decir, aproximadamente 0,37 epocas sobre el conjunto de entrenamiento, y reporta una tasa de exito del 78,9% en 128 episodios de la particion `valid_seen`.

Su relevancia es acotada pero clara: sirve como referencia reproducible de un agente Llama 3.2 de 3B entrenado con imitacion para ALFWorld, util para investigadores que estudian agentes basados en modelos de lenguaje, aprendizaje por experiencia temprana y evaluacion de politicas en entornos textuales. No es un modelo de proposito general, sino un artefacto de investigacion con un dominio muy especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento; contexto nativo de Llama 3.2 3B no indicado en la informacion) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (el modelo base Llama 3.2 soporta varios idiomas, pero la model card no lo detalla) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only denso de aproximadamente 3,6 mil millones de parametros. El ajuste es completo (todos los parametros), en bf16, con gradient checkpointing, usando LlamaFactory para el supervised fine-tuning sobre 4 x A100 de 40 GB con DeepSpeed ZeRO-2 en paralelo de datos. El optimizador es paged AdamW de 8 bits con learning rate 1e-05, calendario coseno con 3% de warmup y semilla 0. El lote es de 16 filas por actualizacion (4 por GPU) y la longitud maxima de secuencia es de 4.096 tokens.

Los datos de entrenamiento son las 21.335 filas expertas liberadas del dataset `osunlp/early-experience` (subcarpeta `alfworld/`), generadas a partir de los walkthroughs dorados incluidos en las partidas de entrenamiento de ALFWorld. La perdida se calcula sobre cada turno del asistente en cada fila, de modo que en las filas multi-turno todas las respuestas son objetivos de entrenamiento. El checkpoint publicado corresponde a la actualizacion 500 de 5.234 programadas, es decir, unas 0,37 epocas. Se guardaron checkpoints cada 500 actualizaciones y el ultimo, y cada uno se evaluo con el mismo protocolo. No se incluye el estado del optimizador, solo los pesos.

La metodologia subyacente es "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), que estudia como los agentes pueden aprender de experiencia temprana. En este caso concreto, la variante es aprendizaje por imitacion sobre trayectorias expertas, sin RLHF ni DPO indicados en la model card.

## Capacidades

- Generacion de texto y razonamiento de proposito general heredados de Llama 3.2 3B Instruct.
- Actuacion como agente en ALFWorld: interpreta observaciones textuales del entorno y emite comandos de navegacion y manipulacion de objetos.
- Razonamiento multi-paso dentro de un episodio: el entrenamiento cubre turnos encadenados hasta un maximo de 50 pasos por episodio en evaluacion.
- Seguimiento de instrucciones en formato conversacional multi-turno, ya que la perdida se aplica a cada turno del asistente.
- Capacidades multilingues: no disponibles de forma especifica; el modelo base tiene cobertura multilingue, pero el ajuste esta orientado a un entorno en ingles.
- Tool calling / function calling: no disponible de forma explicita; el modelo emite acciones en el formato de ALFWorld, no llamadas a funciones genericas.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion en agentes basados en modelos de lenguaje: sirve como politica de referencia entrenada por imitacion para comparar con metodos de RL o de experiencia temprana en ALFWorld, gracias a que el checkpoint y el protocolo de evaluacion estan documentados.
- Reproduccion de experimentos de "Agent Learning via Early Experience": el modelo permite verificar la tasa de exito reportada (78,9%) sobre `valid_seen` con los mismos parametros de decodificacion (temperatura 0,4, top-p 1,0, maximo 50 pasos).
- Estudio de escalado de datos expertos: al conocer el numero exacto de filas (21.335) y el punto del calendario (actualizacion 500 de 5.234), se puede analizar el efecto de entrenar con fracciones pequenas de datos expertos.
- Generacion de trayectorias sinteticas para aumento de datos: el modelo puede producir walkthroughs plausibles en ALFWorld que luego se filtran y se usan como datos de entrenamiento adicionales.
- Evaluacion de robustez de agentes: al ser un ajuste fino de un modelo pequeno (3B), permite medir como se degrada la tasa de exito con distintas temperaturas, longitudes de episodio o variaciones del entorno.
- Docencia y prototipado de agentes textuales: su tamano (7,2 GB en safetensors) y su licencia Llama 3.2 lo hacen manejable en laboratorios con pocos recursos para demostrar el ciclo observacion-accion en entornos tipo textworld.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| ALFWorld `valid_seen` (128 episodios, max. 50 pasos, temp. 0,4, top-p 1,0) | Tasa de exito | 78,9% |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; con contexto de 4.096 tokens conviene prever 10-12 GB en total.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, alrededor de 2 GB, aunque no se publican variantes cuantizadas oficiales.
- GPU recomendadas: A100 40GB (la misma configuracion usada en entrenamiento) o H100 para lotes grandes; RTX 4090, RTX 3090 o RTX 4080 son suficientes para inferencia en bf16 con un solo usuario.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bf16, y en tarjetas con 8 GB si se cuantiza.
- Opciones de despliegue: vLLM o TGI para servido con throughput alto; llama.cpp u Ollama si se generan pesos GGUF a partir de los safetensors; transformers con `device_map` para prototipado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_IL_bs16_IL.500.5234 | 3,6B | 4.096 (entrenamiento) | Agente ALFWorld por imitacion | llama3.2 | Hugging Face, 37 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128K (nativo) | Instrucciones generales | llama3.2 | Hugging Face, ampliamente usado |
| Otros ajustes ALFWorld sobre Llama 3.2 3B del mismo autor | no disponible | no disponible | Agente ALFWorld | llama3.2 | no disponible |
| Agentes ALFWorld con modelos de mayor tamano (p. ej. Llama 3.1 8B o 70B) | no disponible | no disponible | Agente ALFWorld | variable | no disponible |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo esta ajustado para ALFWorld y no se ha validado como modelo de proposito general; su uso fuera de ese entorno puede degradar las capacidades del base.
- Evaluacion optimista: no hay conjunto de validacion separado; los checkpoints se comparan sobre el mismo conjunto de test (`valid_seen`), por lo que la tasa de exito del mejor checkpoint esta sesgada al alza.
- Solo se publica el checkpoint de la actualizacion 500 de 5.234 (0,37 epocas); no es el modelo final del calendario y puede estar infraentrenado respecto al objetivo.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar comandos inexistentes o acciones no validas en el entorno, que el simulador rechazara.
- Sesgos: no se documentan analisis de sesgo; al derivar de Llama 3.2 Instruct, hereda los sesgos del modelo base y de los datos expertos de ALFWorld.
- Idiomas: el ajuste se realiza sobre un entorno en ingles; no se garantiza un buen comportamiento en castellano ni en otros idiomas.
- Licencia llama3.2: el uso comercial esta sujeto a los terminos de la licencia de Llama 3.2, que incluyen restricciones y obligaciones de atribucion; conviene revisarla antes de cualquier despliegue productivo.
- Sin estado del optimizador: no se puede reanudar el entrenamiento desde este checkpoint tal cual.
- Sin datos de latencia, throughput ni cuantizaciones oficiales: cualquier estimacion de produccion requiere medicion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IL_bs16_IL.500.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper de referencia: Zhang et al., "Agent Learning via Early Experience", arXiv 2510.08558 (https://arxiv.org/abs/2510.08558)
- Dataset: https://huggingface.co/datasets/osunlp/early-experience
- ALFWorld: https://alfworld.github.io/
