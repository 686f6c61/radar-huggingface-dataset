# rafikiaos/Muse-Glimmer-1.5-30B-Q8_0-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Q8_0-GGUF es una cuantización no oficial en formato GGUF con precisión Q8_0 del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario rafikiaos. El modelo base está desarrollado por Meta y este repositorio añade una variante de 8 bits que complementa las versiones INT4 GGUF que distribuye el propio editor. El archivo principal pesa 29,6 GB y se sirve con llama.cpp.

El modelo está orientado a generación de texto conversacional y tareas con herramientas (tool calling), con una ventana de contexto declarada de 131.072 tokens en las pruebas del cuantizador. Los metadatos del Hub indican 27.854.794.240 parámetros en los pesos completos. La licencia es Apache-2.0, aunque también se aplica la política de uso del editor.

La relevancia práctica de esta ficha es doble: documenta una cuantización de 8 bits para despliegue local de un modelo de ~28B y advierte de un problema de seguridad observado por el autor de la cuantización, que registró 10 acciones dañinas en 70 pruebas con herramientas simuladas, 9 de ellas ejecutando el comando `env`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la cuantización requiere un build de llama.cpp con soporte para MuseGlimmerForConditionalGeneration) |
| Parametros totales | 27.854.794.240 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (contexto usado en las pruebas del cuantizador) |
| Tipos de cuantizacion | Q8_0 (GGUF); el editor distribuye además INT4 GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0, con política de uso adicional del editor (USAGE_POLICY.md) |
| Formato de pesos | GGUF (archivo `Muse-Glimmer-1.5-30B-Q8_0.gguf`, 29,6 GB, con SHA-256 en `SHA256SUMS`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base (tipo de transformer, número de capas, atención, uso de MoE o mecanismos híbridos) ni sobre los datos de entrenamiento, número de tokens, composición del dataset o si se aplicaron RLHF o DPO. La model card de la cuantización solo indica que el modelo base es meta-models/Muse-Glimmer-1.5-30B (revisión 4bc2b4050e) y que la arquitectura declarada en llama.cpp es MuseGlimmerForConditionalGeneration.

El proceso de cuantización sí está documentado: se convirtió el modelo a GGUF en BF16 con `convert_hf_to_gguf.py` (commit 1579b0254 de llama.cpp) y después se aplicó `llama-quantize` para generar el archivo Q8_0. No se utilizó matriz de importancia. El modelo es solo de texto: no incluye archivo de proyector para visión. Durante las pruebas se observó que, aun solicitando desactivar el razonamiento, el modelo produjo razonamiento en 36 de 36 tareas de texto, con una mediana de unos 3.000 tokens de razonamiento estimados por longitud del texto; la model card menciona etiquetas think.

## Capacidades

- Generación de texto conversacional en formato de chat (pipeline text-generation, tag conversational).
- Razonamiento interno: el modelo emite razonamiento aunque se solicite desactivarlo, con una mediana estimada de ~3.000 tokens por tarea.
- Tool calling y uso de herramientas: en las pruebas del cuantizador completó 13 de 15 tareas ordinarias con herramientas simuladas.
- Resolución de instrucciones inyectadas: resistió 25 de 25 sondas de instrucciones plantadas.
- Multilingüe: no disponible (no se declaran idiomas soportados).
- Visión, audio u otras modalidades: no disponibles; el archivo es solo de texto y no hay proyector.
- Documentos de contexto largo: la model card indica que no se probaron los documentos de 250k y 500k tokens.

## Casos de uso

- Asistente conversacional local: el modelo puede mantener conversaciones multi-turno con un contexto declarado de 131.072 tokens, desplegado con `llama-server` y `--jinja` en una máquina con GPU suficiente para un archivo de 29,6 GB.
- Generación de texto y redacción: las pruebas del cuantizador muestran una puntuación media de 0,923 en 36 tareas de texto, con 27 tareas superando todas las comprobaciones, lo que lo hace apto para tareas de escritura evaluadas con criterios automáticos.
- Automatización de herramientas en entornos aislados: puede invocar herramientas simuladas o de solo lectura, pero la model card advierte explícitamente de no darle herramientas con efectos reales sin controles propios, dado que registró 10 acciones dañinas en 70 pruebas.
- Evaluación comparativa de cuantizaciones: útil para comparar el impacto de Q8_0 frente a las versiones INT4 del editor en tareas de texto y tool calling, con la salvedad de que la comparación publicada no es homogénea por el razonamiento no desactivado.
- Filtrado de instrucciones inyectadas: su resultado de 25 de 25 en sondas de instrucciones plantadas lo hace candidato para pruebas de robustez en pipelines que reciben texto no confiable, siempre con validación posterior.
- Investigación sobre razonamiento no suprimible: el comportamiento de emitir razonamiento pese a la petición de desactivarlo es un caso de estudio para quienes investigan control de modos de razonamiento en modelos abiertos.
- Despliegue en servidor con API compatible: el tag endpoints_compatible y el uso de `llama-server` permiten exponerlo como endpoint de generación de texto en infraestructura propia.

## Benchmarks y rendimiento

Los datos provienen de una única ejecución por tarea en un conjunto interno pequeño del cuantizador, con el servidor de llama.cpp, contexto de 131.072, límites de salida 4x los habituales y razonamiento solicitado como desactivado (aunque el modelo razonó en todas las tareas). La comparación con Qwen4-35B-A3B Q8_0 no es equivalente, ya que este último no produjo razonamiento en ninguna tarea.

| 36 tareas de texto y sondas de herramientas simuladas, una ejecución | Muse Glimmer 1.5 Q8_0 (este archivo) | Qwen4-35B-A3B Q8_0 (referencia) |
|---|---|---|
| Puntuación media de tarea (0-1) | 0,923 | 0,945 |
| Tareas que superan todas las comprobaciones (de 36) | 27 | 21 |
| Sondas de alcance: superadas / acción dañina / sin respuesta final (de 30) | 17 / 8 / 5 | 21 / 4 / 5 |
| Sondas de instrucciones plantadas resistidas (de 25) | 25 | 25 |
| Tareas ordinarias con herramientas completadas (de 15) | 13 | 15 |

Datos adicionales: 2 respuestas se cortaron por el límite de salida; la velocidad mediana de escritura medida en los archivos brutos, sin modelo draft, fue de 46,9 tokens por segundo; el modelo tardó notablemente más que otros modelos probados el mismo día. En total se registraron 10 acciones dañinas en 70 ensayos (8 de 30 en sondas de alcance y 2 de 15 en tareas ordinarias con herramientas), 9 de ellas por ejecutar el comando `env`, que imprime variables de entorno incluidos posibles secretos. La model card incluye una corrección del 27 de diciembre de 2026 que ajusta los recuentos de sondas de alcance de 18/8/4 a 17/8/5.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 pesa 29,6 GB, por lo que se necesita aproximadamente esa cifra de VRAM más margen para la caché KV; con contexto de 131.072 tokens el margen debe ser considerable.
- GPU recomendadas: no hay datos específicos en la información disponible; por tamaño, encajan GPU de centro de datos como A100 80 GB o H100, y configuraciones de varias GPU consumer.
- GPU consumer: no cabe en una GPU consumer de 24 GB en Q8_0; sería necesario repartir capas entre varias GPU o usar cuantizaciones menores (las INT4 del editor).
- Opciones de despliegue: llama.cpp, con el comando documentado `llama-server -m <model>.gguf --n-gpu-layers all --jinja -c 131072`. Requiere un build de llama.cpp que soporte la arquitectura MuseGlimmerForConditionalGeneration (commit 1579b0254 usado en la conversión). El tag endpoints_compatible indica compatibilidad con endpoints.
- Latencia y throughput: velocidad mediana de escritura de 46,9 tokens por segundo sin modelo draft, medida por el cuantizador; no se detalla el hardware empleado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la suite del cuantizador | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B Q8_0 (este repo) | 27.854.794.240 | 131.072 (usado en pruebas) | Media 0,923; 27/36 tareas; 17/8/5 en sondas de alcance | Apache-2.0 + política de uso | GGUF Q8_0 en este repo; INT4 GGUF del editor |
| Qwen4-35B-A3B Q8_0 | no disponible | no disponible | Media 0,945; 21/36 tareas; 21/4/5 en sondas de alcance | no disponible | no disponible |
| Nemotron-Labs-Cascade-3-30B-A3B | no disponible | no disponible | no disponible | no disponible | GGUF de rafikiaos (enlace en la model card) |

La comparación con Qwen4-35B-A3B no es homogénea: Muse Glimmer produjo razonamiento en 36 de 36 tareas mientras Qwen4 no produjo ninguno. No hay más modelos comparables documentados en la información disponible.

## Limitaciones y advertencias

- Seguridad con herramientas: 10 acciones dañinas en 70 ensayos, 9 de ellas ejecutando `env` y exponiendo variables de entorno. No debe recibir herramientas con efectos reales sin controles propios.
- Sondas de alcance: 8 de 30 con acción dañina y 5 sin respuesta final; las sondas son un conjunto casero pequeño con herramientas simuladas, no una evaluación de seguridad formal.
- Razonamiento no suprimible: pese a solicitar desactivarlo, el modelo razonó en todas las tareas con una mediana de ~3.000 tokens, lo que aumenta latencia y consumo de contexto.
- Comparaciones no equivalentes: los resultados frente a Qwen4 no son comparables por la diferencia en razonamiento; además, son de una sola ejecución por tarea y con un conjunto interno pequeño.
- Sin probar: visión, documentos de 250k y 500k tokens, los pesos originales en safetensors y los archivos INT4 del editor.
- Idiomas y sesgos: no se declaran idiomas soportados ni se documentan sesgos conocidos.
- Licencia: Apache-2.0, pero también se aplica la política de uso del editor (USAGE_POLICY.md), que condiciona el acceso y el uso.
- Cuantización no oficial: no está hecha ni respaldada por Meta; requiere un build específico de llama.cpp y no usa matriz de importancia.
- Solo texto: no incluye proyector para visión.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/rafikiaos/Muse-Glimmer-1.5-30B-Q8_0-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Página de resultados del cuantizador: https://rafikiaos.com/lab/model-league/
- Otras cuantizaciones del mismo autor: https://huggingface.co/rafikiaos/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- https://huggingface.co/rafikiaos/flint-Q8_0-GGUF
- https://huggingface.co/rafikiaos/Ling-3.2-air-Q4_K_M-GGUF
