# patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32-hB_IL.500.2283

## Resumen

scienceworld_Llama-3.2-3B_IL_bs32-hB_IL.500.2283 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus (no vinculado oficialmente a Meta) para la tarea de agentes en entornos interactivos de ciencia, concretamente el benchmark ScienceWorld. El modelo se entrena mediante aprendizaje por imitacion (imitation learning) sobre trayectorias expertas de tipo (estado -> accion), con el objetivo de que el modelo aprenda a emitir la siguiente accion correcta en un entorno de texto con estado parcial.

Los pesos publicados corresponden al paso 500 de un calendario de 2.283 pasos, es decir, un snapshot intermedio (aproximadamente 0,42 epocas sobre 38.119 filas expertas), no el modelo final. Se trata de un artefacto de investigacion util para reproducir experimentos de agentes y para estudiar el comportamiento de un LLM de 3B en tareas de planificacion y razonamiento secuencial, pero no de un modelo listo para produccion general.

La relevancia actual radica en que ejemplifica una practica creciente: publicar checkpoints intermedios de ajustes finos orientados a agentes, con una nomenclatura que codifica el benchmark, el algoritmo, el tamano de lote y el paso del calendario. Esto facilita la trazabilidad y la comparacion entre experimentos, aunque exige al lector interpretar correctamente la etiqueta del nombre para saber que esta descargando.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento; ventana nativa de Llama 3.2 3B: 128k) |
| Tipos de cuantizacion | no disponible en el repo (solo safetensors en bf16); compatible con cuantizacion posterior a GGUF/AWQ/GPTQ via herramientas externas |
| Idiomas soportados | no disponible (heredados del modelo base Llama 3.2, oficialmente 8 idiomas: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamano del repositorio | 7,2 GB |
| Paso del checkpoint | 500 de 2.283 (snapshot intermedio) |
| Etapas de entrenamiento | IL.500.2283 (una sola etapa, incompleta) |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only de 3.606 millones de parametros con atencion causal estandar, RoPE y las optimizaciones habituales de la familia Llama 3.2 (GQA en las capas de atencion, tokenizador de 128k entradas). Sobre esa base se aplica un ajuste fino completo (no LoRA ni adaptadores) con LlamaFactory SFT, learning rate 1e-5, calendario coseno con 3% de warmup, precision bf16, optimizador paged AdamW de 8 bits, longitud maxima de 4.096 tokens y semilla 0.

Los datos de entrenamiento son 38.119 trayectorias expertas liberadas de ScienceWorld, una muestra por estado con historial completo (variante D-133). El objetivo es imitation learning supervisado: dado el estado textual del entorno y el historial de acciones, predecir la accion del experto. El lote efectivo es de 32 filas por paso, y el checkpoint publicado corresponde al paso 500 de 2.283, lo que equivale a unas 0,42 epocas sobre el conjunto de datos. No se documentan etapas de RLHF, DPO ni decodificacion especulativa; el estado del optimizador no se incluye en el repositorio.

## Capacidades

- Generacion de texto y razonamiento en ingles, heredadas del modelo base Llama-3.2-3B-Instruct.
- Seleccion de acciones en entornos de texto tipo ScienceWorld: dado un estado y un historial, emite la siguiente accion del agente.
- Razonamiento multi-paso dentro de una partida de hasta 30 rondas (configuracion de evaluacion del autor).
- Seguimiento de instrucciones conversacionales basicas (capacidad del modelo base, no reforzada en este ajuste).
- Generacion de codigo y matematicas basicas (capacidad del modelo base, no evaluada en este checkpoint).
- Soporte de tool calling y function calling: no disponible de forma nativa en este ajuste; el modelo base Llama 3.2 3B Instruct si lo soporta, pero el ajuste fino sobre acciones de ScienceWorld puede degradar ese comportamiento.
- Capacidades multilingues: no evaluadas en este checkpoint; las del modelo base estan limitadas a los 8 idiomas oficiales de Llama 3.2.
- Capacidades especiales: no se documentan modos de pensamiento explicito, vision ni audio.

## Casos de uso

- Investigacion en agentes de texto: usar el checkpoint como linea base reproducible para comparar algoritmos de imitation learning o de RL sobre ScienceWorld, ya que el nombre codifica benchmark, algoritmo, lote y paso del calendario.
- Reproduccion de experimentos: cargar los pesos en el paso 500 para verificar curvas de aprendizaje intermedias y contrastar con el resultado reportado (61,5 de exito en 200 partidas de test).
- Estudio de planificacion secuencial: analizar como un modelo de 3B distribuye la probabilidad sobre acciones validas en entornos con estado parcial y recompensas dispersas.
- Generacion de datos sinteticos de acciones: emplear el modelo como politica inicial para muestrear trayectorias y filtrar las exitosas, ampliando el conjunto de entrenamiento.
- Evaluacion de robustez de agentes: medir la tasa de acciones invalidas o repetitivas en las 139 partidas no vistas que reporta el autor, como proxy de generalizacion.
- Docencia y divulgacion: ejemplo compacto (3B, 7,2 GB) de ajuste fino completo con LlamaFactory que cabe en una GPU de 24 GB en bf16 con tecnicas de ahorro de memoria, util para cursos de agentes y LLMs.
- Base para ajustes posteriores: punto de partida para continuar el calendario hasta 2.283 pasos o para aplicar DPO sobre pares de trayectorias, dado que el estado del optimizador no se incluye y habria que reinicializarlo.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Configuracion |
|---|---|---|---|
| ScienceWorld (AgentGym, 200 partidas de test) | Tasa de exito | 61,5 | 30 rondas, temperatura 0,4, pesos en el update 500 de 2.283 |

No se han publicado en la informacion disponible resultados para MMLU, HumanEval, GSM8K ni otros benchmarks estandar, ni comparaciones numericas con modelos alternativos en ScienceWorld.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7,2 GB solo para pesos, mas cache KV y activaciones; con contexto de 4.096 tokens y lote 1, aproximadamente 9-11 GB.
- VRAM estimada en cuantizacion de 8 bits: unos 4-5 GB de pesos, total aproximado de 6-8 GB.
- VRAM estimada en cuantizacion de 4 bits (GGUF Q4_K_M): unos 2,3-2,5 GB de pesos, total aproximado de 4-6 GB.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluacion por lotes; RTX 4090 (24 GB), RTX 4080 (16 GB) o RTX 3090 (24 GB) para inferencia en bf16 con lote pequeno.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 4-8 bits, y en 12-16 GB en bf16 con contexto reducido.
- Opciones de despliegue: vLLM y TGI para serving en bf16; llama.cpp y Ollama para cuantizaciones GGUF; LlamaFactory para reevaluacion y ajuste posterior.
- Latencia y throughput: no disponibles; no se han publicado mediciones en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_IL_bs32-hB_IL.500.2283 (este) | 3,6B | 4.096 tokens de entrenamiento | 61,5 de exito (200 partidas) | llama3.2 | Hugging Face, checkpoint intermedio |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k tokens | no disponible | llama3.2 | Hugging Face, modelo base |
| Modelos de agente ScienceWorld de referencia (AgentGym y similares) | variable | variable | no disponible en la informacion proporcionada | variable | variable |

No se dispone de datos numericos de otros modelos en ScienceWorld dentro de la informacion proporcionada, por lo que la comparacion cuantitativa queda limitada al resultado del propio autor.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 500 de 2.283 (0,42 epocas); el rendimiento final del calendario puede diferir del reportado.
- No incluye estado del optimizador, por lo que reanudar el entrenamiento exactamente desde este punto no es posible sin reinicializarlo.
- Entrenado exclusivamente para ScienceWorld: el ajuste fino sobre acciones puede degradar capacidades generales del modelo base (instrucciones, codigo, tool calling, multilingue).
- Riesgo de alucinacion y de acciones invalidas: el modelo puede emitir acciones no permitidas por el entorno, especialmente en las 139 partidas no vistas.
- Ventana de contexto de entrenamiento limitada a 4.096 tokens, muy por debajo de los 128k nativos del modelo base; secuencias mas largas pueden degradar el rendimiento.
- Idiomas: el ajuste se realiza sobre trayectorias en ingles; no hay evaluacion multilingue.
- Licencia Llama 3.2 Community License: permite uso comercial con condiciones (atribucion "Built with Llama", limite de 700 millones de usuarios mensuales para el licenciatario y restricciones de uso aceptable); revisar el texto completo antes de desplegar.
- Sesgos: no documentados por el autor; hereda los sesgos del corpus de Llama 3.2 y de las trayectorias expertas de ScienceWorld.
- Repositorio con muy poca traccion (30 descargas, 0 likes) y sin pipeline declarado; no hay garantia de mantenimiento ni de soporte.
- Fecha de creacion del repositorio (2026-12-05) posterior a la de la mayoria de los modelos base; verificar la integridad de los pesos antes de usarlos en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32-hB_IL.500.2283
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- LlamaFactory (framework de entrenamiento citado): https://github.com/hiyouga/LLaMA-Factory
- ScienceWorld (entorno y benchmark): https://github.com/allenai/ScienceWorld
- AgentGym (conjunto de evaluacion citado): https://github.com/WooooDyy/AgentGym
- Paper de Llama 3.2: https://ai.meta.com/research/publications/the-llama-3-herd-of-models/
