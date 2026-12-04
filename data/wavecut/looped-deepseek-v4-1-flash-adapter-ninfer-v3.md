# WaveCut/Looped-DeepSeek-V4.1-Flash-Adapter-NInfer-v3

## Resumen

Looped-DeepSeek-V4.1-Flash-Adapter-NInfer-v3 es un adaptador de bucle (looped adapter) para el modelo DeepSeek-V4.1-Flash, empaquetado en el formato propietario `.ninfer` del motor de inferencia NInfer. Lo publica WaveCut y deriva del adaptador original de Jason Titus (sliderforthewin/Looped-DeepSeek-V4.1-Flash), del que toma dos checkpoints y los convierte en overlays compatibles con la rama `master` de iamwavecut/ninfer-all. No es un modelo completo: contiene unicamente los pesos del adaptador (35,4 millones de parametros en FP32 por checkpoint, 488 tensores) y carece de pesos base y de tokenizer.

El adaptador implementa una tecnica de profundidad recurrente: hace que los bloques 24 a 35 del modelo base se ejecuten dos veces por token, reentrando en el nucleo desde el estado que dejo la primera pasada y anadiendo actualizaciones de rango 16 a las proyecciones de atencion (query, key/value, output) y al experto compartido. El resultado es un modelo que reutiliza computo para mejorar la perplejidad sin anadir parametros densos significativos, algo relevante para quienes buscan exprimir modelos MoE grandes en hardware limitado.

Su relevancia actual es doble: por un lado demuestra una via de bajo coste para mejorar la calidad de un MoE de gran tamano mediante bucles de profundidad; por otro, su empaquetado esta atado a un motor concreto (NInfer-all 2026-12-03.1 o superior), lo que limita su portabilidad. El repo ocupa 0,3 GB y tiene un uso muy reducido (17 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de bucle sobre transformer MoE (DeepSeek-V4.1-Flash) con profundidad recurrente |
| Parametros totales | 35,4 M por checkpoint (solo el adaptador); el modelo base no se incluye |
| Parametros activos | no disponible (depende del MoE base) |
| Longitud de contexto | no disponible (la hereda del modelo base) |
| Tipos de cuantizacion | El adaptador se distribuye en FP32; las bases asociadas usan IQ1_M e IQ2_XXS |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.ninfer` (formato propietario de NInfer); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El adaptador aplica profundidad recurrente sobre el modelo base: los bloques 24 a 35 se ejecutan dos veces por token (configuracion por defecto `--loop-passes 2`). La segunda pasada reentra en el nucleo desde el estado que dejo la primera, a traves de una entrada sobre cada uno de los cuatro flujos de hiperconexion, y suma actualizaciones de rango 16 a las proyecciones de atencion (query, key/value y output) y al experto compartido, tanto en el nucleo como en los bloques 36 a 39. Incorpora ademas LoopCD-Hidden, un mecanismo de correccion con peso configurable (0,3 por defecto en el checkpoint `r5a-000250`, desactivado en `r5a-000300`) que actua sobre la ultima pasada tomando como referencia la pasada anterior o la primera.

No se dispone de informacion sobre el dataset de entrenamiento del adaptador, el numero de tokens, ni si hubo RLHF o DPO. El adaptador no modifica ningun experto enrutado, por lo que es compatible con builds con expertos podados como la variante Coder. El autor reporta verificaciones de equivalencia: una pasada reproduce los logits del modelo base bit a bit, y contra una transcripcion independiente en FP64 del forward con bucle, la segunda pasada altera la NLL de cada token de forma correlacionada (0,908) con la referencia.

## Capacidades

- Hereda las capacidades del modelo base DeepSeek-V4.1-Flash: generacion de texto, razonamiento y codigo.
- Soporte de modo thinking: las peticiones con thinking desactivado se ejecutan sin LoopCD.
- Capacidad de vision: las bases asociadas incluyen la torre de vision, por lo que el pipeline acepta imagenes.
- Decodificacion especulativa mediante el drafter DSpark incluido en las bases.
- Busqueda en contexto (context lookup) y tabla Engram para n-gramas.
- Servidor compatible con las APIs de OpenAI y Anthropic en el puerto 8080.
- Soporte de multiples peticiones concurrentes (de una a 64).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y uso como agente: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre profundidad recurrente: el adaptador permite experimentar con bucles de profundidad sobre un MoE grande sin reentrenar, variando `--loop-passes` entre 1 y 8 y ajustando el peso de LoopCD para estudiar el equilibrio calidad-coste.
- Mejora de perplejidad en despliegues existentes: sobre una base DeepSeek-V4.1-Flash ya desplegada en NInfer, aplicar el overlay reduce la perplejidad en WikiText de 2,3675 a 2,2801 (o 2,2670 con los valores por defecto de `r5a-000250`) con una sola opcion de arranque.
- Servicio de codigo asistido: la base Coder IQ2_XXS con expertos podados acepta el adaptador y puede servir peticiones de generacion de codigo via API compatible con OpenAI, con decodificacion especulativa para reducir latencia.
- Inferencia con expertos en memoria host: con `--expert-residency host` el modelo puede correr en una sola GPU de consumo (RTX 4090) manteniendo los expertos enrutados en RAM, util para prototipado en estaciones de trabajo.
- Evaluacion comparativa de tecnicas de bucle: los dos checkpoints (con y sin LoopCD) permiten aislar el efecto del mecanismo de correccion en experimentos controlados.
- Despliegue de bajo presupuesto con cuantizacion extrema: la base IQ1_M de 1,75 bits con el adaptador ofrece un punto de operacion para hardware modesto, a costa de throughput limitado por las lecturas de disco.

## Benchmarks y rendimiento

Perplejidad en WikiText (una ventana de 2.048 tokens de `00.txt`, 2.047 tokens puntuados, RTX 4090, base IQ1_M con tabla Engram, KV en BF16, 2 de diciembre de 2026):

| Ejecucion | NLL media | Perplejidad |
|---|---:|---:|
| Modelo base | 0,861846 | 2,3675 |
| `r5a-000300`, T = 1 | 0,861846 (identica) | 2,3675 |
| `r5a-000300`, T = 2 | 0,824215 | 2,2801 |
| `r5a-000300`, T = 2, LoopCD 0,3 | 0,822785 | 2,2768 |
| `r5a-000300`, T = 3 | 0,825329 | 2,2826 |
| `r5a-000250`, valores por defecto | 0,818460 | 2,2670 |

El autor indica que no se ha realizado ninguna prueba de calidad de respuesta (AIME y similares) con estos overlays. Los resultados de benchmark propios del release original estan en la model card de sliderforthewin/Looped-DeepSeek-V4.1-Flash. No se dispone de datos de throughput completos en la informacion proporcionada (la tabla de velocidad queda truncada).

## Requisitos de hardware

- El adaptador en si ocupa 0,13 GiB (141.725.696 bytes) por checkpoint y no requiere VRAM adicional significativa.
- El coste real lo determina el modelo base: en la medicion del autor, una RTX 4090 (450 W) con 80 GiB de memoria host, 56.092 MiB de expertos fijados y 53.156 MiB leidos desde disco en cada paso.
- Con `--expert-residency host` los expertos enrutados viven en RAM del host con cache en GPU; con `disk` se leen de los ficheros del artefacto.
- Cabe en GPU de consumo (RTX 4090) para la base IQ1_M, a costa de throughput limitado por las lecturas de memoria y disco.
- Despliegue: motor NInfer-all (release build o imagen Docker desde 2026-12-03.1); `ninfer-serve`, `ninfer` y `ninfer-perplexity` aceptan las mismas opciones. NInfer estandar y versiones anteriores no leen los overlays.
- A T = 2 cada token ejecuta 52 visitas a bloque en lugar de 40, lo que incrementa el coste de computo por token.
- Latencia y throughput exactos: no disponibles (tabla de velocidad truncada en la informacion proporcionada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (WaveCut) | 35,4 M (adaptador) | no disponible | Bucle de profundidad sobre DeepSeek-V4.1-Flash | MIT | Solo NInfer-all |
| Looped-DeepSeek-V4.1-Flash (sliderforthewin) | 35,4 M (adaptador) | no disponible | Adaptador original de bucle | no disponible | Hugging Face |
| DeepSeek-V4.1-Flash-1017 (deepseek-ai) | no disponible | no disponible | MoE base sin bucle | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada, mas alla de que el adaptador reproduce los logits del base a T = 1 y mejora la perplejidad a T = 2.

## Limitaciones y advertencias

- Dependencia estricta del motor: los overlays solo funcionan con NInfer-all 2026-12-03.1 o superior; no son portables a llama.cpp, vLLM, Ollama ni TGI.
- No es un modelo autonomo: no incluye pesos base ni tokenizer, por lo que sin el artefacto base correspondiente no puede ejecutarse.
- El numero de pasadas se fija al arrancar; no puede cambiarse por peticion, y cada pasada mantiene latentes de ventana propias.
- El coste por token crece con las pasadas (52 visitas a bloque frente a 40 a T = 2).
- Sin datos de calidad de respuesta en tareas de razonamiento (AIME y similares); solo se han publicado mediciones de perplejidad.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; se heredan los del modelo base.
- Idiomas soportados no especificados.
- La licencia MIT cubre el adaptador, pero el uso del modelo base queda sujeto a su propia licencia, no indicada aqui.
- Uso muy reducido (17 descargas, 0 likes) y validacion limitada a un unico conjunto de prueba (WikiText, 2.047 tokens).

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/WaveCut/Looped-DeepSeek-V4.1-Flash-Adapter-NInfer-v3
- Adaptador original: https://huggingface.co/sliderforthewin/Looped-DeepSeek-V4.1-Flash
- Repositorio del motor: https://github.com/iamwavecut/ninfer-all
- Documentacion matematica y mediciones: https://github.com/iamwavecut/ninfer-all/blob/master/docs/looped-qwen.md#looped-deepseek-v41
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases
- Base GSQ-RCO IQ1_M: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-v3
- Base GSQ-RCO Coder IQ2_XXS: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-NInfer-v3
- Tabla Engram: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-v3
