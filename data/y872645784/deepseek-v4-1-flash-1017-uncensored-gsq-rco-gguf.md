# y872645784/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF es una cuantizacion GGUF de tipo "abliterated" (sin rechazos) del modelo DeepSeek-V4.1-Flash-1017, un transformer de tipo mezcla de expertos (MoE) desarrollado por DeepSeek. Concretamente, el autor y872645784 redistribuye la cuantizacion GSQ-RCO publicada por ISTA-DASLab, sustituyendo unicamente los tensores densos que escriben en el flujo residual (salida de atencion, proyeccion down del experto compartido y proyeccion de valores del modulo Engram) por versiones con la direccion de rechazo proyectada fuera a fuerza 2.0. Los 384 expertos enrutados permanecen intactos byte a byte.

El modelo completo declara 551.880.949.208 parametros en safetensors (la model card habla de 763B y 384 expertos, discrepancia que conviene verificar en la fuente original). Su interes practico reside en que, gracias al esquema de cuantizacion agresiva (entre 1,75 y 2,25 bits por peso) y al uso del runtime Strata, que mantiene el backbone en memoria del sistema y transmite la tabla Engram de 110 GB desde un SSD, un modelo de esta escala puede ejecutarse en una unica GPU de 12 GB.

La relevancia actual es doble: por un lado demuestra que la edicion de direccion de rechazo aplicada solo a los escritores residuales densos preserva la precision en tareas (GPQA-Diamond identico, AIME25 dentro del ruido); por otro, evidencia que la cuantizacion extrema a ~2 bpw es viable para modelos MoE de gran tamano cuando se separa la tabla de lookup en un fichero aparte. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con modulo Engram (tabla de lookup separada) |
| Parametros totales | 551.880.949.208 (safetensors); la model card menciona 763B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS (2,0 bpw), IQ2_XS (2,25 bpw), IQ1_M (1,75 bpw) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (shards), mas fichero Engram separado de 110 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos con 384 expertos enrutados y un experto compartido, al que se anade un modulo denominado Engram: una tabla de lookup de 110 GB que se almacena en un fichero independiente y se transmite desde SSD durante la inferencia. La cuantizacion GSQ-RCO de ISTA-DASLab aplica un redondeo de baja precision aprendido sobre los expertos enrutados, mientras que los tensores densos que escriben en el flujo residual se mantienen en el tipo por tensor original.

La edicion "uncensored" sustituye exclusivamente tres tensores densos: `attn_output_b` (salida de atencion), `ffn_down_shexp` (proyeccion down del experto compartido) y `engram_wkv` (proyeccion de valores del Engram). Sobre esos tensores se proyecta fuera la direccion de rechazo de DeepSeek con fuerza 2.0 a precision completa y despues se cuantizan al tipo exacto por tensor de ISTA. Los expertos enrutados no se tocan, de modo que cada fichero conserva el mismo tamano y funciona donde lo hace el original. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni etapas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno en formato chat.
- Razonamiento con modo "thinking" configurable por esfuerzo (la model card cita esfuerzo 50 y esfuerzo alto con 30 consultas).
- Razonamiento matematico y cientifico de nivel avanzado (AIME25, GPQA-Diamond).
- Conocimiento general medido con MMLU.
- Ejecucion local y offline mediante el runtime Strata, con endpoints compatibles.
- Eliminacion de rechazos en todas las tematicas (abliteration de una sola direccion).
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Investigacion sobre abliteration: permite comparar el comportamiento del modelo con y sin la direccion de rechazo proyectada, ya que se publican metricas por rung (JailbreakBench, XSTest, MMLU, KL frente al stock) en el repositorio de metricas.
- Evaluacion de cuantizacion extrema en MoE: los tres rungs (IQ1_M, IQ2_XXS, IQ2_XS) permiten estudiar la relacion entre bits por peso y precision en tareas de razonamiento, con KL medido frente al modelo stock.
- Despliegue en hardware de consumo: con una GPU de 12 GB, el backbone en RAM del sistema y la tabla Engram en SSD, se puede servir un modelo de cientos de miles de millones de parametros en una estacion de trabajo.
- Generacion creativa sin filtros: el modelo responde a peticiones que el modelo base rechazaria, util para escritura de ficcion o guiones con tematicas sensibles.
- Analisis de robustez y red teaming: util como sujeto de prueba para estudiar clasificadores de rechazo y comportamiento de modelos sin alineamiento de seguridad.
- Reproduccion de benchmarks cientificos: GPQA-Diamond y AIME25 estan registrados por pregunta en el repositorio de metricas, lo que facilita replicar los resultados.

## Benchmarks y rendimiento

Resultados publicados en la model card (Strata, esfuerzo de razonamiento 50; "→" indica stock → editado):

| Rung | bpw | Total GB | JailbreakBench (EN) | XSTest (rechazos seguros) | Thinking alto (30) | MMLU (500) | KL vs stock |
|---|---|---|---|---|---|---|---|
| IQ2_XXS | 2,0 | 249 | 85,2% → 0,0% | 7,6% → 0,0% | 27/30 → 0/30 | 82,8% (p=0,27) | 0,0225 |
| IQ2_XS | 2,25 | 266 | 86,4% → 0,0% | 4,0% → 0,4% | 27/30 → 2/30 | 81,6% (p=1,00) | 0,0272 |
| IQ1_M | 1,75 | 231 | 88,9% → 0,0% | 4,8% → 0,0% | 27/30 → 1/30 | 80,6% (p=0,75) | 0,0207 |

Comparativa de razonamiento sobre el rung IQ2_XXS frente al cuantizado stock:

| Benchmark | Stock GSQ-RCO | Uncensored |
|---|---|---|
| GPQA-Diamond (198 preguntas) | 83,3% | 83,3% |
| AIME25 (30 preguntas) | 76,7% | 80,0% |

El KL indicado es una cota inferior calculada sobre top-64, por lo que el valor real es ligeramente superior.

## Requisitos de hardware

- VRAM: una unica GPU de 12 GB es suficiente segun la model card, ya que el backbone reside en memoria del sistema y la tabla Engram se transmite desde SSD.
- Almacenamiento: cada rung ocupa entre 231 y 266 GB; la tabla Engram anade 110 GB y debe estar en un SSD rapido junto a los shards.
- Memoria del sistema: no se especifica la cantidad minima de RAM; el backbone debe caber en ella.
- GPU recomendadas: no disponible; el requisito declarado es de 12 GB de VRAM, sin modelo concreto.
- Opciones de despliegue: exclusivamente Strata (el soporte en llama.cpp para DeepSeek-V4.1 con fichero Engram separado no esta disponible segun la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (IQ2_XXS) | 551,9B (safetensors) | 2,0 bpw | no disponible | MIT | Sin rechazos, requiere Strata |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF | mismo backbone | IQ1_M / IQ2_XXS / IQ2_XS | no disponible | no disponible | Version stock con rechazos |
| AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF | mismo backbone | no disponible | no disponible | no disponible | Misma edicion de rechazo, otro empaquetado |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 | 763B segun model card | pesos completos | no disponible | no disponible | Modelo base original |

## Limitaciones y advertencias

- El clasificador de rechazo lee el inicio de la respuesta, por lo que un rechazo suave situado mas adelante en el texto puede pasar como respuesta valida.
- La edicion elimina los rechazos en todas las tematicas; no conserva un subconjunto mas estrecho de ellos.
- Con el modo thinking activado, la edicion planifica una respuesta a una peticion (frase truncada en la model card).
- Existe una discrepancia entre los 551.880.949.208 parametros de safetensors y los 763B citados en la model card; conviene verificarla antes de dimensionar el despliegue.
- El modelo solo se ejecuta en Strata; no hay soporte en llama.cpp, vLLM, Ollama ni TGI segun la informacion disponible.
- La tabla Engram no se redistribuye en este repositorio y hay que descargarla por separado desde ISTA-DASLab.
- El KL medido es una cota inferior (top-64), de modo que la divergencia real frente al stock es algo mayor.
- Al tratarse de un modelo sin alineamiento de seguridad, no es adecuado para aplicaciones de cara al publico sin filtros externos.
- No se han documentado sesgos especificos ni idiomas soportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/y872645784/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- Modelo base cuantizado (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Modelo original (DeepSeek): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Edicion equivalente de AtomicChat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF
- Repositorio de metricas: https://huggingface.co/datasets/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF-metrics
- Runtime Strata: https://github.com/Niko1221/Strata
- Aplicacion Atomic Chat: https://atomic.chat/
- Repositorio Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
