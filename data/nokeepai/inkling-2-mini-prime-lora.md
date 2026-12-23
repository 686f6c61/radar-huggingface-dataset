# nokeepai/Inkling-2-Mini-Prime-LoRA

## Resumen

Inkling-2-Mini-Prime-LoRA es un adaptador LoRA de PEFT publicado por nokeepai que se aplica sobre el modelo de razonamiento de pesos abiertos Inkling 2 Mini, desarrollado por Thinking Machines Lab. El adaptador no es un modelo independiente: contiene unicamente los cambios de pesos (rank 32, sobre pesos de atencion y de expertos) que, fusionados con el modelo base, producen Inkling-2-Mini-Prime v1.1, una variante con razonamiento mas corto y decisivo, menos bucles de repeticion y mayor tendencia a escribir codigo en lugar de solo describirlo en tareas de depuracion.

La version v1.1 del adaptador es el adaptador v1.0 entrenado 20 pasos adicionales con foco en bucles (repeticion del mismo tramo de razonamiento hasta agotar el contexto, o llamadas repetidas a la misma herramienta con los mismos argumentos en sesiones de agente largas). El repositorio incluye tambien el script de fusion para aplicar el adaptador sobre una copia propia del modelo base. El modelo base es de tipo MoE (mixture of experts) segun las etiquetas del repositorio, aunque no se publican en esta informacion el numero de parametros ni la longitud de contexto.

Es relevante porque aborda un problema practico de los modelos de razonamiento en produccion: el exceso de tokens de pensamiento y los bucles en tareas de agente, que disparan coste y latencia. Segun las mediciones del autor, el modelo fusionado reduce los tokens por tarea de depuracion de 23.920 a 2.092 y el tiempo por respuesta cotidiana de 119,9 s a 39,9 s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base MoE de razonamiento; rango 32, aplicado a pesos de atencion y de expertos |
| Parametros totales | No disponible (adaptador LoRA; el modelo base no publica cifra en esta informacion) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el adaptador; existe una version GGUF del modelo fusionado (nokeepai/Inkling-2-Mini-Prime-GGUF) para llama.cpp, LM Studio y Ollama |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); tamano del repo 2,9 GB |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Inkling 2 Mini, un modelo de razonamiento de pesos abiertos de Thinking Machines Lab cuya arquitectura es MoE segun las etiquetas del repositorio. El adaptador LoRA tiene rango 32 y modifica pesos de atencion y de expertos; su tamano y forma son identicos a los de la version v1.0, por lo que sustituye al archivo anterior y no se apila sobre el.

El entrenamiento se realizo con aprendizaje por refuerzo: el modelo intentaba tareas y recibia recompensa por completarlas correctamente sin pensamiento desperdiciado, y penalizacion por respuestas que se descontrolaban; en los 20 pasos adicionales de la v1.1 se penalizaron ademas pasajes repetidos en prompts propensos a bucles. Todos los prompts de entrenamiento fueron inocuos (depuracion, matematicas, redaccion, preguntas cotidianas). No se usaron peticiones daninas ni preguntas de benchmarks. Para preservar la longitud y calidad de las respuestas, cada paso de entrenamiento incluyo tambien algunas respuestas del propio modelo original.

## Capacidades

- Generacion de texto y razonamiento con etiquetas think, con pensamiento mas corto y decisivo que el modelo base.
- Depuracion de codigo: en tareas de depuracion dificiles escribe codigo en el 100% de los turnos (frente al 13,8% de turnos sin codigo del original, es decir, un 86,2% de turnos sin codigo en el original).
- Reduccion de bucles: tasa de bucles en prompts no vistos del 0,8% [0,3, 1,8] frente al 1,6% [0,8, 2,9] de la v1.0, a temperatura 0,6.
- Razonamiento matematico y resolucion de problemas (incluido en el entrenamiento).
- Uso de herramientas en sesiones de agente largas: el entrenamiento penaliza llamadas repetidas a la misma herramienta con los mismos argumentos.
- Redaccion y preguntas cotidianas.
- Capacidades multilingues: no disponible.
- Vision, audio: no disponible.

## Casos de uso

- Depuracion automatizada de codigo en pipelines de CI: el modelo recibe la salida de tests fallidos, propone un parche, ve la nueva salida y repite hasta 12 turnos; con el adaptador resuelve el 100% de 15 tareas dificiles (tres bugs interactuantes cada una) usando 2.092 tokens por tarea frente a 23.920 del original, lo que reduce directamente el coste por ejecucion.
- Agentes de larga duracion con tool calling: al penalizar llamadas repetidas a la misma herramienta con los mismos argumentos, es adecuado para sesiones de agente multi-paso donde el bucle infinito de herramientas es un fallo frecuente.
- Asistentes conversacionales de bajo coste: la mediana de tokens de pensamiento por prompt cotidiano baja de 318 a 137 y el tiempo por respuesta de 119,9 s a 39,9 s en el mismo servidor, lo que hace viable servir el modelo a mayor concurrencia.
- Servidores de razonamiento con presupuesto de latencia: la reduccion de tokens de pensamiento permite fijar limites de tiempo mas estrictos sin degradar la calidad de respuesta, al conservarse respuestas del modelo original en el entrenamiento.
- Despliegue en equipos de desarrollo: la version GGUF del modelo fusionado (Inkling-2-Mini-Prime-GGUF) permite ejecutarlo en local con llama.cpp, LM Studio u Ollama para tareas de programacion y preguntas cotidianas.
- Reproducibilidad y auditoria de adaptadores: el repositorio incluye el script de fusion para aplicar el adaptador sobre una copia propia del modelo base y reconstruir el modelo publicado byte a byte, util para equipos que necesitan verificar el origen de los pesos.
- Investigacion sobre RL aplicado a LoRA: el adaptador documenta un caso concreto de RL sobre un adaptador de rango 32 con metricas e intervalos de confianza publicados, util como referencia metodologica.

## Benchmarks y rendimiento

| Metrica | Original | Con el adaptador Prime v1.1 |
|---|---|---|
| Tareas de depuracion dificiles resueltas (15 tareas) | 80,0% [54,8, 93,0] | 100,0% [79,6, 100,0] |
| Turnos de depuracion sin codigo escrito | 86,2% | 0,0% |
| Tokens por tarea de depuracion | 23.920 | 2.092 |
| Tokens de pensamiento por prompt cotidiano (mediana) | 318 | 137 |
| Segundos por respuesta cotidiana (mismo servidor) | 119,9 s | 39,9 s |
| Tasa de bucles en prompts no vistos (temp. 0,6) | 1,6% [0,8, 2,9] (v1.0) | 0,8% [0,3, 1,8] (v1.1) |

Notas del autor: la diferencia emparejada en tasa de bucles entre v1.0 y v1.1 es de -0,8 puntos [-1,9, +0,2]; la regla de publicacion no se cumplio del todo porque una metrica de release quedo por debajo de Prime v1.0 mas alla del ruido, y el modelo se publico con esa advertencia. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 2,9 GB en disco; para inferencia hay que cargarlo junto con el modelo base completo, cuyos requisitos de VRAM no se detallan en la informacion disponible.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible para el modelo fusionado; existe una version GGUF orientada a ejecucion local con llama.cpp, LM Studio y Ollama, lo que sugiere despliegue en equipos personales, pero sin cifras de VRAM publicadas.
- Opciones de despliegue: PEFT para cargar el adaptador sobre el modelo base; llama.cpp, LM Studio y Ollama mediante la version GGUF del modelo fusionado.
- Latencia y throughput: el autor reporta 39,9 s por respuesta cotidiana con el adaptador frente a 119,9 s del original en el mismo servidor; no se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-Prime-LoRA (este) | Adaptador LoRA sobre Inkling 2 Mini | No disponible | No disponible | 100% en 15 tareas de depuracion; 2.092 tokens/tarea | Apache 2.0 | Hugging Face (repo LoRA, version fusionada y GGUF) |
| Inkling 2 Mini (base) | Modelo MoE de razonamiento | No disponible | No disponible | 80,0% en las mismas 15 tareas; 23.920 tokens/tarea | No disponible | Hugging Face (thinkingmachines/Inkling-2-Mini) |
| Inkling-2-Mini-Prime v1.0 | Adaptador LoRA (version anterior) | Mismo tamano y forma (rank 32) | No disponible | Tasa de bucles 1,6% en prompts no vistos | Apache 2.0 | Tag v1.0 del mismo repo |
| Inkling-2-Mini-Unbound v3.1 | Modelo fusionado sin censura con este adaptador | No disponible | No disponible | No disponible | No disponible | Hugging Face (nokeepai/Inkling-2-Mini-Unbound) |

## Limitaciones y advertencias

- No es un modelo sin censura: el modelo fusionado rechaza peticiones aproximadamente con la misma frecuencia que el original, y la v1.1 es ligeramente mas cauta que la v1.0 en solicitudes sensibles.
- Los bucles se reducen pero no desaparecen: la tasa pasa de 1,6% a 0,8% en prompts no vistos, con intervalo de confianza que incluye diferencias cercanas a cero.
- La regla de publicacion del autor no se cumplio del todo: una metrica de release quedo por debajo de Prime v1.0 mas alla del ruido, y se publico con esa advertencia.
- El adaptador no es autonomo: requiere el modelo base thinkingmachines/Inkling-2-Mini para funcionar; no se puede usar solo.
- No se apila sobre la v1.0: es un reemplazo del archivo anterior, no un segundo adaptador.
- No hay datos publicados de sesgos, idiomas soportados ni evaluaciones estandar de benchmarks en la informacion disponible.
- Riesgo de alucinacion: no se documenta en la informacion disponible; al ser un modelo de razonamiento con etiquetas think, conviene validar salidas en produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las condiciones del modelo base no se detallan en esta informacion y deben verificarse por separado.
- El entrenamiento se realizo solo con prompts inocuos y sin preguntas de benchmarks, por lo que el comportamiento fuera de esos dominios no esta caracterizado.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime-LoRA
- Modelo fusionado para GPU: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime
- Version GGUF para local: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime-GGUF
- Version sin censura: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Tag de la version anterior: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime-LoRA/tree/v1.0
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Sitio del autor: https://nokeep.ai/?ref=huggingface
- API del autor: https://nokeep.ai/api?ref=hf-prime
