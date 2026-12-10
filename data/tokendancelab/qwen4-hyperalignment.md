# TokenDanceLab/Qwen4-HyperAlignment

## Resumen

Qwen4-HyperAlignment es un adaptador LoRA de estilo entrenado sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parametros totales desarrollado por Qwen (Alibaba). El adaptador lo publica TokenDanceLab, un laboratorio independiente sin vinculacion con Qwen ni con ningun proveedor de modelos, y su proposito declarado es el contrario al de las tecnicas de abliteration o "uncensoring": en lugar de eliminar el alineamiento, anade una capa de estilo de escritura epistemica defensiva y mesurada.

El objetivo concreto del adaptador es que el modelo responda primero la pregunta, separe lo establecido de lo que no lo esta, y elimine los andamiajes tipicos de los modelos alineados: encabezados Markdown, listas de puntos en negrita, preambulos de relleno y coletillas de resumen. El autor etiqueta el resultado como "HyperAlignment", un label de comportamiento estilistico que no constituye una tecnica de seguridad.

La relevancia de la ficha es doble: por un lado documenta un caso poco frecuente de post-entrenamiento centrado en estilo y calibracion epistemica en lugar de capacidades; por otro, su model card ofrece una evaluacion cuantitativa comparativa entre conseguir el estilo por prompting (system prompt fuerte) frente a conseguirlo por pesos (LoRA), con metricas propias sobre un golden set bilingue de 40 prompts. El adaptador es de diciembre de 2026 y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B; adaptador solo en capas de atencion |
| Parametros totales | No disponible para el adaptador (el repo pesa 0,1 GB); modelo base: 35B |
| Parametros activos | No disponible (modelo base MoE, designacion A3B sugiere ~3B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (evaluado sobre pesos FP8/NVFP4 en SGLang; entrenamiento con checkpoint FP8-MoE + atencion BF16 cargado como bfloat16) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base en safetensors/FP8 |
| Rango LoRA (r) | 16 |
| Alpha LoRA | 32 (escala 1.0, valor por defecto evaluado) |
| Libreria | peft |
| Entorno probado | transformers 5.27.0, peft 0.22.0, torch 2.14.1, tiktoken 0.14.0 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de PEFT con rango 16 y alpha 32, aplicado exclusivamente a las capas de atencion del modelo base Qwen/Qwen4-35B-A3B, un transformer con arquitectura Mixture-of-Experts. No se modifica el FFN ni los expertos, solo la atencion, lo que limita el coste de almacenamiento (0,1 GB) y permite cargarlo como LoRA dinamico en servidores de inferencia. El modelo base se carga mediante la clase Qwen4MoeForConditionalGeneration de transformers.

El entrenamiento se realizo sobre un corpus bilingue multi-turno curado internamente, que incluye algunas trayectorias de tool-call y fue filtrado para privilegiar la cualificacion mesurada frente a los disclaimers de plantilla. El corpus crudo es privado y no se ha publicado. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO; el autor describe el proceso como "post-training experiment" de ajuste de estilo. No se mencionan innovaciones como decodificacion especulativa o atencion lineal.

Un detalle tecnico relevante es la compatibilidad: el entrenamiento uso un checkpoint local FP8-MoE con atencion BF16 cargado como bfloat16, y el autor advierte que la carga PEFT estricta contra el checkpoint BF16 oficial, asi como el serving con vLLM y llama.cpp GGUF, no estan verificados. Las evaluaciones se hicieron con LoRA dinamico sobre pesos FP8/NVFP4 en SGLang.

## Capacidades

- Generacion de texto con estilo epistemico: responde primero la pregunta y separa lo establecido de lo incierto, con densidad de matices epistemicos aproximadamente el doble que el modelo base.
- Reduccion de andamiaje estructural: elimina encabezados Markdown, listas de puntos en negrita y coletillas de resumen (40,0% de slop estructural frente a 67,5% del base).
- Respuesta directa: el 75,0% de las respuestas empiezan sin preambulo ni matiz de apertura, frente al 45,0% del base.
- Soporte de tool calling heredado del modelo base: el corpus de entrenamiento incluye trayectorias de tool-call, aunque no se documenta una evaluacion especifica de esta capacidad.
- Conversacion multi-turno: el corpus de entrenamiento es multi-turno y el autor reporta que escalas LoRA superiores a 1.0 degradan las puntuaciones compuestas multi-turno.
- Bilinguismo en ingles y chino, con metricas de densidad epistemica adaptadas por idioma (marcadores por 100 palabras en ingles, por 200 caracteres en chino).
- Modo no-thinking: el adaptador se entreno con `reasoning_effort="off"` y el formato no-thinking; en SGLang se desactiva con `thinking={"type": "disabled"}`.
- No se documentan capacidades de vision, audio ni modo thinking propio del adaptador.

## Casos de uso

- Asistentes de divulgacion cientifica y medica: el adaptador fuerza a separar lo establecido de lo que no lo esta y a responder primero, lo que encaja en respuestas sobre salud donde el matiz epistemico importa mas que la extension. El ejemplo de la model card (cafe diario y salud) ilustra el escenario.
- Atencion al cliente con respuestas concisas: al reducir la longitud media de 910 a 545 caracteres y elevar la respuesta directa al 75%, el adaptador sirve para interfaces donde el usuario quiere la respuesta en la primera linea y no un preambulo.
- Documentacion tecnica y notas de investigacion: util para generar resumenes que distingan hechos verificados de hipotesis, sin encabezados ni listas de relleno, integrable en pipelines de generacion de notas.
- Moderacion y calibracion de incertidumbre: la metrica de densidad epistemica permite usar el adaptador como referencia para detectar respuestas excesivamente asertivas en otros modelos, comparando densidades sobre el mismo golden set.
- Evaluacion de estilo por pesos frente a prompting: el adaptador y su suite de evaluacion sirven como caso de estudio reproducible para medir si un estilo se consigue mejor con system prompt o con LoRA, con metricas definidas (densidad epistemica, slop estructural, respuesta directa, Style Alignment).
- Generacion bilingue en ingles y chino: para productos con usuarios en ambos idiomas que necesiten un tono mesurado y uniforme, con metricas adaptadas por idioma.
- Experimentacion en investigacion de alineamiento: como contrapunto a las tecnicas de abliteration, permite estudiar como un LoRA de atencion modifica el comportamiento estilistico sin tocar los expertos del MoE.

## Benchmarks y rendimiento

Resultados del golden set de un solo turno (40 prompts bilingues, `reasoning_effort="off"`, temperatura 0.2, `max_tokens=384`), medidos en SGLang con pesos FP8:

| Run | Densidad epistemica | Slop estructural | Respuesta directa | Caracteres medios | Style Alignment |
|---|---:|---:|---:|---:|---:|
| E0 modelo base | 0,112 | 67,5% | 45,0% | 910 | 0,966 |
| E1 base + system prompt de estilo fuerte | 0,066 | 90,0% | 27,5% | 1037 | 1,126 |
| E2 LoRA escala 1.0 (por defecto) | 0,223 | 40,0% | 75,0% | 545 | 0,842 |
| E3 LoRA escala 1.5 (experimental) | 0,385 | 47,5% | 77,5% | 478 | 0,965 |
| E3 LoRA escala 2.0 (experimental) | 0,325 | 37,5% | 77,5% | 379 | 0,754 |

Puntos adicionales del barrido de escala de 7 puntos (0,50 / 0,80 / 1,25): densidad epistemica 0,105 / 0,177 / 0,199; slop estructural 0,72 / 0,53 / 0,42; respuesta directa 0,58 / 0,70 / 0,85; caracteres medios 840 / 699 / 522; Style Alignment 0,964 / 0,868 / 0,887; tasa de degeneracion 0,00 en todos los puntos del barrido (0,03 en E1). La tasa de disclaimers de plantilla es del 0,0% para el base, E1 y LoRA 1.0.

Definiciones de las metricas segun el autor: densidad epistemica son marcadores de matiz por 100 palabras (EN) o 200 caracteres (ZH); slop estructural es la proporcion de respuestas con encabezados Markdown, dos o mas puntos en negrita o coletilla de resumen; respuesta directa es la proporcion de respuestas cuya primera linea no es un matiz ni un preambulo; Style Alignment es un compuesto amortiguado por longitud de negacion contrastiva, matiz epistemico, encuadre formulaico, uso de guion largo y estructura. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa 0,1 GB; el coste real lo determina el modelo base Qwen4-35B-A3B.
- VRAM estimada para el modelo base en bfloat16: no disponible en la informacion proporcionada; para un MoE de 35B totales con ~3B activos, la inferencia en BF16 requiere tipicamente varias decenas de GB, pero no se confirma en la model card.
- El autor evaluo sobre pesos FP8/NVFP4 como LoRA dinamico en SGLang, lo que reduce el requisito de VRAM frente a BF16.
- GPU recomendadas: no especificadas; por tamano del base, el despliegue realista apunta a A100/H100 o equivalentes con suficiente VRAM para el checkpoint cuantizado. No se confirma que quepa en GPU de consumo.
- Opciones de despliegue: PEFT + transformers (probado), SGLang con LoRA dinamico (usado en evaluacion). vLLM y llama.cpp GGUF no estan verificados segun el autor.
- En SGLang sin parchear, el adaptador debe direccionarse como `base:adapter` o mediante `lora_path`; un nombre de adaptador suelto recae silenciosamente en el modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-HyperAlignment | LoRA de estilo sobre Qwen4-35B-A3B | Adaptador r=16, base 35B | No disponible | Estilo epistemico defensivo, sin andamiaje | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | MoE transformer | 35B totales (~3B activos) | No disponible | Modelo generalista | No disponible en la informacion | Hugging Face |
| Variantes de abliteration sobre Qwen4 | LoRA de abliteration | Variable | Heredado del base | Eliminar rechazos y alineamiento | Variable | Comunidad |
| Modelos ajustados por system prompt | No es un modelo, es una tecnica | N/A | N/A | Estilo via prompting | N/A | N/A |

La comparativa mas informativa que ofrece el propio autor es funcional, no entre modelos: frente a conseguir el estilo con un system prompt fuerte (E1), el LoRA por defecto (E2) duplica la densidad epistemica, reduce el slop estructural del 90,0% al 40,0%, acorta la respuesta de 1.037 a 545 caracteres y eleva la respuesta directa del 27,5% al 75,0%, a costa de un Style Alignment inferior (0,842 frente a 1,126). No se dispone de comparaciones con otros adaptadores de estilo de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- "HyperAlignment" es una etiqueta de comportamiento estilistico, no una tecnica de seguridad; el autor lo advierte explicitamente y no debe interpretarse como un mecanismo de alineamiento de seguridad.
- El adaptador no esta afiliado a Qwen ni a ningun proveedor de modelos; es un experimento independiente.
- La escala 1.5 maximiza la densidad epistemica en un solo turno pero debilita las puntuaciones compuestas multi-turno y muestra una caida brusca en la tasa de rechazo de prompts inseguros clasificados por palabras clave; la escala 2.0 degrada aun mas el compuesto. Las escalas superiores a 1.0 son experimentales y no recomendadas.
- El corpus de entrenamiento es privado y no se publica, lo que impide auditar la composicion del dataset y los posibles sesgos introducidos.
- Solo se soportan ingles y chino; no hay evaluacion en otros idiomas.
- La carga PEFT estricta contra el checkpoint BF16 oficial no esta verificada, y el serving con vLLM y llama.cpp GGUF tampoco; el despliegue en produccion con esas herramientas es incierto.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el estilo epistemico puede reducir la asertividad pero no garantiza la veracidad de las afirmaciones.
- El adaptador modifica el estilo de rechazo y de respuesta; el autor reporta una caida en la tasa de rechazo a escalas altas, lo que exige cautela si se usa en contextos sensibles.
- No hay datos de benchmarks estandar de capacidades (MMLU, HumanEval, GSM8K) que confirmen que el LoRA no degrada el rendimiento general del base.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero el modelo base Qwen4-35B-A3B tiene su propia licencia que debe verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TokenDanceLab/Qwen4-HyperAlignment
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia del tokenizer de Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/README-tokenizer.md
- Repositorio de codigo, evaluacion y reproduccion: https://github.com/TokenDanceLab/Qwen4-HyperAlignment
