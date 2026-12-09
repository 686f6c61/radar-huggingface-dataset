# zyang94/tacet-2b-decision

## Resumen

tacet-2b-decision es un modelo de decisión de 2B parámetros desarrollado por el usuario zyang94, construido sobre el modelo base Qwen/Qwen3.5-2B. Su planteamiento es poco habitual: en lugar de generar texto, recibe un estado (un ticket, un correo, una factura, documentos de recuperación o una posición de juego) junto con un conjunto de preguntas tipadas (choice, noul, score) y devuelve, en un único pase forward, una distribución de probabilidad calibrada sobre los candidatos de cada pregunta. El autor lo describe como un modelo "System One", en contraposición a los modelos generativos "System Two".

La relevancia del modelo reside en su naturaleza no autorregresiva y determinista: no hay texto que parsear ni nada que pueda alucinarse, ya que la salida es directamente una distribución sobre letras que representan candidatos. El espacio de respuestas se define en tiempo de petición, de modo que cambiar el esquema de candidatos no requiere reentrenar. Incorpora además una señal de abstención para los casos en que ningún candidato satisface el requisito o la información es insuficiente.

El modelo tiene 1.881.825.088 parámetros reales según safetensors, un repositorio de 5.0 GB y licencia Apache 2.0. Está etiquetado para clasificación de texto, enrutamiento, scoring y guardrails, y es compatible con endpoints. Su adopción es todavía muy incipiente: 97 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-2B, con lectura no autorregresiva sobre logits de letras |
| Parámetros totales | 1.881.825.088 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 65.536 tokens en el ejemplo de llama.cpp (`-c 65536`); contexto nativo del modelo base no disponible |
| Tipos de cuantización | GGUF (se menciona Q4_K_M verificado con paridad); safetensors en precisión original |
| Idiomas soportados | No disponible (el README es bilingüe chino/inglés, pero no se declaran idiomas soportados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se adapta para una tarea de decisión con salida restringida al canal de letras. La inferencia consiste en un único pase forward: se construye un prompt con el layout `block_instr` (estado, preguntas, criterios, opciones y la marca final `Answer:`), se envuelve en la plantilla de chat del modelo base como un único mensaje de usuario y se leen los logits de la primera posición generada. La respuesta se obtiene aplicando softmax únicamente sobre las K letras candidatas de cada pregunta, tomando para cada letra el máximo entre la variante sin espacio y con espacio inicial. No se muestrea: el autor indica explícitamente que la temperatura carece de sentido en este flujo.

El modelo puede responder varias preguntas en una sola petición, cada una con su propio bloque `[OPTIONS]`, y todas se resuelven en el mismo pase forward. Las preguntas son de tipo choice (elegir entre candidatos), noul (abstención) y score (puntuación). La calibración de probabilidades por candidato se realiza con temperature calibration, según la model card. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; el autor remite a `TRAINING_GUIDE.md` para detalles de protocolo y errores comunes.

## Capacidades

- Decisión con salida en distribución de probabilidad sobre candidatos, sin generación de texto.
- Respuesta a múltiples preguntas tipadas en un solo pase forward.
- Preguntas de tipo choice, noul (abstención por información insuficiente) y score.
- Probabilidades calibradas por candidato mediante temperature calibration.
- Señal explícita de abstención cuando ningún candidato cumple el requisito.
- Definición del espacio de respuestas en tiempo de petición, sin reentrenamiento al cambiar el esquema.
- Casos de uso orientados a enrutamiento, scoring y guardrails.
- Lectura determinista de logits compatible con transformers y con llama.cpp (GGUF).
- Soporte de plantilla de chat del modelo base aplicada en cliente.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el texto de un ticket y una pregunta choice con departamentos candidatos (facturación, técnico, otros), el modelo devuelve la distribución de probabilidad por departamento en un solo pase, lo que permite umbralizar y derivar automáticamente con una señal de confianza explícita.
- Triaje de correo entrante: clasificar mensajes por prioridad o categoría usando preguntas choice con criterios definidos en la petición, aprovechando que el esquema se puede cambiar sin reentrenar.
- Guardrails de contenido en pipelines de producción: usar preguntas de tipo score o choice para evaluar si una salida cumple políticas, con la ventaja de que la respuesta es una probabilidad calibrada y no texto parseable.
- Scoring de documentos recuperados en RAG: puntuar la relevancia de cada documento recuperado frente a una consulta mediante preguntas score, en una única pasada que evalúa varios candidatos a la vez.
- Clasificación de facturas y documentos administrativos: decidir el tipo de documento o el campo aplicable con preguntas choice sobre un conjunto de etiquetas definido en la petición.
- Abstención controlada en atención automatizada: cuando la información es insuficiente, la señal noul permite derivar a un humano en lugar de forzar una respuesta, lo que reduce errores en flujos críticos.
- Evaluación de posiciones de juego: el autor menciona posiciones de juego como tipo de estado, útil para decidir entre movimientos candidatos con una distribución de probabilidad.
- Despliegue en local con llama.cpp: servir el modelo GGUF Q4_K_M con contexto de 65.536 tokens y leer las probabilidades del primer token, adecuado para entornos con requisitos de privacidad y latencia baja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es la verificación de paridad GGUF frente al modelo original: 4 de 5 aciertos en una comprobación de 5 preguntas, con el único fallo en un empate cercano (0,407 frente a 0,593). El autor menciona latencias del orden de 150 ms en una GPU de consumo, sin especificar el hardware exacto.

## Requisitos de hardware

- VRAM estimada: alrededor de 4 GB en safetensors (1.881.825.088 parámetros en fp16), aproximadamente 1,2-1,5 GB en cuantización Q4_K_M.
- GPU recomendadas: cualquier GPU de consumo con al menos 4-6 GB de VRAM para la versión cuantizada; A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, incluidas tarjetas de gama media con 6-8 GB de VRAM en cuantización Q4.
- Opciones de despliegue: llama.cpp (llama-server con GGUF, paridad verificada), transformers con lectura exacta de logits, y una API compatible con Jev mediante `tacet_serve.py`.
- Latencia y throughput: el autor indica un nivel de aproximadamente 150 ms por petición en una GPU de consumo; no se especifican valores de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tacet-2b-decision | 1,88B | Hasta 65.536 en llama.cpp | Decisión no autorregresiva sobre logits de letras | Apache 2.0 | Hugging Face, GGUF |
| Qwen/Qwen3.5-2B (base) | ~2B | No disponible | Generación de texto autorregresiva | No disponible en la información | Hugging Face |
| Clasificadores BERT de tamaño similar | ~0,1-0,3B | 512 típicamente | Clasificación supervisada con clases fijas | Variable | Hugging Face |
| Modelos de enrutamiento tipo embedding + cabezal | Variable | Variable | Clasificación con espacio de etiquetas fijo | Variable | Hugging Face |

La comparación con alternativas de la misma categoría es limitada porque no se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables. La diferencia principal frente a un clasificador BERT es que tacet define los candidatos en tiempo de petición y devuelve probabilidades calibradas con abstención, mientras que un clasificador convencional tiene clases fijas en entrenamiento.

## Limitaciones y advertencias

- No genera texto: cualquier uso que requiera una respuesta en lenguaje natural queda fuera de su alcance.
- La lectura de logits asume que cada letra candidata es un único token; si se cambia el tokenizador o el vocabulario, hay que validar esta suposición.
- El softmax debe aplicarse solo sobre las K letras de cada pregunta, nunca sobre las 26 ni sobre el vocabulario completo; un uso incorrecto invalida la calibración.
- La temperatura es irrelevante y no debe muestrearse; el flujo es determinista por diseño.
- La plantilla de chat debe aplicarse en cliente como un único mensaje de usuario; el canal de letras solo funciona sobre la base de chat.
- El modelo hereda los sesgos del modelo base Qwen/Qwen3.5-2B, no documentados en la información disponible.
- No se declaran idiomas soportados, por lo que el comportamiento multilingüe es incierto.
- La adopción es muy baja (97 descargas, 0 likes), lo que limita la evidencia comunitaria sobre su robustez en producción.
- No hay benchmarks publicados que permitan validar la calidad de las decisiones frente a alternativas.
- La licencia Apache 2.0 permite uso comercial, pero el autor remite a la sección de datos de entrenamiento para las condiciones de los datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zyang94/tacet-2b-decision
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Documentación de protocolo y errores comunes: `TRAINING_GUIDE.md` (referenciado en la model card, secciones 5.1 y 8)
- Script de servicio compatible con Jev: `tacet_serve.py` (incluido en el repositorio según la model card)
