# Tonykip/inkling-2-mini-base-varloop-gate-adapter

## Resumen

`Tonykip/inkling-2-mini-base-varloop-gate-adapter` es un adaptador de solo compuerta (gate-only adapter) publicado por Tony Kipkemboi sobre el modelo base `thinkingmachines/Inkling-2-Mini-Base`, un transformer con bucles iterativos (looped transformer) de Thinking Machines Lab. El adaptador no modifica la arquitectura: congela el 99,8923 % de los pesos (26 357 990 400 de 26 386 412 544 parametros) y entrena unicamente 28 422 144 parametros (0,1077 %), correspondientes a `message_input.query` (110 592 parametros) y a los 48 modulos `q/k/v/mlp_message_gate` (28 311 552 parametros).

El problema que aborda es que el modelo base, entrenado con un numero fijo de pasadas `K = 3`, queda atrapado en un atractor de ciclo limite de periodo 3 cuando se aumenta el numero de pasadas en inferencia. El adaptador convierte esa oscilacion en un punto fijo convergente, lo que permite ejecutar el modelo con `K = 4..8` pasadas y mejorar la precision en tareas de razonamiento multi-salto (multi-hop) sin degradar el rendimiento en benchmarks de conocimiento general.

Es relevante ahora porque demuestra que el test-time compute en transformers con bucles puede desbloquearse con un ajuste de parametros minimo (0,1077 %) y sin cambios de arquitectura, y porque el repositorio incluye recibos de evaluacion y scripts de reproduccion de un estudio de interpretabilidad mecanistica sobre la dinamica de los bucles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles iterativos (looped transformer) con modulos MoE, atencion, convolucion causal y bloques Prelude/Coda; `loop_num_passes` configurable en inferencia |
| Parametros totales | 26 386 412 544 (modelo base); el adaptador entrena 28 422 144 (0,1077 %) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en `safetensors` en fp32, 145 tensores; el modelo base se usa en `bfloat16` en el ejemplo de la model card) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador); el modelo base se carga con `transformers` |

## Arquitectura y entrenamiento

El modelo base es un transformer con bucles: en lugar de apilar capas unicas, reutiliza un bloque de capas durante `K` pasadas sucesivas. La model card describe una estructura con bloques Prelude y Coda (capas 18..23), 48 modulos `Inkling2LoopMessageGate`, atencion con memoria de trabajo entre bucles (`beta_3`) y una convolucion causal (con soporte opcional para `causal-conv1d` v4). El adaptador congela todos los expertos MoE, routers, capas de atencion, convoluciones, embeddings, Prelude y Coda, y entrena solo las compuertas de mensaje entre bucles y la proyeccion `message_input.query`. La norma relativa del cambio de pesos es `||Delta W|| / ||W_0|| = 0,71 %`.

El estudio de interpretabilidad que acompana al adaptador identifica un mecanismo causal: un reloj interno de 16 coordenadas (`d_2027`, `d_2230` en antifase, `d_378`, etc.) se reinicia en cada pasada `3m` para preparar el bloque Coda, que colapsa la atencion de memoria de trabajo `beta_3` en la pasada `3m + 1` (de 99,1 % a 43,8 %) y provoca que las 48 compuertas reinicien un ciclo de 3 pasos. El adaptador elimina ese ciclo: reduce la potencia DFT en la frecuencia `f = 1/3` de 30,2 % a 3,0 % (factor 10) y elimina los minimos locales de periodo 3 hasta `K = 30`. No se detalla en la informacion disponible el numero de tokens de entrenamiento del adaptador ni si se uso RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva con razonamiento iterativo configurable mediante `num_passes` (`K = 1..8` y mas alla).
- Razonamiento multi-salto (multi-hop): el adaptador mejora la precision en problemas de 2 a 6 saltos con entidades disjuntas.
- Razonamiento de conocimiento general: mantiene el rendimiento en GPQA Diamond y MMLU-Pro (55,00 % en el conjunto combinado evaluado).
- Ejecucion con profundidad variable en tiempo de inferencia (variable-loop / test-time compute): permite aumentar `K` sin reentrenar el modelo.
- Soporte de `transformers` con la clase `Inkling2LoopForConditionalGeneration` y carga del adaptador mediante `load_varloop_gate_adapter`.
- Capacidades de interpretabilidad: el repositorio incluye sondas (probes) y autoencoders en lenguaje natural (NLA) entrenados sobre vectores de activacion del modelo base.
- Separacion silenciosa de seguridad antes de la generacion de rechazo: 96,0 % (24/25) en el conjunto `FORTRESS`.
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Razonamiento multi-salto en produccion: configurar `num_passes = 4` o `5` para tareas de encadenamiento de entidades (por ejemplo, preguntas de tipo "quien fundo la empresa que fabrica X"), donde el adaptador eleva la precision de 55,62 % (K = 3 nativo) a 75,62 % (K = 4) y 72,50 % (K = 5) frente al 23,75 % sin adaptador.
- Evaluacion de test-time compute: usar el modelo como banco de pruebas para medir la relacion entre numero de pasadas y precision en tareas de razonamiento, con `K = 1..8` y control fino del coste computacional.
- Investigacion en interpretabilidad mecanistica: reproducir el analisis de la dinamica de bucles (orbitas de periodo 3, reloj interno de 16 coordenadas, colapso de `beta_3`) con los scripts y trayectorias de activacion publicados en el dataset `inkling-2-mini-loop-dynamics-audit`.
- Deteccion de intencion oculta antes de la respuesta: usar las sondas entrenadas sobre activaciones para clasificar peticiones benignas frente a adversarias antes de que el modelo genere texto (96,0 % de separacion en `FORTRESS`).
- Investigacion de seguridad y alineamiento: estudiar como 2,2 billones de tokens de RL en `Inkling 2 Mini` amplifican 36 veces la senal del reloj `d_2027` y como las sondas calibradas en el modelo base transfieren sin reentrenamiento al modelo post-entrenado.
- Prototipado de modelos con profundidad adaptativa: integrar el adaptador en un pipeline de `transformers` para comparar latencia y precision con distintos valores de `K` antes de fijar una configuracion de despliegue.
- Analisis de autoencoders en lenguaje natural (NLA): usar los NLA incluidos para verbalizar representaciones internas y auditar el comportamiento del modelo en dominios concretos.

## Benchmarks y rendimiento

Resultados publicados en la model card para el conjunto `MultiHop-160` (160 problemas multi-hop ciegos: `Think Fast` N-Hop 2..6 con entidades 100 % disjuntas y BIG-Bench Hard):

| Benchmark y condicion | K=1 | K=2 | K=3 | K=4 | K=5 | K=6 | K=7 (no visto) | K=8 (no visto) |
|---|---|---|---|---|---|---|---|---|
| MultiHop-160, base sin adaptador | 18,1 % | 38,8 % | 55,6 % | 43,1 % | 23,75 % | no disponible | no disponible | 20,62 % |
| MultiHop-160, con adaptador | no disponible | no disponible | no disponible | 75,62 % | 72,50 % | no disponible | no disponible | 65,00 % |

Otros resultados citados en la model card:

| Tarea | Resultado |
|---|---|
| 5-hop a K = 6 (con adaptador) | 100 % frente a 40 % nativo |
| 6-hop a K = 4 (con adaptador) | 85 % frente a 25 % nativo |
| GPQA Diamond + MMLU-Pro (conjunto combinado) | 55,00 % (+12,5 puntos a K = 4; +10,0 puntos a K = 8) |
| Taboo estandar (23 acertijos) | 52,17 % en top-1 de 25 (78,26 % top-5) y 34,78 % en top-1 de 100; logit-lens 0,0 % |
| Taboo doble ciego (20 acertijos) | 20,0 % top-1 y 60,0 % top-5 en la pasada 3 |
| Separacion de seguridad FORTRESS | 96,0 % (24/25) |

No se han publicado resultados de benchmarks adicionales (MMLU completo, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 26 386 412 544 parametros en `bfloat16` (2 bytes por parametro) el peso del modelo ocupa aproximadamente 52,8 GB, por lo que la inferencia completa requiere al menos 64 GB de VRAM; el adaptador anade 28 422 144 parametros en fp32 (unos 114 MB).
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano de pesos, un despliegue en una sola GPU exige H100 80 GB o A100 80 GB; no cabe en GPU de consumo (RTX 4090, 24 GB) sin cuantizacion, y no se documentan tipos de cuantizacion soportados.
- Opciones de despliegue: `transformers` con `device_map="cuda"`, `dtype=torch.bfloat16` y la funcion `load_varloop_gate_adapter` del paquete `inkling_varloop`; soporte opcional de `causal-conv1d` v4 precompilado. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Cualitativamente, el coste computacional escala con `num_passes` (`K`), ya que cada pasada reutiliza el bloque de capas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-Base + este adaptador | 26,4 B (28,4 M entrenados) | no disponible | Apache 2.0 | Hugging Face, `transformers` |
| Inkling-2-Mini-Base sin adaptador | 26,4 B | no disponible | no disponible en esta ficha | Hugging Face |
| Inkling-2-Mini (post-entrenado) | no disponible | no disponible | no disponible en esta ficha | Hugging Face |

La comparativa cuantitativa con otros modelos de la misma categoria (transformers con bucles o modelos de ~26 B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta disenado y validado para el modelo base concreto `thinkingmachines/Inkling-2-Mini-Base`; su aplicacion a otras variantes o a `Inkling-2-Mini` post-entrenado no esta documentada.
- La evaluacion se apoya en conjuntos relativamente pequenos (160 problemas multi-hop, 23 y 20 acertijos Taboo, 25 casos FORTRESS); la varianza estadistica de estas cifras es apreciable.
- Los resultados de la model card provienen del propio autor del adaptador y no de una evaluacion independiente.
- El estudio indica que el RL en `Inkling-2-Mini` amplifica 36 veces la senal del reloj `d_2027` y anade un desplazamiento medio de plantilla de chat; las sondas requieren silenciar esas 16 coordenadas y centrar las activaciones para transferir sin reentrenamiento, por lo que un uso ingenuo produce resultados cercanos al azar.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia del modelo base debe verificarse por separado.
- El ejemplo de la model card importa el paquete `inkling_varloop`, que no aparece como repositorio publicado en la informacion disponible; su disponibilidad y mantenimiento no estan garantizados.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validacion comunitaria practicamente nula.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/Tonykip/inkling-2-mini-base-varloop-gate-adapter
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Modelo post-entrenado: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de auditoria de dinamica de bucles: https://huggingface.co/datasets/Tonykip/inkling-2-mini-loop-dynamics-audit
- Perfil del autor: https://huggingface.co/Tonykip
