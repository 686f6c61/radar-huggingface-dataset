# Xylolabs/Dexter-1-0.8B-QC

## Resumen

Dexter-1-0.8B-QC es un paquete de inferencia cuantizado en W8A16 para el NPU Hexagon de Qualcomm, derivado de Dexter-1 0.8B de Steelman Labs. Dexter-1 es un modelo Vision-Language-Action (VLA) orientado al uso de ordenador: recibe una instruccion corta en lenguaje natural, como `Click the "Apply" button`, percibe la pantalla como flujo de video y ejecuta acciones de raton (clics, arrastres, desplazamientos) controlando directamente el cursor.

El paquete de Xylolabs convierte los pesos originales del punto de control `af3ca1d275c6` en binarios de contexto QNN ejecutables sobre el Hexagon HTP v68. Se ejecutan en el NPU tanto el codificador visual (233,0 MB), el backbone de 24 capas (510,8 MB repartidos en dos binarios con pesos compartidos, uno con ratio de atencion AR=8 y otro con AR=1) como las cabezas de puntero, estado de tarea y gestos, con una ventana de contexto de 1.280 tokens.

Su relevancia actual se debe al despliegue en placa local: en un QCS6490 DragonWing, un paso completo de accion de 1.068 tokens con `--use-ar-prefill` consume 17,82 s y mantiene una precision de acierto de 19 de 32 objetivos, identica a la del modelo original. El conjunto es Apache 2.0 y esta pensado para acoplarse a un planificador LLM o funcionar de forma autonoma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) con backbone de 24 capas y variante DeltaNet; codificador visual mas cabezas de puntero, estado de tarea y gestos |
| Parametros totales | 0,8 B en el modelo base (SteelmanLabs/Dexter-1-0.8B) |
| Parametros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | 1.280 tokens |
| Tipos de cuantizacion | W8A16 en binarios de contexto QNN para Hexagon NPU |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios de contexto QNN (formato nativo de Qualcomm), con libreria onnxruntime / onnxruntime-qnn; tamano del repo 1,3 GB |

## Arquitectura y entrenamiento

El paquete deriva de Dexter-1 0.8B, que a su vez parte de Hcompany/Holo-3.1-0.8B, construido sobre Qwen 3.5 0.8B. El backbone tiene 24 capas y se distribuye en dos binarios de pesos compartidos con ratios de atencion distintos (AR=8 y AR=1), lo que permite procesar prefill de contexto largo y decodificacion paso a paso con los mismos pesos. El codificador visual procesa un fotograma de 896x512 junto con un recorte de fovea, y las cabezas especializadas traducen la representacion en coordenadas de puntero, estado de la tarea y gestos de raton.

Toda la pila (vision, backbone y cabezas) se compila para el Hexagon HTP v68 en modo `burst`, ejecutandose con `--use-ar-prefill` sobre un unico nucleo Cortex-A78. El paquete ocupa 743,9 MB de binarios (vision mas shards). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base. Entre los detalles tecnicos destacables, cada paso admite estrategia de 2-PD y prefill con AR=8 para reducir el tiempo por accion.

## Capacidades

- Percepcion visual del estado de la pantalla como video en resolucion 896x512 con recorte de fovea.
- Ejecucion de acciones de raton: clic, arrastre, desplazamiento y gestos de puntero.
- Seguimiento de instrucciones cortas en ingles orientadas a objetivos visuales concretos.
- Control directo del cursor mediante cabezas de puntero en lugar de coordenadas generadas como texto.
- Interoperacion con un planificador LLM externo (el modelo actua como manipulador) o uso autonimo.
- Integracion mediante servidor y cliente WebSocket y servidor MCP del repositorio Steelman-Labs/dexter.
- Inferencia completa en NPU Qualcomm sin GPU dedicada.
- No se declara soporte de tool calling generico ni capacidades de audio.

## Casos de uso

- Automatizacion de escritorio en placas Qualcomm: ejecutar tareas guiadas sobre un dispositivo embebido con QCS6490, controlando el cursor a partir de instrucciones puntuales; el paquete QNN permite prescindir de GPU y mantener el consumo en 422 MB de RSS y 52,8 grados centigrados.
- Agente de navegador guiado por un planificador LLM: el LLM decide la siguiente accion logica y Dexter-1 se encarga del movimiento fisico del cursor; en el harness de Steelman Labs esta combinacion obtiene 92,1% en HardBench y 98,9% en ComponentBench.
- Pruebas automatizadas de interfaces graficas: verificar que un boton o control responde correctamente mediante instrucciones como `Click the "Apply" button`, con 19 de 32 objetivos acertados en escenas de escritorio dibujadas.
- Rellenado de formularios y flujos administrativos: encadenar arrastres, clics y desplazamientos para recorrer ventanas con muchos controles, aprovechando la ventana de 1.280 tokens para retener contexto de la tarea en curso.
- Asistencia remota sobre kioscos o paneles industriales: desplegar un agente que interprete la pantalla de un HMI y realice operaciones repetitivas sin infraestructura de servidor dedicada.
- Prototipado de agentes de computer-use en local: validar politicas de planificacion contra el modelo real en un entorno sin coste de tokens de un modelo fronteriza, usando el servidor WebSocket incluido en el repositorio.

## Benchmarks y rendimiento

Rendimiento de inferencia medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, un nucleo Cortex-A78, paso completo de 1.068 tokens, 2-PD, `--use-ar-prefill`):

| Hardware | Precision | Binarios (vision+shards) | Vision (frame+fovea) | Backbone (1.068 tok) | Paso total | RSS / Temperatura |
|---|---:|---:|---:|---:|---:|---|
| QCS6490 DragonWing | W8A16 | 743,9 MB | 1.800,4 ms | 15,97 s (66,9 tok/s) | 17,82 s | 422 MB / 52,8 °C |

Precision de punteria en 32 escenas de escritorio dibujadas con un objetivo nombrado (puntero dentro del objetivo):

| Modelo | Objetivos acertados |
|---|---:|
| SteelmanLabs/Dexter-1-0.8B | 19 de 32 |
| Este paquete en QCS6490 DragonWing con `--use-ar-prefill` | 19 de 32 |
| Este paquete en QCS6490 DragonWing, token a token | 19 de 32 |

Resultados del modelo base dentro de harness con planificador LLM:

| Benchmark | Harness | Modelo | Resultado | Coste por tarea | Tiempo medio |
|---|---|---|---:|---:|---:|
| HardBench | Steelman Labs | gpt-6.2-sol + Dexter-1 0.8B | 92,1% | $0,80 | 120 s |
| HardBench | Claude Code | claude-fable-5-2 | 92,0% | $1,24 | 378 s |
| HardBench | Codex | gpt-6.2-sol | 87,0% | $0,39 | 267 s |
| ComponentBench | Steelman Labs | gpt-6.2-sol + Dexter-1 0.8B | 98,9% | no disponible | 9,1 s |
| ComponentBench | Browser-Use | gemini-3-flash | 95,2% | no disponible | 46,2 s |

No se han publicado resultados de benchmarks en la informacion disponible para este paquete QNN mas alla de los indicados arriba.

## Requisitos de hardware

- Plataforma objetivo: NPU Qualcomm Hexagon HTP v68 (probado en QCS6490 DragonWing).
- Huella en memoria: 422 MB de RSS con el proceso en ejecucion; binarios de 743,9 MB (vision 233,0 MB y backbone 510,8 MB en dos shards).
- No cabe en GPU consumer ni CUDA: los binarios son de contexto QNN y requieren la pila `onnxruntime-qnn`.
- Despliegue: `onnxruntime`, `onnxruntime-qnn`, `numpy`, `pillow`, `tokenizers<1` y `huggingface-hub`; en placa con `fastrpc` 1.0.7 es necesario instalar `fastrpc-dev`.
- Script de ejecucion incluido `run_dexter_qcs6490.py` y `qnn_multipd.py`; fijar afinidad con `taskset -c 4`.
- Latencia: 1.800,4 ms para el codificador visual y 15,97 s para el backbone (66,9 tok/s), con un total de 17,82 s por paso.
- El modelo base (sin cuantizar QNN) se ejecuta con servidor y cliente del repositorio Steelman-Labs/dexter; en GPU 4090-class con `--device cuda:0` y en Mac con Apple silicon cada paso tarda 700 ms o mas, degradando la calidad. Para el paquete QNN no se han publicado mediciones en 4090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado destacado | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs/Dexter-1-0.8B-QC | 0,8 B | 1.280 tok | 19/32 objetivos; paso de 17,82 s en QCS6490 | Apache 2.0 | Hugging Face, ONNX Runtime QNN |
| SteelmanLabs/Dexter-1-0.8B | 0,8 B | no disponible | 19/32 objetivos; 92,1% en HardBench con planificador | Apache 2.0 | Hugging Face, servidor CUDA/Apple silicon |
| Hcompany/Holo-3.1-0.8B | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Qwen 3.5 0.8B | 0,8 B | no disponible | no disponible | no disponible | Hugging Face (modelo raiz) |

## Limitaciones y advertencias

- Solo admite instrucciones en ingles; no hay soporte multilingue declarado.
- La ventana de 1.280 tokens limita la cantidad de contexto de pantalla y de historial de acciones que puede retener un paso.
- Riesgo de fallo de gestos: la precision de punteria es del 19 de 32 en escenas sinteticas; los errores de clic o arrastre afectan a entornos reales.
- En Mac con Apple silicon la latencia superior a 700 ms por paso degrada la calidad y provoca fallos de gesto.
- Los datos de coste de HardBench en Steelman Labs omiten el tiempo de GPU del propio Dexter-1, por lo que la comparacion economica no es completa.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- Fijar la afinidad de CPU (`taskset -c 4`) es parte del procedimiento; ejecutar sin fijarla puede alterar los tiempos medidos.
- Version critica: los binarios de pesos anteriores al 2026-12-27 deben volver a descargarse; `run_dexter_qcs6490.py` y `qnn_multipd.py` se reemplazaron el 2026-12-29 porque las versiones antiguas podian colgar la placa.
- No se dispone de informacion sobre sesgos del modelo base ni sobre limites de uso comercial distintos de la licencia Apache 2.0.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de terceros minimo y sin validacion independiente publicada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Dexter-1-0.8B-QC
- Modelo base Dexter-1 0.8B: https://huggingface.co/SteelmanLabs/Dexter-1-0.8B (punto de control `af3ca1d275c6`: https://huggingface.co/SteelmanLabs/Dexter-1-0.8B/tree/af3ca1d275c6)
- Modelo raiz Holo-3.1-0.8B: https://huggingface.co/Hcompany/Holo-3.1-0.8B
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/dexter-1-0.8b-qc/
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de utilidades Tensix BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del paquete: https://huggingface.co/Xylolabs/Dexter-1-0.8B-QC/blob/main/BENCHMARKS.md
- Codigo servidor, cliente y MCP: https://github.com/Steelman-Labs/dexter
- Nota de lanzamiento: https://steelmanlabs.com/blog/dexter-1-08b
- Steelman Labs: https://steelmanlabs.com
- Leaderboard de Stagehand: https://www.stagehand.dev/evals
- ComponentBench: https://componentbench.com/results
