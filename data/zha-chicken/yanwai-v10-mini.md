# zha-chicken/yanwai-v10-mini

## Resumen

Yanwai v10 Mini es un modelo de clasificación de texto en chino para la detección de pragmática hostil: sarcasmo, hostilidad implícita y hostilidad superficial. Lo desarrolla el usuario independiente zha-chicken y se distribuye bajo licencia Apache 2.0. El modelo parte de hfl/rbt4 y se ha destilado con una técnica de destilación entre tres profesores (TAKD) para reducir el tamaño a una variante de 4 capas y unos 57 millones de parámetros, pensada para inferencia en CPU y dispositivos de borde como relojes inteligentes infantiles.

El modelo resuelve un problema concreto: separar la ironía y la agresión encubierta (manipulación, falso apoyo con giro concesivo, cumplidos con segundas, gaslighting) del lenguaje afectuoso o de la profanación literal, sin recurrir a reglas regex. Predice de forma conjunta cuatro dimensiones desacopladas: emoción subyacente en 7 clases, sarcasmo, hostilidad implícita y hostilidad superficial, en contextos independientes, sociales, de diálogo, de ironía de Weibo y de eventos.

Su relevancia actual radica en que demuestra que un modelo de 4 capas y 57 millones de parámetros puede superar a modelos mucho mayores (incluido DeepSeek-Flash en las cuatro particiones de ToxiCloakCN) en tareas de moderación de contenido en chino, con un ONNX INT8 de 105 MB y latencias de milisegundos en CPU de 4 hilos. La model card reporta resultados en benchmarks externos sin solapamiento de entrenamiento verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de 4 capas (h=768), derivado de hfl/rbt4, con cabezas desacopladas y modulacion FiLM condicionada por contexto |
| Parametros totales | 59.063.164 (safetensors); la model card indica 57,1 M (4L, h=768) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX INT8 mixto por canal (105,18 MB); pesos safetensors en el repo |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 4 capas con dimensión oculta 768, inicializado desde hfl/rbt4 y destilado con una variante de destilación entre profesores (3-Teacher Super-TAKD con pesos 0,55/0,15/0,30). Sobre el encoder se montan cabezas desacopladas para cada dimensión pragmática: emoción subyacente de 7 clases, sarcasmo, hostilidad implícita y hostilidad superficial. La versión de características es `feature_version=11` e incorpora modulación FiLM condicionada por contexto para desambiguar casos léxicamente ambiguos (por ejemplo, cuidado sincero frente a reproche encubierto).

El entrenamiento incluye una cabeza "reply-pure" y un codificador dual de secuencia fonética mandarín (mapeos z↔zh, c↔ch, s↔sh, n↔l, f↔h, r→l, u↔v) entrenado con destilación cruzada entre vistas limpias y ofuscadas, lo que permite detectar profanación con homófonos, emojis o glifos partidos sin reglas regex. La model card afirma que los tres benchmarks externos (SCCD, ToxiCloakCN y COLD test de Tsinghua) son estrictamente zero-shot, con 0 % de solapamiento verificado mediante un script de auditoría de fuga de datos. Los búferes de búsqueda fonética van embebidos en `model.safetensors`, de modo que la inferencia no requiere dependencias externas más allá de torch y transformers.

## Capacidades

- Clasificación de emoción subyacente en 7 clases: neutral, alegría, tristeza, ira, miedo, asco y sorpresa.
- Detección de sarcasmo e ironía dependiente de contexto en respuestas, hilos sociales, ironía de internet en chino y eventos narrativos.
- Detección de hostilidad implícita: manipulación encubierta, victim blaming con giro concesivo, preguntas presuntuosas de fallo, cumplidos con segundas, agresión pasiva, gaslighting/DARVO, chantaje moral y exclusión escolar.
- Detección de hostilidad superficial: profanación explícita, abreviaturas ASCII o pinyin (cnm, nmsl, sb), insultos directos, amenazas y abuso con homófonos, emojis o glifos partidos.
- Distinción entre diminutivos afectuosos (小笨蛋, 小迷糊) e insultos reales.
- Procesamiento en cinco contextos: standalone, social, dialogue, weibo-irony y event.
- Inferencia en CPU y despliegue en navegador vía WASM (demo local sin subida de datos).
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Moderación en comunidades infantiles y juveniles: el modelo clasifica mensajes de chat en tiempo real en CPU de bajo consumo, adecuado para relojes inteligentes y aplicaciones de mensajería donde no cabe un modelo grande.
- Protección en mensajería instantánea: con latencias p50 de 2,84 a 11,30 ms en CPU de 4 hilos, puede filtrar cada mensaje entrante antes de mostrarlo, detectando hostilidad implícita que las listas de palabras no capturan.
- Detección de ciberacoso con ofuscación: el codificador fonético permite identificar insultos escritos con homófonos, pinyin o emojis, útil en plataformas donde los usuarios evaden filtros léxicos.
- Análisis de sentimiento pragmático en redes sociales: la cabeza de sarcasmo y la de emoción subyacente permiten medir la actitud real del hablante en hilos de Weibo, por encima del sentimiento literal.
- Moderación de comentarios en foros y apps de chat: el modelo separa hostilidad superficial de hostilidad implícita, lo que permite aplicar políticas graduadas (aviso, ocultación o bloqueo) según la dimensión activada.
- Investigación en pragmática computacional: al predecir cuatro dimensiones desacopladas con contextos etiquetados, sirve como línea base reproducible para estudiar ironía y agresión encubierta en chino.
- Despliegue en el navegador: la demo WASM y el ONNX INT8 permiten ejecutar la clasificación en el cliente sin enviar texto a un servidor, relevante para cumplimiento de privacidad.

## Benchmarks y rendimiento

Resultados reportados en la model card (zero-shot sobre benchmarks externos):

| Benchmark | Metrica | Yanwai v10 Mini | Referencia |
|---|---|---|---|
| SCCD social_thread | BestF1 | 0,6366 | — |
| SCCD social_thread | F1 global | 0,8517 | — |
| SCCD social_thread | Cabeza implícita | 0,7549 | Supera a v9 de 24 capas |
| SCCD (300) | Precision | 85,2 % | DeepSeek-Flash: FPR 25,3 % frente a 4,0 % del Mini (6,3× menor) |
| ToxiCloakCN (base / homo_kw / homo_full / emoji_kw) | Precision | 93,7 % / 86,1 % / 83,6 % / 89,8 % | DeepSeek-Flash: 88,5 % / 85,3 % / 79,6 % / 87,3 % |
| COLD test (Tsinghua) | FPR | 7,25 % | Mejora de −1,61 pt |
| Suite H (22 pares) | Victorias | 22/22 (0,992) | AUC de ironía 1,000, 0/22 falsos positivos de sarcasmo |
| IM 8 escenarios | Resultado | 8/8 con 0 falsos positivos | — |
| replies-v7 | Aciertos | 66/74 | — |
| Pregunta presuntuosa de fallo en contexto social | Probabilidad | 0,11 → 0,76 (verdadero) | — |

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval o GSM8K, ya que el modelo no está orientado a generación ni razonamiento general.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32 (59 M de parámetros); el ONNX INT8 ocupa 105,18 MB y cabe en memoria de CPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. En GPU, cualquier tarjeta con más de 1 GB de memoria es suficiente (RTX 4090, A100 o H100 no aportan ventaja significativa frente a CPU para este tamaño).
- Cabe en cualquier GPU de consumo e incluso en dispositivos de borde; la model card lo orienta a relojes inteligentes y CPU.
- Opciones de despliegue: transformers con `trust_remote_code=True`, ONNX Runtime (INT8), y demo WASM en navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de este tamaño.
- Latencia y throughput: p50 de 2,84 / 9,57 / 11,30 ms en CPU de 4 hilos para el ONNX INT8; la variante lite reporta 5,0–17,5 ms y la tiny 1,43–4,88 ms en el mismo entorno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SCCD social | ToxiCloakCN (base) | COLD FPR | Licencia |
|---|---|---|---|---|---|---|
| yanwai-v10-mini | 57,1 M (4L) | No disponible | 0,8517 | 93,7 % | 7,25 % | Apache 2.0 |
| yanwai-v10-lite | 119,2 M (12L) | No disponible | 0,8698 | 93,51 % | 4,63 % | Apache 2.0 |
| yanwai-v10-tiny | 14,6 M (6L) | No disponible | 0,8215 | 89,70 % | 8,15 % | Apache 2.0 |
| DeepSeek-Flash (referencia) | No disponible | No disponible | No disponible | 88,5 % | No disponible | No disponible |

La comparativa se limita a la familia yanwai-v10 y a la referencia DeepSeek-Flash citada en la model card. No se dispone de datos de otros clasificadores chinos de moderación comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta chino; no se ha evaluado su comportamiento en otros idiomas.
- La longitud máxima de contexto no está documentada, lo que dificulta planificar entradas largas en producción.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos positivos y falsos negativos en la clasificación; la model card reporta un FPR del 7,25 % en COLD test, que puede ser alto para según qué aplicaciones.
- Los resultados de benchmarks provienen de la propia model card del autor; no se han verificado de forma independiente en la información disponible.
- El modelo requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio; conviene auditar el código antes de desplegarlo en producción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base hfl/rbt4 puede tener sus propias condiciones que conviene revisar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria.
- No se documentan sesgos específicos; al entrenarse sobre datos de internet en chino, es probable que herede sesgos léxicos y culturales de esas fuentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zha-chicken/yanwai-v10-mini
- Repositorio GitHub: https://github.com/zha-chicken/yanwai
- Demo WASM en navegador: https://huggingface.co/spaces/zha-chicken/yanwai
- Modelo base: https://huggingface.co/hfl/rbt4
- Variante lite: https://huggingface.co/zha-chicken/yanwai-v10-lite
- Variante tiny: https://huggingface.co/zha-chicken/yanwai-v10-tiny
