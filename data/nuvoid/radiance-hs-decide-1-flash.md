# nuvoid/radiance-hs-decide-1-flash

## Resumen

`nuvoid/radiance-hs-decide-1-flash` es la conversión al contenedor Radiance (formato RAD2) del modelo de decisión `hindsight-ai/hs-decide-1-flash`, publicado por el usuario `nuvoid`. Se trata de un modelo especializado en tareas de consolidación y decisiones de tipo Reflect dentro del sistema de memoria Hindsight, no de un modelo de propósito general. El repositorio contiene un único fichero de pesos en bf16 sin cuantizar, con un tamaño de 2,07 GiB (2.223.542.272 bytes) y un SHA-256 verificable.

La arquitectura subyacente es `qwen35`, descrita por el autor como un modelo híbrido de atención lineal y atención completa de la familia Qwen3.5 con aproximadamente 0,85B de parámetros. El modelo se sirve mediante el motor Radiance 2.9.0 en el endpoint `POST /v1/systemone` con el proveedor `hindsight`, y el propio autor documenta una carga de unos 1,1 segundos y un consumo residente de 2,6-2,9 GiB sobre 2x AMD R9700.

Su relevancia es acotada pero específica: permite ejecutar localmente el componente de decisión del sistema Hindsight sin depender de un LLM general, con una ventana de contexto configurada de 32.768 tokens y un límite de 64 preguntas por petición impuesto por el tipo de decisión `hsdecide`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen35` (familia Qwen3.5, híbrida de atención lineal y atención completa) |
| Parametros totales | ~0,85B (según la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (`max-model-len: 32768` en la configuración de ejemplo) |
| Tipos de cuantizacion | bf16 sin cuantizar (conversión "as-is") |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | RAD2 (contenedor Radiance, fichero `.rad`) |

## Arquitectura y entrenamiento

El modelo original pertenece a la familia Qwen3.5 y emplea una arquitectura híbrida que combina capas de atención lineal con capas de atención completa, con aproximadamente 0,85B de parámetros. La conversión incluida en este repositorio se realizó con la herramienta `rad-convert` de Radiance 2.9.0 el 9 de diciembre de 2026, manteniendo los pesos en bf16 sin cuantización y añadiendo metadatos de procedencia con `decision.type=hsdecide`. Los metadatos son idénticos a los de una salida estándar de `rad-convert` de la imagen `stilldeadcode/radiance:2.9.0`, salvo por la etiqueta de procedencia.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card tampoco detalla innovaciones técnicas adicionales más allá de la propia arquitectura híbrida heredada de Qwen3.5 y del mecanismo de decisión `hsdecide`, que limita cada petición a un máximo de 64 preguntas.

## Capacidades

- Modelo de decisión especializado en consolidación y decisiones de tipo Reflect del sistema de memoria Hindsight.
- Servido a través del endpoint `POST /v1/systemone` del motor Radiance con el proveedor `hindsight`.
- Procesamiento de hasta 64 preguntas por petición, según el límite impuesto por el tipo de decisión `hsdecide`.
- Ventana de contexto de 32.768 tokens.
- No se documentan capacidades de generación de texto general, código, matemáticas, visión, tool calling, agentes ni multilingüismo.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Consolidación de memoria en Hindsight: el modelo se invoca desde el proveedor de decisiones de Hindsight para resolver las decisiones de consolidación del sistema de memoria, sustituyendo la llamada a un LLM general por un modelo dedicado de menor tamaño.
- Decisiones Reflect en Hindsight: se utiliza en el flujo Reflect del sistema de memoria para decidir qué información retener o descartar, con un coste de cómputo muy inferior al de un LLM general.
- Despliegue local de bajo consumo: con 2,6-2,9 GiB residentes y una carga de ~1,1 s, puede mantenerse residente junto a modelos mayores en la misma máquina (el autor lo midió junto a un Qwen4-35B-A3B en 2x AMD R9700).
- Servicio dedicado en flota de inferencia: la configuración de ejemplo de `fleet.yaml` (prioridad 50, `tp: 1`, `max-num-seqs: 8`, `max-model-len: 32768`) permite integrarlo como miembro de una flota Radiance con admisión de 8 secuencias y 64 preguntas por petición.
- Aislamiento de la ruta de decisión: al apuntar el proveedor de decisiones de Hindsight a `http://<host>:8084` sin cadena de miembros, si el endpoint cae la consolidación y Reflect vuelven al LLM durante 30 segundos, lo que permite mantener el sistema operativo aunque el modelo dedicado no esté disponible.
- Evaluación de conversiones RAD2: el repositorio sirve como referencia reproducible de una conversión `rad-convert` con SHA-256 publicado, útil para validar pipelines de conversión al formato Radiance.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 2,6-2,9 GiB residentes en bf16 sin cuantizar, según la medición del autor.
- GPU recomendadas: el autor midió el modelo en 2x AMD R9700; no se documentan recomendaciones para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible (no se documenta prueba en GPU consumer).
- Opciones de despliegue: motor Radiance 2.9.0 (formato RAD2, endpoint `POST /v1/systemone`, proveedor `hindsight`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: tiempo de carga de ~1,1 s; no se documentan latencia por petición ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nuvoid/radiance-hs-decide-1-flash` | ~0,85B | 32.768 tokens | RAD2 | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| `hindsight-ai/hs-decide-1-flash` | ~0,85B | no disponible | no disponible | Apache-2.0 | Hugging Face (modelo original) |
| Qwen4-35B-A3B (mencionado como residente en la misma máquina) | 35B (A3B) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado: no es un modelo de propósito general; su uso está orientado al sistema Hindsight y al tipo de decisión `hsdecide`.
- Límite de 64 preguntas por petición impuesto por el tipo de decisión `hsdecide`.
- Sin datos de benchmarks, idiomas soportados ni composición del entrenamiento, por lo que no se puede evaluar su calidad fuera del caso de uso previsto.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial, heredada del modelo original de `hindsight-ai`.
- Dependencia del motor Radiance 2.9.0: el formato RAD2 no es portable a otros motores de inferencia según la documentación disponible.
- Si el endpoint de decisión cae, Hindsight vuelve al LLM durante 30 segundos, lo que introduce latencia adicional en ese escenario.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin pipeline declarado.

## Enlaces

- https://huggingface.co/nuvoid/radiance-hs-decide-1-flash
- https://huggingface.co/hindsight-ai/hs-decide-1-flash
- https://huggingface.co/hindsight-ai
