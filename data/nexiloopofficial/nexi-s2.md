# nexiloopofficial/nexi-s2

## Resumen

NEXI-S2 es un modelo de decisión especializado en "computer use" desarrollado por nexiloopofficial. A diferencia de los agentes basados en VLMs en la nube, NEXI-S2 no procesa píxeles ni requiere conectividad: lee un árbol de accesibilidad (accessibility tree) ya disponible localmente y puntúa cada control accionable para decidir cuál es el siguiente elemento sobre el que actuar. Con 1.918.722 parámetros en fp32 (7,7 MB de exportación), es un modelo pensado para ejecutarse en CPU y en el borde (edge).

Su relevancia radica en la latencia: NEXI-S2 decide en 2,9–3,6 ms de media en un procesador de 8 núcleos sin GPU, frente a los segundos por paso que implican las llamadas a VLMs en la nube (latencia de red más inferencia de un modelo grande). Se distribuye junto con un runtime en Rust puro sin dependencias, con paridad bit a bit verificada frente a la referencia en PyTorch, y con un consumo pico de RSS de 24 MB.

El modelo está orientado a actuar como la ruta rápida de agentes de escritorio: cuando la confianza es alta, ejecuta el clic directamente; en caso contrario, cede el control a un planificador. Es el fast path del modo Glide de Vouy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de decisión sobre candidatos (detalles de capas no disponibles; inferencia secuencial sobre hasta 32 candidatos) |
| Parametros totales | 1.918.722 (fp32, exportación de 7,7 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explícitamente; opera sobre escenas de hasta 32 candidatos y árboles de accesibilidad |
| Tipos de cuantizacion | No disponible (checkpoint en fp32; formato binario f32 documentado) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`s2.pt`) y binario portable f32 (`nexi-s2.bin`) |

## Arquitectura y entrenamiento

NEXI-S2 es una red neuronal de decisión de 1.918.722 parámetros que recibe una instrucción en lenguaje natural y una lista de candidatos extraídos de un árbol de accesibilidad (cada candidato con id, acción y etiqueta), y devuelve una distribución de probabilidad sobre los candidatos junto con una probabilidad de abstención. La model card no detalla el número de capas, dimensiones ni mecanismo de atención; sí documenta que el modelo puntúa escenas de hasta 32 candidatos, frente a los 16 de NEXI-S1 v2.

El entrenamiento se realizó sobre datos sintéticos en 8 núcleos de CPU sin GPU, con un coste total de aproximadamente 6 minutos. La evaluación se llevó a cabo sobre una partición sintética retenida de 1.500 filas para la precisión de elección, abstención y calibración, y sobre un banco de 43 tareas con elementos reales para la precisión en "hard bench" (paráfrasis difíciles, escenas densas, compuertas de abstención y seguridad, y árboles construidos a mano). La calibración (ECE) es de 0,011. No se menciona el uso de RLHF o DPO.

La innovación principal es el acoplamiento con un runtime en Rust sin dependencias que reproduce bit a bit la referencia en PyTorch. El runtime actual (~10 ms) es más lento que torch+MKL en servidores x86 (~3 ms) debido a multiplicaciones de matrices escalares sin intrínsecos SIMD, pero existe para permitir la integración embebida sin dependencias.

## Capacidades

- Selección de control en interfaces gráficas: dada una instrucción y un árbol de accesibilidad, elige el siguiente elemento accionable entre hasta 32 candidatos.
- Razonamiento de un solo paso orientado a decisión: no genera texto libre, sino una distribución de probabilidad sobre candidatos más una abstención.
- Mecanismo de abstención calibrado: distingue cuándo ningún candidato es adecuado (precision/recall 1,0/1,0 en la partición sintética retenida).
- Integración como fast path de agentes: cuando la confianza es alta, dispara la acción; en caso contrario, delega en un planificador.
- Ejecución offline y en CPU: no requiere GPU ni conexión de red.
- Multilingüe: no disponible (los idiomas soportados no están documentados).
- Tool calling, function calling y vision: no documentados; el modelo no procesa píxeles, la visión queda como fallback según la model card.

## Casos de uso

- Agentes de escritorio en tiempo real: usar NEXI-S2 como paso de decisión entre la observación del árbol de accesibilidad y la actuación, reduciendo la latencia por paso de segundos a ~3 ms. Es adecuado porque el árbol ya está disponible localmente y no se necesita llamada a la nube.
- Automatización RPA offline: ejecutar flujos de clic sobre aplicaciones nativas en entornos sin red o con requisitos de privacidad, dado que el modelo corre en CPU con 24 MB de RSS pico.
- Fast path con fallback a planificador: integrar el modelo en un agente donde la confianza alta ejecuta la acción directamente y la abstención delega en un VLM o planificador. La abstención calibrada (ECE 0,011) hace viable esta política.
- Asistentes de accesibilidad: aplicaciones que guían la interacción con la GUI para usuarios con discapacidad motora o visual, aprovechando el árbol de accesibilidad como entrada nativa y la baja latencia para respuestas interactivas.
- Automatización de tareas de escritorio en el borde: despliegue en dispositivos con recursos limitados (CPU de 8 núcleos, presupuesto de 1 GB, consumo de 24 MB) donde no cabe un VLM.
- Investigación en agentes de computer use: reproducibilidad completa con la cadena `model_s2.py`, `train_s2.py`, `data_s2.py`, `export_s2.py`, `parity_check.py` y el script `bench_cua.py`, con entrenamiento en ~6 minutos para iterar rápidamente sobre políticas.
- Integración en pipelines de automatización de pruebas de UI: seleccionar el control siguiente en pruebas end-to-end sin coste de tokens por paso.

## Benchmarks y rendimiento

| Metrica | NEXI-S2 | NEXI-S1 v2 | Medicion |
|---|---|---|---|
| Precision hard bench | 83,7% | 67,4% | Banco de 43 tareas con elementos reales: paráfrasis difíciles, escenas densas, abstención y seguridad, árboles a mano |
| Latencia de decisión en bucle | 2,9 ms media / 3,0 ms p90 | 5,2 ms / 7,5 ms | Mismo banco, CPU de 8 núcleos sin GPU |
| Precision en elección retenida | 99,1% | 99,7%* | 1.500 filas sintéticas retenidas (*distribuciones distintas, no comparables entre filas) |
| Precision/recall de abstención | 1,0 / 1,0 | 1,0 / 1,0 | Misma partición retenida |
| Calibración (ECE) | 0,011 | 0,043 | Misma partición retenida |
| Latencia de inferencia pura | 3,5 ms | 2,1 ms | Microbench batch-1; S2 sobre escenas de 21 candidatos frente a 4 de v2 |
| Maximo de candidatos | 32 | 16 | Escenas reales tienen 20–100 controles |
| Decision nativa en Rust | ~10 ms | — | Runtime sin dependencias |
| RSS pico (runtime Rust) | 24 MB | — | Proceso completo incluida carga del modelo |
| Parametros | 1.918.722 | ~1 M | fp32, exportación de 7,7 MB |
| Coste de entrenamiento | ~6 minutos | 72 s | 8 núcleos de CPU, sin GPU |

No se han publicado resultados de benchmarks estandar tipo MMLU, HumanEval o GSM8K en la información disponible; las cifras anteriores corresponden al banco interno de tareas de computer use.

## Requisitos de hardware

- VRAM: no aplica; el modelo corre en CPU. Checkpoint fp32 de 7,7 MB.
- GPU recomendadas: ninguna imprescindible. El modelo está diseñado para CPU (medido en 8 núcleos sin GPU).
- Consumer GPU: innecesaria; cabe en cualquier CPU con holgura (RSS pico de 24 MB en el runtime Rust).
- Opciones de despliegue: runtime en Rust puro sin dependencias (crate `nexi-s2` del repositorio vouy) y referencia en Python mediante PyTorch (`s2.pt` cargado con `torch.load`, `model_s2.S1`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 2,9 ms de media / 3,0 ms p90 de decisión en bucle sobre CPU de 8 núcleos; 3,5 ms de inferencia pura a batch-1; ~10 ms en el runtime Rust nativo, que es más lento que torch+MKL en servidores x86 (~3 ms) por el uso de matmuls escalares sin SIMD. El throughput no está documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / candidatos | Precision en computer use | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NEXI-S2 | 1.918.722 | Hasta 32 candidatos | 83,7% hard bench; 2,9 ms por decisión | Apache 2.0 | Hugging Face (nexiloopofficial/nexi-s2), runtime Rust en repo vouy |
| NEXI-S1 v2 | ~1 M | Hasta 16 candidatos | 67,4% hard bench; 5,2 ms por decisión | No disponible en la información | Mencionado en la model card de S2 |
| Agentes VLM en la nube (OpenAI CUA y similares) | No disponible | No disponible | No disponible; latencia de segundos por paso | Propietaria | API en la nube |

La comparativa con agentes VLM en la nube es cualitativa: percepción por capturas subidas frente a árbol de accesibilidad local, latencia de segundos frente a ~3 ms, siempre offline frente a nunca offline, y coste por paso en tokens de API frente a coste cero tras el despliegue. No hay cifras de benchmarks públicos comparables en la información disponible.

## Limitaciones y advertencias

- Datos de entrenamiento sintéticos y banco de evaluación construido a mano: la afirmación de mejor rendimiento se apoya en latencia medida y precisión en un banco interno; falta una ejecución en un arnés público de clase OSWorld.
- S2 elige elementos, no cargas de texto: decide qué control pulsar, no qué escribir; el contenido de la escritura recae en el planificador de tareas.
- Los fallos restantes del banco se concentran en discriminación de paráfrasis difíciles y en los límites de abstención.
- El runtime en Rust (~10 ms) es más lento que torch+MKL en x86 (~3 ms) por matmuls escalares sin SIMD; existe para permitir integración sin dependencias, no para maximizar rendimiento.
- Idiomas soportados no documentados; sesgos conocidos no documentados.
- Riesgo de alucinación en la selección de control no cuantificado fuera del banco interno; la tasa de elecciones erróneas según la propia model card es ~16,3% en el hard bench.
- Licencia Apache 2.0: permite uso comercial, aunque no se documentan garantías, github oficial ni roadmap de mantenimiento.
- El repositorio en Hugging Face tiene 0 descargas y 0 likes y un tamaño de 0.0 GB reportado, pese a que la model card describe artefactos (`s2.pt`, `nexi-s2.bin` y scripts); conviene verificar la disponibilidad real de los archivos.
- El límite de 32 candidatos puede ser insuficiente en escenas reales con 20–100 controles; la model card lo reconoce explícitamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nexiloopofficial/nexi-s2
- Repositorio Vouy (crate `nexi-s2`): https://github.com/mohameodo/vouy
- Repositorio Vouy (referencia en Rust, `nexi-s2/`): https://github.com/PupppyLoverr/vouy
- Repositorio de drivers y banco de evaluación: https://github.com/PupppyLoverr/NEXI-Models-Drivers/tree/main/nexi-cua
