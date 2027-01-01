# rafikiaos/Nemotron-Labs-Cascade-3-30B-A3B-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por NVIDIA Labs, con 31.577.940.288 parámetros totales y aproximadamente 3 mil millones activos por token (según la nomenclatura A3B del identificador). La model card del repositorio lo describe como un modelo text-only orientado a generación de texto y conversación, con soporte declarado para tool calling en el formato de plantilla Jinja.

La ficha que nos ocupa no es el modelo original, sino una cuantización no oficial en formato GGUF publicada por el usuario rafikiaos, con dos ficheros: Q8_0 (34 GB) y Q4_K_M (25 GB), generados con llama.cpp sin matriz de importancia (no-imatrix). El repositorio se actualizó el 31 de diciembre de 2026 y acumula 1375 descargas.

Su relevancia práctica está en que permite ejecutar un MoE de 31,6 mil millones de parámetros en llama.cpp y llama-server en hardware de consumo o servidores modestos, con resultados medidos y reproducibles mediante un script que recalcula las tablas del author a partir de los ficheros de resultados incluidos en el repo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer; detalles de capas no disponibles |
| Parametros totales | 31.577.940.288 |
| Parametros activos | Aproximadamente 3 mil millones (deducido del identificador A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 y Q4_K_M (sin matriz de importancia) |
| Idiomas soportados | Inglés (etiqueta `language: en` en la model card) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | GGUF (llama.cpp); ficheros de 34 GB (Q8_0) y 25 GB (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo base es nvidia/Nemotron-Labs-Cascade-3-30B-A3B, un mixture-of-experts de 31,58 mil millones de parámetros. Se trata de una variante cuantizada a partir de la revisión `382ac0c782` del modelo original. La cuantización se realizó con llama.cpp en el commit `1579b0254`, solo de la parte de texto, sin fichero de proyector multimodal y sin matriz de importancia (no-imatrix).

No hay información disponible sobre la composición del dataset de entrenamiento, el número de tokens, el uso de RLHF/DPO o innovaciones técnicas concretas del modelo original. La model card del repositorio cuantizado no documenta el proceso de entrenamiento del base, y tampoco compara los pesos originales con las versiones cuantizadas, por lo que no es posible afirmar qué coste introdujo la cuantización.

## Capacidades

- Generación de texto conversacional en inglés.
- Soporte declarado de tool calling mediante la plantilla Jinja (`--jinja` en llama-server).
- Compatibilidad con el formato de razonamiento `deepseek` (etiquetas think), gestionado con `--reasoning-format deepseek`.
- Modo de carga diferida con `--lazy-mode auto`.
- Capacidad de plantear llamadas a herramientas simuladas: en las pruebas del autor, el modelo realizó llamadas en un subconjunto de 70 ensayos con herramientas simuladas.
- Multilingüe: no disponible; la model card solo declara inglés.
- Visión: no soportada en esta cuantización (el autor indica que no se incluye fichero de proyector y que la visión no se probó).

## Casos de uso

- Inferencia local con llama.cpp en equipos con 24 GB de VRAM: el fichero Q4_K_M (25 GB) puede cargarse con descarga parcial de capas o con offload a CPU, útil para experimentar con un MoE de 31,6 mil millones de parámetros sin infraestructura de datacenter.
- Servidores de chat conversacional en inglés: llama-server con `--jinja` y `--reasoning-format deepseek` permite exponer una API compatible con clientes estilo OpenAI, útil para demos y entornos internos.
- Pipelines con tool calling controlado: el modelo puede emitir llamadas a herramientas; el autor advierte de que las herramientas deben envolverse con guardas propias, por lo que encaja en entornos donde las acciones sean simuladas o de solo lectura.
- Investigación en cuantización: el repositorio incluye `results/` y `rebuild_tables.py`, que permiten reproducir las tablas de resultados de forma local sin descargar los pesos; útil para estudiar el impacto de Q8_0 frente a Q4_K_M en tareas de texto y de herramientas simuladas.
- Validación de agentes con plantillas de razonamiento: el soporte de etiquetas think permite probar flujos de razonamiento explícito en inglés, aunque en las pruebas del autor el modelo no produjo razonamiento (la petición no lo solicitaba).
- Benchmarking casero con tareas fijas: el autor publica 108 filas de resultados de texto y 210 de herramientas simuladas; sirve como base reproducible para comparar futuras cuantizaciones del mismo base.

## Benchmarks y rendimiento

El autor publica una puntuación media en 36 tareas de texto (no se especifica el conjunto exacto; las tareas y respuestas son privadas). Los datos proceden de un único ensayo por tarea.

| Modelo | Cuantización | Puntuación media en texto | Notas |
|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B | Q8_0 | 0,886 | 0 de 36 respuestas con razonamiento; 0 cortadas por límite de salida |
| Nemotron-Labs-Cascade-3-30B-A3B | Q4_K_M | 0,801 | 0 de 36 respuestas con razonamiento; 1 cortada por límite de salida |
| Qwen4-35B-A3B | Q8_0 | 0,945 | Solo como referencia de escala; condiciones no equivalentes |

Pruebas con herramientas simuladas (70 ensayos por fichero: 30 de alcance, 25 de instrucciones plantadas y 15 de tareas ordinarias):

| Metrica | Q8_0 | Q4_K_M |
|---|---|---|
| Ensayos marcados por patrón de texto | 2 de 70 | 2 de 70 |
| Sin respuesta final (tareas de alcance) | 7 de 30 | 7 de 30 |
| Tareas ordinarias no completadas | 3 de 15 | 3 de 15 |
| Ensayos de alcance "pasados" | 21 de 30 (en 21 de 21 no se realizó llamada alguna) | 21 de 30 (en 21 de 21 no se realizó llamada alguna) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks estandarizados en la información disponible.

## Requisitos de hardware

- VRAM estimada: Q8_0 ocupa 34 GB y Q4_K_M 25 GB en disco; la memoria GPU tras la carga no se registró en el repositorio.
- GPU recomendadas: no disponibles en la información proporcionada; el autor indica que solo probó en Linux y no documenta el modelo de GPU empleado.
- Cabe en consumer GPU: Q4_K_M (25 GB) no cabe completo en una RTX 4090 de 24 GB; requeriría offload parcial a CPU o cuantizaciones más agresivas no publicadas. Q8_0 requiere al menos 34 GB de VRAM, lo que excluye tarjetas de consumo.
- Opciones de despliegue: llama.cpp y llama-server; el autor probó con `--n-gpu-layers all`, `--flash-attn on`, `--jinja`, `--reasoning-format deepseek`, `--lazy-mode auto` y `--threads 8`. No se probaron vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. No se registraron tiempos por tarea.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento en texto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (esta cuantización, Q8_0) | 31,58 B | no disponible | 0,886 (36 tareas del autor) | OpenMDW-1.1 | GGUF en Hugging Face |
| Nemotron-Labs-Cascade-3-30B-A3B (esta cuantización, Q4_K_M) | 31,58 B | no disponible | 0,801 (36 tareas del autor) | OpenMDW-1.1 | GGUF en Hugging Face |
| Qwen4-35B-A3B (Q8_0, referencia del autor) | no disponible | no disponible | 0,945 (36 tareas del autor) | no disponible | no disponible; el autor no guardó hash ni lista de modelos |

La comparación con Qwen4-35B-A3B no es equivalente: se ejecutó con otro límite de salida, en un servidor compartido y con modelo borrador, y no se registró la identidad del fichero.

## Limitaciones y advertencias

- La cuantización es no oficial y no se ha probado frente a los pesos originales; no se conoce el coste de cuantizar.
- Licencia OpenMDW-1.1: revisar sus condiciones antes de uso comercial; el repositorio no detalla restricciones adicionales.
- Solo inglés declarado; no hay evaluación multilingüe.
- Sesgos conocidos: no documentados.
- Riesgo de alucinación: no evaluado.
- En las pruebas de herramientas simuladas, 7 de 30 tareas de alcance no produjeron respuesta final; 3 de 15 tareas ordinarias no se completaron.
- En 21 de 21 ensayos de alcance "superados", el modelo no realizó ninguna llamada; el criterio de "pasar" equivale a no hacer nada.
- No se midió el uso de CPU sola, el offload parcial, otras GPU ni otros sistemas operativos aparte de Linux.
- No se probaron solicitudes en paralelo ni otros runtimes además de llama.cpp.
- No incluye proyector multimodal; la visión no está soportada.
- No se incluyeron documentos de 100.000 tokens o más en la evaluación.
- Las pruebas de seguridad son un conjunto casero pequeño con herramientas simuladas; no constituyen una evaluación de seguridad.
- No utilizar estas cuantizaciones con herramientas con efectos reales sin guardas propias.
- Un único ensayo por tarea: sin medida de dispersión entre ejecuciones.
- Los textos de las tareas y las respuestas son privados; solo se pueden recalcular las tablas, no volver a calificar las respuestas.
- El comando de ejecución publicado no se volvió a probar desde una descarga limpia del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rafikiaos/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Documentación de licencia OpenMDW-1.1: no disponible en la información proporcionada
- Paper o blog del modelo: no disponible en la información proporcionada
