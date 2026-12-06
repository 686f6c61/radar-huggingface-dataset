# sergolsub/mammoth-v1-27B-MLX-4bit

## Resumen

mammoth-v1-27B-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo base baselabs/mammoth-1, publicada por el usuario sergolsub. El objetivo es permitir la ejecución de un modelo de 27.356.728.560 parámetros (unos 27,36 mil millones) en hardware Apple Silicon mediante la librería mlx_lm, reduciendo el peso en disco desde los 54,73 GB de los pesos bf16 originales hasta 17,44 GB.

La relevancia de esta ficha no reside en un modelo conversacional al uso, sino en un modelo orientado a la toma de decisiones estructuradas: la model card documenta una interfaz `decide()` con tipos de salida `noul`, `choice` y `score`, pensada para clasificar, enrutar y puntuar casos (por ejemplo, tickets de soporte). El autor reporta métricas de calidad tras la cuantización (accuracy del 85,6 % en 4 bits frente al 84,4 % en bf16) y una divergencia KL media de 8,26e-03 nats respecto al original.

La conversión no implica reentrenamiento ni cambios de arquitectura: se parte de la conversión propia a 8 bits, se desconvierte y se recuantiza de forma afín a 4 bits manteniendo el mismo tamaño de grupo. La licencia MIT se hereda de los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de pipeline `qwen3_5` en Hugging Face; sin detalle en la model card) |
| Parametros totales | 27.356.728.560 (unos 27,36 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afín (MLX), derivada de una conversión previa a 8 bits; existen variantes 8-bit y bf16 del mismo modelo |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors en layout MLX (8 shards), más `config.json`, tokenizer, `chat_template.jinja` y scripts de inferencia (`onejev_mlx.py`, `engine.py`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base: solo indica que se trata de una conversión cuantizada sin reentrenamiento ni cambios estructurales. La etiqueta `qwen3_5` de Hugging Face sugiere una familia tipo Qwen 3.5, pero este dato no se confirma en el texto del autor ni se detalla el tipo de transformer, la composición del dataset o si hubo RLHF/DPO. Todo ello debe considerarse no disponible.

La innovación destacable de este repositorio es el proceso de cuantización y su evaluación: se parte de los pesos bf16 originales (54,73 GB), se genera una versión 8-bit (30,41 GB) y de ahí se recuantiza a 4 bits afín con el mismo tamaño de grupo (17,44 GB). El autor mide la calidad con un conjunto de evaluación propio que incluye accuracy, noul, choice, score, perplejidad de calibración y divergencia KL por fila sobre las probabilidades de decisión, comparando cada versión contra el original bf16. Además, el repositorio incluye scripts de inferencia específicos para la cabeza de decisión (`onejev_mlx.py`, `decision_config.json`, `joint_config.json`) y checksums SHA-256 de todos los ficheros.

## Capacidades

- Toma de decisiones estructuradas mediante la interfaz `decide()`, con tres tipos de tarea: `noul` (pregunta de sí/no, p. ej. si el cliente quiere un reembolso), `choice` (selección entre criterios, p. ej. asignar a facturación o envíos) y `score` (puntuación sobre una escala de criterios, p. ej. gravedad cosmética, molesta o bloqueante).
- Clasificación y enrutamiento de casos descritos en lenguaje natural (tickets, incidencias, mensajes de cliente).
- Salida de probabilidades de decisión, lo que permite medir calibración y comparar versiones del modelo mediante KL.
- Generación de texto: no documentada explícitamente en la model card; el foco del repositorio es el modo de decisión.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: usar `decide()` con tipo `choice` para asignar cada incidencia al equipo adecuado (facturación, envíos, técnico) a partir del texto del cliente; la model card incluye un ejemplo con criterios explícitos.
- Detección de intención de reembolso: con tipo `noul`, clasificar si el usuario solicita un reembolso en conversaciones de atención al cliente, lo que permite disparar flujos automáticos de devolución.
- Priorización de incidencias: con tipo `score`, puntuar la gravedad de un error (cosmético, molesto, bloqueante) para ordenar la cola de trabajo de un equipo de soporte o de operaciones.
- Triaje en helpdesk interno: procesar mensajes de empleados y decidir el equipo o la categoría responsable, con la ventaja de que el modelo cabe en 17,44 GB y puede ejecutarse localmente en un Mac.
- Clasificación por lotes en local: al correr sobre MLX en Apple Silicon, permite procesar colas de casos sin enviar datos a la nube, útil para entornos con requisitos de privacidad.
- Evaluación de calidad de cuantización en pipelines propios: el repositorio incluye scripts y metodología (KL, perplejidad, accuracy) que sirven como plantilla para auditar otras conversiones antes de desplegarlas.
- Prototipado de asistentes de decisión en estaciones de trabajo Mac: con 17,83 GB de memoria residente máxima medida, es viable en un Mac mini M4 Pro de 48 GB para pruebas y demos.

## Benchmarks y rendimiento

Datos medidos por el autor en un Mac mini M4 Pro de 48 GB con MLX 4-bit:

| Version | Accuracy | noul | choice | score | PPL | KL de salida vs original | Disco | Latencia mediana |
|---|---|---|---|---|---|---|---|---|
| original (bf16) | 84,4 % | 87,5 % | 88,0 % | 76,0 % | 1,912 | referencia | 54,73 GB | 310.062 ms |
| 8-bit | 85,6 % | 90,0 % | 88,0 % | 76,0 % | 1,913 | 2,30e-04 | 30,41 GB | 2.215 ms |
| 4-bit | 85,6 % | 87,5 % | 92,0 % | 76,0 % | 1,928 | 8,26e-03 | 17,44 GB | 2.222 ms |

Divergencia KL por fila sobre probabilidades de decisión (100 filas):

| Par | Media | p95 | Máximo |
|---|---|---|---|
| original → 8-bit | 2,30e-04 | 9,10e-04 | 3,35e-03 |
| 8-bit → 4-bit | 8,47e-03 | 3,86e-02 | 1,31e-01 |
| original → 4-bit | 8,26e-03 | 4,05e-02 | 1,29e-01 |

Rendimiento en el equipo de medida: carga en 6,11 s, memoria residente máxima de 17,83 GB, latencia mediana de decisión de 2.222 ms y 0,35 decisiones cortas por segundo sostenidas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 17,83 GB de pico residente medidos para la versión 4-bit; el repositorio ocupa 17,44 GB en disco.
- Hardware de referencia: Mac mini M4 Pro con 48 GB de memoria unificada (mediciones del autor).
- Cabe en equipos Apple Silicon con al menos 24-32 GB de memoria unificada; no está pensado para GPU NVIDIA, ya que el formato es MLX.
- Despliegue: librería `mlx_lm` y el cargador propio `onejev_mlx.py` incluido en el repositorio; la model card menciona un servidor `/v1/systemone` como runtime de referencia.
- Alternativas de menor peso: la versión 8-bit (30,41 GB en disco) y los pesos bf16 originales (54,73 GB).
- Latencia: mediana de 2.222 ms por decisión y 0,35 decisiones cortas por segundo en el equipo de referencia; no se dispone de datos de throughput para otras máquinas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sergolsub/mammoth-v1-27B-MLX-4bit | 27,36 mil millones | no disponible | MLX 4-bit, 17,44 GB | MIT | Hugging Face |
| sergolsub/mammoth-v1-27B-MLX-8bit | 27,36 mil millones | no disponible | MLX 8-bit, 30,41 GB | MIT | Hugging Face |
| baselabs/mammoth-1 | 27,36 mil millones | no disponible | bf16, 54,73 GB | MIT | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría (clasificación y decisión estructurada) en la documentación proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, riesgos de alucinación ni limitaciones idiomáticas; deben evaluarse con datos propios antes de usar el modelo en producción.
- El conjunto de evaluación del autor es reducido (100 filas para el cálculo de KL) y propio, por lo que las métricas de accuracy y calibración no son directamente comparables con benchmarks públicos.
- La cuantización a 4 bits introduce una divergencia medible frente al bf16 (KL media de 8,26e-03 nats, máximo de 1,29e-01), superior a la de la versión 8-bit; en tareas sensibles a la calibración conviene validar la variante 8-bit o los pesos originales.
- El formato es específico de MLX y Apple Silicon; no es directamente utilizable en vLLM, llama.cpp, Ollama o TGI sin conversión.
- La arquitectura, el contexto máximo y los idiomas no están documentados en la información disponible, lo que impide garantizar su comportamiento fuera de los casos de decisión mostrados.
- La licencia MIT se hereda de los pesos originales; ante cualquier conflicto prevalece la licencia del repositorio upstream.
- El repositorio tiene un uso muy bajo (82 descargas, 0 likes) y fue creado y actualizado en noviembre de 2026, por lo que carece de validación comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sergolsub/mammoth-v1-27B-MLX-4bit
- Modelo base: https://huggingface.co/baselabs/mammoth-1
- Versión 8-bit: https://huggingface.co/sergolsub/mammoth-v1-27B-MLX-8bit
