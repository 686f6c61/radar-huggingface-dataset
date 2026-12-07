# Suvir-Misra/Nyaya-Vidhi-14B-ColdWeight

## Resumen

Nyaya-Vidhi-14B-ColdWeight es un modelo de lenguaje de 14.770 millones de parametros, derivado de Qwen2.5-14B-Instruct y ajustado por Suvir-Misra para razonamiento juridico y adjudicacion en derecho indio, con enfasis en GST (Goods and Services Tax). Se distribuye en formato MLX cuantizado a 4 bits, orientado a ejecucion en Apple Silicon, y sigue el paradigma "ColdWeight": los pesos del modelo se reservan para el razonamiento juridico estructurado, mientras que las autoridades estatutarias y factuales (tipos impositivos, notificaciones, jurisprudencia) residen en un almacen externo editable y auditable denominado NyayaColdStore.

El modelo resuelve el problema de la caducidad normativa: en lugar de incorporar a los pesos tasas y notificaciones volatiles que quedan obsoletas y no se pueden auditar ni eliminar, el conocimiento estatutario se consulta desde un fichero JSONL externo. Asi, actualizar una notificacion de GST o sustituir el IPC de 1860 por el BNS de 2023 se reduce a editar una entrada del almacen, sin reentrenamiento.

La model card reporta una mejora de 24,0 % a 96,0 % de exactitud en 25 casos juridicos indios multidominio al comparar el nucleo sin ColdStore frente al sistema completo con ColdStore. El modelo base es Qwen2.5-14B-Instruct, con licencia Apache 2.0 y un repositorio de 8,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste LoRA fusionado sobre Qwen2.5-14B-Instruct |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-14B-Instruct) |
| Tipos de cuantizacion | 4 bits (MLX); pesos fusionados en 4-bit |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 4-bit); repositorio de 8,5 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-14B-Instruct, un transformer decoder-only de 14.770 millones de parametros, y aplica un ajuste en dos etapas sobre pesos cuantizados a 4 bits en formato MLX. La etapa 1 consiste en un LoRA ColdWeight de 39 dominios con 45,88 millones de parametros entrenables (rank=16, 32 capas superiores), entrenado durante 200 pasos sobre 5.454 ejemplos de entrenamiento y 348 de validacion, con enmascaramiento de perdida solo en la respuesta (response-only loss masking); la perdida de validacion descendio de 1,5884 a 0,5030. La etapa 2 aplica 60 pasos dirigidos a abstencion en casos vacios o con distractores y a la extraccion estatutaria multiparte completa. Finalmente, el adaptador se fusiona en los pesos 4-bit MLX.

La innovacion central es el paradigma ColdWeight: el modelo razona dentro de etiquetas think sobre los pasajes `[COLD_EVIDENCE]` recuperados del NyayaColdStore, verifica fechas de vigencia y excepciones estatutarias, cita fuentes `[SRC-i]` y se abstiene cuando el registro suministrado es insuficiente. El almacen externo (`coldstore/editable_store.jsonl`) siembra anclas estatutarias en 39 dominios del derecho indio, desde derecho constitucional y penal (BNS 2023, BNSS 2023, BSA 2023) hasta GST, IBC, SARFAESI, RERA, arbitraje, propiedad intelectual y derecho internacional publico. No se especifica en la informacion disponible la composicion detallada del dataset de entrenamiento ni el uso de RLHF o DPO mas alla del ajuste supervisado descrito.

## Capacidades

- Generacion de texto y razonamiento juridico estructurado con etiquetas think para verificar evidencia y excepciones estatutarias.
- Adjudicacion y sintesis de resoluciones en derecho indio, con enfasis en GST (CGST/IGST/SGST) y en los 39 dominios cubiertos por el ColdStore.
- Verificacion estructurada de evidencia: 25/25 (100 %) segun la model card.
- Abstencion estricta (CW-9): se abstiene cuando `[COLD_EVIDENCE]` no contiene registro estatutario o factual coincidente, en lugar de alucinar tipos o notificaciones.
- Cita de fuentes controladas mediante referencias `[SRC-i]`.
- Actualizacion temporal y de enmiendas sin reentrenamiento: editar el JSONL del ColdStore basta para incorporar cambios como la Seccion 74A CGST o el BNS 2023.
- Integracion con recuperacion (RAG) a traves de NyayaColdStore, con opcion de carga RAG.
- Conversacional multi-turno (pipeline text-generation, tag conversational).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Capacidades multilingues: solo ingles segun la model card.

## Casos de uso

- Adjudicacion de GST: el modelo razona sobre los pasajes `[COLD_EVIDENCE]` del ColdStore para determinar la seccion aplicable (por ejemplo, que la Seccion 74A CGST sustituye a las Secciones 73 y 74 desde el ejercicio 2024-25), verificando fechas de vigencia y excepciones antes de sintetizar la resolucion.
- Borrador de ordenes de adjudicacion: genera ordenes estructuradas citando fuentes `[SRC-i]` y distinguiendo hechos de derecho, adecuado para pipelines de revision humana en despachos y departamentos tributarios.
- Asistencia a litigio multidominio: con anclas en 39 dominios (penal, civil, laboral, societario, propiedad intelectual), sirve como nucleo de razonamiento para consultas que cruzan materias, como una disputa contractual con implicaciones de IBC o SARFAESI.
- Actualizacion normativa sin reentrenamiento: al publicarse una notificacion o una nueva ley (BNS 2023 en lugar del IPC 1860), el equipo juridico edita `coldstore/editable_store.jsonl` y el modelo pasa a razonar con la norma vigente, manteniendo trazabilidad y capacidad de auditoria.
- Revision de cumplimiento y deteccion de plazos: el modelo comprueba plazos de limitacion (Limitation Act, 1963) y umbrales pecuniarios (Consumer Protection Act, 2019) contra el registro frio, reduciendo el riesgo de citar normas derogadas.
- Despliegue local en Apple Silicon: al estar en formato MLX 4-bit (8,5 GB), permite ejecutar el nucleo de razonamiento en portatiles y estaciones Mac para prototipos y revisiones confidenciales sin enviar datos a la nube.
- Filtro de abstención en produccion: en flujos RAG juridicos, el modelo puede actuar como verificador que se abstiene cuando la recuperacion no aporta evidencia suficiente, evitando respuestas inventadas sobre tipos o notificaciones.

## Benchmarks y rendimiento

Evaluacion sobre 25 casos juridicos indios multidominio (GST, BNS/BNSS/BSA, CPC, contratos, IBC, consumo, seguros, arbitraje, electricidad, derecho electoral, almirantazgo, SARFAESI, Specific Relief, sucesion hindu, IT/ciber, aduanas, renta, laboral, suelo/RERA, extradicion y abstencion estricta):

| Condicion | Puntuacion | Exactitud |
|---|---:|---:|
| Closed-Book (nucleo de adjudicacion Qwen2.5 14B, sin ColdStore) | 6 / 25 | 24,0 % |
| Nyaya-Vidhi-14B-ColdWeight (nucleo ColdWeight + NyayaColdStore) | 24 / 25 | 96,0 % (+72,0 pp) |

- Verificacion estructurada de evidencia con etiquetas think: 25/25 (100 %).
- Abstencion estricta (CW-9): correcta en los casos de evidencia vacia o con distractores.
- No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 8,5 GB en 4 bits; en inferencia MLX el consumo se situa en el orden de esa cifra mas el overhead de contexto y cache KV (no se publican cifras exactas).
- GPU recomendadas: el formato es MLX, por lo que el destino natural son chips Apple Silicon (M1/M2/M3/M4, con preferencia por variantes Pro/Max/Ultra por memoria unificada). Para CUDA no se distribuyen pesos GGUF ni safetensors estandar en el repositorio.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente (16 GB o mas recomendable para 4 bits con contexto moderado); en GPU Nvidia de consumo requeriria conversion de formato, no soportada de forma nativa por el repositorio.
- Opciones de despliegue: `mlx_lm` (libreria declarada, `mlx_lm.load`), con integracion de `NyayaColdStore` para recuperacion. vLLM, llama.cpp, Ollama o TGI no estan soportados de forma nativa por el formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nyaya-Vidhi-14B-ColdWeight | 14,77 B (4-bit MLX) | no disponible | Derecho indio + ColdWeight/RAG | Apache 2.0 | Hugging Face, formato MLX |
| Qwen2.5-14B-Instruct (base) | 14,77 B | no disponible en esta ficha | Proposito general, multilingue | Apache 2.0 | Hugging Face, safetensors/GGUF |
| Modelos juridicos generalistas de 7-14 B | variable | variable | Derecho generico | variable | variable |

La comparacion cuantitativa con alternativas juridicas especificas no esta disponible en la informacion proporcionada. Frente a su modelo base, la diferencia clave es la especializacion en derecho indio y el mecanismo ColdStore, que externaliza el conocimiento estatutario a un almacen auditable.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; no se declaran capacidades en hindi ni en otras lenguas de la India.
- El rendimiento depende criticamente de la calidad y cobertura del NyayaColdStore: si el almacen no contiene la norma o el hecho pertinente, el modelo se abstiene (comportamiento deseado) pero no responde.
- Riesgo de alucinacion en los pesos: aunque el diseno mitiga la invencion de tipos y notificaciones mediante abstencion, el razonamiento generado dentro de las etiquetas think no esta garantizado como correcto y requiere revision humana.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; al derivar de Qwen2.5-14B-Instruct hereda los sesgos de su corpus de entrenamiento, no evaluados en esta ficha.
- Ambito jurisdiccional limitado al derecho indio; su uso fuera de ese ordenamiento no esta validado.
- Formato MLX 4-bit: la cuantizacion puede degradar la precision frente a los pesos completos; no se publican evaluaciones de la perdida por cuantizacion.
- Despliegue restringido a Apple Silicon de forma nativa; no hay pesos GGUF ni integracion con vLLM/TGI, lo que limita el uso en infraestructura de servidores Nvidia.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias juridicas; las salidas no constituyen asesoramiento legal y deben validarse por profesionales.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: madurez y soporte comunitario no verificables.
- No se dispone de informacion sobre la longitud de contexto efectiva ni sobre el comportamiento en conversaciones muy largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suvir-Misra/Nyaya-Vidhi-14B-ColdWeight
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Referencia del paradigma ColdWeight citada en la model card: `FINAL-Bench/Darwin-35B-ColdWeight` (no se proporciona URL directa en la informacion disponible)
- Repositorio de codigo, paper, blog o demo: no disponibles en la informacion proporcionada.
