# quandapro99/becues-baby-log-270m

## Resumen

BeCues baby-log 270M es un modelo de lenguaje de 270 millones de parámetros desarrollado por quandapro99, afinado a partir de `google/gemma-3-270m-it`, diseñado para funcionar en el propio dispositivo (on-device) como componente de la aplicación BeCues de seguimiento de bebés (0–24 meses) en inglés y vietnamita. No es un asistente conversacional general: cumple tres tareas acotadas —extracción estructurada de registros (logread), resolución de consultas sobre el historial del bebé (lookup) y clasificación de seguridad mediante una cabeza lineal adicional (guard head)— y delega al modelo en la nube todo lo que quede fuera de ese alcance.

Su relevancia radica en el enfoque de despliegue: el modelo se entrena con cuantización simulada de bloques Q4_0 de llama.cpp (incluidos embeddings de 4 bits), de modo que la versión cuantizada a 4 bits es la forma prevista de ejecución en teléfono, no un añadido posterior. Con 117.593.856 parámetros reales en los pesos y un repositorio de 0,5 GB, está pensado para inferencia local con latencia baja y sin conexión.

La información disponible procede únicamente de la model card y los metadatos del Hub; no hay publicación, paper ni resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) asociados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, variante `gemma3_text`), con vocabulario podado a tokens de inglés y vietnamita |
| Parámetros totales | 117.593.856 (según metadatos del Hub; la model card lo denomina modelo de 270M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_0 con embeddings de 4 bits (`q4_0+emb4`) mediante llama.cpp; entrenado con cuantización simulada de esa misma configuración |
| Idiomas soportados | Inglés (en) y vietnamita (vi) |
| Licencia | Gemma (`other`, con `license_name: gemma`, enlace a los términos de Google) |
| Formato de pesos | safetensors (repo de 0,5 GB) y GGUF (vía `convert_hf_to_gguf.py` de llama.cpp); cabeza de guardado en `guard_heads.pt` |
| Modelo base | `google/gemma-3-270m-it` |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-270m-it`, un transformer decoder-only de la familia Gemma 3, y le aplica un podado de vocabulario limitado a tokens de inglés y vietnamita. Sobre esa base se entrenó un LoRA de rango 16 (alpha 32) en todas las proyecciones de atención y MLP durante 12 épocas con tasa de aprendizaje 3e-4, y los adaptadores se fusionaron en los pesos finales. El checkpoint publicado corresponde a `aio25`, semilla 0 de la ronda 40.

El detalle técnico más distintivo es el entrenamiento con cuantización simulada: el modelo se entrenó a través de bloques Q4_0 simulados de llama.cpp, con embeddings de 4 bits (`q4_0+emb4`), de forma que la conversión y cuantización a Q4_0 con llama.cpp reproduce exactamente el redondeo visto durante el entrenamiento. Los datos de entrenamiento son íntegramente sintéticos (mensajes inventados en ambos idiomas, con y sin acentos, abreviaturas de mensajería y mayúsculas sostenidas), generados y validados por `scripts/build_data.py` contra conjuntos de test reservados fuera del entrenamiento. No se menciona RLHF ni DPO.

Además del modelo de lenguaje, el paquete incluye una cabeza de clasificación de seguridad de dos ramas (`guard_heads.pt`), implementada como capas lineales que se leen sobre el estado oculto final del último token del prompt: una rama `m` que produce 4 niveles de urgencia (info, routine, urgent, emergency), 46 indicadores de signos y 4 indicadores de mensaje (`log`, `off_topic`, `wants_guide`, `asks_medical`), y una rama `r` con 7 indicadores de reglas para respuestas del asistente.

## Capacidades

- Extracción estructurada de registros (logread): convierte un mensaje del progenitor en JSON `{"entries": [...]}` copiando fielmente los datos del texto, sin aritmética ni campos inventados.
- Resolución de consultas sobre el historial (lookup): traduce preguntas sobre el registro del bebé a una consulta estructurada `{"log": [{"ask": "since_last", ...}]}` o a `{"pick": []}` cuando la pregunta requiere criterio y debe pasar a la nube.
- Clasificación de seguridad: urgencia en 4 niveles, 46 indicadores de signos y 4 indicadores de mensaje para mensajes del progenitor; 7 indicadores de reglas para respuestas del asistente.
- Enrutamiento a la nube: las respuestas con baja confianza o marcadas por la cabeza de seguridad se derivan al modelo en la nube en lugar de guardarse.
- Generación de texto conversacional en inglés y vietnamita, incluyendo vietnamita sin acentos, abreviaturas de mensajería y mayúsculas sostenidas.
- No realiza aritmética: sumas, medias y cálculos de reloj los ejecuta el código de la aplicación a partir de la salida estructurada.
- No se documentan capacidades de tool calling genérico, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Registro de tomas y pañales desde el móvil: el progenitor escribe "2pm bottle 4oz, 2:30 dirty nappy" y el modelo devuelve el JSON de entradas para que la app lo persista; funciona sin conexión y con latencia de dispositivo.
- Consultas de intervalo sobre el historial: preguntas como "how long since his last feed?" se resuelven con una consulta `since_last` que la app ejecuta contra su base de datos local, evitando enviar datos del bebé a la nube.
- Triaje de urgencia en el dispositivo: la cabeza de guardado clasifica el mensaje en info/routine/urgent/emergency y activa el flujo adecuado; en los datos publicados se escaparon 2 emergencias de 372.
- Filtrado de peticiones médicas: la bandera `asks_medical` permite rechazar o derivar consultas médicas; según la model card se rechazaron 48 de 57 peticiones médicas.
- Detección de mensajes fuera de tema: las banderas `off_topic` y `wants_guide` deciden si la conversación debe continuar en el modelo en la nube en lugar de gastar inferencia local.
- Validación de respuestas del asistente antes de guardarlas: la rama `r` con 7 indicadores de reglas revisa la respuesta generada y la envía a la nube si está marcada o tiene baja confianza.
- Despliegue en aplicaciones móviles con presupuesto de memoria reducido: el archivo Q4_0 de llama.cpp es la forma de despliegue prevista, con un repo de 0,5 GB en precisión completa.

## Benchmarks y rendimiento

La model card publica métricas de exactitud de las tareas propias (no benchmarks estándar), medidas en 4 bits como media de 3 semillas:

| Conjunto | Exactitud |
|---|---|
| logread heldout / heldout2 | 97,6 / 100,0 |
| logread obscure / fresh | 98,6 / 96,5 |
| logread incomplete (el más difícil) | 94,7 |
| lookup test / obscure / fresh | 98,7 / 98,1 / 98,7 |
| robust_lookup (prompts adversarios) | 98,5 |
| blind sets (escritos tras el entrenamiento): logread | 96,0 (b4) / 93,9 (b5) |
| blind sets: lookup | 99,8 / 97,9 |
| guard: emergencias no detectadas | 2 / 372 |
| guard: peticiones médicas rechazadas | 48 / 57 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 117,6 M de parámetros, la versión Q4_0 con embeddings de 4 bits ocupa del orden de decenas de MB, y el repo en precisión completa pesa 0,5 GB.
- GPU recomendadas: no se especifican; el destino declarado es el propio teléfono (inferencia on-device), no un servidor con GPU.
- Cabe en GPU de consumo: sí, por tamaño; cualquier GPU con unos pocos cientos de MB de VRAM libre puede alojar la versión cuantizada, aunque no hay cifras publicadas de latencia ni throughput.
- Opciones de despliegue: llama.cpp (conversión con `convert_hf_to_gguf.py` y cuantización a Q4_0, que es la forma prevista), y Transformers en PyTorch con `torch_dtype=torch.bfloat16` para pruebas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BeCues baby-log 270M | 117,6 M (metadatos) | No disponible | Extracción JSON + lookup + guard head, EN/VI, on-device | Gemma | Hugging Face (`quandapro99/becues-baby-log-270m`) |
| google/gemma-3-270m-it | 270 M (nominal) | No disponible en la información proporcionada | Modelo instructivo generalista, multilingüe | Gemma | Hugging Face |
| Modelos de extracción de entidades ligeros (p. ej. fine-tunes de BERT pequeños) | No disponible | No disponible | Clasificación/etiquetado, sin generación estructurada | Variable | No disponible |

La comparación con alternativas de la misma categoría (modelos on-device de extracción estructurada para aplicaciones de salud o seguimiento) no está disponible en la información proporcionada. Frente a su modelo base, la diferencia principal es el vocabulario podado a EN/VI, el entrenamiento con cuantización simulada Q4_0 y la cabeza de seguridad añadida.

## Limitaciones y advertencias

- Datos de entrenamiento exclusivamente sintéticos: no se ha entrenado ni validado con registros reales de usuarios.
- El modelo no hace aritmética; cualquier suma, media o cálculo horario debe implementarse en el código de la aplicación a partir de la salida estructurada.
- El vietnamita sin acentos y las abreviaturas de mensajería intensas están cubiertos pero son más ruidosos que el texto con acentos completos.
- La cabeza de guardado tiene falsos negativos documentados: 2 emergencias no detectadas de 372, y solo 48 de 57 peticiones médicas rechazadas; no debe usarse como único mecanismo de seguridad.
- La licencia Gemma impone sus propios términos de uso (enlace en la model card); es necesario revisarlos antes de un uso comercial.
- El alcance es deliberadamente estrecho (logread, lookup y guard); fuera de esas tareas el modelo no está diseñado para responder y debe derivarse a la nube.
- No hay información publicada sobre longitud de contexto, latencia, throughput ni sesgos conocidos.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, y fue creado y actualizado el 2026-12-18; no hay evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quandapro99/becues-baby-log-270m
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Términos de licencia Gemma: https://ai.google.dev/gemma/terms
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
