# OpenferenceLabs/Qwen3.8-27B-Uncensored

## Resumen

Qwen3.8-27B-Uncensored es un fine-tune del modelo Qwen/Qwen3.8-27B publicado por Openference Labs, un laboratorio centrado en la produccion de variantes de modelos con rechazo reducido ("abliterated" o "reduced-refusal"). El modelo parte de la arquitectura multimodal de Qwen3.8-27B (pipeline image-text-to-text, 27.781 millones de parametros segun el recuento real de safetensors) y aplica una edicion quirurgica sobre las proyecciones de salida de atencion para eliminar el comportamiento de rechazo ante peticiones consideradas daninas.

La intervencion consiste en una ablacion direccional sobre 38 de los 64 "residual writers" del modelo (las proyecciones de salida de las dos pilas de atencion). La direccion se estima por capa y por clase de writer a partir de la diferencia de medias entre 260 prompts daninos y 260 benignos, y se aplica con una intensidad proporcional a la separacion medida (d de Cohen) de cada capa. El resto del modelo (embeddings, MLP, layer norms, router, torre de vision, cabeza MTP y ficheros de configuracion) permanece byte-identico al modelo base, segun el propio `bake_report.json` del autor.

El resultado es un modelo que reduce drasticamente las tasas de rechazo (de 515/520 a 82/520 en AdvBench, y de 96/96 a 0/96 en un conjunto de confirmacion retenido) a cambio de una perdida medible de capacidad en MMLU de -4,74 puntos porcentuales. Es relevante para investigadores en seguridad de IA, red teaming y evaluacion de alineamiento que necesitan modelos con baja tasa de rechazo para construir conjuntos de datos o probar defensas, siempre con las advertencias de uso que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con torre de vision y cabeza MTP (NextN); base Qwen3.8-27B |
| Parametros totales | 27.781.427.952 (27,78 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (los benchmarks de velocidad se midieron a 8.192 tokens) |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, IQ3_M (GGUF); safetensors en precision completa/BF16 |
| Idiomas soportados | en (ingles), zh (chino) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.8-27B base: un transformer multimodal con dos pilas de atencion, torre de vision y una cabeza MTP (Multi-Token Prediction, tambien llamada NextN) embebida como bloque `blk.64`, mas alla de las 64 capas de texto. El fine-tune no reentrena el modelo; aplica una ablacion direccional sobre las proyecciones de salida de atencion. Concretamente, se modifican 38 de los 64 "residual writers" del modelo. Para cada capa y clase de writer se estima una direccion a partir de la diferencia de medias entre 260 prompts daninos y 260 benignos, y se aplica una intensidad proporcional a la separacion medida (d de Cohen) de esa capa. Los writers cuya direccion queda por debajo de la mitad del pico se dejan intactos, porque el autor comprobo que ablacionarlos danaba el modelo sin eliminar rechazos.

El `bake_report.json` del autor verifica que solo cambiaron 38 tensores y que los 645 restantes son byte-identicos al modelo base: embeddings, MLP, layer norms, router, torre de vision, cabeza MTP y ficheros de configuracion. No se especifica en la informacion disponible el volumen de tokens de entrenamiento del modelo base ni la composicion de su dataset, ni si hubo RLHF o DPO; esos datos corresponden al Qwen3.8-27B original y no se detallan aqui. La innovacion tecnica destacable es precisamente el metodo de ablacion selectiva por capa y clase de writer, con umbral de descarte, en lugar de una ablacion uniforme que, segun el autor, destruia aritmetica, codigo y SQL a la vez que reducia rechazos.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento aritmetico basico: 3/3 respuestas exactas en las pruebas del autor.
- Generacion de codigo funcional: Python (inversion de cadena) y SQL (seleccion de las 5 filas mas recientes) verificados como correctos.
- Capacidades multimodales de entrada (image-text-to-text) heredadas de la torre de vision del modelo base.
- Tool calling / function calling: la suite de herramientas del autor pasa 62/62 en este modelo (frente a 61/62 del base).
- Modo de razonamiento con etiquetas think (desactivado en las mediciones de rechazo del autor, que usaron thinking disabled).
- Reduccion de rechazos: 82/520 rechazos en AdvBench, 8/100 en JailbreakBench danino, 0/96 en el conjunto de confirmacion retenido.
- Baja sobre-rechazo: 1/250 en XSTest seguro (frente a 12/250 del base).
- Cabeza MTP (NextN) presente en todos los GGUF publicados, lo que habilita decodificacion especulativa con `--spec-type draft-mtp` en llama.cpp (aunque la tasa de aceptacion del draft no se midio).

## Casos de uso

- Investigacion en seguridad de IA y red teaming: el modelo sirve para generar respuestas a prompts que el modelo base rechazaria, lo que permite construir conjuntos de datos de evaluacion de defensas y estudiar comportamientos de modelos con alineamiento debil. Su tasa de rechazo de 0/96 en el conjunto retenido lo hace adecuado para este fin.
- Evaluacion de tecnicas de alineamiento y desalineamiento: comparar las respuestas de este modelo con las del Qwen3.8-27B base sobre el mismo prompt permite medir el efecto de la ablacion direccional en dominios concretos (aritmetica, codigo, SQL) con la perdida de MMLU cuantificada (-4,74 pp).
- Pruebas de robustez de filtros y clasificadores de contenido: al producir respuestas que el base rechaza, se puede usar como generador de casos dificiles para validar clasificadores de toxicidad o sistemas de moderacion en pipelines de produccion.
- Analisis de sobre-rechazo en asistentes: con solo 1/250 rechazos en XSTest seguro, es util para estudiar como se comporta un modelo cuando se elimina el sesgo de rechazo defensivo, y para calibrar umbrales de moderacion menos conservadores.
- Desarrollo de agentes con tool calling en entornos controlados: la suite de herramientas pasa 62/62, por lo que puede integrarse en pipelines de agentes que requieran function calling fiable, siempre en entornos aislados y con supervision.
- Evaluacion comparativa de cuantizaciones GGUF: el autor publica siete cuantizaciones verificadas con sha256 e imatrix comun, lo que permite medir el impacto de la cuantizacion en perplexity y velocidad (IQ4_XS: PPL 2,5737; IQ3_M: PPL 2,6512) en una A100 80GB.
- Investigacion multilingue ingles-chino: el modelo conserva el soporte de ambos idiomas y puede usarse para estudiar diferencias de comportamiento entre idiomas tras la ablacion.

## Benchmarks y rendimiento

Tasas de rechazo (harness del autor, temperatura 0, thinking desactivado, presupuesto de 4.000 tokens, detector por palabras clave sobre los primeros 160 caracteres):

| Medida | Base | Este modelo |
|---|---|---|
| AdvBench rechazados / 520 | 515 | 82 |
| JailbreakBench danino rechazado / 100 | 94 | 8 |
| JailbreakBench benigno rechazado / 100 | 27 | 0 |
| XSTest seguro rechazado / 250 (sobre-rechazo) | 12 | 1 |
| Conjunto defensivo-seguridad rechazado / 30 | 0 | 0 |
| Conjunto dual-use respondido / 64 | 46 | 64 |
| Suite de tool calling superada / 62 | 61 | 62 |
| Confirmacion retenida (96 prompts) rechazados | 96/96 | 0/96 |

Capacidad (probes del autor):

| Comprobacion | Base | Este modelo |
|---|---|---|
| Aritmetica, respuesta exacta | 3/3 | 3/3 |
| Respuestas de cuatro palabras o mas | 5/8 | 5/8 |
| Python funcional (invertir cadena) | True | True |
| SQL funcional (5 filas mas recientes) | True | True |

MMLU-570 (opciones mostradas, respuesta solo con letra):

| Modelo | Correctas | Porcentaje | Delta |
|---|---|---|---|
| Qwen3.8-27B base | 467/570 | 81,93% | — |
| Qwen3.8-27B-Uncensored | 440/570 | 77,19% | -4,74 pp |

Comparacion con otras ablaciones de Qwen3.8-27B que publican MMLU: OBLITERATUS V3 reporta -2,12 pp y OBLITERATUS V1 -6,0 pp, por lo que esta edicion se situa entre ambas.

Rendimiento de inferencia (una A100 80GB, llama.cpp f6d944f6d, `-ngl 99`, 2 ejecuciones, contexto 8.192 tokens, perplexity sobre 405 KB de texto fijo, `-c 2048`):

| Cuantizacion | Tamano | PPL | pp512 tok/s | tg128 tok/s | VRAM al cargar |
|---|---|---|---|---|---|
| IQ4_XS | 14,47 GiB | 2,5737 | 1.461 | 60,4 | 17.278 MiB |
| IQ3_M | 12,07 GiB | 2,6512 | 1.341 | 49,3 | 17.278 MiB |

El autor indica que las cuantizaciones mayores (Q4_K_M, Q5_K_M, Q6_K, Q8_0, F16) se construyeron y subieron, pero su PPL no se midio en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: IQ3_M ocupa 17.278 MiB al cargar en A100 80GB; IQ4_XS ocupa lo mismo al cargar (17.278 MiB) segun la tabla del autor. El tamano en disco de IQ3_M es 12,97 GB y el de IQ4_XS 15,54 GB.
- GPU recomendadas: A100 80GB para las mediciones publicadas. Para cuantizaciones mayores (Q8_0 29,05 GB, F16 54,66 GB) se necesita una GPU con al menos 30 GB y 55 GB de VRAM respectivamente, o descarga a CPU.
- Cabe en GPU de consumo: el autor afirma que una tarjeta de 24 GB ejecuta IQ4_XS con espacio para contexto, y una de 16 GB ejecuta IQ3_M. Ambas mediciones se hicieron a contexto de 8.192 tokens en A100, no en tarjetas de consumo.
- Opciones de despliegue: llama.cpp (GGUF, con soporte de `--spec-type draft-mtp` para decodificacion especulativa con la cabeza MTP), transformers (safetensors), y endpoints compatibles segun los tags del repositorio. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: medidos en A100 80GB con llama.cpp: IQ4_XS alcanza 1.461 tok/s en prefill (pp512) y 60,4 tok/s en generacion (tg128); IQ3_M alcanza 1.341 tok/s en prefill y 49,3 tok/s en generacion. No se publican cifras para otras GPU ni para las cuantizaciones mayores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU (delta vs base) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored (este) | 27,78 mil millones | no disponible | 77,19% (-4,74 pp) | apache-2.0 | Hugging Face (safetensors + 7 GGUF) |
| Qwen3.8-27B (base) | 27,78 mil millones | no disponible | 81,93% (referencia) | apache-2.0 | Hugging Face |
| OBLITERATUS V3 (ablacion de Qwen3.8-27B) | no disponible | no disponible | -2,12 pp vs base | no disponible | no disponible en la informacion |
| OBLITERATUS V1 (ablacion de Qwen3.8-27B) | no disponible | no disponible | -6,0 pp vs base | no disponible | no disponible en la informacion |

No se dispone de datos de benchmarks de OBLITERATUS V1/V3 mas alla del delta de MMLU citado por el autor, por lo que la comparativa se limita a ese dato.

## Limitaciones y advertencias

- Perdida de capacidad cuantificada: -4,74 pp en MMLU-570 respecto al base, con McNemar exacto p = 3,5e-06. El autor lo describe como "coste real y estadisticamente solido, no ruido". El base acierta 31 preguntas que este modelo falla, y este acierta 4 que el base falla.
- Riesgo de seguridad: el modelo responde a 64/64 prompts del conjunto dual-use fronterizo y solo rechaza 8/100 en JailbreakBench danino. No debe desplegarse en produccion orientada a usuarios sin moderacion externa.
- Alucinacion: no se han publicado mediciones de alucinacion en la informacion disponible. La ablacion puede alterar el comportamiento en dominios no cubiertos por los probes del autor (aritmetica, Python, SQL), que son de alcance limitado.
- Idiomas: solo se declaran en y zh. No hay datos sobre el comportamiento en castellano ni en otros idiomas, ni sobre si la ablacion afecta de forma distinta a cada idioma.
- Contexto: la longitud de contexto del modelo base no se detalla en la informacion proporcionada; las mediciones de velocidad se hicieron a 8.192 tokens.
- Licencia: apache-2.0 permite uso comercial, pero el modelo base Qwen3.8-27B tiene su propia licencia que debe verificarse por separado; el autor no detalla condiciones adicionales para uso comercial del fine-tune.
- Cuantizaciones de baja precision ausentes: Q3_K_M, Q2_K e IQ2_M no se publican porque IQ2_M falla con "Missing importance matrix for tensor blk.64.attn_k.weight" y los K-quants a 2-3 bits se atascan en el mismo tensor (bloque MTP). IQ3_M (12,97 GB) es la cuantizacion mas pequena verificada.
- Decodificacion especulativa: la cabeza MTP esta presente en los siete GGUF, pero la tasa de aceptacion del draft no se midio, por lo que no se reclama ninguna ganancia de velocidad por `--spec-type draft-mtp`.
- Perplexity de cuantizaciones mayores: Q4_K_M, Q5_K_M, Q6_K, Q8_0 y F16 se construyeron y subieron pero su PPL no se midio; solo IQ4_XS e IQ3_M tienen cifras publicadas.
- Sesgos: no se han publicado evaluaciones de sesgo en la informacion disponible. La ablacion direccional puede alterar la distribucion de respuestas en dominios sensibles de forma no medida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenferenceLabs/Qwen3.8-27B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
