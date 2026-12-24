# Xylolabs/Dexter-1-0.8B-QC

## Resumen

Dexter-1-0.8B-QC es una compilación para NPU Qualcomm Hexagon del modelo Dexter-1 0.8B, un modelo Vision-Language-Action (VLA) orientado al uso de ordenador ("computer use"). El original lo desarrolla Steelman Labs, y esta variante la publica Xylolabs como binarios de contexto QNN en precisión W8A16, ejecutables con `onnxruntime-qnn`. El modelo recibe como entrada una instrucción breve en inglés, capturas de pantalla, un recorte ampliado centrado en el cursor y el historial reciente de estados del ratón, y produce la siguiente acción: posición objetivo del cursor y tipo de gesto.

El problema que resuelve es la ejecución fiable de acciones de ratón de bajo nivel dentro de flujos de automatización de interfaz gráfica, pensado para actuar como "manipulador" de un planificador LLM (o de forma autónoma). Su relevancia ahora radica en que demuestra inferencia VLA completa —encoder visual, backbone de 24 capas y cabezas de acción— sobre hardware embebido Qualcomm (QCS6490 / Hexagon HTP v68), con un paso de acción completo de 1.068 tokens en 23,24 s usando decodificación especulativa AR=8.

La arquitectura del backbone es de tipo DeltaNet según las etiquetas del repositorio, con 0,8B parámetros y una ventana de contexto de 1.280 tokens en los binarios QNN. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action sobre backbone DeltaNet (etiqueta `deltanet`); 24 capas en el backbone, encoder visual y cabezas de puntero, estado de tarea y gesto |
| Parametros totales | 0,8B |
| Parametros activos | no disponible |
| Longitud de contexto | 1.280 tokens (en los binarios QNN); paso de acción de referencia de 1.068 tokens |
| Tipos de cuantizacion | W8A16 (enteros de 8 bits en pesos, activaciones de 16 bits) para QNN |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios de contexto QNN para ONNX Runtime (`onnxruntime-qnn`), empaquetados en repo de 2,7 GB; vision encoder 222,5 MB, backbone 517,7 MB en dos binarios compartidos AR=8/AR=1 |

## Arquitectura y entrenamiento

Dexter-1 0.8B es un modelo VLA construido sobre Hcompany/Holo-3.1-0.8B, a su vez derivado de Qwen 3.5 0.8B. En cada paso, el modelo consume una secuencia única compuesta por: la instrucción textual, el fotograma más reciente de pantalla y otro de 200 ms antes, un recorte ampliado alrededor del cursor, los últimos 2 segundos de estados del ratón y 4 tokens aprendidos. Un backbone VLM procesa toda la secuencia en un único forward pass. Después, un clasificador determina el estado de la tarea (en progreso, terminada o imposible) y dos cabezas predicen la siguiente acción: una la posición objetivo y otra el tipo de gesto (mover, mantener, clic, doble clic, clic derecho, desplazar arriba y desplazar abajo). El servidor convierte cada predicción en 4 estados de ratón separados 33 ms, con una nueva predicción aproximadamente cada 133 ms o según lo permitan la red y la GPU.

Los datos concretos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La innovación destacable de esta publicación es la compilación W8A16 para NPU Hexagon con dos binarios de backbone compartidos en pesos para decodificación especulativa con AR=8 y AR=1, lo que permite ejecutar el encoder visual, el backbone y todas las cabezas íntegramente en la NPU.

## Capacidades

- Percepción visual de pantalla como vídeo: consume el fotograma actual y uno de 200 ms antes, más un recorte ampliado alrededor del cursor.
- Control directo del cursor: predicción de posición objetivo y del gesto (mover, mantener, clic, doble clic, clic derecho, scroll arriba y scroll abajo).
- Clasificación de estado de tarea: en progreso, terminada o imposible.
- Ejecución de instrucciones cortas en inglés, como `Click the "Apply" button`.
- Funciona como manipulador de bajo nivel para un planificador LLM, aunque también puede usarse de forma autónoma.
- Integración mediante servidor WebSocket (`ws://<host>:8765/ws`) y MCP en el repositorio de Steelman Labs.
- Decodificación especulativa AR=8 para acelerar la generación del backbone en NPU.
- No dispone de capacidades de generación de texto libre, código, matemáticas ni visión genérica fuera del dominio de control de interfaz.

## Casos de uso

- Automatización de tareas de escritorio repetitivas: el modelo traduce instrucciones breves en clics, arrastres y desplazamientos directos sobre la interfaz, sin necesidad de selectores DOM ni scripts frágiles.
- Agente de navegador guiado por un planificador LLM: se usa como capa de ejecución de ratón mientras un LLM de mayor tamaño decide los pasos; en HardBench alcanzó 92,1 % de precisión combinado con gpt-6.2-sol.
- Asistentes de accesibilidad por voz o texto: una instrucción como "haz clic en Aplicar" se convierte en movimientos de cursor, útil para usuarios con movilidad reducida.
- Pruebas de regresión de interfaz gráfica: el modelo puede ejecutar flujos de componentes de UI; en ComponentBench logró 98,9 % de tasa de aprobación con 9,1 s por tarea.
- Automatización de formularios y back-offices: cubre secuencias de clics, dobles clics y scroll en aplicaciones de escritorio sin API programática.
- Ejecución en dispositivo embebido o industrial: los binarios QNN corren íntegramente en NPU Qualcomm (QCS6490) con 424 MB de RSS, adecuado para quioscos o terminales con recursos limitados.
- Sustituto de automatizaciones RPA tradicionales: elimina la dependencia de coordenadas fijas al predecir la posición a partir de la imagen y del contexto del cursor.

## Benchmarks y rendimiento

Rendimiento medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`) para un paso completo de 1.068 tokens (fotograma 896x512 + recorte de fovea + backbone de 24 capas + cabezas de acción, 2-PD con AR=8/AR=1):

| Hardware | Precision | Binarios (vision+shards) | Vision (frame+fovea) | Backbone (1.068 tok) | Total Step | RSS / Temp |
|---|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 | 740,3 MB | 1.326,8 ms | 21,87 s (AR=8, 48,8 tok/s) / 98,68 s (AR=1) | 23,24 s (AR=8) | 424 MB / 50,0 °C |

Resultados del modelo base Dexter-1 0.8B en tareas de agente:

HardBench (frente al leaderboard de Stagehand de 2026-11-18):

| Rank | Harness | Modelo | Precision | Coste por tarea | Tiempo medio por tarea |
|---|---|---|---|---|---|
| 1 | Steelman Labs | gpt-6.2-sol + Dexter-1 0.8B | 92,1 % | 0,80 USD | 120 s |
| 2 | Claude Code | claude-fable-5-2 | 92,0 % | 1,24 USD | 378 s |
| 7 | Codex | gpt-6.2-sol | 87,0 % | 0,39 USD | 267 s |
| 14 | Codex | gpt-6.1-terra | 79,0 % | 0,12 USD | 312 s |

ComponentBench:

| Rank | Harness | Modelo | Pass rate | Tiempo medio por tarea |
|---|---|---|---|---|
| - | Human baseline | - | 100 % | 4,8 s |
| 1 | Steelman Labs | gpt-6.2-sol + Dexter-1 0.8B | 98,9 % | 9,1 s |
| 2 | Browser-Use | gemini-3-flash | 95,2 % | 46,2 s |

Nota: los resultados de HardBench y ComponentBench se obtuvieron con el harness de Steelman Labs, donde gpt-6.2-sol high actúa como planificador y Dexter-1 realiza el trabajo de ratón. El coste excluye el tiempo de GPU de Dexter-1. Los benchmarks anteriores corresponden al modelo base, no a la compilación QNN, cuya única métrica publicada es la de latencia en QCS6490.

## Requisitos de hardware

- Hardware objetivo de esta publicación: NPU Qualcomm Hexagon HTP v68 sobre QCS6490 DragonWing, con 740,3 MB de binarios y 424 MB de RSS.
- Consumo térmico medido: 50,0 °C en QCS6490.
- Para el modelo base Dexter-1 0.8B: se recomienda GPU clase RTX 4090 para servidor (`--device cuda:0`), con pasos de predicción en torno a 133 ms según red y GPU.
- En Mac con Apple silicon es posible la inferencia local, pero cada paso tarda 700 ms o más, degradando la calidad y provocando fallos en algunos gestos.
- Drivers/entornos de despliegue: `onnxruntime` + `onnxruntime-qnn`, `numpy`, `pillow`, `tokenizers<1`, `huggingface-hub`.
- Despliegue del modelo base: repositorio `Steelman-Labs/dexter` con servidor `dexter-server serve` y cliente vía WebSocket (`ws://<host>:8765/ws`).
- No se dispone de datos de VRAM para inferencia del modelo base en formatos estándar (safetensors/GGUF) ni de instrucciones de despliegue con vLLM, llama.cpp, Ollama o TGI en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en HardBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dexter-1-0.8B-QC (esta publicacion) | 0,8B | 1.280 tokens (QNN) | No medido en QNN; base con gpt-6.2-sol 92,1 % | Apache 2.0 | Hugging Face + Model Zoo de Xylolabs |
| SteelmanLabs/Dexter-1-0.8B | 0,8B | no disponible | 92,1 % (con gpt-6.2-sol) | Apache 2.0 | Hugging Face y GitHub |
| claude-fable-5-2 (harness Claude Code) | no disponible | no disponible | 92,0 % | propietaria | servicio en la nube |
| gpt-6.2-sol (harness Codex) | no disponible | no disponible | 87,0 % | propietaria | servicio en la nube |

## Limitaciones y advertencias

- Solo soporta inglés (`en`) en la instrucción; no se declaran otros idiomas.
- La compilación está específicamente orientada a NPU Qualcomm Hexagon HTP v68 y binarios QNN; no es portable a GPU sin volver al modelo base.
- El contexto de 1.280 tokens limita la longitud de instrucción y el historial incluido por paso.
- En Mac con Apple silicon la latencia por paso (≥700 ms) provoca fallos en algunos gestos, según la model card.
- Existe riesgo de predicciones erróneas de posición o tipo de gesto; la cabeza de estado admite la categoría "impossible", pero no hay garantía de recuperación sin supervisión.
- Los benchmarks publicados (HardBench, ComponentBench) corresponden al modelo base dentro del harness de Steelman Labs con un planificador LLM; no son cifras de esta compilación QNN, de la que solo hay latencias en QCS6490.
- El coste por tarea reportado en HardBench excluye el tiempo de GPU de Dexter-1, por lo que la comparativa económica está parcializada.
- Proyecto comunitario independiente no afiliado, patrocinado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- La licencia Apache 2.0 la hereda del modelo base SteelmanLabs/Dexter-1-0.8B; conviene revisar `LICENSE` y `NOTICE` del repositorio antes de uso comercial en producción.
- El repo no registra descargas ni "likes" hasta la fecha, y las métricas de validación detalladas dependen de `BENCHMARKS.md`, no incluidas en esta información.

## Enlaces

- Hugging Face (esta compilación): https://huggingface.co/Xylolabs/Dexter-1-0.8B-QC
- Modelo base: https://huggingface.co/SteelmanLabs/Dexter-1-0.8B
- Modelo base (revisión concreta): https://huggingface.co/SteelmanLabs/Dexter-1-0.8B/tree/af3ca1d275c6
- Base del backbone: https://huggingface.co/Hcompany/Holo-3.1-0.8B
- Codigo (servidor, cliente y MCP): https://github.com/Steelman-Labs/dexter
- Blog de lanzamiento: https://steelmanlabs.com/blog/dexter-1-08b
- Web de Steelman Labs: https://steelmanlabs.com
- Model Zoo run guide (Xylolabs): https://modelzoo.xylolabs.com/m/dexter-1-0-8b-qc/
- Benchmarks de NPU (Xylolabs): https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de assets Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- HardBench / leaderboard Stagehand: https://www.stagehand.dev/evals
- ComponentBench: https://componentbench.com/results
