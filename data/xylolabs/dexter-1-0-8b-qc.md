# Xylolabs/Dexter-1-0.8B-QC

## Resumen

Dexter-1-0.8B-QC es una cuantizacion para NPU Qualcomm Hexagon del modelo Dexter-1-0.8B de Steelman Labs, un Vision-Language-Action (VLA) de 0,8B parametros disenado para computer use: recibe una instruccion corta y controla directamente el cursor del raton (clics, arrastres, scroll, doble clic). No es un modelo de proposito general, sino un "manipulador" pensado para que un LLM planificador le delegue la ejecucion fisica de acciones sobre la pantalla.

El checkpoint de Xylolabs empaqueta el modelo como binarios de contexto QNN (Qualcomm AI Engine Direct) ejecutables sobre el Hexagon NPU via `onnxruntime-qnn`, con un encoder de vision compartido en pesos (`W8A16`, frame 896x512 y fovea de 222,5 MB) y un backbone hibrido de 24 capas (18 Gated DeltaNet + 6 Partial-RoPE GQA) particionado en dos binarios `AR=8`/`AR=1` con estado recurrente en `UINT16` y cache KV en `UINT8`, con `ctx_len=1280`.

Su relevancia es de nicho pero clara: demuestra que un VLA de computer use puede ejecutarse en hardware de borde (QCS6490 DragonWing) sin GPU, con un paso completo de accion de 23,24 s en modo `AR=8` y 424 MB de RSS. La licencia Apache 2.0 del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 24 capas (18 Gated DeltaNet + 6 Partial-RoPE GQA), backbone VLM con encoder de vision y cabezas de prediccion (posicion, tipo de gesto, estado de tarea) |
| Parametros totales | 0,8B (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1280 tokens (`ctx_len=1280`) |
| Tipos de cuantizacion | W8A16 (pesos int8, activaciones int16) en binarios QNN |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios de contexto QNN (ONNX Runtime QNN / Hexagon NPU); repo de 2,7 GB |

## Arquitectura y entrenamiento

El modelo base Dexter-1-0.8B se construye sobre Hcompany/Holo-3.1-0.8B, a su vez derivado de Qwen 3.5 0.8B. El backbone combina 18 capas de Gated DeltaNet (atencion lineal con estado recurrente) y 6 capas de GQA con Partial-RoPE, una mezcla que reduce el coste de la atencion en secuencias de video de pantalla. Sobre el backbone se anaden un encoder de vision con dos vistas (frame completo 896x512 y recorte foveal alrededor del cursor), cuatro tokens aprendidos y cabezas especificas: un clasificador de estado de tarea (en progreso, hecho, imposible) y dos cabezas de accion (posicion objetivo y tipo de gesto entre move, hold, click, double click, right click, scroll up y scroll down).

En cada paso el modelo lee una secuencia unica compuesta por la instruccion, el frame mas reciente y otro de 200 ms antes, el recorte foveal, los ultimos 2 segundos de estados de raton y los tokens aprendidos; todo se procesa en un unico forward pass. El servidor convierte cada prediccion en 4 estados de raton separados 33 ms, con una nueva prediccion aproximadamente cada 133 ms segun lo permitan red y GPU. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Percepcion visual de pantalla como video (frame actual + frame de 200 ms antes + recorte foveal).
- Prediccion de acciones de raton: mover, mantener pulsado, clic, doble clic, clic derecho, scroll arriba y scroll abajo.
- Clasificacion de estado de tarea: en progreso, completada o imposible.
- Ejecucion de instrucciones cortas en lenguaje natural en ingles (por ejemplo, `Click the "Apply" button`).
- Integracion como manipulador subordinado a un LLM planificador, o uso autonomo.
- Soporte de servidor, cliente y MCP en el repositorio de Steelman Labs.
- Capacidad multilingue: limitada al ingles segun la model card.
- No se documentan capacidades de generacion de texto libre, codigo, matematicas, tool calling generico ni modo de razonamiento extendido.

## Casos de uso

- Automatizacion de tareas de escritorio repetitivas: el modelo recibe instrucciones como "rellena el formulario y pulsa Enviar" y ejecuta los clics y scrolls sobre la interfaz real, sin necesidad de selectores DOM ni APIs.
- Agente de navegador guiado por un LLM planificador: un modelo grande decide el plan y Dexter-1 ejecuta las acciones de raton, reduciendo el coste por tarea frente a usar un unico modelo grande para todo (el harness de Steelman Labs logra 92,1 % en HardBench con 0,80 USD por tarea).
- Testing end-to-end de aplicaciones GUI: el modelo puede recorrer flujos de interfaz como un usuario humano, util en pipelines de QA donde no existe automatizacion por API.
- Asistentes de accesibilidad: traduccion de instrucciones verbales o escritas en acciones concretas de raton para usuarios con movilidad reducida, con la latencia de 133 ms por prediccion del servidor.
- Ejecucion en dispositivos de borde sin GPU: con los binarios QNN sobre Hexagon NPU (QCS6490), el modelo cabe en 424 MB de RSS y 740,3 MB de binarios, habilitando computer use en portatiles o dispositivos embebidos con NPU Qualcomm.
- Automatizacion de flujos en aplicaciones de escritorio legacy sin API: el modelo opera sobre la representacion visual, por lo que funciona con software que no expone interfaces programaticas.
- Orquestacion via MCP: al exponerse como servidor MCP, puede integrarse en un ecosistema de herramientas donde un agente LLM lo invoca para ejecutar acciones fisicas sobre la pantalla.

## Benchmarks y rendimiento

Rendimiento medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, paso completo de 1.068 tokens: frame 896x512 + fovea + backbone 24 capas + cabezas, 2-PD con pesos compartidos `AR=8`/`AR=1`):

| Hardware | Precision | Binarios (vision+shards) | Vision (frame+fovea) | Backbone (1.068 tok) | Total paso | RSS / Temp |
|---|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 | 740,3 MB | 1.326,8 ms | 21,87 s (`AR=8`, 48,8 tok/s) / 98,68 s (`AR=1`) | 23,24 s (`AR=8`) | 424 MB / 50,0 °C |

Resultados del modelo base Dexter-1 0.8B en HardBench (leaderboard de Stagehand del 18-11-2026), con gpt-6.2-sol high como planificador:

| Rank | Harness | Modelo | Precision | Coste por tarea | Tiempo medio por tarea |
|---|---|---|---|---|---|
| 1 | Steelman Labs | gpt-6.2-sol + Dexter-1 0.8B | 92,1 % | 0,80 USD | 120 s |
| 2 | Claude Code | claude-fable-5-2 | 92,0 % | 1,24 USD | 378 s |
| 7 | Codex | gpt-6.2-sol | 87,0 % | 0,39 USD | 267 s |
| 14 | Codex | gpt-6.1-terra | 79,0 % | 0,12 USD | 312 s |

ComponentBench:

| Rank | Harness | Modelo | Tasa de exito | Tiempo medio por tarea |
|---|---|---|---|---|
| - | Baseline humano | - | 100 % | 4,8 s |
| 1 | Steelman Labs | gpt-6.2-sol + Dexter-1 0.8B | 98,9 % | 9,1 s |
| 2 | Browser-Use | gemini-3-flash | 95,2 % | 46,2 s |

El coste indicado corresponde a tokens de modelo a precio de lista y excluye el tiempo de GPU de Dexter-1. No se han publicado resultados de benchmarks estandar de NLP (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- Inferencia en NPU Qualcomm Hexagon: binarios QNN de 740,3 MB (vision + shards), 424 MB de RSS y 50,0 °C en QCS6490 DragonWing con modo `burst`.
- Inferencia en GPU: el servidor de Steelman Labs soporta `--device cuda:0`; en una GPU de clase RTX 4090 se recomienda ejecucion local, aunque no se publican cifras de latencia para ese hardware.
- Apple silicon: ejecucion local posible, con 700 ms o mas por paso, lo que degrada la calidad y provoca fallos en algunos gestos.
- No cabe en consumer GPU de gama baja con garantias de latencia interactiva; el modelo base de 0,8B es pequeno, pero el pipeline incluye encoder de vision y cabezas adicionales.
- Opciones de despliegue: `onnxruntime` + `onnxruntime-qnn` para NPU Qualcomm; servidor `dexter-server` (repositorio Steelman-Labs/dexter) con `uv` para GPU; cliente WebSocket en `ws://<host>:8765/ws`.
- Throughput medido en NPU: 48,8 tok/s con `AR=8` frente a una ejecucion de 98,68 s con `AR=1` para 1.068 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dexter-1-0.8B-QC (este) | 0,8B | 1280 tokens | VLA computer use, cuantizado QNN para Hexagon NPU | Apache 2.0 | Hugging Face (Xylolabs) |
| SteelmanLabs/Dexter-1-0.8B | 0,8B | 1280 tokens | VLA computer use, pesos originales | Apache 2.0 | Hugging Face |
| Hcompany/Holo-3.1-0.8B | 0,8B | No disponible | VLM base sobre Qwen 3.5 0.8B | No disponible | Hugging Face |
| gemini-3-flash (via Browser-Use) | No disponible | No disponible | Agente de navegador propietario | Propietaria | API |
| claude-fable-5-2 (via Claude Code) | No disponible | No disponible | Agente de computer use propietario | Propietaria | API |

La comparativa relevante es frente a agentes propietarios de computer use: en HardBench y ComponentBench, el combo gpt-6.2-sol + Dexter-1 0.8B supera en precision a claude-fable-5-2 y gemini-3-flash con menor tiempo medio por tarea, aunque a un coste por tarea superior al de gpt-6.2-sol solo. No hay modelos abiertos de la misma categoria y tamano con datos publicados comparables en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles; instrucciones en otros idiomas no estan garantizadas.
- Ventana de contexto de 1280 tokens, suficiente para el formato de paso disenado (instruccion + dos frames + fovea + estados de raton) pero no para dialogos largos ni documentos extensos.
- El modelo no genera texto libre ni codigo: su salida son acciones de raton y un estado de tarea. No debe evaluarse como LLM generalista.
- En Apple silicon la latencia de 700 ms o mas por paso degrada la calidad y provoca fallos en algunos gestos.
- El checkpoint QC esta acoplado a hardware Qualcomm Hexagon (QNN); no es portable a GPU sin recurrir al modelo base original.
- Los binarios QNN usan W8A16, con la perdida de precision asociada frente a los pesos originales; no se documenta una evaluacion de degradacion de accuracy tras la cuantizacion.
- Riesgo de alucinacion de acciones: el modelo puede predecir clics en posiciones incorrectas o marcar una tarea como completada sin estarlo; en produccion conviene validacion externa del estado.
- El coste por tarea reportado en HardBench excluye el tiempo de GPU de Dexter-1, por lo que la comparativa de coste no es completa.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas de Qualcomm.
- La licencia Apache 2.0 permite uso comercial, pero se deben conservar LICENSE y NOTICE del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Dexter-1-0.8B-QC
- Modelo base: https://huggingface.co/SteelmanLabs/Dexter-1-0.8B
- Modelo base de Holo: https://huggingface.co/Hcompany/Holo-3.1-0.8B
- Repositorio de codigo (servidor, cliente, MCP): https://github.com/Steelman-Labs/dexter
- Blog de lanzamiento: https://steelmanlabs.com/blog/dexter-1-08b
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/dexter-1-0-8b-qc/
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Leaderboard HardBench (Stagehand): https://www.stagehand.dev/evals
- Resultados ComponentBench: https://componentbench.com/results
