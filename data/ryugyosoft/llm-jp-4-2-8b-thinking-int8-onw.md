# ryugyosoft/llm-jp-4.2-8b-thinking-int8-onw

## Resumen

`ryugyosoft/llm-jp-4.2-8b-thinking-int8-onw` es una conversión del modelo de razonamiento en japonés `llm-jp/llm-jp-4.2-8b-thinking` (desarrollado por el Instituto Nacional de Informática de Japón, NII) para el motor `onw`, que ejecuta modelos de lenguaje exclusivamente sobre la NPU integrada de los procesadores Intel Core Ultra. El repositorio contiene únicamente los pesos cuantizados a INT8 por canal y los grafos estáticos necesarios para el motor; el propio motor se descarga aparte.

El modelo base tiene 8.000 millones de parámetros con arquitectura tipo Llama, un vocabulario de 197.000 tokens y un modo de razonamiento explícito en formato harmony (pensamiento previo obligatorio antes de responder, con niveles de esfuerzo `low`/`medium`/`high`). Según la model card del autor, la versión 4.2 eleva la media agregada de cinco dominios (conocimiento, razonamiento, código, seguimiento de instrucciones y agentes) de 55,45 en la 4.1 a 67,14, con mejoras destacadas en agentes (+19,89) y razonamiento (+15,85), situándose al nivel de Qwen3.5-9B (67,02).

La relevancia inmediata de esta variante radica en que permite ejecutar un modelo de 8B en inferencia local íntegramente sobre NPU sin GPU dedicada, con una fidelidad del 98,3 % de coincidencia en el token más probable respecto al modelo bf16 original y una velocidad reportada de 13-21 tok/s con decodificación especulativa EAGLE-3 en Panther Lake.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (32 capas) con modo de razonamiento harmony |
| Parámetros totales | 8.000 millones (aproximado, derivado del nombre del modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT8 por canal (pesos de las 32 capas y capa de salida); INT4 en los embeddings; EAGLE-3 en INT8 (~468 MB) |
| Idiomas soportados | Japonés y inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos estáticos onw (`.xml` + `.bin`), `engine.json`, tokenizer y configuración originales. No usa safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer denso tipo Llama de 32 capas con vocabulario de 197.000 tokens, entrenado desde cero por LLM-jp (NII). La versión 4.2 reutiliza el preentrenamiento de la 4.1 y repite el postentrenamiento. El modelo emite razonamiento previo en inglés antes de responder (formato harmony, igual que la familia gpt-oss); el razonamiento se devuelve en el campo `reasoning_content` solo en modo pensamiento y su extensión se controla con `reasoning_effort` (`low`, `medium`, `high`).

La conversión a onw reestructura el modelo en grafos estáticos de cuantización INT8 por canal: cuatro segmentos de 8 capas más un segmento de salida independiente, con grafos de procesamiento de prompt en bloques de 64 tokens (`seg*_S64.xml`) y, desde onw 3.10.0, grafos de verificación de 4 tokens (`seg*_S4.xml`). La cuantización por canal (en lugar de por grupo) se eligió porque esta última multiplica el tiempo de compilación para NPU hasta unos 8 minutos por parte, frente a aproximadamente 1 segundo con cuantización por canal. El repositorio incluye además el modelo borrador EAGLE-3 de LLM-jp (`llm-jp/llm-jp-4.2-8b-thinking-eagle3`, 1 capa de atención, ~490 millones de parámetros) convertido a INT8 para decodificación especulativa: predice 3 tokens usando las salidas de las capas 2, 16 y 29, y el modelo principal verifica 4 tokens mediante grafos no fusionados, de modo que la salida es idéntica bit a bit a la inferencia sin especulación.

## Capacidades

- Generación de texto en japonés e inglés.
- Razonamiento con modo de pensamiento explícito en formato harmony y control de esfuerzo (`low`, `medium`, `high`).
- Generación y razonamiento de código.
- Task calling mediante API compatible con OpenAI (`tools`), con soporte de llamadas en paralelo.
- Flujos de agente y razonamiento multi-paso.
- Instrucciones conversacionales multi-turno.
- Según datos del modelo base: mejora sustancial en el dominio de agentes (+19,89 puntos frente a la versión 4.1) y en razonamiento (+15,85); el seguimiento de instrucciones supera a Qwen3.5-9B, mientras que el razonamiento queda por debajo.
- Nota: el razonamiento consume presupuesto de tokens; la model card recomienda `max_tokens` de al menos 300.

## Casos de uso

- Asistente de código local sin GPU: el modelo puede servir como backend de autocompletado o generación de funciones en japonés e inglés sobre un portátil con NPU Intel; la velocidad medida de hasta ~20,8 tok/s en generación de código con EAGLE-3 lo hace viable para consultas interactivas.
- Agentes y automatización de herramientas: con soporte de `tools` y llamadas en paralelo, puede integrarse en flujos de agente (consulta de APIs, ejecución de acciones encadenadas) expuestos como API compatible con OpenAI en `http://localhost:8000/v1`.
- Atención al cliente en japonés en entornos sin GPU: la conversación multi-turno en japonés nativo se beneficia de un modelo entrenado desde cero en japonés, ejecutable en equipos de escritorio con Intel Core Ultra.
- Resumen de documentos extensos: la model card muestra un caso de resumen de ~3.000 tokens (13,0 tok/s con EAGLE-3 en Panther Lake) con procesamiento de prompt en bloques de 64 tokens a ~320 tok/s.
- Prototipado de aplicaciones con LLM en E/S restringida: para equipos donde no hay GPU disponible o se quiere evitar el consumo energético de una, la ejecución íntegra en NPU permite desplegar un 8B en local.
- Evaluación de modelos de razonamiento en entornos de investigación con hardware modesto: el modo de pensamiento configurable (`reasoning_effort`) y la fidelidad del 98,3 % respecto al bf16 permiten trabajar con el modelo casi sin degradación.
- Edge computing en Windows 11 o Ubuntu 22.04+: despliegue en máquinas con NPU de series 1, 2 o 3 (Meteor Lake, Arrow Lake, Lunar Lake, Panther Lake) para aplicaciones de procesamiento de lenguaje en cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la información disponible. La model card del modelo base reporta, en el agregado de cinco dominios (conocimiento, razonamiento, código, seguimiento de instrucciones y agentes), una media de 67,14 para la versión 4.2 frente a 55,45 en la 4.1, y compara con Qwen3.5-9B (67,02). También se reportan resultados de fidelidad de la cuantización frente al bf16:

| Variante | Coincidencia top-1 | KL medio | KL mediana |
|---|---|---|---|
| INT4 | 93,0 % | 0,036 | 0,008 |
| NF4 | 96,0 % | 0,017 | 0,006 |
| INT8 (esta versión) | 98,3 % | 0,003 | 0,001 |

Rendimiento de inferencia medido en Panther Lake (Core Ultra X7 358H, NPU 5010, 64 GB de RAM, onw 3.20.0, temperatura 0):

| Tarea | Sin especulación (tok/s) | Con EAGLE-3 (tok/s) |
|---|---|---|
| Explicación en japonés | 8,7 | 17,9 |
| Código | 8,8 | 20,8 |
| Pregunta con razonamiento | 8,9 | 20,6 |
| Resumen de 3.000 tokens | 6,9 | 13,0 |

Procesamiento de prompt de 3.000 tokens: ~9,5 s (~320 tok/s). No se han publicado resultados de benchmarks relativos a medidas de calidad detalladas por tarea (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Memoria: recomendada para PC con 24 GB de RAM o más; en PC con 16 GB se debe activar el «modo de ahorro de memoria» en la configuración.
- Descarga: 8,8 GB (tamaño del repositorio: 8,7 GB).
- Hardware compatible: NPU de Intel Core Ultra series 1 y 2 (Meteor Lake, Arrow Lake, Lunar Lake) y serie 3 (Panther Lake); Windows 11 o Ubuntu 22.04 o posterior.
- Tiempos de compilación para NPU: primera carga ~2 minutos y medio (compilación de grafos para NPU).
- GPU dedicadas: no aplica; el motor onw ejecuta exclusivamente sobre NPU. No se ha publicado soporte para A100, H100 ni RTX 4090 en la información disponible.
- Opciones de despliegue: motor onw (versión 3.10.0 o superior para EAGLE-3; la model card cita onw 3.20.0 en las mediciones). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~13-21 tok/s con EAGLE-3 en Panther Lake; procesamiento de prompt ~320 tok/s. No hay cifras para Lunar Lake ni para NPU 3720 con esta versión INT8.
- EAGLE-3: activada por defecto en NPU 3720, 4000 y 5010 con onw 3.10.0 o superior; se desactiva con `ONW_EAGLE=0` y no se usa en modo de ahorro de memoria.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llm-jp-4.2-8b-thinking-int8-onw (esta versión) | ~8B | No disponible | Media de 5 dominios: 67,14 (según model card del base); fidelidad INT8 98,3 % | Apache 2.0 | Hugging Face, requiere motor onw y NPU Intel |
| llm-jp/llm-jp-4.2-8b-thinking (base, bf16) | ~8B | No disponible | Media de 5 dominios: 67,14 | Apache 2.0 | Hugging Face |
| ryugyosoft/llm-jp-4.2-8b-thinking-onw (INT4) | ~8B | No disponible | Fidelidad top-1: 93,0 %; KL medio 0,036 | Apache 2.0 | Hugging Face, motor onw, cabe en PC de 16 GB |
| Qwen3.5-9B | ~9B | No disponible | Media de 5 dominios: 67,02 | No disponible | No disponible |

## Limitaciones y advertencias

- Riesgo de alucinación: como todo LLM generativo, puede producir contenido incorrecto; no se han publicado evaluaciones de calibración de esta conversión.
- Idiomas: soporte declarado únicamente de japonés e inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Longitud de contexto: no disponible en la información proporcionada; la model card no indica el máximo de ventana.
- Consumo de tokens por razonamiento: el pensamiento previo obligatorio se incluye en el límite de tokens; con `max_tokens` por debajo de 300 se puede truncar la respuesta.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base y el modelo borrador EAGLE-3 provienen de LLM-jp (Apache 2.0); se recomienda conservar los avisos de atribución correspondientes.
- Restricciones de hardware: solo funciona en NPU de Intel Core Ultra con Windows 11 o Ubuntu 22.04+; no hay soporte documentado para GPU, AMD o Apple Silicon.
- Degradación cuantizada: aunque la coincidencia top-1 es del 98,3 %, existe una diferencia menor frente al bf16 (KL medio 0,003); no se han reportado mediciones de tareas completas tras cuantizar.
- Velocidad muy dependiente del hardware: las cifras (13-21 tok/s) corresponden a Panther Lake con 64 GB de RAM; en Lunar Lake o NPU 3720 no se ha medido esta versión INT8.
- El modo de ahorro de memoria (PC de 16 GB) reduce prestaciones y desactiva EAGLE-3.
- EAGLE-3: la salida se declara idéntica bit a bit a la inferencia sin especulación, por lo que no introduce diferencias de calidad, pero depende de la versión del motor (3.10.0+).
- El repositorio no incluye el motor onw ni código de inferencia independiente; el contenido debe descargarse con LFS (`hf download` o `git clone` con Git LFS), ya que un clone sin LFS no descarga los pesos y el motor lo detecta y detiene la ejecución.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/ryugyosoft/llm-jp-4.2-8b-thinking-int8-onw
- Modelo base: https://huggingface.co/llm-jp/llm-jp-4.2-8b-thinking
- Modelo borrador EAGLE-3: https://huggingface.co/llm-jp/llm-jp-4.2-8b-thinking-eagle3
- Motor onw: https://huggingface.co/ryugyosoft/onw
- Documentación técnica de onw: https://huggingface.co/ryugyosoft/onw/blob/main/TECHNICAL.md
- Variante INT4: https://huggingface.co/ryugyosoft/llm-jp-4.2-8b-thinking-onw
