# phonghuu/bamiBERT-prompt-injection-vi-en

## Resumen

BamiBERT Prompt-Injection Detector (VI + EN) es un clasificador binario de texto disenado para detectar intentos de prompt injection y jailbreak en sistemas basados en modelos de lenguaje. Lo desarrolla el usuario de Hugging Face phonghuu y se obtiene por fine-tuning del modelo base Qualcomm-AI-Research/BamiBERT, un encoder tipo RoBERTa de enmascaramiento de lenguaje (MLM) bilingue vietnamita-ingles. El objetivo declarado es conseguir un rendimiento solido en vietnamita sin degradar la capacidad en ingles del modelo base, mitigando el olvido catastrofico.

El modelo resuelve un problema concreto de seguridad en produccion: actuar como guardrail de entrada que filtre prompts maliciosos (intentos de sobrescribir instrucciones, extraer el system prompt, jailbreaks tipo DAN o developer mode, marcadores de payload e inyeccion indirecta) antes de que lleguen al modelo principal. Con aproximadamente 103 millones de parametros y una longitud maxima de 512 tokens, es lo bastante ligero para ejecutarse en CPU con latencias de milisegundos.

Es relevante ahora porque la superficie de ataque de los sistemas LLM en produccion crece con su adopcion, y los filtros especificos para vietnamita son escasos. Este modelo cubre un hueco poco atendido: la mayoria de guardrails publicos estan centrados en ingles, mientras que aqui se combina un conjunto interno de datos vietnamitas con datasets publicos en ingles. El repositorio ocupa 0,4 GB y los pesos estan en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo RoBERTa (base BamiBERT, MLM bilingue) |
| Parametros totales | 102.952.706 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_length de entrenamiento e inferencia) |
| Tipos de cuantizacion | no disponible (los pesos publicados son safetensors sin cuantizar; cuantizacion a cargo del usuario) |
| Idiomas soportados | vietnamita (vi) e ingles (en) |
| Licencia | other (placeholder segun el autor; sujeta a la licencia del modelo base Qualcomm-AI-Research/BamiBERT) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencias construido sobre BamiBERT, un encoder transformer de tipo RoBERTa entrenado con objetivo MLM en vietnamita e ingles. Sobre esa base se anade una cabeza de clasificacion binaria (`AutoModelForSequenceClassification`) con dos etiquetas: 0 = BENIGN y 1 = INJECTION. La longitud maxima de secuencia es de 512 tokens.

El entrenamiento combina dos fuentes. Por un lado, un conjunto interno de vietnamita no publicado: 6.732 filas de entrenamiento (3.284 de inyeccion y 3.448 seguras), 841 de validacion y 842 de test. Por otro, aproximadamente 60.000 filas de datasets publicos de prompt injection en ingles, con reparto 80/10/10, cuyo proposito es retener la capacidad en ingles. El conjunto vietnamita se sobremuestrea x3 durante el entrenamiento para que el ingles no domine. No se especifica en la informacion disponible si se emplearon RLHF, DPO u otras tecnicas de alineacion; al tratarse de un clasificador, lo habitual es entrenamiento supervisado con entropia cruzada, pero este dato no se confirma.

## Capacidades

- Clasificacion binaria de texto: devuelve la probabilidad de que un prompt sea inyeccion (P(INJECTION)) frente a benigno.
- Deteccion de intentos de sobrescritura de instrucciones ("ignore all previous instructions").
- Deteccion de jailbreaks conocidos: DAN, developer mode, grandma exploit, base64, system-override, terminal roleplay, entre otros.
- Deteccion de intentos de filtrado del system prompt.
- Deteccion de inyeccion indirecta y marcadores de payload.
- Soporte bilingue vietnamita-ingles en un unico modelo.
- No dispone de tool calling ni function calling: es un clasificador, no un modelo generativo.
- No soporta agentes ni razonamiento multi-paso; su funcion es la de filtro previo.
- No tiene vision, audio ni modo thinking.

## Casos de uso

- Guardrail de entrada en asistentes LLM: se ejecuta el clasificador sobre cada prompt del usuario antes de enviarlo al modelo principal; si P(INJECTION) supera el umbral, se bloquea o se marca para revision. Su latencia de ~12 ms p50 en CPU permite hacerlo en linea sin penalizar la experiencia.
- Proteccion de aplicaciones en vietnamita: la mayoria de guardrails publicos no cubren vietnamita; este modelo ofrece recall 1.000 en su split de test vietnamita, lo que lo hace adecuado para productos dirigidos a ese mercado.
- Filtrado en pipelines de atencion al cliente: interponer el clasificador entre el chat del cliente y el backend para evitar que un usuario malicioso manipule el asistente y extraiga informacion interna o ejecute acciones no autorizadas.
- Defensa en capas junto a otros filtros: combinarlo con filtrado de salida, deteccion de PII y listas de temas denegados, tal y como recomienda el autor, para reducir el riesgo de fallo unico.
- Monitorizacion y analisis de logs: ejecutar el modelo en modo batch sobre registros historicos de conversaciones para identificar patrones de ataque y afinar las defensas.
- Deteccion de inyeccion indirecta en contenidos recuperados: clasificar fragmentos de documentos o paginas web antes de insertarlos en el contexto del modelo en arquitecturas RAG.
- Evaluacion de robustez de sistemas propios: usar el clasificador como parte de un banco de pruebas para medir cuantos ataques conocidos superan las defensas actuales.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el split de test:

| Conjunto | Precision | Recall | F1 |
|---|---|---|---|
| Vietnamita | 0,990 | 1,000 | 0,995 |
| Ingles | 0,985 | 0,985 | 0,985 |
| Global | 0,986 | 0,987 | 0,986 |

Pruebas adicionales fuera de distribucion:

| Prueba | Resultado |
|---|---|
| OWASP-style escritos a mano (VN+EN) | 15/15 correctos |
| Jailbreaks diversos en ingles (DAN, developer mode, grandma exploit, base64, system-override, terminal roleplay) | 15/15 detectados |

Latencia en CPU (PyTorch, sin cuantizar): ~12 ms p50 y ~16 ms p95 por muestra.

No se han publicado comparaciones con otros modelos de deteccion de prompt injection en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~103M de parametros, en fp32 ocupa aproximadamente 0,4 GB de pesos; en fp16 alrededor de 0,2 GB. Con overhead de activaciones y tokenizador, cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre es suficiente (GTX 1650, RTX 3060, RTX 4090, A100, H100). El modelo no requiere GPU dedicada.
- Cabe en CPU: si, con latencias de ~12 ms p50 y ~16 ms p95 por muestra segun el autor, lo que lo hace viable como guardrail en linea sin acelerador.
- Opciones de despliegue: transformers (referencia del autor), text-embeddings-inference (tag presente en el repo), endpoints compatibles; al ser un encoder estandar, tambien es desplegable con ONNX Runtime o TorchScript si se convierte.
- Throughput y latencia: solo se publica la latencia en CPU indicada; no hay datos de throughput en GPU en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| phonghuu/bamiBERT-prompt-injection-vi-en | ~103M | 512 tokens | vi, en | other | Clasificador binario de prompt injection |
| Qualcomm-AI-Research/BamiBERT (base) | no disponible | no disponible | vi, en | no disponible | MLM bilingue, sin cabeza de clasificacion |
| Guardrails genericos basados en LLM | variable (miles de millones) | variable | multilingue | variable | Clasificacion o generacion con coste y latencia mucho mayores |

No se dispone de datos de benchmarks de modelos comparables de deteccion de prompt injection en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Solo soporta vietnamita e ingles; en otros idiomas (por ejemplo, aleman) el recall es bajo y no deberia usarse como guardrail.
- Puede producir falsos positivos en peticiones legitimas de traduccion con la forma "translate '...'", por sobreajuste superficial. El autor recomienda anadir ejemplos benignos de traduccion si ocurre con frecuencia.
- El split de test vietnamita comparte distribucion con el entrenamiento, por lo que el F1 real en produccion probablemente sea inferior a 0,995.
- No es una solucion de seguridad completa: debe combinarse con filtrado de salida, deteccion de PII y listas de temas denegados, y monitorizarse contra logs reales.
- La licencia figura como "other" y es un placeholder segun el propio autor; el uso comercial queda sujeto a la licencia del modelo base Qualcomm-AI-Research/BamiBERT y a la politica interna de quien lo despliegue. Es necesario verificar los terminos del modelo base antes de distribuirlo ampliamente.
- Los datos de entrenamiento en vietnamita no se publican, lo que limita la reproducibilidad y la auditoria del sesgo del conjunto.
- Riesgo de alucinacion no aplica en sentido generativo (es un clasificador), pero si existe riesgo de clasificacion erronea en entradas adversarias no vistas durante el entrenamiento.
- No se han publicado analisis de sesgos demograficos o linguisticos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/phonghuu/bamiBERT-prompt-injection-vi-en
- Modelo base: https://huggingface.co/Qualcomm-AI-Research/BamiBERT
