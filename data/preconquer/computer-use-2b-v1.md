# preconquer/computer-use-2b-v1

## Resumen

`preconquer/computer-use-2b-v1` es un modelo de decisión multimodal especializado en tareas de computer-use, derivado de `vllm-sr/d3.1-nano` (a su vez basado en `Qwen/Qwen3.5-2B`, una arquitectura híbrida de 24 capas con Gated DeltaNet, Full Attention y codificador de visión). Lo desarrolla el usuario de Hugging Face preconquer mediante una técnica propia denominada Weight-Space Programming (WSP), implementada en Rust en el repositorio `gogoymh/wsp-cu-dm`, que aplica ediciones declarativas sobre los pesos en lugar de un ajuste fino tradicional.

El modelo resuelve un problema concreto: dada una captura de pantalla y un conjunto de opciones discretas (por ejemplo, elementos de interfaz con sus coordenadas), devuelve una distribución de probabilidad sobre qué opción seleccionar. Es un modelo "System-1" de decisión rápida, pensado para ser invocado en bucles de agentes que operan interfaces gráficas, no para generar texto libre. Su relevancia radica en que demuestra que se pueden modificar capacidades de decisión mediante ediciones de bajo rango en la capa de lectura (readout) sin reentrenar el backbone, manteniendo compatibilidad total de esquema con `transformers` y con `candle`.

Con 2.213.241.664 parámetros, licencia Apache 2.0 y un repositorio de 4,4 GB, el modelo conserva el mismo rendimiento de precisión que su base en los benchmarks medidos, pero mejora la calibración de probabilidades (la probabilidad media de la respuesta correcta sube de 0,41 a 0,45 en el promedio global).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de 24 capas: Gated DeltaNet + Full Attention, con codificador de visión |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor solo documenta ejecución en F32/F16 nativo con candle y transformers) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (617 tensores de backbone + tensor `readout` de forma `[255, 2048]` en F32) |

## Arquitectura y entrenamiento

El backbone es el de `vllm-sr/d3.1-nano`, es decir, un transformer híbrido de 24 capas que combina capas de Gated DeltaNet (atención lineal con estado recurrente) y capas de Full Attention, más un codificador de visión para entrada multimodal. Sobre ese backbone, el autor añade un tensor de lectura `readout.safetensors` de forma `[255, 2048]` en F32, que actúa como cabeza de clasificación sobre 255 opciones posibles. El pipeline es de `feature-extraction`: el modelo no genera texto, sino que produce una distribución de probabilidad sobre las opciones proporcionadas.

El "entrenamiento" no es un fine-tuning clásico. Se aplica Weight-Space Programming (WSP) mediante el motor en Rust `wsp-cu-dm`, con un IR declarativo (`wsp-edit-ir/1`), streaming de capas copy-on-write y rollback automático sobre un conjunto de holdout. La edición adoptada es una alineación contrastiva de rango 4 sobre el readout (`scale = 0.15`, receta `wsp-v1-recipe.json`) más una calibración de temperatura a 0,85 en `decision_config.json`. Se probaron cuatro iteraciones; solo la primera se adoptó, y las otras tres se revirtieron porque degradaban la precisión de exploración (de 65,77 % a 63,27 % o 64,52 %). El backbone, el tokenizador, `modeling_d3.py` y `pipeline_d3.py` se preservan sin cambios, con paridad de esquema del 100 % y cero valores NaN/Inf.

## Capacidades

- Decisión sobre opciones discretas: dado un estado (texto o captura de pantalla) y una lista de opciones con etiquetas y, opcionalmente, coordenadas, devuelve la opción más probable y el vector de probabilidades.
- Grounding de elementos de interfaz: localización de elementos UI en capturas de pantalla (evaluado en ScreenSpot-v2, ScreenSpot-Pro, OSWorld-G, UI-Vision, VenusBench-GD).
- Comprensión de estado de pantalla y contexto de tarea: el modelo recibe una descripción textual del estado y las instrucciones, y combina esa información con la imagen.
- Soporte multimodal: entrada de imagen vía codificador de visión, con preprocesado configurable (`som=true, vision=true, profile=FastCpu` en los benchmarks).
- Inferencia de un solo paso (single forward pass): no es un modelo de razonamiento multi-paso ni genera cadenas de pensamiento.
- Compatibilidad con `transformers` (`trust_remote_code=True`) y con Rust `candle` mediante el motor `wsp-cu-dm`.
- No dispone de tool calling, generación de texto libre, capacidades de agente autónomo ni modo thinking documentados.

## Casos de uso

- Agentes de automatización de escritorio: el modelo actúa como política de selección de acción en un bucle de agente que captura la pantalla, enumera los elementos interactivos y consulta al modelo qué elemento pulsar. Es adecuado porque devuelve directamente una distribución sobre opciones con coordenadas, sin necesidad de parsear texto generado.
- Rellenado de formularios web: dado el estado del formulario y la lista de campos y botones, el modelo elige el siguiente control a interactuar; su evaluación en Mind2Web (53,8 %) y OSWorld-G (93,8 %) respalda este uso.
- Navegación guiada en aplicaciones de escritorio: para tareas de grounding de elementos en interfaces densas (ScreenSpot-Pro, 68,8 %), el modelo selecciona el elemento objetivo entre candidatos propuestos por un detector.
- Enrutado de decisiones en pipelines RPA: integrado como clasificador de bajo coste (1,5 s de latencia media, 8,63 GB de RSS pico en Metal) para decidir entre acciones predefinidas antes de invocar herramientas más costosas.
- Evaluación de políticas de computer-use: como modelo de referencia "System-1" para comparar con modelos de decisión más grandes en benchmarks de grounding.
- Prototipado de investigación en Weight-Space Programming: el repositorio `wsp-cu-dm` y el IR `wsp-edit-ir/1` permiten reproducir y extender las ediciones de pesos sobre el backbone, útil para estudiar edición de modelos sin reentrenamiento.
- Despliegue en entornos con restricciones de memoria: con 8,6 GB de RSS pico y ejecución en Metal (macOS aarch64), es viable en estaciones de trabajo con GPU consumer de gama alta.

## Benchmarks y rendimiento

Los datos provienen de ejecuciones medidas por el autor con `candle` nativo en macOS aarch64 sobre Metal, `seed = 42`, preprocesado `som=true, vision=true, profile=FastCpu`. No se han publicado resultados de benchmarks adicionales en la información disponible.

| Benchmark | VLX-Decide-2B | d3.1-nano | computer-use-2b-v1 | GT Prob |
|---|---:|---:|---:|---:|
| ScreenSpot-v2 (16) | 87,5 % | 81,3 % | 81,3 % | 0,60 -> 0,65 |
| ScreenSpot-Pro (16) | 68,8 % | 68,8 % | 68,8 % | 0,37 -> 0,40 |
| OSWorld-G (16) | 100,0 % | 93,8 % | 93,8 % | 0,60 -> 0,65 |
| Mind2Web (13) | 61,5 % | 53,8 % | 53,8 % | 0,43 -> 0,46 |
| GUI-360° (16) | 50,0 % | 31,3 % | 31,3 % | 0,18 -> 0,20 |
| UI-Vision (16) | 75,0 % | 37,5 % | 37,5 % | 0,29 -> 0,30 |
| VenusBench-GD (16) | 100,0 % | 75,0 % | 75,0 % | 0,43 -> 0,48 |
| OmniAct (16) | 81,3 % | 56,3 % | 56,3 % | 0,39 -> 0,43 |
| Exploration Avg (5) | 73,6 % | 65,8 % | 65,8 % | 0,43 -> 0,47 |
| Holdout Avg (3) | 85,4 % | 56,3 % | 56,3 % | 0,37 -> 0,40 |
| Overall Avg (8) | 78,0 % | 62,2 % | 62,2 % | 0,41 -> 0,45 |
| Peak RSS | 8,61 GB | 8,60 GB | 8,63 GB | — |
| Avg Latency | 1,40 s | 1,43 s | 1,50 s | — |

Notas: el número entre paréntesis es el número de muestras evaluadas (n = 125 total). Las métricas de UI-Vision, VenusBench-GD y OmniAct son de holdout (excluidas del ajuste WSP). OSWorld-Verified y VisualWebArena no se evaluaron porque requieren entornos VM/Docker en vivo; el harness registra `status: "env_required"` en lugar de inventar resultados.

## Requisitos de hardware

- VRAM/RAM estimada: el autor reporta un Peak RSS de 8,63 GB en ejecución nativa con `candle` sobre Metal (macOS aarch64). En GPU dedicada, el peso en F32 de 2,2B parámetros más el readout `[255, 2048]` y el codificador de visión sitúa la huella en torno a 8-9 GB; no se documentan cuantizaciones que la reduzcan.
- GPU recomendadas: no hay datos específicos del autor. Por huella de memoria, encaja en RTX 4090 (24 GB), RTX 4080 (16 GB) y RTX 3090 (24 GB); en A100/H100 sobra capacidad, pero no se aportan cifras de throughput en esas GPU.
- Cabe en GPU consumer: sí, en tarjetas con 12 GB o más de VRAM en F16/F32; no se ha verificado el comportamiento en 8 GB.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (Python) y `candle` mediante `wsp-cu-dm` (Rust). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el tag `endpoints_compatible` aparece en los metadatos del Hub.
- Latencia y throughput: 1,50 s de latencia media por decisión en el entorno de benchmark del autor (macOS aarch64, Metal). No se reporta throughput en tokens/s porque el modelo no genera texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall Avg (8) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| preconquer/computer-use-2b-v1 | 2,21 B | no disponible | 62,2 % | Apache 2.0 | Hugging Face |
| vllm-sr/d3.1-nano (base) | no disponible | no disponible | 62,2 % | Apache 2.0 | Hugging Face |
| VLX-Decide-2B | no disponible | no disponible | 78,0 % | no disponible | no disponible |

El modelo iguala en precisión a su base `d3.1-nano` en los ocho benchmarks y mejora la calibración de probabilidades (GT Prob media de 0,41 a 0,45). Queda por debajo de VLX-Decide-2B en todos los benchmarks reportados, con una diferencia de 15,8 puntos en el promedio global. No se dispone de datos de otros modelos de decisión de computer-use en la información proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto: es un clasificador de opciones. No debe usarse para diálogo, generación de código ni razonamiento libre.
- No se han publicado datos sobre sesgos, idiomas soportados ni composición del dataset de entrenamiento del backbone; el campo de idiomas figura como "no disponible".
- La longitud de contexto no está documentada, lo que impide planificar tareas con estados de pantalla muy extensos.
- Riesgo de alucinación en el sentido de seleccionar una opción incorrecta cuando la probabilidad está poco concentrada; la calibración mejora con WSP, pero la precisión en holdout (56,3 %) es baja en tareas fuera de distribución.
- El uso comercial está permitido por la licencia Apache 2.0, pero el modelo base `vllm-sr/d3.1-nano` y `Qwen/Qwen3.5-2B` imponen sus propias condiciones; conviene revisar el NOTICE del repositorio.
- Requiere `trust_remote_code=True` en `transformers`, lo que implica ejecutar código del autor; auditar `modeling_d3.py` y `pipeline_d3.py` antes de producción.
- El motor `wsp-cu-dm` solo se ha validado en Rust `candle` sobre macOS aarch64/Metal; no hay evidencia publicada de ejecución en CUDA ni en servidores Linux.
- Los benchmarks de OSWorld-Verified y VisualWebArena no se han medido (entorno no disponible), por lo que el rendimiento en tareas de agente de extremo a extremo está sin verificar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un modelo recién publicado sin validación de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/preconquer/computer-use-2b-v1
- Modelo base: https://huggingface.co/vllm-sr/d3.1-nano
- Repositorio GitHub del motor WSP: https://github.com/gogoymh/wsp-cu-dm
- Informe completo de benchmarks: https://github.com/gogoymh/wsp-cu-dm/blob/main/reports/wsp-v1-report.json
- Licencia Apache 2.0: https://huggingface.co/preconquer/computer-use-2b-v1/blob/main/LICENSE
- Dataset ScreenSpot-v2: https://huggingface.co/datasets/OS-Copilot/ScreenSpot-v2
- Dataset ScreenSpot-Pro: https://huggingface.co/datasets/TIGER-Lab/ScreenSpot-Pro
- Dataset OSWorld-G: https://huggingface.co/datasets/MMInstruction/OSWorld-G
- Dataset Mind2Web: https://huggingface.co/datasets/osunlp/Multimodal-Mind2Web
- Dataset GUI-360°: https://huggingface.co/datasets/vyokky/GUI-360
- Dataset UI-Vision: https://huggingface.co/datasets/ServiceNow/ui-vision
- Dataset VenusBench-GD: https://huggingface.co/datasets/inclusionAI/VenusBench-GD
- Dataset OmniAct: https://huggingface.co/datasets/Writer/omniact
