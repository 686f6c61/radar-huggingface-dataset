# Xylolabs/Dexter-1-0.8B-QC

## Resumen

Dexter-1-0.8B-QC es un paquete de cuantización W8A16 en formato QNN (ONNX Runtime para el NPU Hexagon de Qualcomm) del modelo Dexter-1-0.8B, un modelo Vision-Language-Action (VLA) para uso de ordenador desarrollado por Steelman Labs y empaquetado por Xylolabs. El modelo recibe una instrucción corta en inglés (por ejemplo, «Click the "Apply" button») y una secuencia de imágenes de pantalla, y devuelve acciones de ratón (clics, arrastres, desplazamientos) controlando directamente el cursor. Está pensado como manipulador de bajo nivel para un planificador LLM, aunque puede usarse de forma autónoma.

El modelo base tiene 0,8B parámetros y deriva de Hcompany/Holo-3.1-0.8B, construido a su vez sobre Qwen 3.5 0.8B. La arquitectura emplea DeltaNet, según las etiquetas del repositorio. Esta variante QC empaqueta el encoder de visión (233,0 MB) y el backbone de 24 capas (510,8 MB en dos binarios con pesos compartidos AR=8 y AR=1) para ejecución íntegra en NPU, con una ventana de contexto de 1.280 tokens.

Su relevancia actual es doble: por un lado, demuestra que un modelo VLA de 0,8B puede ejecutarse en hardware de borde (QCS6490 DragonWing) con 17,82 s por paso completo en un entorno de uso de ordenador; por otro, su integración con planificadores LLM alcanza el primer puesto en HardBench (92,1%) y ComponentBench (98,9%) según los datos publicados por el autor del modelo base.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeltaNet (VLA, vision-language-action), segun etiquetas del repo; modelo base de 24 capas |
| Parametros totales | 0,8B (modelo base); el paquete QNN contiene encoder de vision (233,0 MB) y backbone (510,8 MB) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.280 tokens |
| Tipos de cuantizacion | W8A16 (QNN context binaries) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | QNN context binaries para ONNX Runtime QNN (Qualcomm Hexagon NPU); tamano total del repo 1,3 GB |

## Arquitectura y entrenamiento

El modelo es un VLA de 0,8B parámetros etiquetado como DeltaNet (una arquitectura de estado recurrente lineal, tipo SSM/linear attention), con un backbone de 24 capas y un encoder de visión separado. En cada paso, el modelo procesa una secuencia de entrada compuesta por la instrucción, el fotograma más reciente de la pantalla y un fotograma anterior (la información disponible se corta tras «a frame from 200», presumiblemente 200 ms atrás). Sobre esa representación multimodal genera acciones de puntero, además de cabezales auxiliares de puntero, estado de tarea y gestos. Todos estos componentes —encoder de visión, backbone, cabezales de puntero, estado y gestos— se ejecutan en la NPU Hexagon en esta variante QC.

El modelo base Dexter-1 0.8B fue entrenado por Steelman Labs a partir de Hcompany/Holo-3.1-0.8B (basado en Qwen 3.5 0.8B) y publicado el 10 de diciembre de 2026. No se dispone de información en la model card sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. La variante QC añade una optimización de prefill con atención recursiva en bloques de 8 tokens (`--use-ar-prefill`), que reduce el tiempo por paso de 64 s (un token a la vez) a 18 s en QCS6490.

## Capacidades

- Percepción visual de la pantalla como flujo de vídeo (fotograma actual y fotograma anterior) para comprender la interfaz.
- Ejecución de acciones de ratón: clics, arrastres, desplazamientos y otros gestos de puntero.
- Interpretación de instrucciones cortas en inglés del tipo «Click the "Apply" button».
- Cabezales auxiliares de puntero, estado de tarea y gestos integrados en el paquete QNN.
- Uso como manipulador de bajo nivel para un planificador LLM (arquitectura planner + Dexter-1).
- Capacidad de ejecución autónoma sin planificador, aunque con menor fiabilidad.
- Inferencia en NPU Qualcomm Hexagon mediante ONNX Runtime QNN.
- Soporte de prefill con atención recursiva de 8 tokens (`--use-ar-prefill`).
- No se documentan capacidades de tool calling genérico, razonamiento multilingüe ni generación de texto libre fuera del dominio de acción.

## Casos de uso

- Automatización de escritorio en entornos de borde: ejecución en QCS6490 DragonWing con 17,82 s por paso y 422 MB de RSS permite desplegar agentes de uso de ordenador en dispositivos sin GPU dedicada.
- Agente de navegador asistido por planificador: con gpt-6.2-sol como planificador y Dexter-1 controlando el ratón, se obtuvieron 92,1% de precisión en HardBench y 98,9% en ComponentBench, con 120 s y 9,1 s por tarea respectivamente.
- Rellenado de formularios y flujos de escritorio repetitivos: el modelo ejecuta clics y arrastres sobre elementos nombrados en la instrucción, adecuado para tareas de RPA con interfaces gráficas.
- Pruebas E2E de aplicaciones de escritorio: el modelo puede actuar como usuario sintético que pulsa botones y gestos sobre la interfaz real, integrándose en pipelines de CI/CD mediante el servidor y cliente del repositorio de Steelman Labs.
- Integración vía MCP: el repositorio de Steelman Labs incluye servidor, cliente y MCP, lo que permite exponer las acciones de Dexter-1 como herramientas a un agente LLM.
- Prototipado de agentes de uso de ordenador en portátiles con NPU Qualcomm: el paquete QNN permite ejecutar el paso completo (codificación de visión + backbone + cabezales) en NPU con 52,8 °C, útil para validar pipelines antes de pasar a GPU.
- Investigación en VLA de bajo parámetro: servir como referencia reproducible de un VLA de 0,8B con contexto de 1.280 tokens para experimentos de planificación jerárquica.

## Benchmarks y rendimiento

Rendimiento de inferencia en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, un núcleo Cortex-A78 con `taskset -c 4`, paso completo de 1.068 tokens: fotograma 896x512 + recorte de fovea + backbone de 24 capas + cabezales de acción, 2-PD, `--use-ar-prefill`):

| Hardware | Precisión | Binarios (visión+shards) | Visión (frame+fovea) | Backbone (1.068 tok) | Paso total | RSS / Temp |
|---|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 | 743,9 MB | 1.800,4 ms | 15,97 s (66,9 tok/s) | 17,82 s | 422 MB / 52,8 °C |

Precisión en 32 escenas de escritorio dibujadas con un objetivo nombrado cada una (puntero dentro del objetivo):

| Modelo | Objetivos acertados |
|---|---|
| SteelmanLabs/Dexter-1-0.8B | 19 de 32 |
| Este paquete, QCS6490 DragonWing, `--use-ar-prefill` | 19 de 32 |
| Este paquete, QCS6490 DragonWing, un token a la vez | 19 de 32 |

Resultados del modelo base Dexter-1 0.8B en tareas de uso de ordenador:

| Rank | Harness | Modelo | HardBench: precisión | Coste/tarea | Tiempo medio/tarea |
|---|---|---|---|---|---|
| 1 | Steelman Labs | gpt-6.2-sol + Dexter-1 0.8B | 92,1% | $0,80 | 120 s |
| 2 | Claude Code | claude-fable-5-2 | 92,0% | $1,24 | 378 s |
| 7 | Codex | gpt-6.2-sol | 87,0% | $0,39 | 267 s |
| 14 | Codex | gpt-6.1-terra | 79,0% | $0,12 | 312 s |

| Rank | Harness | Modelo | ComponentBench: tasa de acierto | Tiempo medio/tarea |
|---|---|---|---|---|
| - | Baseline humano | - | 100% | 4,8 s |
| 1 | Steelman Labs | gpt-6.2-sol + Dexter-1 0.8B | 98,9% | 9,1 s |
| 2 | Browser-Use | gemini-3-flash | 95,2% | 46,2 s |

En ambos benchmarks, gpt-6.2-sol (high) actúa como planificador y Dexter-1 como manipulador. El coste indicado corresponde a tokens de modelo a precio de lista y excluye el tiempo de GPU de Dexter-1. No se han publicado resultados de benchmarks en la información disponible para el paquete QC en tareas de uso de ordenador con planificador; solo la prueba de 32 escenas de apuntado.

## Requisitos de hardware

- VRAM/RAM del paquete QNN: los binarios de visión y shards suman 743,9 MB y la ejecución completa en QCS6490 usa 422 MB de RSS.
- Hardware principal: NPU Qualcomm Hexagon (HTP v68 en QCS6490 DragonWing); el repositorio de benchmarks de Xylolabs (XylolabsInc/npu-benchmarks) puede cubrir otros SoC, pero no se detallan aquí.
- No se recomienda para GPU de consumidor: esta variante concreta requiere ONNX Runtime QNN sobre Hexagon. Para GPU (por ejemplo, RTX 4090-class) la model card del modelo base indica usar el servidor de Steelman Labs con `--device cuda:0` y el modelo original SteelmanLabs/Dexter-1-0.8B.
- En Mac con Apple silicon, el modelo base puede ejecutarse localmente, pero cada paso tarda 700 ms o más, con menor calidad y fallos en algunos gestos.
- Despliegue: ONNX Runtime + `onnxruntime-qnn` para esta variante; servidor/cliente/MCP de Steelman-Labs/dexter (protocolo WebSocket en `ws://<host>:8765/ws`) para el modelo base en GPU.
- Latencia y throughput medidos (QCS6490 DragonWing, W8A16): visión 1.800,4 ms; backbone 15,97 s a 66,9 tok/s para 1.068 tokens; paso total 17,82 s con `--use-ar-prefill`, frente a 64 s token a token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SteelmanLabs/Dexter-1-0.8B | 0,8B | 1.280 tokens (según el paquete QC del mismo backbone) | VLA de uso de ordenador | Apache 2.0 | Hugging Face |
| Xylolabs/Dexter-1-0.8B-QC (este) | 0,8B (cuantizado W8A16) | 1.280 tokens | VLA de uso de ordenador en NPU Hexagon | Apache 2.0 | Hugging Face |
| Hcompany/Holo-3.1-0.8B | 0,8B | no disponible | Modelo base multimodal | no disponible | Hugging Face |
| Qwen 3.5 0.8B | 0,8B | no disponible | LLM base | no disponible | no disponible |

No se dispone de datos de benchmarks de Holo-3.1-0.8B ni de Qwen 3.5 0.8B en la información suministrada para comparar directamente. Frente a alternativas comerciales de agentes de uso de ordenador, la model card compara el sistema gpt-6.2-sol + Dexter-1 con claude-fable-5-2 y gpt-6.2-sol solo en HardBench y con gemini-3-flash (Browser-Use) en ComponentBench, con los resultados mostrados en la sección de benchmarks.

## Limitaciones y advertencias

- Solo admite instrucciones en inglés; no hay soporte documentado de otros idiomas.
- Ventana de contexto limitada a 1.280 tokens, suficiente para instrucción más fotogramas pero no para historiales largos de interacción.
- Precisión limitada: 19 de 32 objetivos acertados en las escenas de prueba; en Mac con Apple silicon, pasos de 700 ms o más degradan la calidad y provocan fallos de gestos.
- No es un agente de propósito general: está diseñado como manipulador de bajo nivel para un planificador LLM; usarlo solo puede reducir la fiabilidad.
- El paquete QC está ligado a la NPU Hexagon de Qualcomm mediante ONNX Runtime QNN; no es portable a GPU o CPU convencionales sin usar el modelo base.
- No es un proyecto oficial de Qualcomm: la model card indica que es un proyecto comunitario independiente, sin afiliación, respaldo ni patrocinio de Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- Los binarios se reemplazaron el 2026-12-27 para corregir el orden de resultados con `--use-ar-prefill`; es necesario volver a descargar si se había descargado antes.
- Licencia Apache 2.0 heredada del modelo base. Deben revisarse también LICENSE y NOTICE del repositorio, así como las condiciones de los modelos sobre los que se construye (Holo-3.1-0.8B y Qwen 3.5 0.8B), no detalladas en la información disponible.
- Riesgo de alucinación y de acciones erróneas sobre la interfaz: el modelo genera acciones de ratón directas; en producción conviene incluir validación, límites de paso y supervisión de un planificador.
- Los resultados de HardBench y ComponentBench se obtuvieron con el harness propio de Steelman Labs y no se han replicado de forma independiente en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Dexter-1-0.8B-QC
- Modelo base: https://huggingface.co/SteelmanLabs/Dexter-1-0.8B
- Revisión del modelo base citada: https://huggingface.co/SteelmanLabs/Dexter-1-0.8B/tree/af3ca1d275c6
- Modelo antecesor: https://huggingface.co/Hcompany/Holo-3.1-0.8B
- Guía de ejecución en el Model Zoo: https://modelzoo.xylolabs.com/m/dexter-1-0-8b-qc/
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de herramientas de cuantización Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Código de Dexter (servidor, cliente y MCP): https://github.com/Steelman-Labs/dexter
- Blog de lanzamiento: https://steelmanlabs.com/blog/dexter-1-08b
- Web de Steelman Labs: https://steelmanlabs.com
- Leaderboard de HardBench (Stagehand): https://www.stagehand.dev/evals
- Resultados de ComponentBench: https://componentbench.com/results
