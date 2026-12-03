# S4MPL3BI4S/inkling-2-mini-coding-agent-gguf

## Resumen

Inkling 2 Mini Coding Agent GGUF es una cuantización Q4_K_M del modelo base Inkling 2 Mini de Thinking Machines Lab, publicada por el usuario S4MPL3BI4S. Se trata de un fine-tuning mediante LoRA sobre el checkpoint original, orientado a generación de código y tool calling, con el adaptador ya fusionado en los pesos. El resultado se distribuye como un único fichero GGUF autónomo, por lo que no requiere descargar el modelo base ni el adaptador por separado.

El modelo resuelve el problema de desplegar un asistente de código con capacidad de llamada a herramientas en entornos locales con llama.cpp, sin necesidad de infraestructura de GPU de datacenter. Con 26.070.385.152 parámetros (aproximadamente 26 mil millones) y un peso de 17,48 GB en Q4_K_M, está pensado para ejecutarse en GPUs de consumo de gama alta o en servidores modestos.

Es relevante ahora porque el ecosistema llama.cpp ha incorporado soporte para la arquitectura del modelo (`inkling2_loop`) en builds recientes, lo que permite servirlo con una API compatible con OpenAI (`/v1/chat/completions`). La licencia Apache 2.0 del modelo base facilita su uso comercial, aunque las validaciones publicadas por el autor son únicamente smoke tests y no establecen precisión general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre del soporte en llama.cpp, `inkling2_loop`, sugiere una arquitectura con componentes recurrentes o de bucle, sin confirmación en la información disponible) |
| Parámetros totales | 26.070.385.152 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `-c 1024`, pero no se especifica el máximo del modelo) |
| Tipos de cuantización | Q4_K_M (única publicada en este repo); se genera desde una referencia BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con tokenizer y chat template embebidos) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Inkling 2 Mini de Thinking Machines Lab. El soporte en llama.cpp se denomina `inkling2_loop`, un indicador del nombre interno de la arquitectura, pero no se aportan especificaciones sobre atención, capas recurrentes o mecanismos híbridos. El modelo cuenta con 26.070.385.152 parámetros según los datos de safetensors del checkpoint.

El proceso de creación de esta publicación consta de varias etapas documentadas: primero se fusionan los deltas LoRA del adaptador `S4MPL3BI4S/inkling-2-mini-coding-agent` (revisión `0d0be913f403b8ab5b4a6e18953384598fdd29fc`) sobre el checkpoint en layout original de Unsloth (`78ac8edb76a2b7379a97067be7f1c4ac86d11c99`), no sobre los pesos NF4 empaquetados usados en entrenamiento. Después se escribe una referencia BF16 en GGUF y se cuantiza a Q4_K_M. El adaptador se entrenó, según su model card, con el dataset `driaforall/pythonic-function-calling`, orientado a llamadas a funciones en Python. No se especifican el número de tokens de entrenamiento, la composición completa del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y código: el autor valida la generación de una función Python `square` correcta tanto en Q4_K_M como en la referencia BF16.
- Tool calling / function calling: soporta llamadas estructuradas cuando se fuerza la selección con `tool_choice: "required"` y se proporciona una única herramienta; devuelve la llamada estructurada esperada en ese escenario.
- Integración con API compatible con OpenAI mediante `llama-server` y la flag `--jinja` para el chat template.
- Conversación multi-turno (tag `conversational` en el repo).
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles; el autor indica explícitamente que esta release no incluye proyector de visión ni modelo companion de decodificación especulativa.

## Casos de uso

- Asistente de código local en estación de trabajo: con 17,48 GB en Q4_K_M, puede servirse con `llama-server` en una GPU de consumo de gama alta y ofrecer autocompletado y generación de funciones sin enviar código a servicios externos.
- Automatización de llamadas a funciones en pipelines Python: el fine-tuning sobre `pythonic-function-calling` lo hace adecuado para generar argumentos estructurados de herramientas en flujos de orquestación, forzando `tool_choice` cuando el cliente requiera una llamada determinista.
- Prototipado de agentes de código: al exponer una API compatible con OpenAI, se puede conectar a frameworks de agentes existentes que esperen ese contrato, sustituyendo el endpoint remoto por uno local.
- Revisión y generación de fragmentos en CI/CD: integrado como servicio interno, puede generar o revisar código en pasos de pre-commit o pull request, con la advertencia de revisar siempre la salida antes de ejecutarla.
- Entornos con requisitos de privacidad: al ser un fichero GGUF autónomo con licencia Apache 2.0, permite despliegue on-premise sin dependencia de proveedores cloud.
- Experimentación e investigación: sirve como base para evaluar el comportamiento de tool calling de un modelo de 26B cuantizado frente a la referencia BF16, ya que el autor publica ambos para comparación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta smoke tests cualitativos: generación correcta de una función `square` en Python y devolución de una llamada estructurada de búsqueda de libro con `tool_choice: "required"` y una única herramienta, tanto en Q4_K_M como en BF16. En modo automático, ambos modelos respondieron en prosa sin devolver `tool_calls` en el mismo prompt. El autor advierte que estas pruebas no establecen precisión general de código ni de tool calling.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M ocupa 17,48 GB (decimal), por lo que se necesita al menos esa cantidad de VRAM para cargarlo completo en GPU; con overhead de contexto y KV cache, conviene disponer de 20 GB o más.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, encaja en GPUs con 24 GB o más (por ejemplo, RTX 3090/4090 en el segmento de consumo, o A100/H100 en servidor), aunque el autor no confirma modelos concretos.
- Cabe en GPU de consumo: sí, en aquellas con 24 GB de VRAM o más, siempre que se ajuste el contexto; el ejemplo del autor usa `-c 1024`.
- Opciones de despliegue: `llama-server` de llama.cpp con build que soporte `inkling2_loop` (el autor cita la release `b12930`), con CUDA. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos, por lo que no es posible establecer una comparativa rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Las validaciones publicadas son smoke tests; no hay evidencia de precisión general en código ni en tool calling.
- En modo automático (`tool_choice` no forzado), el modelo respondió en prosa sin emitir `tool_calls` en el prompt probado; los clientes que necesiten llamadas estructuradas deben forzar la selección de herramienta.
- No incluye proyector de visión ni modelo companion de decodificación especulativa.
- No se documentan sesgos conocidos, riesgo de alucinación medido ni limitaciones de idioma; los idiomas soportados figuran como no disponibles.
- Las llamadas a herramientas generadas son solicitudes para que el cliente las ejecute; el autor recomienda revisar el código y los argumentos antes de ejecutarlos.
- Licencia Apache 2.0, pero el modelo base remite a la Model Acceptable Use Policy de Thinking Machines Lab, que debe consultarse para uso comercial.
- Requiere un build de llama.cpp con soporte `inkling2_loop`; builds anteriores no cargarán el modelo.
- El adaptador no registró la revisión de entrenamiento en su configuración; el autor seleccionó el snapshot de entrenamiento a partir del historial del Hub, lo que introduce una incertidumbre documentada sobre la procedencia exacta de los pesos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/S4MPL3BI4S/inkling-2-mini-coding-agent-gguf
- Adaptador LoRA: https://huggingface.co/S4MPL3BI4S/inkling-2-mini-coding-agent
- Dataset de fine-tuning: https://huggingface.co/datasets/driaforall/pythonic-function-calling
- Modelo base (Thinking Machines Lab): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Mirror de Unsloth (layout original): https://huggingface.co/unsloth/Inkling-2-Mini
- Snapshot de entrenamiento en 4 bits: https://huggingface.co/unsloth/Inkling-2-Mini-unsloth-bnb-4bit
- Release de llama.cpp citada: https://github.com/ggml-org/llama.cpp/releases/tag/b12930
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Política de uso aceptable del modelo base: https://thinkingmachines.ai/model-acceptable-use-policy/
