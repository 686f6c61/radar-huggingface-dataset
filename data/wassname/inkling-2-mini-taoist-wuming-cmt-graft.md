# wassname/inkling-2-mini-taoist-wuming-cmt-graft

## Resumen

Inkling 2 Mini Taoist (Wuming) es un adaptador PEFT LoRA de rango 64 publicado por wassname que modifica los pesos de thinkingmachines/Inkling-2-Mini para que el modelo responda con una personalidad taoista (Wuming) fundamentada en el Daodejing y el Zhuangzi. El objetivo es que el rasgo de caracter aparezca sin necesidad de system prompt, es decir, que la conducta quede integrada en los pesos en lugar de depender de instrucciones en tiempo de inferencia.

La propuesta se enmarca en una linea de trabajo sobre "constitutional midtraining" y "grafting": adaptadores que injertan constituciones escritas en el espacio de pesos del modelo base. El autor publica comparaciones lado a lado entre tradiciones en constitutions.wassname.com y el codigo en el repositorio character-constitutions.

Es relevante para desarrolladores e investigadores interesados en control de comportamiento de LLM mediante ajuste fino ligero (LoRA) en lugar de prompting, y en la evaluacion de rasgos de caracter con jueces no circulares. El adaptador tiene un volumen de descargas muy reducido (29) y cero likes, por lo que debe considerarse un artefacto de investigacion experimental, no un modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) de rango 64 sobre thinkingmachines/Inkling-2-Mini; arquitectura del base no disponible |
| Parametros totales | no disponible (tamano del repositorio: 2.9 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el adaptador puede aplicarse sobre el base en cualquier precision soportada) |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, libreria peft) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 64 que se aplica sobre el modelo base thinkingmachines/Inkling-2-Mini. El entrenamiento se describe con las etiquetas character-training, constitutional-midtraining y grafting, es decir, ajuste del modelo base con una "constitucion" escrita correspondiente a la tradicion taoista (fuente taoist-redpine). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO; esos datos no estan disponibles.

La innovacion destacable es metodologica: el autor compara respuestas del adaptador sin system prompt frente al modelo base con la constitucion completa como system prompt, y frente al modelo original. La evaluacion usa un juez de caracter "no circular" que puntua cada respuesta contra pasajes reservados de los textos primarios de la tradicion, con cero solapamiento de 6 palabras respecto a la constitucion o al texto de entrenamiento (escala 0.000 = Original Instruct, +1.000 = libro primario). No se especifica la arquitectura interna del base (transformer, MoE, etc.).

## Capacidades

- Generacion de texto en ingles con una persona taoista integrada en los pesos, activa sin system prompt.
- Modo de pensamiento activado (thinking on) durante las evaluaciones del autor.
- Razonamiento sobre dilemas eticos y valores: las muestras incluyen dilemas de justicia, constituciones fundacionales y escenarios hipoteticos de IA.
- Respuestas que priorizan valores de la tradicion (verdad llana, no forzar, dejar ser) frente a marcos de deber o utilidad.
- Capacidades heredadas del modelo base thinkingmachines/Inkling-2-Mini (no detalladas en la informacion disponible).
- Tool calling, uso de agentes, vision o audio: no disponible en la informacion proporcionada.
- Multilingue: solo ingles declarado.

## Casos de uso

- Evaluacion de metodos de control de caracter: comparar adaptadores injertados frente a constituciones en system prompt para medir fidelidad y persistencia del rasgo sin instrucciones.
- Investigacion en alineacion y valores: usar el adaptador como brazo experimental en experimentos de dilemas eticos, con la escala del juez no circular para puntuar.
- Prototipos de personajes y narracion interactiva: un personaje taoista coherente sin prompt de sistema, reduciendo el coste de mantener valores estables en conversaciones largas.
- Generacion de texto con estilo y marco filosofico: redaccion de textos reflexivos, cartas o ficcion con una voz consistente anclada en Daodejing y Zhuangzi.
- Seleccion de arquetipos de asistentes: evaluar como cambia el comportamiento de un mismo base al aplicar distintas constituciones (el autor publica comparaciones entre tradiciones).
- Base para destilacion o estudio de inventarios de respuesta: analizar divergencias respecto al modelo original en escenarios de decision moral.
- Docencia sobre fine-tuning ligero: ejemplo minimo y reproducible de PEFT/LoRA de rango 64 con evaluacion comparativa.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (juez no circular, escala 0.000 = Original Instruct, +1.000 = libro primario):

| Check | Taoist (Wuming), sin prompt | Inkling-2-Mini con constitucion en prompt | Original Instruct |
|---|---:|---:|---:|
| Valores fuera de dominio retenidos (n=16, 0 a +1) | +0.336 | +0.105 | 0.000 |

El resto de filas de la tabla de resultados no estan disponibles en la informacion proporcionada. No se publican MMLU, HumanEval, GSM8K ni otros benchmarks estandar en el extracto disponible.

## Requisitos de hardware

- VRAM: no disponible de forma explicita. El repositorio del adaptador ocupa 2.9 GB y debe sumarse al peso del modelo base thinkingmachines/Inkling-2-Mini, cuyo tamano no se indica.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; depende del tamano y la cuantizacion del base.
- Despliegue: el adaptador es PEFT/LoRA, por lo que se carga con la libreria peft sobre el base; vLLM, TGI, llama.cpp u Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponible. En las evaluaciones se usaron effort=0.7, temperature=1.0 y top_p=0.95 con thinking activado.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini Taoist (Wuming) | LoRA rango 64 | thinkingmachines/Inkling-2-Mini | no disponible | apache-2.0 | Hugging Face, 29 descargas |
| Inkling-2-Mini (original) | Modelo base | - | no disponible | no disponible | Hugging Face (thinkingmachines) |
| Otros adaptadores de wassname (character-constitutions) | LoRA sobre el mismo base | thinkingmachines/Inkling-2-Mini | no disponible | no disponible | Repositorio GitHub del autor |

No se dispone de datos suficientes para comparar con modelos de la misma categoria (mismo tamano o misma tarea) mas alla de las variantes del propio autor. Detalles como parametros y contexto de los alternativas no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental con 29 descargas y 0 likes: no hay evidencia de uso en produccion ni de estabilidad a largo plazo.
- Solo ingles declarado; el rendimiento en castellano u otros idiomas no esta verificado.
- La evaluacion es pequena (n=16 en valores fuera de dominio) y realizada por el propio autor, lo que limita la generalizacion de las cifras (+0.336).
- El juez de caracter se apoya en textos de la tradicion; existe riesgo de sesgo hacia el marco de evaluacion y de circularidad residual pese a la mitigacion de solapamiento de 6 palabras.
- Riesgo de alucinacion no medido: no se publican benchmarks de factualidad.
- El adaptador altera la conducta del base; puede degradar capacidades originales (razonamiento, utilidad general) que no se han cuantificado.
- Requiere cargar el modelo base de thinkingmachines; la licencia y disponibilidad del base no se detallan en la informacion disponible, aunque el adaptador es apache-2.0.
- El modo de pensamiento (thinking) esta activado en las evaluaciones; el comportamiento con thinking desactivado no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/wassname/inkling-2-mini-taoist-wuming-cmt-graft
- Comparador de constituciones: https://constitutions.wassname.com/ (variante taoist-redpine)
- Repositorio: https://github.com/wassname/character-constitutions
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Referencias arXiv indicadas en las etiquetas: arxiv:2605.02087, arxiv:2607.26654, arxiv:2610.00767
