# nngo2/tax-llm-v1

## Resumen
`nngo2/tax-llm-v1` es un ajuste fino (fine-tuning) de Qwen3-14B, un transformer denso de 14.768 millones de parametros y 40 capas, especializado en responder preguntas sobre el impuesto federal estadounidense sobre la renta de personas fisicas correspondiente al ano fiscal 2025 (con cifras de 2026 recuperadas mediante RAG). Lo publica el usuario `nngo2` bajo licencia Apache-2.0 y lo distribuye en BF16 con 12 shards safetensors (29,5 GB).

El modelo cubre todos los roles de un asistente con recuperacion aumentada: redacta la respuesta final a partir de pasajes recuperados y resultados de herramientas, y ejecuta los pasos auxiliares (clasificar la pregunta, planificar la recuperacion y las herramientas, comprobar cobertura y revisar el borrador). No esta pensado como chat general: el autor indica explicitamente que las respuestas no constituyen asesoramiento fiscal.

Su relevancia radica en que ejemplifica un patron creciente de modelos verticales empaquetados con prompts fijos y modos de razonamiento separados (etiquetas think activadas para la respuesta final y desactivadas para los pasos auxiliares), unida a una publicacion trazable con verificacion `sha256sum` y contexto de servicio acotado a unos 8.192 tokens.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), 40 capas, hidden 5.120, 40 cabezas de atencion / 8 cabezas KV |
| Parametros totales | 14.768.307.200 (14,77 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Entrenado con secuencias de hasta 8.192 tokens; en servicio los prompts tienen una mediana de ~3.900 tokens y un maximo de ~5.200; la orden de despliegue usa `--max-model-len 16384` |
| Tipos de cuantizacion | Pesos publicados en BF16; el ajuste se entreno sobre una base Qwen3-14B cuantizada a 4 bits (cuantizacion afin por grupos, grupo 64) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 (heredada de Qwen3) |
| Formato de pesos | `safetensors` (BF16, 12 shards, 29,5 GB) |

## Arquitectura y entrenamiento
La arquitectura es la de Qwen3-14B sin modificaciones estructurales: transformer denso con 40 capas, dimension oculta de 5.120 y atencion con 40 cabezas de consulta y 8 cabezas de clave-valor (GQA). El ajuste se realizo con LoRA de rango 16 y alpha 320 (factor de escala 20), dropout 0,05, aplicado a las 7 proyecciones (q, k, v, o, gate, up y down) en las 40 capas. El entrenamiento fue de una epoca sobre el split de entrenamiento, con batch de 1 y acumulacion de gradiente de 16, tasa de aprendizaje 1e-4 con decaimiento coseno, longitud maxima de 8.192 tokens y funcion de perdida calculada unicamente sobre los tokens de respuesta.

El detalle tecnico mas relevante es el procedimiento de fusion. El LoRA se entreno contra los pesos de Qwen3-14B cuantizados a 4 bits (estilo QLoRA) y por tanto se fusiono sobre esos pesos desnormalizados, no sobre la publicacion BF16 original de Qwen. El autor documenta que ambas bases difieren casi tanto como el propio ajuste y que el adaptador nunca vio los pesos originales: una comprobacion sobre las 280 matrices LoRA indica que la fusion conserva entre el 99,98 % y el 100,21 % del cambio entrenado, con un error de redondeo del 0,60 % al 2,57 % del cambio. Fusionar de vuelta sobre pesos de 4 bits no reproduce el modelo (conserva solo entre el 45 % y el 99 % del cambio, con errores tan grandes como el propio cambio). No se informa de fases de RLHF ni de DPO.

## Capacidades
- Generacion de texto con razonamiento activable: la respuesta final se produce con las etiquetas think activadas (`enable_thinking: true`) y un maximo de 1.600 tokens, con el bloque de razonamiento antes de la respuesta.
- Pasos auxiliares de pipeline con razonamiento desactivado (`enable_thinking: false`) y hasta 1.200 tokens: clasificacion de la pregunta, planificacion de recuperacion y herramientas, comprobacion de cobertura y revision del borrador.
- Respuesta estrictamente anclada en evidencia: el modelo trabaja sobre 4 pasajes de referencia en formato documental (titulo, seccion, paginas) mas resultados de herramientas exactos.
- Calculo fiscal mediante herramientas: copia importes, porcentajes y fechas literalmente de los pasajes y usa los resultados de calculadoras de formularios del IRS, limitando la aritmetica propia a un paso simple mostrado.
- Manejo de conflicto de fuentes: cuando un pasaje y las cifras verificadas de una herramienta difieren, el modelo debe usar la cifra verificada.
- Cumplimiento de plantilla: el modelo ha aprendido dos prompts concretos (respuesta y plan de investigacion) cuya parte fija debe reproducirse Palabra por Palabra; una reescritura cambia el comportamiento.
- Multilingue: no disponible mas alla del ingles, que es el unico idioma declarado.

## Casos de uso
- Asistencia fiscal de autoservicio con RAG documental: el modelo redacta respuestas directas con la causa y la fuente a partir de 4 pasajes recuperados de publicaciones del IRS, lo que permite construir un asistente que cite normativa en lugar de recitar de memoria.
- Clasificacion y enrutado de consultas: como paso auxiliar con `enable_thinking: false`, etiqueta la pregunta (materia, ano fiscal, formulario afectado) antes de decidir el indice de recuperacion, reduciendo el coste frente a un modelo general mas grande.
- Planificacion de recuperacion y uso de herramientas: genera el plan de consultas y las llamadas a herramientas a partir de la pregunta, lo que encaja en un orquestador multi-paso que despues verifica la cobertura de los pasajes.
- Revision de borradores antes de publicar: el rol de revision comprueba que cada condicion, excepcion o limite del pasaje aplicable aparezca en la respuesta y que el importe no contradiga las cifras verificadas, util como filtro anti-alucinacion.
- Calculo de tramos y limites con verificacion numerica: cuando la pregunta exige una cifra (tramos, creditos, umbrales), el modelo delega en la herramienta de formularios del IRS e incorpora las lneas exactas, minimizando errores aritmeticos.
- Generacion de documentacion interna y material formativo fiscal: a partir de un corpus curado de publicaciones del IRS, produce explicaciones concisas con secciones de advertencias solo cuando el pasaje aplica una condicion concreta.
- Evaluacion de sistemas RAG: el modelo sirve como generador controlado para medir la calidad de un pipeline de recuperacion, ya que su comportamiento degrada de forma observable cuando los pasajes no cubren la pregunta (responde que las publicaciones no lo declaran).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: alrededor de 29,5 GB de pesos, mas cache KV y activaciones; el despliegue realista requiere GPU de 40 GB o mas, o bien tensor parallel en dos GPU de 24 GB.
- Cuantizacion a 4 o 8 bits (no publicada en el repositorio, pero aplicable al linaje Qwen3): permitiria reducir el peso a aproximadamente 8-16 GB, aunque el autor advierte que volver a 4 bits no reproduce el cambio entrenado y no se validan resultados en ese formato.
- GPU recomendadas: A100 40/80 GB, H100, L40S 48 GB; en consumer, RTX 4090/5090 de 24 GB solo con tensor parallel en dos tarjetas o cuantizacion, sujeta a la advertencia anterior.
- Opciones de despliegue: `vllm serve` con `--dtype bfloat16 --max-model-len 16384 --generation-config vllm` como metodo indicado por el autor; compatible con transformers y con endpoints de text-generation-inference segun las etiquetas del Hub. `llama.cpp` y Ollama requeririan convertir los pesos a GGUF, conversion no publicada ni validada.
- Ajustes de generacion prescritos: temperatura 0, top_p 0,95 con razonamiento activo (0,8 desactivado), top_k 20.
- Latencia y throughput: no disponibles. Como referencia de orden, los prompts de servicio median ~3.900 tokens y la respuesta usa hasta 1.600 tokens con razonamiento incluido, lo que implica coste prefill elevado por consulta.
- Verificacion previa recomendada: `hf download` con revision fija y `sha256sum -c manifest.sha256` antes de servir.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|---|
| nngo2/tax-llm-v1 | 14,77 mil millones (denso) | Entrenado a 8.192; servicio a ~5.200 reales | Ingles | Apache-2.0 | Ajuste para impuesto federal EE. UU. con RAG | Hub, BF16 safetensors |
| Qwen/Qwen3-14B | 14,77 mil millones (denso) | No disponible en la informacion proporcionada | No disponible | Apache-2.0 | Modelo base generalista | Hub |
| Modelo fiscal especializado alternativo equivalente | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

El unico punto de comparacion solido con los datos disponibles es el modelo base: `tax-llm-v1` aporta especializacion y plantillas propias de dominio a cambio de una ventana efectiva reducida y de un ambito restringido a un ano fiscal y a un sistema impositivo. No se dispone de cifras de rendimiento propio ni de modelos de la misma categoria para contrastar.

## Limitaciones y advertencias
- Ambito cerrado: solo impuesto federal estadounidense sobre la renta de personas fisicas, ano fiscal 2025, con cifras de 2026 aportadas por recuperacion; queda fuera el ambito estatal, empresarial, de sucesiones o no estadounidense, y los anos fuera del conjunto de datos del pipeline.
- No responde sin evidencia: las preguntas sin pasajes recuperados estan explicitamente fuera de ambito; en ese caso el modelo debe declarar que las publicaciones no lo recogen.
- Dependencia de plantilla: usa dos prompts entrenados cuya parte fija debe preservarse literalmente; un texto reescrito o un marcador de posicion sin rellenar degrada la calidad de forma no cuantificada.
- Sensibilidad a la fusion: el modelo no se reproduce fusionando de vuelta sobre pesos de 4 bits ni se ha validado sobre la publicacion BF16 original de Qwen; cualquier recuantizacion posterior debe re-evaluarse.
- Riesgo de alucinacion mitiga, no elimina, la tendencia a incorporar normas, tasas o limites de memoria; el propio prompt lo prohibe, pero no hay benchmarks publicados que midan la tasa residual.
- No es asesoramiento fiscal ni legal: el autor lo declara explicitamente y el prompt prohibe prometer devoluciones o resultados de inspeccion.
- Sesgos: no se han publicado evaluaciones de sesgo, robustez ni comportamiento en preguntas ambiguas.
- Idioma: solo ingles; las etiquetas think deben separarse y retirarse antes de mostrar la respuesta.
- Trazabilidad: el repositorio recomienda fijar una revision (commit sha) y verificar el manifiesto SHA-256 al descargar, dado que el modelo se actualiza (ultima modificacion 2026-12-30).
- Vocacion: el modelo no sirve como chat general y sus respuestas dependen por completo de la calidad de los pasajes y de los resultados de herramientas que le entregue el pipeline.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/nngo2/tax-llm-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
