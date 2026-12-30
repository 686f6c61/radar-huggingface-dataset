# RogueWeights/Loom-Core-350M-v1.4

## Resumen

Loom-Core-350M-v1.4 es un modelo de lenguaje de 333,8 millones de parametros entrenado desde cero por RogueWeights. Emplea una arquitectura de transformer con bucles (*looped transformer*) denominada `LoomVResLoopV14SO2`, que combina un preludio de 2 capas, un nucleo recurrente de 4 capas que se aplica *k* veces y una salida de 2 capas, lo que da una profundidad efectiva de entre 12 y 68 capas. La dimension del modelo es `d=1536` con 24 cabezas de consulta y 6 de clave-valor, y un tokenizador BPE de 32.000 entradas.

El modelo destaca por dos innovaciones. Por un lado, incorpora una proyeccion hipersferica parametrizada por angulos en `SO(2)` y una rotacion de Householder que preservan la norma, junto con una induccion esferica NoPE sin recorte. Por otro lado, introduce «cartuchos de conocimiento» (*knowledge cartridges*) de tipo *zero-FLOP*: modulos de hasta 18,88 MB que se acoplan sobre los pesos congelados sin alterar la linea base («0.0 base drift») y permiten especializar el modelo en dominios concretos.

Su relevancia actual reside en que demuestra un flujo inusual de compilacion de conocimiento: cuatro de los nueve cartuchos incluidos se compilan mediante una representacion intermedia conductual reversible de bytes desde dos modelos MoE de frontera con tokenizadores incompatibles (Qwen3.5-397B, con vocabulario de 248.000 entradas, y Ergo-1.1T, con 262.000), ejecutandose despues sobre el core de 319 MB sin necesitar memoria RAM del donante. Todo el servicio se opera en Apple Silicon mediante MLX a velocidades de hasta 264,6 tokens por segundo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (`LoomVResLoopV14SO2`): 2 capas de preludio + 4 capas de nucleo recurrentes × k + 2 capas de salida (12 a 68 capas efectivas), `d=1536`, 24 cabezas de consulta y 6 de clave-valor, puerta `SO(2)` parametrizada por angulos, rotacion de Householder con `n_blocks=2` que preserva `V0`, induccion esferica NoPE `w=3` |
| Parametros totales | 333,8 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; se menciona un tokenizador BPE de 32.000 entradas y una prueba de copia «3× long» a 68 capas efectivas |
| Tipos de cuantizacion | FP32 (1,34 GB) y `GeoQ4` de 4 bits con proteccion de salida (319,2 MB) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (`weights_fp32.safetensors`), con runtime propio de MLX y cartuchos en FP32 plegado |

## Arquitectura y entrenamiento

La arquitectura `LoomVResLoopV14SO2` combina pesos compartidos entre iteraciones del nucleo con una geometria hipersferica estricta: la puerta `SO(2)` se parametriza por angulos y la rotacion de Householder `n_blocks=2` preserva el subespacio `V0`, de modo que la proyeccion cumple `||y|| == ||x||`. El entrenamiento emplea inicializacion geometrica segura (`--geo-init safe`) y rebalanceo de pesos cada 500 pasos, con monitorizacion mediante `scry-watch`. La profundidad efectiva variabiliza entre 12 y 68 capas segun el numero de iteraciones *k*, lo que permite escalar capacidad de razonamiento sin aumentar parametros.

Los cartuchos de conocimiento son modulos FFN de `d_ff=1024` (para `chat_instruct`) o `d_ff=768` (para el resto) que se pliegan sobre el modelo base en FP32, con un tamaño de 14,16 o 18,88 MB y un desplazamiento nulo sobre la linea base. Los cartuchos «de frontera» se compilan mediante una representacion intermedia conductual reversible de bytes (`binding_plus_realize`, `w=1.5`, sin etiquetas doradas) y se ejecutan con `0` bytes de RAM del donante. Se menciona el conjunto de instrucciones SmolTalk como referencia en la evaluacion de `chat_instruct` y un total de 3.670 millones de tokens en la comparacion `v1.3` frente a `v1.4`; no se detalla la composicion completa del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva con bucle recursivo, con profundidad efectiva configurable (`k=2` a `k=16`).
- Razonamiento multi-paso: encadenamiento de 1, 2 y 3 saltos con 100% de acierto en los conjuntos de evaluacion no vistos.
- Trazas de codigo en Python de 4 y 8 pasos, con un 62,5% en `py4` y un 32,8% en `py8` con `k=2`.
- Copia exacta de fragmentos cortos y de fragmentos tres veces mas largos, plana hasta 68 capas efectivas.
- Modo conversacional mediante el cartucho `chat_instruct` (reduccion del 24,96% de perplejidad en SmolTalk retenido).
- Especializacion en dominios mediante cartuchos: MLX y PyTorch, diseno experimental y estadistica, algebra lineal y tensores, shell, Git y SQL, Rust y C++, y estadistica y causalidad.
- Cuatro cartuchos compilados desde tokenizadores ajenos (Qwen3.5-397B y Ergo-1.1T) con enrutado automatico o manual.
- Ejecucion en Apple Silicon via MLX con el runtime `loom` y auditoria estatica sin GPU via `scry-watch`.
- No se documentan capacidades de vision, audio, tool calling ni function calling.

## Casos de uso

- Asistente conversacional especializado en dominios tecnicos: montando `chat_instruct` junto con uno o varios cartuchos de dominio (por ejemplo `tensor_math` y `mlx_pytorch`), el modelo puede mantener conversaciones con terminologia tecnica y vocabulario especializado sin reentrenar el core.
- Educacion en estadistica: el cartucho `q_stats_bal`, compilado desde Qwen3.5-397B, mejora la seleccion de pruebas no parametricas en datos sesgados (`6/8` en `B_A` sellados), util para tutoria interactiva de estadistica aplicada en un portatil Apple.
- Generacion de codigo Rust y C++ en un portatil: `e_rust_bal` y `q_rust_bal` producen identificadores idiomaticos (`std::string_view`, `io_uring`, `Drop`) con 6/16 de coincidencia exacta en modo greedy, viable en entornos locales sin GPU dedicada.
- Automatizacion de scripts de shell, Git y SQL: `bash_git_sql` proporciona reduccion de perplejidad en tareas de administracion de sistemas, adecuado para asistentes de terminal locales en Mac.
- Investigacion academica en modelos recurrentes: la profundidad efectiva variable (`k`) y la auditoria estatica de cabezas muertas (`0/192`) permiten estudiar fenomenos de congelacion de puertas en bucles profundos, con series comparativas documentadas entre `v1.3` y `v1.4`.
- Prototipado edge con presupuesto de memoria minimo: el modelo en `GeoQ4` ocupa 319,2 MB y rinde a 264,6 tok/s con `k=2` en Apple Silicon, valido para asistentes offline en hardware de consumo.
- Transferencia de conocimiento entre modelos de frontera: los cartuchos compilados desde MoE ajenos permiten inyectar capacidades de dominios especificos sin cargar los modelos donantes (0 bytes de RAM del donante), util para auditar que conocimiento efectivamente se transfiere.

## Benchmarks y rendimiento

Comparacion `v1.3` frente a `v1.4`, con 3,67 mil millones de tokens emparejados:

| Metrica | `v1.3` | `v1.4` (`SO(2)` + Geo-Init seguro) |
|---|---:|---:|
| `val_ppl` final (P2) | 6,73 | 6,81 |
| `val_ppl` en paso 500 | 59,79 | 38,71 (−35%) |
| 1 / 2 / 3 saltos no vistos (`k=4..16`) | 100 / 100 / 100% | 100 / 100 / 100% |
| 2 saltos con `k=2` | — | 98,4% (+2,6 pp) |
| Trazas Python de 4 pasos (`py4`, P2) | 59,4% | 62,5% |
| Python fuera de distribucion de 8 pasos (`py8`, P2, `k=2 / k=4`) | 26,6 / 31,2% | 32,8 / 31,2% |
| `S_5` disjunto de 4 pasos (P1 / P2) | 21,9 / 12,5% | 25,0 / 9,4% |
| Copia corta / 3× larga (`k=2..16`) | 100 / 100% | 100 / 100% |
| `gate_z` de bucle (P1 / P2) | 0,00065 / 0,00113 | 0,17792 / 0,17762 (157-274×) |
| Salud estatica `scry` (17 marcos) | 0 / 192 cabezas muertas | 0 / 192 cabezas muertas |
| Apple Silicon `GeoQ4` (`k=2 / k=4 / k=8`) | — / 157,1 / — | 264,6 / 165,6 / 91,5 tok/s |

Rendimiento de los cartuchos (con `k=4`, 0,0 de deriva):

| Cartucho | Tamaño | Resultado verificado |
|---|---:|---|
| `chat_instruct` | 18,88 MB | −24,96% PPL en SmolTalk retenido (6,329 → 4,749), `replay_kl=0,00345` |
| `mlx_pytorch` | 14,16 MB | −9,6% PPL de dominio (3,63 → 3,28) |
| `exp_design` | 14,16 MB | −2,7% PPL de dominio (10,90 → 10,61) |
| `tensor_math` | 14,16 MB | −2,0% PPL de dominio (5,80 → 5,69) |
| `bash_git_sql` | 14,16 MB | 8,87 → 8,84 PPL de dominio |
| `q_stats_bal` | 14,16 MB | 6/8 `B_A` sellados (+1,10 mediana), −0,87% PPL neutro |
| `e_rust_bal` | 14,16 MB | 4/8 `B_A` sellados, 6/16 coincidencia greedy exacta |
| `q_rust_bal` | 14,16 MB | 7/8 `B_A` sellados (+3,52 mediana), 6/16 coincidencia greedy exacta |
| `e_stats_bal` | 14,16 MB | 5/8 `B_A` sellados (+1,27 mediana), 1/16 coincidencia greedy exacta |

La pila cruzada `q_stats_bal + e_rust_bal` alcanza 9/32 (9× respecto a la base 1/32) en coincidencia greedy exacta sin restricciones, con +1,79% de PPL neutro y 100% de recuperacion en la prueba de aguja `OBSIDIAN-7429`.

## Requisitos de hardware

- Inferencia en FP32: 1,34 GB de pesos; en `GeoQ4`: 319,2 MB.
- Diseñado para Apple Silicon (MLX); el runtime `loom` sirve pure-MLX con hasta 264,6 tok/s a `k=2`.
- No se documenta soporte para GPU NVIDIA (A100, H100, RTX 4090) ni para vLLM, llama.cpp, Ollama o TGI.
- Con 4 cartuchos apilados en `GeoQ4` se observan 143,3 tok/s.
- Latencia y throughput por profundidad efectiva (`GeoQ4`): 264,6 tok/s a `k=2`, 165,6 a `k=4`, 91,5 a `k=8`.
- Auditoria estatica de pesos en CPU pura mediante `scry-watch --once` (sin GPU).

## Comparativa con modelos similares

No se dispone de comparaciones publicadas con modelos externos de la misma categoria (transformer con bucles de ~350M). Los unicos datos comparativos de la informacion disponible son frente a la version anterior del propio modelo:

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia |
|---|---:|---|---|---|
| Loom-Core-350M-v1.4 | 333,8 M | no disponible | `py4` 62,5%, `gate_z` 0,178, 264,6 tok/s (GeoQ4, Apple Silicon) | Apache-2.0 |
| Loom-Core-350M-v1.3 | 333,8 M | no disponible | `py4` 59,4%, `hop4-6` P2 43,2% (frente a 32,3% de `v1.4`) | Apache-2.0 |

## Limitaciones y advertencias

- La proyeccion hipersferica estricta `||y|| == ||x||` rinde peor que `v1.3` en razonamiento profundo con `hop4-6` supervisado (`32,3%` frente a `43,2%`), aunque el escalado Pass@16 de secuencia completa crece de forma monotona hasta `39,9%` con `k=16`.
- El modelo es de 333,8 M de parametros: su conocimiento factual general es limitado y debe cotejarse en despliegues de produccion.
- No se han publicado los idiomas soportados; no hay garantia de cobertura multilingue fuera del ingles, presente en los datos de evaluacion (SmolTalk).
- No se documenta longitud de contexto maxima; el uso de un tokenizador BPE de 32.000 entradas y una ventana no especificada desaconseja tareas de contexto largo sin validacion previa.
- La licencia Apache-2.0 permite uso comercial con atribucion, pero el autor no publica NOTICE con detalles adicionales sobre compilacion de cartuchos desde modelos donantes; conviene revisar las licencias de Qwen3.5-397B y Ergo-1.1T si se redistribuyen los cartuchos compilados.
- La libreria `rogueweights-loom` (0 descargas, 0 likes al momento de la ficha) es propietaria y requiere el runtime `loom` y `scry` (v0.6.0+) de repositorios del propio autor; no hay integracion con ecosistemas estandar de inferencia.
- Los resultados de los cartuchos cruzados (`9/32`, 6/16, etc.) son metricas de evaluacion sellada de dominio limitado y no implican capacidad general.
- Riesgo de alucinacion no medido: no se publican evaluaciones de veracidad ni de calibracion.

## Enlaces

- Hugging Face: https://huggingface.co/RogueWeights/Loom-Core-350M-v1.4
- Repositorio del scanner: https://github.com/rogueweights/scry
- Repositorio del runtime: https://github.com/rogueweights/loom
- Sitio del autor: https://rogueweights.com
