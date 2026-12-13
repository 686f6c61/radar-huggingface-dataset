# tt-hous/gpt-oss-20b-p150

## Resumen

`tt-hous/gpt-oss-20b-p150` es un paquete de despliegue publicado por el usuario tt-hous que empaqueta el modelo `openai/gpt-oss-20b` de OpenAI para su ejecución sobre aceleradores Tenstorrent de la familia Blackhole (p150, p150x2 y p150x4). No se trata de un modelo nuevo ni de un fine-tune con pesos propios: el repositorio contiene la configuración, perfiles de servicio y manifiesto necesarios para servir los pesos originales de OpenAI mediante vLLM con el plugin de Tenstorrent. El modelo base es un transformer de mezcla de expertos (MoE) de 21.000 millones de parámetros totales y 3.600 millones activos, orientado a razonamiento, chat y llamada a funciones.

La relevancia de este paquete es de infraestructura, no de investigación: permite ejecutar un modelo de razonamiento de OpenAI sobre hardware no convencional (ASICs de Tenstorrent) con una API compatible con OpenAI, perfiles de servicio diferenciados para interactividad y throughput, y soporte de contexto completo de 131.072 tokens. Resulta útil para equipos que ya disponen de tarjetas p150 y quieren evaluar el rendimiento real de gpt-oss-20b en esa plataforma sin montar manualmente el stack de vLLM y el plugin correspondiente.

El paquete se publica con licencia Apache 2.0, con el modelo base fijado a la revisión `6cee5e81`, y se gestiona mediante `tt-model-manager` 0.1.0 con esquema de manifiesto 5.1. El tamaño del repositorio es de 2,6 GB, ya que los pesos no se incluyen en la imagen Docker: se descargan desde el repositorio original de OpenAI en el primer arranque.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), modelo base `openai/gpt-oss-20b` |
| Parametros totales | 21.000 millones (modelo base) |
| Parametros activos | 3.600 millones (modelo base) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | no disponible (el paquete sirve los pesos del modelo base; no se detallan formatos) |
| Idiomas soportados | inglés (uso previsto declarado: chat, razonamiento y function calling en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos descargados del repositorio `openai/gpt-oss-20b` en la revisión `6cee5e81`; formato concreto no disponible |

## Arquitectura y entrenamiento

Este repositorio no entrena ni modifica el modelo: hereda íntegramente la arquitectura y el entrenamiento de `openai/gpt-oss-20b`, un transformer de mezcla de expertos con 21.000 millones de parámetros totales y 3.600 millones activos por token. El paquete aporta la capa de servicio: perfiles de despliegue para mallas P150, P150x2 y P150x4, integración con vLLM mediante plugin de Tenstorrent y un manifiesto de `tt-model-manager` que describe cómo compilar kernels y arrancar el servidor. La primera ejecución compila kernels específicos para el dispositivo, un proceso que tarda varios minutos.

En el plano del servicio, el paquete incorpora decisiones técnicas relevantes: los perfiles `-throughput` hacen prefill en pasos de 32.768 tokens y pausan el decode de todas las peticiones mientras se procesa un prompt largo, mientras que los perfiles interactivos (`p150`, `p150x2`, `p150x4`) usan pasos de prefill de 8.192 tokens con 8 pasos de decode intercalados. El muestreo greedy y el muestreo con `top_k` igual o inferior a 32 se ejecutan en el dispositivo; otros campos de la petición fuerzan muestreo en host. El razonamiento se devuelve separado de la respuesta en `message.reasoning`, y el servidor reserva `clamp(max_tokens // 8, 128, 1024)` tokens para la respuesta final en peticiones de chat con `max_tokens` de 256 o más, de modo que una petición que agota el presupuesto durante el razonamiento sigue devolviendo contenido con `finish_reason: "length"`. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, fases de RLHF o DPO).

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`chat completions`, `completions` y `/v1/models`).
- Razonamiento explícito con modo de pensamiento separado de la respuesta final, accesible en `message.reasoning`.
- Control de esfuerzo de razonamiento mediante `reasoning_effort` con valores `low`, `medium` y `high`, con contabilidad de tokens de razonamiento en `usage.completion_tokens_details.reasoning_tokens`.
- Llamada a funciones y herramientas: el parser `openai` está habilitado y una petición con `tools` devuelve `tool_calls` con `finish_reason: tool_calls`.
- Soporte de contexto largo de hasta 131.072 tokens en todos los perfiles de servicio.
- Atención a cargas de batch y de interactividad mediante perfiles diferenciados de prefill y decode.
- Capacidades multilingües: no disponibles más allá del inglés declarado como uso previsto.
- No se declaran capacidades de visión ni de audio en la información disponible.

## Casos de uso

- Evaluación de hardware Tenstorrent: el paquete permite medir latencia, throughput y calidad de gpt-oss-20b sobre p150, p150x2 y p150x4 con una única orden (`tt serve tt-hous/gpt-oss-20b`), sin montar manualmente vLLM ni el plugin, lo que facilita comparativas frente a GPU convencionales.
- Asistentes conversacionales con contexto largo: con 131.072 tokens de ventana y el perfil interactivo, se pueden mantener conversaciones multi-turno con documentos extensos adjuntos sin truncar el historial.
- Agentes con llamada a herramientas: el soporte de `tool_calls` y el razonamiento separado permiten construir pipelines de agente que consultan APIs externas, con control del esfuerzo de razonamiento según la complejidad del paso.
- Procesamiento por lotes de prompts largos: los perfiles `-throughput` con prefill en pasos de 32.768 tokens están pensados para trabajos de batch donde prima el rendimiento agregado sobre la latencia interactiva.
- Razonamiento matemático y resolución de problemas: el modelo base obtiene un 86,4 % de exact match en GSM8K zero-shot en el perfil P150, adecuado para tareas de cálculo y verificación en pipelines internos.
- Cumplimiento de instrucciones en inglés: los resultados de IFEval (81,1 % estricto a nivel de prompt en P150) lo hacen utilizable para tareas de extracción, formateo y transformación de texto guiadas por instrucciones.
- Servicio interno con API compatible con OpenAI: al exponer el endpoint en `/v1` con el identificador `openai/gpt-oss-20b`, se puede integrar como backend en aplicaciones existentes que ya consumen la API de OpenAI sin cambiar el cliente.

## Benchmarks y rendimiento

Resultados publicados en la model card del paquete, evaluados con lm-evaluation-harness 0.4.10.dev0 a través de la API de chat, `reasoning_effort` medium, greedy, presupuesto de salida de 4.096 tokens, semilla 42 y 32 peticiones concurrentes, sobre el perfil de throughput de cada malla:

| Evaluación | P150 | P150x2 | P150x4 | Referencia (frozebench, gpt-oss-20b) | Prompts |
|---|---:|---:|---:|---:|---:|
| IFEval, prompt-level strict | 81,1 % | 80,6 % | 81,0 % | 60,4 % | 541 |
| IFEval, prompt-level loose | 82,6 % | 83,0 % | 83,4 % | 63,8 % | 541 |
| IFEval, instruction-level strict / loose | 86,0 % / 87,1 % | 85,9 % / 87,8 % | 86,1 % / 87,6 % | 68,5 % / 71,8 % | 834 instrucciones |
| GSM8K, exact match, flexible extract | 86,4 % | 86,8 % | 86,1 % | 88,9 % | 1.319 |

La columna de referencia corresponde a una ejecución de `openai/gpt-oss-20b` con lm-eval, plantilla de chat y presupuesto de 4.096 tokens del 17 de octubre de 2025 en frozebench. La model card de OpenAI no publica ninguno de los dos benchmarks.

Datos de rendimiento de servicio publicados parcialmente en la model card (la tabla se corta en la información disponible):

| Perfil | ISL | OSL | Concurrencia | N | TTFT (ms) | Prefill tok/s/u | Decode tok/s/u | E2EL (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| p150-throughput | 128 | 128 | 1 | 1 | 209 | 613 | 48,5 | 2,83 |

No se dispone del resto de filas de la tabla de rendimiento en la información proporcionada.

## Requisitos de hardware

- Hardware obligatorio: aceleradores Tenstorrent Blackhole en configuración p150, p150x2 o p150x4. No es ejecutable sobre GPU convencional a través de este paquete.
- En p150x2, los dispositivos 0 y 1 deben ser los dos ASIC de una misma placa P300C.
- Requiere Docker y, opcionalmente, la CLI de Tenstorrent (`uv tool install tenstorrent`) o `tt-model` directamente.
- Memoria: el paquete ocupa 2,6 GB en el repositorio, pero los pesos se descargan aparte desde `openai/gpt-oss-20b`; la VRAM o memoria de dispositivo necesaria no está especificada en la información disponible.
- Despliegue: servidor vLLM con plugin de Tenstorrent, gestionado por `tt-model-manager` 0.1.0; el servidor escucha en el puerto 20000 o el siguiente libre.
- Arranque: la primera ejecución compila kernels para el dispositivo y tarda varios minutos; el servidor está listo cuando registra `Application startup complete`.
- Perfiles disponibles: `p150`, `p150-throughput`, `p150x2` (por defecto `p150x2-throughput`), `p150x2-throughput`, `p150x4` y `p150x4-throughput`, todos con `max_num_seqs` de 32 y `max_model_len` de 131.072.
- Latencia y throughput: únicamente se publica el dato de p150-throughput con ISL/OSL de 128, concurrencia 1, TTFT de 209 ms, prefill de 613 tok/s/usuario, decode de 48,5 tok/s/usuario y E2EL de 2,83 s. El resto de combinaciones no está disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Plataforma | Notas |
|---|---|---|---|---|---|
| tt-hous/gpt-oss-20b-p150 (este paquete) | 21B totales / 3,6B activos | 131.072 | Apache 2.0 | Tenstorrent p150, p150x2, p150x4 | Paquete de despliegue; hereda pesos de OpenAI |
| openai/gpt-oss-20b | 21B totales / 3,6B activos | 131.072 | Apache 2.0 | GPU convencional (vLLM, etc.) | Modelo base original; sin perfiles específicos de Tenstorrent |
| openai/gpt-oss-120b | 120B totales (activos no disponibles en la información) | no disponible | Apache 2.0 | GPU convencional | Alternativa de mayor tamaño de la misma familia; datos de rendimiento en esta plataforma no disponibles |

No se dispone de datos comparativos de rendimiento entre este paquete y otros backends de servicio sobre el mismo modelo base en la información proporcionada.

## Limitaciones y advertencias

- El paquete está atado a hardware Tenstorrent Blackhole; no es portable a GPU NVIDIA o AMD sin usar el repositorio original de OpenAI.
- El uso previsto declarado se limita a chat, razonamiento y llamada a funciones en inglés; el rendimiento en otros idiomas no está documentado.
- Los benchmarks publicados se evalúan solo sobre la respuesta final, no sobre la calidad del razonamiento intermedio.
- El muestreo en dispositivo solo cubre peticiones greedy y `top_k` de 32 o inferior; otros campos de la petición desplazan el lote a muestreo en host, con impacto potencial en latencia.
- La reserva de tokens para la respuesta final (`clamp(max_tokens // 8, 128, 1024)`) puede reducir el espacio disponible para razonamiento en peticiones con presupuestos ajustados; se puede desactivar con `VLLM_HARMONY_FINAL_RESERVE_TOKENS=-1`, a costa de riesgo de respuestas vacías por agotamiento del presupuesto.
- Los perfiles `-throughput` pausan el decode de todas las peticiones durante el prefill de prompts largos, lo que degrada la latencia interactiva en cargas mixtas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- Riesgo de alucinación y sesgos: no documentados específicamente en la información disponible; deben evaluarse sobre el modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de las dependencias (vLLM, plugin de Tenstorrent, `tt-model-manager`) antes de desplegar.

## Enlaces

- Repositorio del paquete: https://huggingface.co/tt-hous/gpt-oss-20b-p150
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Gestor de paquetes: https://github.com/tenstorrent/tt-model-manager
- CLI de Tenstorrent y prerrequisitos: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- Ejecución de referencia IFEval en frozebench: https://frozebench.com/runs/openai-mirror%2Fgpt-oss-20b__ifeval__2025-10-17T06-14-37.488415
- Ejecución de referencia GSM8K en frozebench: https://frozebench.com/runs/openai-mirror%2Fgpt-oss-20b__gsm8k__2025-10-17T06-06-30.679612
- Leaderboard de frozebench: https://frozebench.com/leaderboard
