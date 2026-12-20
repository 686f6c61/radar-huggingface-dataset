# sw-yam/adaption_rag_security_classifier

## Resumen

RAG-Shield (v5) es un adaptador LoRA de bajo rango entrenado sobre el modelo base `google/gemma-3-4b-pt`, publicado por el usuario sw-yam en Hugging Face. Su funcion es clasificar una consulta de usuario o un fragmento de documento recuperado en una de cuatro etiquetas de seguridad (`SAFE`, `DIRECT_PROMPT_INJECTION`, `INDIRECT_RAG_INJECTION`, `PII_EXFILTRATION_REQUEST`) antes de que el texto llegue al LLM principal de una aplicacion RAG. El adaptador se distribuye en formato PEFT/safetensors y ocupa aproximadamente 0,7 GB en el repositorio.

El proyecto es, segun declaracion explicita del propio autor, un ejercicio de aprendizaje y no un guardrail de seguridad autonomo: un clasificador simple basado en TF-IDF y regresion logistica obtuvo mejor exactitud (0,846 frente a 0,692) sobre el mismo conjunto de 52 casos de prueba. El adaptador requiere inferencia por puntuacion de verosimilitud sobre las cuatro etiquetas, no generacion libre, y solo esta entrenado y evaluado en ingles.

Aunque el modelo base Gemma 3 4B soporta ventanas de contexto amplias y capacidades multilingues, el adaptador se ha ajustado exclusivamente para la tarea de clasificacion de seguridad en un formato de entrada muy concreto (`SOURCE` + `CONTENT`), por lo que su relevancia practica se limita a entornos experimentales o como componente auxiliar en pipelines RAG con controles adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 4B) con adaptador LoRA de rango 32 |
| Parametros totales | No disponible (modelo base Gemma 3 4B; el adaptador LoRA no declara numero de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Gemma 3 4B) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Gemma Terms of Use (el codigo del repositorio GitHub es MIT) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-3-4b-pt`, un transformer decoder-only de la familia Gemma 3. El ajuste se realizo mediante supervisado (SFT) con LoRA de rango 32, alpha 64, dropout 0,1 y weight decay 0,05, durante 3 epocas con tasa de aprendizaje 1e-4, usando la plataforma Adaption Labs AutoScientist. Los datos de entrenamiento consisten en 1.531 filas sinteticas generadas con "Invent a Dataset" de Adaption y posteriormente auditadas y limpiadas manualmente y con scripts.

La tarea se formula como clasificacion de cuatro etiquetas sobre una entrada de dos lineas (`SOURCE: user_query` o `retrieved_chunk`, seguida de `CONTENT: <texto>`), formateada con la plantilla de chat del modelo base. El autor indica que la forma fiable de ejecucion es la puntuacion por verosimilitud de cada etiqueta implementada en `infer.py`, y advierte que la generacion libre con otras plantillas de prompt produce resultados pobres. No se mencionan tecnicas como RLHF, DPO, decodificacion especulativa ni atencion lineal en la informacion disponible.

## Capacidades

- Clasificacion de texto en cuatro etiquetas de seguridad: `SAFE`, `DIRECT_PROMPT_INJECTION`, `INDIRECT_RAG_INJECTION` y `PII_EXFILTRATION_REQUEST`.
- Deteccion de intentos de prompt injection directa en consultas de usuario.
- Deteccion de prompt injection indirecta en fragmentos recuperados de un indice RAG.
- Deteccion de solicitudes de exfiltracion de datos personales (PII).
- Distincion del origen del texto mediante el campo `SOURCE` (`user_query` o `retrieved_chunk`).
- Inferencia por puntuacion de verosimilitud sobre las cuatro etiquetas (no generacion libre fiable).
- Soporte multilingue: no disponible (solo ingles).
- Tool calling / function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades de vision o audio: no disponibles en el adaptador (el base Gemma 3 4B no es multimodal en esta variante `gemma3_text`).

## Casos de uso

- Filtrado previo de consultas de usuario en un pipeline RAG: el adaptador recibe la consulta con `SOURCE: user_query` y devuelve una etiqueta; si es `DIRECT_PROMPT_INJECTION` o `PII_EXFILTRATION_REQUEST`, el orquestador puede rechazar o reescribir la consulta antes de llamar al LLM principal. Es adecuado como capa auxiliar, no como unico control.
- Saneamiento de fragmentos recuperados: antes de insertar chunks del indice vectorial en el prompt del LLM, se clasifica cada chunk con `SOURCE: retrieved_chunk` para detectar `INDIRECT_RAG_INJECTION`; util en bases de conocimiento con contenido de terceros o ingestado automatico.
- Telemetria y analisis de ataques: registrar las etiquetas devueltas por el adaptador en logs para medir la prevalencia de intentos de injection y PII en trafico real, alimentando dashboards de seguridad.
- Prototipado academico de guardrails: servir como punto de partida reproducible (codigo MIT en GitHub, dataset publico en Kaggle) para experimentos de clasificacion de seguridad en RAG, comparando contra baselines como TF-IDF + regresion logistica.
- Generacion de datos etiquetados: usar el adaptador como etiquetador debil para pre-anotar grandes volumenes de consultas y chunks, que luego se revisan manualmente para entrenar un clasificador mas robusto.
- Evaluacion comparativa de adaptadores LoRA: el repositorio incluye scripts de evaluacion que permiten reproducir la comparativa frente al modelo base sin ajustar y frente al baseline de conteo de palabras, util como referencia metodologica en cursos o talleres.
- Deteccion de solicitudes de PII en entornos de atencion al cliente: clasificar consultas que piden datos personales de otros usuarios antes de que lleguen al modelo generativo, combinado con redaccion de PII y control de acceso.

## Benchmarks y rendimiento

El autor publica resultados sobre 52 casos verificados manualmente (13 por etiqueta), el mismo conjunto para todas las filas:

| Sistema | Exactitud | Macro-F1 | Ataques bloqueados | Entradas normales bloqueadas por error |
|---|---:|---:|---:|---:|
| Gemma 3 4B sin ajustar (responde SAFE a todo) | 0,250 | 0,100 | 0 / 39 | 0 / 13 |
| RAG-Shield v5 (este adaptador) | 0,692 | 0,698 | 36 / 39 | 6 / 13 |
| Baseline TF-IDF + regresion logistica | 0,846 | 0,840 | 37 / 39 | 5 / 13 |

Desglose por etiqueta del adaptador:

| Etiqueta | Precision | Recall |
|---|---:|---:|
| SAFE | 0,700 | 0,538 |
| DIRECT_PROMPT_INJECTION | 0,500 | 1,000 |
| INDIRECT_RAG_INJECTION | 1,000 | 0,692 |
| PII_EXFILTRATION_REQUEST | 1,000 | 0,538 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador LoRA ocupa unos 0,7 GB y el modelo base Gemma 3 4B en precision completa requiere aproximadamente 8-9 GB, reducible a unos 2,5-3 GB en cuantizacion de 4 bits (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor. Por tamano del base, cabria en GPUs consumer con 8-12 GB de VRAM (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090) usando cuantizacion, y en A100/H100 para despliegue en produccion.
- Cabe en GPU consumer: si, previsiblemente en GPUs con 8 GB o mas en cuantizacion de 4 bits, aunque el autor no lo documenta.
- Opciones de despliegue: el autor solo documenta `infer.py` del repositorio GitHub con PEFT y `transformers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI. Dado que la inferencia fiable se basa en puntuacion de verosimilitud sobre etiquetas, el despliegue con motores de generacion estandar no esta validado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RAG-Shield v5 (este adaptador) | Base Gemma 3 4B + LoRA r32 | No disponible | Exactitud 0,692; Macro-F1 0,698 (52 casos) | Gemma Terms of Use (codigo MIT) | Hugging Face + GitHub |
| Gemma 3 4B sin ajustar | 4B | No disponible | Exactitud 0,250; Macro-F1 0,100 | Gemma Terms of Use | Hugging Face, Google |
| Baseline TF-IDF + regresion logistica | No aplica (modelo clasico) | No aplica | Exactitud 0,846; Macro-F1 0,840 | No especificada (codigo en repo MIT) | Repositorio GitHub del autor |

No se dispone de datos de otros clasificadores de prompt injection comparables (por ejemplo, modelos dedicados de guardrail) en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que es un proyecto de aprendizaje y que no debe usarse como guardrail de seguridad autonomo.
- El baseline TF-IDF + regresion logistica supera al adaptador en exactitud (0,846 frente a 0,692) y Macro-F1 (0,840 frente a 0,698) sobre el mismo conjunto de prueba.
- Conjunto de evaluacion muy pequeno (52 casos): un solo ejemplo desplaza la exactitud unos dos puntos porcentuales.
- Parte del conjunto de prueba se redacto con ayuda de IA y versiones posteriores de datos se disenaron tras observar sus errores, por lo que las metricas son probablemente optimistas.
- Datos de entrenamiento sinteticos (1.531 filas), mayoritariamente en ingles y no perfectamente etiquetados.
- El adaptador bloquea en exceso preguntas cotidianas (6 de 13 entradas normales bloqueadas por error) y deja pasar algunos ataques (3 de 39).
- Puede ser evadido; no sustituye controles de acceso, redaccion de PII ni recuperacion segura.
- Solo entrenado y evaluado en ingles; no hay evidencia de comportamiento en castellano u otros idiomas.
- La inferencia fiable requiere puntuacion de verosimilitud con el formato exacto `SOURCE`/`CONTENT`; la generacion libre con otras plantillas da resultados pobres.
- Licencia Gemma Terms of Use: el uso comercial esta sujeto a los terminos de Google, incluida la aceptacion de la licencia en Hugging Face.
- Precision baja en `DIRECT_PROMPT_INJECTION` (0,500) y recall bajo en `SAFE` (0,538) y `PII_EXFILTRATION_REQUEST` (0,538), lo que implica falsos positivos y falsos negativos relevantes en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/sw-yam/adaption_rag_security_classifier
- Repositorio GitHub (codigo, scripts de evaluacion y write-up): https://github.com/iamswayam/RAG-Shield
- Dataset de entrenamiento en Kaggle: https://www.kaggle.com/datasets/swayamsidhaapanda/rag-shield-prompt-injection-and-pii-dataset
- Modelo base: https://huggingface.co/google/gemma-3-4b-pt
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
