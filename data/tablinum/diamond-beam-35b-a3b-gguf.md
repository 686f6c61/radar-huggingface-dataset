# tablinum/Diamond-Beam-35B-A3B-GGUF

## Resumen

Diamond-beam 35B-A3B es una cuantización GGUF publicada por tablinum, un perfil que distribuye variantes especializadas de modelos abiertos bajo una marca propia. En este caso, el modelo es una adaptación orientada a dominios de béisbol (estadísticas, reglas, resultados de partidos y arbitraje) construida sobre Moon-Beam 3, que a su vez deriva del checkpoint CTRL-35B-A3B de Expedient, basado en Qwen4-35B-A3B. La nomenclatura "35B-A3B" indica una arquitectura de mezcla de expertos (MoE) con aproximadamente 35 mil millones de parámetros y unos 3 mil millones activos por token, aunque el dato real de safetensors del repositorio asciende a 56.376.690.560 parámetros totales.

El modelo no introduce pesos nuevos: los ficheros GGUF son idénticos byte a byte a los de Moon-Beam 3. La diferencia funcional reside en la configuración externa (catálogo de datos de béisbol, índices SQL, motor de reglas y herramientas de recuperación) que acompaña al checkpoint. Por tanto, la ficha describe tanto las capacidades del modelo base como el flujo de trabajo específico que el autor documenta.

La relevancia actual es doble: por un lado, ejemplifica el patrón de "modelo + herramientas + datos de dominio" que está sustituyendo a los ajustes finos costosos; por otro, ofrece resultados medibles en un benchmark propio (Diamond-Bench) que separa el rendimiento en libro cerrado del rendimiento con recuperación y SQL. La licencia Apache 2.0 y el formato GGUF facilitan su despliegue en entornos locales, aunque el tamaño del repositorio (145 GB) y la falta de validación independiente son limitaciones a considerar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de Qwen4-35B-A3B, según la model card |
| Parametros totales | 56.376.690.560 (dato real de safetensors); la nomenclatura comercial indica 35B |
| Parametros activos | Aproximadamente 3B por token (según nomenclatura A3B) |
| Longitud de contexto | No disponible de forma explícita; el ejemplo de ejecución usa `--ctx 16K` |
| Tipos de cuantizacion | IQ1_S, IQ2_M, Q4_K_XL, Q8_0 (dos shards) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card indica que el checkpoint procede de Expedient CTRL-35B-A3B, derivado a su vez de Qwen4-35B-A3B. Se trata, por tanto, de una arquitectura transformer con mezcla de expertos, con unos 56,4 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token. El autor no documenta el proceso de entrenamiento, el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se detallan innovaciones técnicas internas del modelo base.

La aportación específica de esta release es la cuantización GGUF y la integración con Terrabeam, un runtime propio que permite ejecutar el modelo y conectar herramientas externas (recuperación, SQL, motor de reglas, ledger de conversación). El proyector de visión opcional se hereda de Moon-Beam 3. Los conjuntos de datos e índices de béisbol se configuran por separado y no forman parte del repositorio de pesos.

## Capacidades

- Generación de texto conversacional en inglés, orientada a preguntas y respuestas de dominio.
- Razonamiento sobre estadísticas de temporada, resultados de partidos y reglas del béisbol.
- Uso de herramientas (tool-use) mediante integración con Terrabeam: recuperación de evidencia, consultas SQL y motor de reglas.
- Respuestas multi-parte verificables contra registros fuente cuando se activan las herramientas.
- Soporte de visión opcional a través del proyector heredado de Moon-Beam 3 (desactivable con `--no-vision`).
- Capacidad de ejecución local en cuantizaciones bajas (IQ1_S) con offload a memoria del sistema.
- No se documentan capacidades de audio ni modo de razonamiento extendido (thinking mode); las etiquetas think no aparecen en la model card.

## Casos de uso

- Resúmenes de partidos de MLB: el modelo puede generar recaps a partir de campos verificados de la caja de anotaciones, como demuestra el ejemplo Orioles–Twins del 27 de septiembre de 2024, evitando detalles no respaldados por la fuente.
- Comparación de estadísticas de temporada: con el índice SQL de Terrabeam activado, responde a preguntas comparativas entre jugadores o equipos consultando tablas estructuradas en lugar de depender de la memoria del modelo.
- Consultas sobre reglas y escenarios de arbitraje: el motor de reglas permite resolver preguntas sobre el acuerdo laboral 2022–2026 y situaciones arbitrales con respuestas comprobables.
- Asistente interno para operaciones de club: el autor ofrece modelos privados adaptados a scouting, desarrollo de jugadores y flujos de conocimiento interno, lo que sugiere este caso como uso previsto.
- Verificación de datos en pipelines editoriales: la separación entre recuperación y generación permite renderizar resúmenes solo con campos validados, reduciendo el riesgo de alucinación en publicaciones.
- Evaluación comparativa de modelos en dominios verticales: Diamond-Bench sirve como banco de pruebas reproducible para medir el efecto de herramientas externas frente a libro cerrado.
- Despliegue local en estaciones de trabajo modestas: con IQ1_S (21,3 GB) y offload a host, el autor ejecuta la demo en una RTX A2000 de 12 GB.

## Benchmarks y rendimiento

Resultados publicados por el autor en Diamond-Bench, con Q8_0 y thinking desactivado. En libro cerrado (sin herramientas):

| Suite | Diamond-beam (MB3) | Gemma 4 26B-A4B IT | Qwen 3.8 27B |
|---|---:|---:|---:|
| D1 · Acuerdo MLB 2022–2026 y escenarios | 149/363 (41,0%) | 146/363 (40,2%) | 98/363 (27,0%) |
| D2 · Estadísticas de temporada y hechos de partidos | 142/936 (15,2%) | 97/936 (10,4%) | 89/936 (9,5%) |
| D4 · Registros multi-parte y de arbitraje | 0/300 (0,0%) | 0/300 (0,0%) | 0/300 (0,0%) |

Con datos y herramientas de béisbol activados (mismo checkpoint Q8_0, ledger desactivado):

| Suite | Evidencia recuperada | Terrabeam SQL |
|---|---:|---:|
| D2 · Estadísticas de temporada y hechos de partidos | 897/936 (95,8%) | 926/936 (98,9%) |
| D4 · Registros multi-parte y de arbitraje | 299/300 (99,7%) | 299/300 (99,7%) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las puntuaciones de APIs frontera están pendientes de una ejecución equiparable según el autor.

## Requisitos de hardware

- VRAM estimada: IQ1_S ocupa 21,3 GB en disco; IQ2_M, 26,6 GB; Q4_K_XL, 36,2 GB; Q8_0, 60,0 GB en dos shards. Con offload a memoria del sistema es posible ejecutar cuantizaciones bajas en GPUs de 12 GB.
- GPU recomendadas: el autor demuestra IQ1_S en una RTX A2000 de 12 GB con offload. Para Q8_0 sin offload se requiere una GPU de 80 GB (A100/H100) o varias GPUs.
- GPU de consumo: sí cabe en tarjetas de 24 GB (RTX 3090/4090) con cuantizaciones IQ2_M o Q4_K_XL y offload parcial; IQ1_S cabe en 12 GB.
- Opciones de despliegue: Terrabeam (runtime del autor, con soporte de `--ctx` y `--no-vision`); al ser GGUF, es compatible con llama.cpp y derivados como Ollama, aunque la model card solo documenta Terrabeam.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | D1 (libro cerrado) | D2 (libro cerrado) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Diamond-beam 35B-A3B | 56,4B totales / ~3B activos | No disponible (ejemplo a 16K) | 41,0% | 15,2% | Apache 2.0 | GGUF en HF |
| Gemma 4 26B-A4B IT | 26B (MoE) | No disponible | 40,2% | 10,4% | No disponible en la información | No disponible en la información |
| Qwen 3.8 27B | 27B | No disponible | 27,0% | 9,5% | No disponible en la información | No disponible en la información |

La comparación se limita a los datos del benchmark propio del autor; no hay resultados en benchmarks estándar que permitan una comparación independiente.

## Limitaciones y advertencias

- Los pesos son idénticos a Moon-Beam 3: la especialización en béisbol depende de datos y herramientas externas, no del modelo en sí.
- El rendimiento en libro cerrado es bajo en las suites D2 (15,2%) y D4 (0,0%), lo que indica que sin recuperación o SQL el modelo no responde de forma fiable a preguntas factuales detalladas.
- El benchmark Diamond-Bench es propio del autor y no ha sido validado de forma independiente; los modelos comparados no tienen contexto ni configuración documentados en la información disponible.
- Riesgo de alucinación en resúmenes de forma libre: el propio autor advierte que los recaps pueden introducir detalles no respaldados y recomienda renderizarlos a partir de campos verificados.
- Idioma limitado al inglés; no se documenta soporte multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales sobre los datos de béisbol ni sobre el runtime Terrabeam.
- El repositorio ocupa 145 GB y las cuantizaciones de mayor calidad requieren hardware de gama alta.
- No hay información sobre sesgos, composición del dataset de entrenamiento ni evaluaciones de seguridad.
- El modelo base Qwen4-35B-A3B y el checkpoint CTRL-35B-A3B de Expedient no están documentados en detalle en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tablinum/Diamond-Beam-35B-A3B-GGUF
- Modelo base Moon-Beam 3: https://huggingface.co/tablinum/Moon-Beam-3-35B-A3B-GGUF
- Checkpoint de origen CTRL-35B-A3B: https://huggingface.co/expedient-ai/CTRL-35B-A3B
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Terrabeam: https://github.com/chadstthomas-svg/terrabeam
- Documentación de BeamStore y TDP: https://github.com/chadstthomas-svg/terrabeam/blob/master/docs/tdp-beamstore.md
- Resumen de evaluación: https://huggingface.co/tablinum/Diamond-Beam-35B-A3B-GGUF/blob/main/evaluation.json
- Demo en vídeo del recap: https://huggingface.co/tablinum/Diamond-Beam-35B-A3B-GGUF/resolve/main/assets/diamond-beam-recap.mp4
- Caja de anotaciones oficial MLB (Orioles–Twins, 27/09/2024): https://www.mlb.com/gameday/orioles-vs-twins/2024/09/27/745847/final/box
- Foro de contacto para clubes MLB: https://huggingface.co/tablinum/Diamond-Beam-35B-A3B-GGUF/discussions
