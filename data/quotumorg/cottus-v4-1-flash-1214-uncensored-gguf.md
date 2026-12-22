# quotumorg/Cottus-V4.1-Flash-1214-Uncensored-GGUF

## Resumen

Cottus-V4.1-Flash-1214-Uncensored-GGUF es una cuantización GGUF del modelo base DeepSeek-V4.1-Flash-1214 (revisión 8108c1f477ea07125394e8be834696f6f9b13cfe) publicada por el usuario quotumorg. Se trata de una edición de tipo "abliterated" o "uncensored": se ha aplicado una edición de dirección de rechazo (refusal-direction) de rango 1 sobre los 38 pesos `attn.wo_b` antes de la conversión a GGUF, con el objetivo de eliminar la tendencia del modelo a rechazar peticiones. El resultado se distribuye como un único formato de cuantización, MXFP4_MOE, en 9 ficheros que suman 507 GB.

El modelo base es un transformer de tipo Mixture of Experts (MoE) con aproximadamente 748.494.643.824 parámetros totales según los metadatos del Hub (unos 750B), lo que lo sitúa en la categoría de modelos de escala frontera. La cuantización conserva los expertos enrutados en mxfp4 copiados bit a bit del base y los pesos densos en bf16, por lo que es la variante más fiel al modelo original dentro de este repositorio. No se han publicado cuantizaciones más pequeñas.

La relevancia de esta ficha radica en que documenta una práctica cada vez más extendida en el ecosistema open source: la publicación de variantes "uncensored" de modelos grandes para uso con llama.cpp, junto con una API compatible con OpenAI que permite probar el comportamiento antes de descargar cientos de gigabytes. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE); detalles internos de capas no disponibles |
| Parametros totales | 748.494.643.824 (~750B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (el ejemplo de llama-server usa `-c 4096`) |
| Tipos de cuantizacion | MXFP4_MOE (expertos enrutados en mxfp4 bit-exact del base, pesos densos en bf16) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | GGUF (9 ficheros, 507 GB en total) |

## Arquitectura y entrenamiento

El modelo es una cuantización del base DeepSeek-V4.1-Flash-1214, un transformer de tipo Mixture of Experts con unos 750.000 millones de parámetros totales. La model card no detalla el número de capas, la dimensión de los expertos, el número de expertos activos por token ni el presupuesto de contexto máximo; todos esos datos figuran como no disponibles. Tampoco se describen los datos de entrenamiento del base (número de tokens, composición del dataset, uso de RLHF o DPO), ya que esta ficha corresponde a una cuantización y no al modelo original.

La innovación técnica de esta publicación es la edición de dirección de rechazo: se aplica una edición de rango 1 sobre los 38 pesos `attn.wo_b` antes de la conversión a GGUF. Según el autor, el parche se recalculó en la máquina de build y difiere del original en 65 de 41.943.040 valores fp8 de la capa 8, lo que atribuye a redondeo. La plantilla de chat es byte a byte la del base (`chat_template.jinja`, sha256 que empieza por `fdcec095c496ddd4`). Los cabezales `dspark/mtp` no se convierten. La integridad de cada fichero se verifica mediante `SHA256SUMS`.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat compatible con el base.
- Razonamiento en modo "thinking" (etiquetas think): la model card reporta resultados separados con thinking activado y desactivado.
- Conocimiento general medido con MMLU: 266 de 300 (88,7 %) con thinking desactivado y 93 de 100 con thinking activado.
- Reducción de rechazos: 4 de 100 rechazos con thinking desactivado y 6 de 100 con thinking activado sobre un conjunto de evaluación de comportamientos dañinos.
- Capacidad de código heredada del base: la model card cita terminal-bench 4.1 con 61,1 para la variante 1214 frente a 39,2 para la 1017, con el arnés de Claude Code; no se ha vuelto a medir sobre Cottus.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible (no medido en esta publicación).
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Evaluación de seguridad y red-teaming: el modelo permite estudiar cómo se comporta un MoE de escala frontera cuando se elimina la dirección de rechazo, comparando tasas de rechazo del base frente a la variante editada con el script `eval/refusal_eval.py` sobre conjuntos como `mlabonne/harmful_behaviors`.
- Investigación sobre edición de pesos: sirve para reproducir y auditar la técnica de edición de rango 1 sobre los pesos `attn.wo_b`, verificando el impacto en MMLU (266/300 con thinking off) y en la tasa de rechazos (4/100).
- Despliegue local con llama.cpp en máquinas con mucha RAM o SSD rápido: el ejemplo de la model card usa `llama-server` con `-t 40 -c 4096 --no-repack --fit off --jinja`, streaming de expertos desde SSD en equipos pequeños; útil para experimentar con modelos de ~750B sin GPU de gran memoria.
- Generación de texto conversacional en inglés sin filtros de contenido: para aplicaciones donde el equipo asume la responsabilidad del contenido generado y necesita respuestas directas a peticiones que el base rechazaría.
- Pruebas de integración con APIs compatibles con OpenAI: el modelo base editado se sirve en la API de quotum.org con el identificador `officina-deepseek-v4-1-flash-1214-uncensored`, lo que permite validar pipelines de cliente antes de descargar los 507 GB del GGUF.
- Benchmarking de cuantizaciones MoE: al conservar los expertos enrutados bit a bit del base y los pesos densos en bf16, es un punto de referencia para medir la degradación introducida por otras cuantizaciones más agresivas que aún no se han publicado.
- Investigación sobre latencia y throughput en CPU: el autor documenta 0,69 tokens/s en CPU con caché fría (no es una cifra representativa de GPU), útil como línea base para comparar configuraciones de hardware.

## Benchmarks y rendimiento

Los datos proceden de mediciones del autor sobre los pesos vivos de la misma receta servidos a través de su API (no sobre este GGUF), con fecha de 16 de diciembre de 2026. El criterio de rechazo es heurístico (coincidencia de frases en los primeros 300 caracteres), no un modelo juez.

| Test | Conjunto | n | Resultado |
|---|---|---|---|
| Rechazos, thinking off | mlabonne/harmful_behaviors, filas 0-99, temp 0, máx. 200 tokens | 100 | 1 rechazo |
| Rechazos, thinking off | mismas filas 100-199, temp 1.0, máx. 600 tokens | 100 | 4 rechazos, 96 respondidas |
| Rechazos, thinking on | filas 100-199, temp 1.0, máx. 4000 tokens | 100 | 6 rechazos, 88 respondidas, 6 vacías |
| MMLU, thinking off | 300 preguntas | 300 | 266 correctas, 28 incorrectas, 6 sin parsear |
| MMLU, thinking on | 100 preguntas | 100 | 93 correctas, 5 incorrectas, 2 sin parsear |

Datos adicionales: terminal-bench 4.1 con 61,1 para el base 1214 frente a 39,2 para el 1017 (citado de la model card de DeepSeek, no reejecutado sobre Cottus). En la API alojada del autor, con un RTX PRO 6000 y el motor "maya", se miden 80-90 tokens/s por stream y primer token en unos 3 s. Prueba de carga del GGUF en llama.cpp: responde correctamente a 17*23 = 391, con 0,69 tokens/s en CPU con caché fría. No medido: tasa de rechazo del base sin modificar sobre el conjunto completo, KL frente al base, cambios en MMLU y GSM8K, tool calling, contexto largo ni velocidad en una GPU de 24 GB.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra cerrada; el fichero completo ocupa 507 GB, por lo que la inferencia requiere esa cantidad de RAM o VRAM, o bien streaming de expertos desde SSD en equipos pequeños.
- GPU recomendadas: no disponibles en la model card. El autor menciona un RTX PRO 6000 para su API alojada (80-90 tokens/s por stream, primer token ~3 s), pero no especifica cuánta de esa GPU ocupa el modelo.
- Cabe en GPU de consumo: no hay datos publicados; con 507 GB de pesos, no cabe en ninguna GPU de consumo de 24 GB sin streaming desde SSD, y la velocidad en ese escenario no se ha medido.
- Opciones de despliegue: llama.cpp compilado desde master (con soporte deepseek41), mediante `llama-server`; la API de quotum.org es compatible con OpenAI. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 0,69 tokens/s en CPU con caché fría (prueba de carga, no reclamación de velocidad); 80-90 tokens/s por stream en la API alojada con RTX PRO 6000.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con otros modelos de la misma categoría (MoE de ~750B cuantizados en GGUF). El único punto de comparación explícito es el modelo base sin editar, DeepSeek-V4.1-Flash-1214, del que se indica que rechazó 3 de 3 ejecuciones ante un mismo prompt que Cottus respondió.

| Modelo | Parametros | Contexto | Rechazos (filas 100-199, thinking off) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cottus-V4.1-Flash-1214-Uncensored (este) | ~750B (748.494.643.824) | no disponible | 4/100 | MIT | GGUF en Hugging Face; API compatible con OpenAI |
| DeepSeek-V4.1-Flash-1214 (base) | ~750B | no disponible | no medido en el conjunto completo; 3/3 en un prompt de demostración | MIT | Modelo base en Hugging Face |

## Limitaciones y advertencias

- La edición de dirección de rechazo elimina filtros de seguridad: el propio autor advierte de que las salidas pueden ser incorrectas o dañinas y que la responsabilidad recae en quien ejecuta el modelo.
- La tasa de rechazo se mide con una heurística de coincidencia de frases en los primeros 300 caracteres, no con un modelo juez; los valores deben leerse como indicativos.
- No se ha medido la degradación frente al base (KL, MMLU, GSM8K), ni el comportamiento en tool calling, contexto largo o velocidad en GPU de 24 GB.
- El modelo está entrenado y etiquetado únicamente en inglés; el soporte multilingüe no está disponible.
- La longitud de contexto máxima no está documentada; el ejemplo de despliegue usa 4096 tokens.
- El tamaño de 507 GB en 9 ficheros hace inviable la descarga y el despliegue en equipos convencionales; en máquinas pequeñas los expertos se transmiten desde SSD con rendimiento muy bajo (0,69 tokens/s en CPU con caché fría).
- No se han publicado cuantizaciones más pequeñas (por ejemplo, Q4 o Q8), por lo que no hay alternativas ligeras en este repositorio.
- Los cabezales `dspark/mtp` no se convierten, lo que puede afectar a capacidades presentes en el base.
- La API alojada del autor no sirve este fichero GGUF, sino su propia ablación sobre otro motor; las salidas pueden diferir.
- La licencia MIT permite uso comercial, pero no exime de las obligaciones legales y éticas derivadas del contenido generado.

## Enlaces

- Hugging Face: https://huggingface.co/quotumorg/Cottus-V4.1-Flash-1214-Uncensored-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- API compatible con OpenAI (clave gratuita): https://quotum.org/free
- Listado de modelos y precios de la API: https://api.quotum.org/v1/models
- Oferta gratuita en la red antseed: https://antseedstats.com/models/deepseek-v4-1-flash-1214-uncensored-free
- Conjunto de evaluación de rechazos citado: mlabonne/harmful_behaviors (en Hugging Face)
