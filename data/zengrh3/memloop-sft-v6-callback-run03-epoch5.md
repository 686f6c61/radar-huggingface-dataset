# zengrh3/memloop-sft-v6-callback-run03-epoch5

## Resumen

MemLoop SFT v6 (callback) es un ajuste fino supervisado (SFT) del modelo Qwen3-4B-Instruct-2507, desarrollado por el usuario zengrh3, orientado a sistemas de memoria de largo plazo en arquitecturas multiagente. El modelo ha sido entrenado para desempeñar los tres roles de un sistema de recuperación de memoria (memory, retrieval y answer) y, además, para emitir retroalimentación estructurada cuando detecta un error en su propia salida o en la de un agente anterior, solicitando que se repita el paso con esa corrección.

El modelo parte de la arquitectura transformer densa de Qwen3-4B-Instruct-2507, con 4.411.424.256 parámetros totales, y se distribuye en formato safetensors con licencia Apache 2.0. Está especializado en inglés y en tareas de memoria conversacional evaluadas sobre LongMemEval y LoCoMo. Este checkpoint corresponde a la época 5 de 10 del run `sft-longmemeval-membuilder-callback-v6-2026-11-18-run03`, y se presenta explícitamente como el punto de partida de los runs de RL (GRPO) con callbacks de MemLoop.

Su relevancia radica en que introduce un mecanismo de autocorrección explícito dentro del bucle de agentes: cada respuesta es exactamente una llamada a herramienta que incluye los campos `revisit_agent` y `feedback`, lo que permite que un agente upstream rehaga su paso con información concreta sobre lo que falló. Es un modelo pequeño (4B), ejecutable en hardware de consumo, pensado para investigación en memoria de agentes más que para uso generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-4B-Instruct-2507 soporta 262.144 tokens, pero la model card no lo confirma para este ajuste) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors; no se listan GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado sobre Qwen3-4B-Instruct-2507, un transformer denso de 4.411.424.256 parámetros. No se documenta en la model card el volumen de tokens de entrenamiento ni la composición exacta del dataset, más allá de que el entrenamiento se realizó sobre LongMemEval en el run `sft-longmemeval-membuilder-callback-v6-2026-11-18-run03`, con 10 épocas planificadas y este checkpoint correspondiente a la época 5 (paso 1050), seleccionada como la mejor en LongMemEval con callbacks.

La innovación principal es el formato de entrenamiento: cada agente emite exactamente una llamada a herramienta con la estructura `<tool_call>{"name": ..., "arguments": {...}}</tool_call>`, cuyos argumentos terminan en dos campos de callback, `revisit_agent` (valores `none`, el propio agente o un agente upstream, siguiendo la cadena memory ← retrieval ← answer) y `feedback` (vacío para `none`, o una descripción corta y específica del problema). Cada entrada termina con `Callback budget: N`, con un presupuesto de 1 callback por agente y como máximo 3 por trayectoria. El modelo se ha entrenado sin modo thinking y debe servirse con la plantilla de chat incluida. Este checkpoint es la base de partida para los runs de RL con GRPO del proyecto MemLoop.

## Capacidades

- Generación de texto conversacional en inglés con formato estricto de llamada a herramienta única por turno.
- Interpretación de los tres roles del sistema de memoria: memory (construcción/gestión de memoria), retrieval (recuperación) y answer (respuesta final).
- Autocorrección mediante callbacks: detecta problemas en la salida propia o de un agente upstream, redacta feedback específico y solicita la repetición del paso.
- Razonamiento multi-paso dentro de una trayectoria de agente, con un presupuesto acotado de callbacks (1 por agente, 3 por trayectoria).
- Soporte de tool calling mediante el formato `<tool_call>` con argumentos JSON.
- Capacidad de memoria de largo plazo evaluada sobre LongMemEval y LoCoMo.
- No se documentan capacidades de visión, audio ni modo thinking en este ajuste.

## Casos de uso

- Investigación en memoria de agentes: servir el modelo como los tres agentes de un pipeline de memoria y medir el efecto de los callbacks sobre LongMemEval y LoCoMo, replicando la configuración del autor.
- Punto de partida para RL con GRPO: usar este checkpoint como inicialización de los runs de RL con callbacks del proyecto MemLoop, tal y como indica la model card.
- Asistentes conversacionales con memoria persistente: el modelo puede construir y recuperar recuerdos de conversaciones largas y responder consultas que dependen de información mencionada anteriormente.
- Sistemas multiagente con autocorrección: integrar el mecanismo `revisit_agent`/`feedback` para que un agente de respuesta devuelva el control a retrieval o memory cuando la información recuperada es insuficiente o incorrecta.
- Evaluación de pipelines de recuperación: comparar el rendimiento con y sin ejecución de callbacks (75,00 frente a 72,25 de accuracy en LongMemEval) para cuantificar el valor del bucle de retroalimentación.
- Prototipado en hardware de consumo: con 4B parámetros, es viable desplegar el modelo en una sola GPU para experimentar con arquitecturas de memoria antes de escalar a modelos mayores.
- Generación de feedback estructurado: reutilizar el formato de los campos `feedback` como señal de evaluación automática de la calidad de las salidas de otros agentes.

## Benchmarks y rendimiento

Evaluación con juez GPT-4o-mini. LongMemEval: 400 preguntas de test. LoCoMo: 856 preguntas (conversaciones 41, 42, 48, 49 y 50). El modo "with callbacks" ejecuta los callbacks que escribe el modelo; "without callbacks" los ignora.

| Benchmark | Modo | Accuracy | F1 | BLEU-1 |
|---|---|---|---|---|
| LongMemEval | with callbacks | 75,00 | 49,79 | 42,05 |
| LongMemEval | without callbacks | 72,25 | 47,32 | 39,68 |
| LoCoMo | with callbacks | 80,84 | 49,76 | 43,79 |
| LoCoMo | without callbacks | 74,88 | 46,54 | 41,07 |

No se han publicado en la información disponible comparaciones con otros modelos en estos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 9 GB solo para pesos, más overhead de KV cache; el repositorio ocupa 8,8 GB en safetensors.
- Cuantización: no se distribuyen GGUF oficiales, pero al derivar de Qwen3-4B es probable que se pueda cuantizar con herramientas estándar (llama.cpp, GPTQ, AWQ); no verificado en la información disponible.
- GPU recomendadas: A100 o H100 para servir en fp16 con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes en fp16 para contextos moderados.
- Cabe en GPU de consumo: sí, en tarjetas con 12-16 GB o más en cuantización de 8 bits, y en 8 GB con cuantización de 4 bits (estimación, no confirmada oficialmente).
- Opciones de despliegue: SGLang lee correctamente el `config.json`; vLLM 0.8.x requiere añadir `"rope_theta": 5000000` en el nivel superior de una copia del `config.json`, ya que de lo contrario cae a 10000 y produce salidas incoherentes en entradas largas. Transformers también es compatible (el config fue escrito por transformers 5.x).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia |
|---|---|---|---|---|
| MemLoop SFT v6 (callback) | 4,41B | no disponible | Memoria de largo plazo y callbacks multiagente (LongMemEval, LoCoMo) | apache-2.0 |
| Qwen3-4B-Instruct-2507 (base) | 4,41B | 262.144 tokens (según el modelo base) | Instrucciones generales, multilingüe | apache-2.0 |
| Modelos de memoria de agentes de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de otros ajustes finos comparables en la categoría de memoria de agentes con callbacks, por lo que la comparación cuantitativa de rendimiento queda como no disponible.

## Limitaciones y advertencias

- Entrenado únicamente en inglés; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Formato de salida rígido: el modelo espera y produce exactamente una llamada a herramienta por turno con los campos `revisit_agent` y `feedback`; usarlo como modelo conversacional genérico probablemente degrade la calidad.
- Debe servirse con la plantilla de chat incluida y sin modo thinking; no hacerlo puede romper el formato esperado.
- Problema conocido de compatibilidad con vLLM 0.8.x: sin el ajuste manual de `rope_theta` en el `config.json`, las salidas en entradas largas son incorrectas.
- Riesgo de alucinación inherente a un modelo de 4B en tareas de recuperación de memoria; el feedback generado puede ser incorrecto y provocar reintentos innecesarios o correcciones erróneas.
- El presupuesto de callbacks está acotado (1 por agente, 3 por trayectoria); no se ha evaluado su comportamiento fuera de ese régimen.
- Los benchmarks se han medido con un juez GPT-4o-mini y sobre dos conjuntos concretos (LongMemEval y LoCoMo); no hay evidencia de generalización a otros dominios de memoria.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no incluye garantías y su uso en producción requeriría una evaluación propia.
- Es un checkpoint intermedio de un proceso de SFT (época 5 de 10) pensado como base para RL; no es un modelo final pulido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zengrh3/memloop-sft-v6-callback-run03-epoch5
- Repositorio de código (rama `memoalign`): https://github.com/zengrh3/Memloop
- Configuración de entrenamiento SFT: `training/sft/longmemeval/membuilder/` (dentro del repositorio anterior)
- Configuración de RL GRPO con callbacks: `thirdparty/miles/examples/memloop_grpo_callback/` (dentro del repositorio anterior)
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
