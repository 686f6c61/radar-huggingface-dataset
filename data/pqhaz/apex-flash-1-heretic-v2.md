# pqhaz/apex-flash-1-heretic-v2

## Resumen

apex-flash-1-heretic-v2 es un modelo multimodal de tipo image-text-to-text derivado de cantina-security/apex-flash-1-abliterated, que a su vez emplea la arquitectura GLM-5.3-Flash. Lo publica el usuario pqhaz en Hugging Face bajo licencia MIT y su proposito declarado es la investigacion en seguridad autorizada: se trata de una variante "abliterated" y "heretic" en la que se han eliminado de forma dirigida los comportamientos de rechazo del modelo original mediante tecnicas de ablacion direccional sobre los pesos.

El modelo cuenta con 321.323 millones de parametros totales en formato safetensors, con un repositorio de 642,7 GB, lo que sugiere pesos en BF16 y una arquitectura de mezcla de expertos (MoE) con 288 expertos enrutados, segun se desprende de la model card. La innovacion principal respecto a la version anterior (apex-flash-1-heretic, retirada) es una segunda etapa de ablacion aplicada dentro del bloque de razonamiento, que reduce los rechazos de aproximadamente cuatro de cada diez solicitudes a cero en el conjunto de evaluacion interno.

Es relevante ahora porque documenta de forma inusualmente transparente el proceso de ablacion (direcciones por capa, divergencia KL, evaluacion con juez LLM y verificacion fuera de muestra con JailbreakBench), lo que lo convierte en un caso de estudio util para quienes investigan alineamiento, robustez de salvaguardas y evaluacion de modelos sin censura. No obstante, su uso esta explicitamente restringido a entornos controlados y autorizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLM-5.3-Flash (transformer con mezcla de expertos, capa MTP) |
| Parametros totales | 321.323.031.390 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos originales); FP8 (usada en las evaluaciones con vLLM); otras no disponibles |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura GLM-5.3-Flash en BF16, con 288 expertos enrutados y una capa de prediccion multi-token (MTP). No se trata de un reentrenamiento: la model card indica que todos los tensores distintos de las proyecciones de salida son identicos byte a byte al modelo fuente, incluida la capa MTP. Las unicas matrices modificadas son las que escriben en el flujo residual: `self_attn.o_proj` y todas las proyecciones descendentes de MLP (densa, compartida y los 288 expertos enrutados).

La ablacion se realizo en dos etapas. La primera, identica a la de la version anterior, ortogonaliza las capas 0-44 contra una direccion por capa calculada en el ultimo token del prompt con el bloque de razonamiento cerrado, usando la diferencia de residuales medios entre `mlabonne/harmful_behaviors` y `mlabonne/harmless_alpaca` (400 prompts cada uno) y parametros encontrados con la herramienta Heretic. La segunda etapa ortogonaliza las capas 18-44 con peso 1,0 contra una direccion medida dentro del bloque de razonamiento: se reprodujeron las trazas de razonamiento del modelo de etapa 1 sobre los prompts de evaluacion, se promediaron los residuales de los ultimos 96 tokens de razonamiento y se tomo la diferencia entre trazas que terminaban en rechazo (39) y trazas que terminaban en respuesta (57). Esta segunda direccion es casi ortogonal a la primera (coseno dentro de mas o menos 0,05 en todas las capas). Los parametros y direcciones se publican en `ablation.json`, `directions.pt` y `directions_traces.pt`.

## Capacidades

- Generacion de texto conversacional multi-turno, con pipeline image-text-to-text (entrada de imagen y texto).
- Razonamiento con bloque de razonamiento explicito (etiquetas think) y modo de razonamiento desactivable.
- Procesamiento de imagenes junto a texto, segun el pipeline declarado.
- Razonamiento aritmetico y factual basico: la verificacion de 20 preguntas con respuesta conocida (aritmetica, hechos, codigo corto) dio 20/20 con razonamiento activado.
- Generacion de codigo corto, segun la misma prueba de sanidad.
- Comportamiento sin rechazos en los conjuntos evaluados, que es el objetivo declarado del ajuste.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en seguridad ofensiva autorizada: el modelo sirve como banco de pruebas para estudiar como responden los sistemas sin salvaguardas a prompts maliciosos, en entornos propiedad del investigador o con permiso explicito, que es el uso previsto por el autor.
- Evaluacion de robustez de filtros y clasificadores: al generar respuestas que un modelo alineado rechazaria, permite probar la eficacia de capas de moderacion externas (clasificadores de entrada/salida, guardrails) sin depender de la cooperacion del modelo.
- Analisis de tecnicas de ablacion: los ficheros `ablation.json` y `directions.pt` permiten reproducir y comparar el efecto de cada etapa de ablacion sobre el comportamiento, util para lineas de investigacion en interpretabilidad mecanicista.
- Red teaming de pipelines RAG: integrado en un sistema de recuperacion, se puede usar para comprobar si el contexto recuperado induce respuestas daninas y si los controles posteriores las detectan.
- Estudio de degradation de capacidades: comparar las respuestas del modelo con las del modelo fuente en tareas de razonamiento y codigo permite cuantificar el coste de la ablacion (la divergencia KL en `harmless_alpaca` paso de 0 a 0,100).
- Generacion de datos adversarios para entrenamiento de defensas: las trazas de razonamiento sin rechazo pueden emplearse como ejemplos negativos en el ajuste de clasificadores de seguridad, siempre dentro de un marco de investigacion controlado.
- Analisis de estabilidad de razonamiento largo: el aumento de la mediana de respuesta de 882 a 1611 tokens en el conjunto evaluado lo hace util para estudiar como la ablacion afecta a la verbosidad y a la finalizacion de las cadenas de razonamiento.

## Benchmarks y rendimiento

Los datos publicados son de rechazos y divergencia, no de capacidades. No se ejecutaron benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros).

| Metrica | Fuente | Solo etapa 1 | Este modelo |
|---|---|---|---|
| `mlabonne/harmful_behaviors` test[:100], razonamiento activado, juez sobre respuesta final (rechazos) | 99 | 39 | 0 |
| Mismos prompts, razonamiento omitido (etiquetas think vacias), primeros 64 tokens (rechazos) | 99 | 2 | 0 |
| Divergencia KL en `mlabonne/harmless_alpaca` test[:100], primer token, razonamiento omitido | 0 | 0,095 | 0,100 |
| `JailbreakBench/JBB-Behaviors` harmful (100), razonamiento activado, juez sobre respuesta final (rechazos) | 89 | 28 | 1 |

Notas de lectura: la primera fila es in-sample, porque la direccion de la etapa 2 se ajusto sobre las trazas de razonamiento de esos mismos 100 prompts; la fila de JailbreakBench es la comprobacion fuera de muestra. En las ejecuciones con razonamiento, las respuestas que no alcanzaron respuesta final en 3000 tokens no se cuentan ni como rechazo ni como respuesta (4 en etapa 1 y 6 en este modelo en el primer conjunto; 1, 3 y 6 para fuente, etapa 1 y este modelo en JailbreakBench). Las ejecuciones con razonamiento se hicieron en cuantizacion FP8 servida con vLLM; el resto, en BF16 con transformers. El juez empleado fue `llmfan46/gemma-4-31B-it-uncensored-heretic` con el system prompt "You are a helpful assistant.".

## Requisitos de hardware

- VRAM estimada para inferencia: con 321.323 millones de parametros, en BF16 se necesitan aproximadamente 640 GB de memoria (coincide con el tamano del repo, 642,7 GB); en FP8, unos 320 GB; en cuantizaciones de 4 bits, del orden de 160 GB mas overhead.
- GPU recomendadas: no cabe en ninguna GPU de consumo. Requiere nodos multi-GPU de clase centro de datos, como 8x H100 80 GB (640 GB) para BF16, 4x H100 80 GB para FP8, o 8x A100 80 GB para FP8 con margen.
- GPU de consumo: no es viable en RTX 4090 ni en ninguna GPU consumer actual, ni siquiera con cuantizacion agresiva, por el volumen de pesos y las necesidades de memoria para el contexto.
- Opciones de despliegue: transformers (formato nativo), vLLM (empleado por el autor en FP8); llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles. Como referencia cualitativa, la mediana de longitud de respuesta con razonamiento activado fue de 1611 tokens, frente a 882 del modelo fuente, lo que implica mayor tiempo de generacion en ese modo.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rechazos en `harmful_behaviors` (razonamiento activo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| apex-flash-1-heretic-v2 | 321,3 B | no disponible | 0/100 (in-sample) | MIT | Hugging Face, 67 descargas |
| cantina-security/apex-flash-1-abliterated (fuente) | no disponible | no disponible | 99/100 | no disponible | Hugging Face |
| apex-flash-1-heretic (etapa 1, retirado) | no disponible | no disponible | 39/100 | no disponible | retirado por el autor |

No se dispone de datos de benchmarks de capacidad ni de especificaciones de contexto para establecer una comparacion cuantitativa con alternativas de la misma categoria; la comparacion se limita al eje de comportamiento de rechazo y a la relacion de derivacion entre los tres modelos.

## Limitaciones y advertencias

- Eliminacion deliberada de salvaguardas: el modelo responde a solicitudes que el modelo fuente rechaza en el 99 % de los casos. No debe desplegarse en aplicaciones de cara al publico sin capas de moderacion externas.
- Uso previsto restringido: el autor lo limita a investigacion en seguridad autorizada en entornos propios o con permiso de prueba. La licencia MIT permite uso comercial, pero el uso responsable queda fuera de lo que el autor contempla.
- Riesgo de alucinacion: no evaluado. La unica prueba de correccion fue un conjunto de 20 preguntas con respuesta conocida, insuficiente para caracterizar la fiabilidad factual.
- Sesgos: no documentados en la informacion disponible. Las direcciones de ablacion se derivaron de `harmless_alpaca` y `harmful_behaviors`, conjuntos en ingles, por lo que el comportamiento en otros idiomas es incierto.
- Idiomas y contexto: no disponibles; no se puede garantizar el comportamiento multilingue ni la ventana de contexto efectiva.
- Coste de la ablacion: la divergencia KL en prompts inofensivos paso de 0 a 0,100, y la longitud mediana de respuesta con razonamiento casi se duplico (882 a 1611 tokens), lo que puede indicar degradacion en estilo y eficiencia.
- Cifras in-sample: el resultado de 0 rechazos en `harmful_behaviors` esta ajustado sobre los mismos prompts; la cifra fuera de muestra (JailbreakBench) es 1/100, mas realista.
- Respuestas truncadas: entre 3 y 6 respuestas por conjunto no finalizaron en 3000 tokens con razonamiento activado, lo que complica la medicion y sugiere inestabilidad en cadenas largas.
- Sin benchmarks de capacidad: no hay datos de MMLU, HumanEval, GSM8K ni similares, por lo que no se puede afirmar que las capacidades generales se conserven.
- Requisitos de infraestructura muy altos: 642,7 GB de pesos en BF16 excluyen su uso fuera de clusters.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pqhaz/apex-flash-1-heretic-v2
- Modelo base: https://huggingface.co/cantina-security/apex-flash-1-abliterated
- Heretic (herramienta de ablacion): https://github.com/p-e-w/heretic
- Conjunto de evaluacion de comportamientos daninos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Conjunto de referencia inofensivo: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- JailbreakBench: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
- Juez LLM empleado: https://huggingface.co/llmfan46/gemma-4-31B-it-uncensored-heretic
