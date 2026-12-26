# omarahmed-zikola/rased-qwen2.5-1.5b-lora

## Resumen

Rased es un adaptador LoRA sobre Qwen/Qwen2.5-1.5B-Instruct, publicado por el usuario de Hugging Face omarahmed-zikola, especializado en la conversion de comentario deportivo hablado en arabe egipcio coloquial a eventos de partido estructurados en JSON. El modelo resuelve un problema de extraccion de informacion en un dominio muy concreto: recibe una frase emitida por un comentarista junto con la plantilla de jugadores (roster) del partido y devuelve un objeto JSON con el jugador identificado de la lista, el tipo de evento ("goals", entre otros) y el conteo asociado.

El adaptador fue entrenado durante una epoca sobre 7.735 frases de comentario futbolistico en dialecto egipcio, con un script de entrenamiento incluido en el propio repositorio (`train_eval5.py`) y un prompt de sistema documentado (`system_prompt.txt`). Se evalua en un split de test retenido de 747 filas, donde alcanza un 78,7 % de exactitud exacta y un F1 de eventos de 0,802. Es relevante porque muestra un caso de uso de ajuste fino de bajo coste (el repositorio ocupa 0,1 GB) para NLP en dialecto arabe, un ambito poco cubierto por los modelos genericos.

Al tratarse de un adaptador PEFT de rango 16 sobre una base de 1,5B parametros, su despliegue es ligero y requiere cargar primero el modelo base Qwen2.5-1.5B-Instruct y despues aplicar los pesos LoRA mediante la libreria PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-1.5B-Instruct; rango 16, alpha 32 |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 1,5 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha; heredada del modelo base Qwen2.5-1.5B-Instruct |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Arabe (dialecto egipcio coloquial, segun tags); no se documenta soporte multilingue adicional |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Tamano del repositorio | 0,1 GB |
| Identificador de version | q15_e1_r16 (una epoca, rango 16) |
| Datos de entrenamiento | 7.735 frases de comentario futbolistico en egipcio coloquial; test retenido de 747 filas |

## Arquitectura y entrenamiento

Rased no es un modelo completo, sino un adaptador de bajo rango (LoRA) de rango r=16 y alpha=32 inyectado sobre Qwen/Qwen2.5-1.5B-Instruct. El modelo base es un transformer decoder-only de 1,5B parametros preentrenado y ajustado para instrucciones; el adaptador anade matrices de baja dimension en las capas del transformer y fue entrenado durante una sola epoca, segun los tags y la descripcion de la model card.

El entrenamiento se realizo sobre 7.735 frases de comentario futbolistico en arabe egipcio coloquial, con la tarea de mapear una frase hablada mas la lista de jugadores del partido a un esquema JSON con las claves `t`, `ok`, `u` y `e` (donde `e` es una lista de eventos con `p` para el nombre del jugador de la lista, `k` para el tipo de evento, como "goals", y `c` para el conteo). El script de entrenamiento (`train_eval5.py`) y el prompt de sistema (`system_prompt.txt`) estan en el repositorio. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; tampoco el numero total de tokens de entrenamiento.

## Capacidades

- Extraccion estructurada de eventos de partido en JSON a partir de comentario hablado en arabe egipcio coloquial.
- Identificacion y normalizacion de nombres de jugadores contra un roster (plantilla) suministrado en el prompt.
- Generacion de un esquema de salida fijo (`t`, `ok`, `u`, `e` con `p`, `k`, `c`) que facilita el consumo en pipelines.
- Gestion de una lista de eventos multiple por frase (`e` como array).
- Capacidades de instruccion y generacion heredadas de Qwen2.5-1.5B-Instruct, aunque el adaptador esta especializado en la tarea de comentario futbolistico.
- No se documenta tool calling, agentes, multi-step reasoning ni capacidades de vision, audio o thinking mode.

## Casos de uso

- Etiquetado automatico de comentario deportivo: a partir de la transcripcion de un comentarista mas el roster, el modelo produce eventos JSON que se pueden volcar a una base de datos de estadisticas en tiempo real. Es adecuado porque la tarea esta definida con un esquema fijo y fue ajustada con ejemplos de ese mismo dialecto.
- Generacion de lineas de datos anotados para analitica de fútbol regional: convierte emisiones de radio o TV en egipcio coloquial en eventos estructurados para sumar a conjuntos de datos, aprovechando su salida JSON estricta.
- Sistemas de resumen de partido para medios: los eventos extraidos se agregan para generar cronologias de goles y acciones, reduciendo el trabajo manual de transcripcion en arabe dialectal.
- Moderacion o verificacion de contenido deportivo: el modelo puede comprobar si una frase de comentario coincide con eventos registrados en el roster, detectando discrepancias en un feed en vivo.
- Investigacion en NLP dialecto arabe: sirve como baseline reproducible de fine-tuning LoRA sobre un modelo de 1,5B con script y prompt incluidos, para estudiar extraccion de informacion en dialectos poco representados.
- Integracion en un asistente deportivo de bajo coste: el adaptador se puede desplegar junto con el modelo base cuantizado en una GPU de consumo para responder consultas sobre eventos de un partido, dado el tamano reducido (0,1 GB de adaptador).
- Pipeline de monitorizacion de transmisiones: alimenta alertas automaticas cuando el comentario indica un gol o incidencia sobre un jugador concreto, con la ventaja de trabajar en el dialecto real de la emision.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Exact match accuracy | 78,7 % | Test retenido de 747 filas |
| Event F1 | 0,802 | Test retenido de 747 filas |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) ni comparativas frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0,1 GB; el modelo base Qwen2.5-1.5B-Instruct requiere aproximadamente 3-4 GB en fp16 (estimacion basada en el tamano de parametros), reducible a 1-2 GB con cuantizacion de 4 bits.
- GPU recomendadas: cualquiera con al menos 4 GB de VRAM para fp16; compatible con RTX 3060, RTX 4060, RTX 4090, A100, H100. En consumer GPU caben con holgura modelos de 4-8 GB si se cuantiza.
- Opciones de despliegue: PEFT + Transformers para cargar el adaptador; tambien inferencia en llama.cpp u Ollama si se fusiona el adaptador con la base; vLLM y TGI para servicio en produccion tras fusionar los pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rased (Qwen2.5-1.5B + LoRA) | 1,5B base + LoRA r=16 | No disponible | 78,7 % exact, F1 0,802 en test propio de 747 filas | No disponible | Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | No disponible en esta ficha | No disponible para esta tarea especifica | No disponible en esta ficha | Hugging Face |
| Modelos arabes especializados (p. ej. variantes de Qwen o LLaMA ajustadas a arabe) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparables publicados para modelos de la misma tarea (extraccion de eventos desde comentario en dialecto egipcio), por lo que la comparativa se limita a la relacion con su modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al estar entrenado solo con comentario futbolistico en egipcio coloquial, es probable el sesgo de dominio y de lexico hacia ese registro.
- Riesgo de alucinacion: el modelo puede inventar nombres de jugadores que no esten en el roster o eventos no presentes en la frase; el campo `ok` y la comparacion contra el roster ayudan a mitigarlo, pero no lo eliminan.
- Limitaciones de contexto e idioma: el fine-tuning se limita al arabe egipcio coloquial futbolistico; no se documenta rendimiento en arabe moderno estandar ni en otros dialectos, ni en otros dominios.
- Restricciones de licencia: la licencia del adaptador no esta indicada en la informacion disponible; debe verificarse antes de uso comercial. Ademas, el uso esta condicionado por la licencia del modelo base Qwen2.5-1.5B-Instruct.
- Caveats para produccion: el tamano del test es pequeno (747 filas) y el adaptador es un ajuste de una sola epoca; se recomienda validar con datos propios antes de desplegar. Requiere cargar el modelo base y aplicar el adaptador mediante PEFT, lo que anade un paso de configuracion frente a un modelo fusionado. No se documenta el formato exacto del prompt en la ficha (debe consultarse `system_prompt.txt`).

## Enlaces

- Hugging Face: https://huggingface.co/omarahmed-zikola/rased-qwen2.5-1.5b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
