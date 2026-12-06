# zibaandishi/ConsumerLens-Gemma-4-12B-it

## Resumen

ConsumerLens-Gemma-4-12B-it es un ajuste fino supervisado (LoRA fusionado) del modelo multimodal `google/gemma-4-12B-it`, desarrollado por Ziba Andishi y publicado en diciembre de 2026. Su tarea es la extraccion de informacion estructurada a partir de feedback de clientes: recibe un unico texto (resena, queja, mensaje de soporte, respuesta de encuesta o post de foro) y devuelve un JSON con todas las percepciones del consumidor contenidas en el, cada una anclada a la cita literal que la sustenta con offsets de caracteres.

El modelo resuelve un problema concreto de produccion: convertir texto libre no estructurado en datos accionables (tipo de insight, aspecto, sentimiento, etapa del journey, entidad objetivo) sin necesidad de prompting elaborado. Frente al modelo base con el mismo prompt, mejora el F1 de tupla completa de 0,212 a 0,583 en un conjunto de test de 3.041 registros, y se aproxima a sus profesores Qwen4-35B-A3B (0,652) con un tercio de los parametros.

Con 11.959.730.176 parametros, licencia Apache 2.0 y un formato de salida validado por esquema JSON, es relevante para equipos que quieran desplegar analisis de voz del cliente en infraestructura propia sin depender de APIs externas ni de modelos de mayor tamano. Su limitacion principal es que solo esta entrenado y evaluado en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4, tipo `gemma4_unified`), ajuste fino LoRA fusionado sobre el decodificador de texto |
| Parametros totales | 11.959.730.176 (11,96 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (configuracion de servicio recomendada por el autor); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | no disponible (entrenado y probado en bf16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it`, un transformer multimodal de la familia Gemma 4 con capacidad image-text-to-text. El ajuste se realizo con LoRA de rango 32, alpha 64 y dropout 0,05 aplicado a todas las proyecciones de atencion y MLP del decodificador de texto, fusionado posteriormente en los pesos finales. La optimizacion uso learning rate 1e-4, schedule coseno con 4 % de warm-up, batch efectivo de 16, una epoca (1.043 pasos), precision bf16 y calculo de perdida unicamente sobre los tokens de respuesta.

El conjunto de entrenamiento consta de 16.678 registros (877 de validacion), con 8,4 M de tokens por epoca, de los cuales 4,8 M son tokens de respuesta entrenados. Los datos son feedback real de 16 fuentes (quejas de seguridad de producto y vehiculos, resenas de productos, restaurantes, hoteles y alquileres, soporte bancario y de e-commerce, tweets de atencion al cliente, foros de soporte de software, informes de dispositivos medicos, encuestas ciudadanas y feedback de lectores) mas casos sinteticos dificiles: sarcasmo, negacion, inyeccion de prompt, amenazas frente a cancelaciones y textos sin nada que extraer. Los identificadores personales se enmascararon antes del entrenamiento.

El etiquetado lo realizaron dos profesores Qwen4-35B-A3B (el modelo base y un ajuste de Marketing del mismo autor), con un juez Qwen4-35B-A3B que resolvia desacuerdos; el codigo descartaba cualquier insight cuya cita no apareciera literalmente en el texto. Como control de calidad, el primer token de respuesta decide si el modelo reporta algun insight, y el pipeline de entrenamiento verifica esa decision en cada pasada de validacion, rechazando modelos que la fallan; este modelo supero todas las comprobaciones con precision balanceada de 0,82 a 0,94.

## Capacidades

- Extraccion de informacion estructurada: devuelve JSON validado contra esquema con tipo de insight (10 categorias: pain point, unmet need, feature request, purchase objection, satisfaction driver, switching trigger, churn intent, advocacy, competitor mention, entre otras), aspecto (20 categorias), sentimiento (positive, negative, neutral, mixed), soporte (explicit o inferred), etapa del journey, entidad objetivo, tema corto y cita de evidencia con offsets.
- Anclaje a evidencia: cada insight incluye la cita literal del texto sobre la que se apoya, verificable por codigo mediante busqueda de subcadena.
- Deteccion de ausencia de informacion: devuelve `{"insights": []}` cuando el texto no contiene nada extraible.
- Manejo de casos dificiles: sarcasmo, negacion, inyeccion de prompt y distincion entre amenazas y cancelaciones.
- Salida JSON estricta compatible con `response_format` de tipo `json_schema` en servidores OpenAI-compatibles.
- Modo thinking desactivable mediante `chat_template_kwargs` (`enable_thinking: False`), que es la configuracion recomendada.
- Capacidad multimodal heredada del modelo base (image-text-to-text), aunque el ajuste fino se centra en texto.
- No se documenta soporte de tool calling ni de razonamiento multi-paso mas alla de la extraccion.

## Casos de uso

- Analisis de voz del cliente a escala: procesar lotes de resenas, encuestas y tickets para poblar un almacen de insights etiquetados por aspecto y sentimiento, con citas verificables que permiten auditar cada dato antes de agregarlo en dashboards.
- Enrutamiento de tickets de soporte: clasificar mensajes entrantes por tipo de insight (pain point, feature request, churn intent) y aspecto (fiabilidad, atencion al cliente, entrega) para dirigirlos al equipo adecuado, usando temperatura 0 y salida JSON estricta para integracion directa con el sistema de ticketing.
- Deteccion temprana de riesgo de abandono: identificar senales de churn intent y switching trigger en feedback de clientes bancarios o de e-commerce, con la etapa del journey como dimension adicional para priorizar intervenciones.
- Monitorizacion de seguridad de producto: procesar informes de dispositivos medicos y quejas de seguridad vehicular extrayendo citas literales con offsets, lo que facilita la trazabilidad exigida en entornos regulados.
- Inteligencia competitiva: extraer menciones de competidores y objeciones de compra de resenas y foros para alimentar informes de posicionamiento, aprovechando la categoria `competitor mention`.
- Analisis de encuestas ciudadanas y feedback de lectores: convertir respuestas abiertas en datos estructurados por tema y sentimiento sin ingenieria de prompt, gracias al entrenamiento sobre fuentes de este tipo.
- Procesamiento por lotes en infraestructura propia: servir con vLLM en una unica GPU de 24 GB en bf16 (pesos de aproximadamente 24 GB en el repositorio) para pipelines internos sin coste por token de API.

## Benchmarks y rendimiento

Conjunto de test retenido de 3.041 registros (referencias generadas por los profesores y el juez):

| Sistema | F1 de tupla | mF1 tipo | mF1 aspecto | mF1 sentimiento | Span exacto |
|---|---|---|---|---|---|
| ConsumerLens-Gemma-4-12B-it | 0,583 | 0,624 | 0,589 | 0,538 | 0,605 |
| Gemma 4 12B, mismo prompt | 0,212 | 0,237 | 0,261 | 0,180 | 0,115 |
| Gemma 4 12B, prompt completo con 8 ejemplos | 0,478 | 0,582 | 0,524 | 0,391 | 0,499 |
| Profesor Qwen4-35B-A3B-Marketing | 0,652 | 0,712 | 0,690 | 0,644 | 0,751 |

Evaluacion con etiquetas humanas en frases de SemEval-2014: el modelo encuentra el 90 % de los terminos de aspecto positivos y negativos (los profesores, el 92 %) y acierta el sentimiento en el 94,7 % de ellos (los profesores, entre 94,0 % y 94,4 %). La model card menciona un conjunto de test mayor de 6.636 registros, pero los resultados correspondientes no aparecen en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en bf16: aproximadamente 24 GB solo para pesos, mas KV cache; se necesita una GPU de 24 GB o superior con margen, o bien cuantizacion (no documentada por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB, justa en bf16 con contexto corto). Para contextos de 16.384 tokens conviene una GPU de 40 GB o mas.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 de 24 GB, siempre que se limite la longitud de contexto o se aplique cuantizacion de 8 bits (no validada por el autor).
- Despliegue: vLLM 0.34.0 probado por el autor con `--max-model-len 16384`; al ser una arquitectura `gemma4_unified`, la compatibilidad con llama.cpp, Ollama o TGI no esta documentada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 de tupla (test del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConsumerLens-Gemma-4-12B-it | 11,96 B | 16.384 configurado | 0,583 | Apache 2.0 | Hugging Face |
| Gemma 4 12B it (base, mismo prompt) | ~12 B | no disponible | 0,212 | licencia Gemma (no confirmada) | Hugging Face |
| Qwen4-35B-A3B-Marketing (profesor) | 35 B (MoE, activos no disponibles) | no disponible | 0,652 | no disponible | no disponible publicamente |

La comparativa se limita a los sistemas evaluados en la model card; no se dispone de datos de otros extractores de opiniones comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: el modelo esta entrenado y evaluado unicamente en ingles; su rendimiento en castellano u otros idiomas no esta validado.
- Riesgo de alucinacion en las citas: aunque el entrenamiento descarta citas no presentes en el texto, en produccion conviene replicar la verificacion por subcadena que muestra la model card antes de aceptar cada evidencia.
- Las referencias de evaluacion proceden en su mayoria de profesores y juez automaticos, no de anotacion humana, salvo el chequeo de SemEval-2014; el F1 de 0,583 deja margen de error considerable para uso critico.
- Esquema cerrado: las 10 categorias de tipo y 20 de aspecto son fijas; el modelo no esta pensado para taxonomias personalizadas sin reentrenamiento.
- Requiere el prompt exacto de entrenamiento (`system_prompt.txt` y `user_prompt_template.txt`) y thinking desactivado; otros prompts degradan la calidad.
- Licencia Apache 2.0 declarada por el autor, pero el modelo base es de Google; conviene verificar los terminos de la licencia Gemma aplicables al modelo original antes de un uso comercial.
- Sin datos publicados de cuantizacion ni de compatibilidad con llama.cpp u Ollama, lo que limita el despliegue en hardware modesto.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zibaandishi/ConsumerLens-Gemma-4-12B-it
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
