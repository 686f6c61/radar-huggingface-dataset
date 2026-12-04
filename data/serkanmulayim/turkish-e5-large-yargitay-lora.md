# serkanmulayim/turkish-e5-large-yargitay-lora

## Resumen

`turkish-e5-large-yargitay-lora` es un adaptador LoRA sobre el modelo de embeddings `ytu-ce-cosmos/turkish-e5-large`, desarrollado por serkanmulayim y publicado en diciembre de 2026. Su proposito es la recuperacion semantica de decisiones del Tribunal de Casacion turco (Yargitay) a partir de la descripcion en lenguaje natural de una situacion juridica. El autor lo presenta explicitamente como "un experimento, no un modelo de produccion".

El adaptador se entrena con 4.915 pares de consulta (escrita por un LLM) y fragmento de decision que la responde, y se evalua sobre un conjunto propio y sobre el dataset publico `newmindai/caselaw-retrieval`. En ambos obtiene mejoras significativas frente al modelo base en nDCG@10 y recall, aunque la mejora es mayor en el conjunto propio por compartir el estilo de generacion de las consultas.

Es relevante como ejemplo reproducible de ajuste fino de un modelo de embeddings para dominio juridico en un idioma de bajos recursos como el turco, con codigo, metodo y hardware documentados (Apple M3 Max, 263 minutos de entrenamiento). No obstante, sus limitaciones son notables: solo funciona sobre fragmentos y no sobre decisiones completas, y no ha sido validado por juristas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (modelo base `ytu-ce-cosmos/turkish-e5-large`) con adaptador LoRA |
| Parametros totales | no disponible (depende del modelo base; el repositorio del adaptador ocupa 0,1 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (`max_seq_length` configurado en el ejemplo de uso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo parte de `ytu-ce-cosmos/turkish-e5-large`, un encoder de frases de la familia E5 adaptado al turco. Sobre el se aplica un adaptador LoRA de rango 32, alpha 64 y dropout 0,05 en todas las capas lineales, entrenado con `CachedMultipleNegativesRankingLoss` (escala 20). Los negativos son los demas positivos del lote mas un fragmento aleatorio de otra decision por par. Batch de 32 pares, learning rate 2e-4 constante tras warmup, 5 epocas ejecutadas de las que se conserva la cuarta (seleccionada sobre 549 pares de desarrollo no publicados).

Los datos de entrenamiento son 4.915 pares consulta-fragmento generados por un LLM, con decisiones procedentes del dataset `geginhug/turkish-court-decisions` (licencia CC0). Las decisiones se trocean en fragmentos de como maximo 1.500 caracteres y cada decision puntua segun su mejor fragmento, con busqueda coseno exacta. El entrenamiento se completo en 263 minutos sobre una Apple M3 Max.

## Capacidades

- Generacion de embeddings de frases para similitud semantica y recuperacion (retrieval) en turco.
- Busqueda de decisiones del Yargitay a partir de una descripcion de situacion juridica.
- Soporte de instruccion en la consulta (prefijo `Instruct: ... Query:`) mientras los fragmentos de documento se codifican sin prefijo.
- Normalizacion de embeddings para similitud coseno.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento.
- No soporta vision ni audio.
- Monolingue: solo turco.

## Casos de uso

- Busqueda juridica interna: un abogado describe el caso de un cliente y el sistema devuelve los fragmentos de decisiones del Yargitay mas relevantes, usando el adaptador sobre un indice de fragmentos de 1.500 caracteres.
- Construccion de un RAG juridico: los fragmentos recuperados se pasan como contexto a un LLM generador para redactar resumenes de jurisprudencia aplicable, aprovechando la mejora en recall@100 (0,954 en el conjunto propio).
- Clasificacion y triaje de consultas entrantes en un despacho: comparar la consulta con un banco de decisiones para asignarla a la materia y al abogado correspondiente.
- Deteccion de precedentes en revisiones de contratos: dado un fragmento contractual problematico, localizar decisiones que hayan resuelto disputas similares.
- Investigacion academica en recuperacion de informacion juridica en turco: el codigo y el metodo estan publicados, lo que permite reproducir y comparar variantes.
- Enriquecimiento de bases de conocimiento internas: generar enlaces entre descripciones de casos y jurisprudencia para un sistema de recomendacion documental.
- Evaluacion comparativa de embeddings turcos: usar el adaptador como linea base ajustada frente al modelo base en tareas de similitud de frases legales.

## Benchmarks y rendimiento

| Conjunto de test | Consultas escritas por | Modelo | nDCG@10 | R@10 | R@100 |
|---|---|---|---|---|---|
| Propio CX (1.000 consultas, 47.778 decisiones) | un LLM, como las de entrenamiento | base | 0,465 | 0,642 | 0,885 |
| | | este adaptador | 0,663 | 0,817 | 0,954 |
| `newmindai/caselaw-retrieval` (1.386 consultas, 1.381 decisiones) | otros LLM (GPT-4o y Gemini), otro equipo, resumenes de palabras clave legales | base | 0,289 | 0,385 | 0,713 |
| | | este adaptador | 0,331 | 0,426 | 0,823 |

Ambas mejoras son significativas (test pareado, p <= 0,0002). La ganancia en el conjunto propio (+43%) supera a la del conjunto publico (+15%) porque el mismo LLM genero las consultas de entrenamiento y las del test propio. Con la decision completa como un unico texto, el adaptador empeora al base en el conjunto publico (nDCG@10 de 0,279 a 0,261).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el tamano del adaptador es de 0,1 GB y se suma al modelo base `turkish-e5-large`.
- GPU recomendadas: no especificadas; el autor entreno en Apple M3 Max (263 minutos).
- Cabe en GPU de consumo: previsiblemente si, dado que el adaptador es pequeno y el base es un encoder de tamano grande, pero no hay datos publicados.
- Opciones de despliegue: `sentence-transformers` con `peft` (merge del adaptador con `merge_and_unload`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 (publico) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `serkanmulayim/turkish-e5-large-yargitay-lora` | adaptador LoRA sobre base grande | 512 tokens | 0,331 | MIT | Hugging Face |
| `ytu-ce-cosmos/turkish-e5-large` (base) | no disponible | 512 tokens | 0,289 | no disponible | Hugging Face |
| Otros embeddings multilingues (p. ej. familia E5 multilingue) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables sobre el dataset `newmindai/caselaw-retrieval` en la informacion proporcionada.

## Limitaciones y advertencias

- Debe usarse sobre fragmentos de como maximo 1.500 caracteres, no sobre decisiones completas: con la decision entera rinde peor que el modelo base.
- Entrenado exclusivamente con consultas escritas por LLM; no hay validacion por parte de juristas.
- Solo cubre decisiones del Yargitay, no otra jurisprudencia turca.
- La mejora en el conjunto propio esta inflada por compartir el mismo generador de consultas que el entrenamiento.
- Monolingue: no funciona en otros idiomas sin reentrenamiento.
- Riesgo de alucinacion no aplica directamente (es un modelo de embeddings), pero la recuperacion puede devolver fragmentos irrelevantes o incompletos.
- Licencia MIT permite uso comercial, pero el modelo base puede tener condiciones propias que deben verificarse.
- Es un experimento sin validacion en produccion ni datos de latencia o throughput.

## Enlaces

- Hugging Face: https://huggingface.co/serkanmulayim/turkish-e5-large-yargitay-lora
- Modelo base: https://huggingface.co/ytu-ce-cosmos/turkish-e5-large
- Codigo, metodo y tablas: https://github.com/serkanmulayim/turkish-caselaw-retrieval-lab
- Dataset de entrenamiento: https://huggingface.co/datasets/geginhug/turkish-court-decisions
- Dataset de evaluacion publico: https://huggingface.co/datasets/newmindai/caselaw-retrieval
