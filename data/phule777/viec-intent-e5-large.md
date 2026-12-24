# phule777/viec-intent-e5-large

## Resumen

`viec-intent-e5-large` es un modelo de clasificación de intenciones (intent classification) con detección de fuera de alcance (out-of-scope, OOS) diseñado para mensajes de clientes de comercio electrónico en vietnamita. Lo desarrolla el usuario phule777 como un fine-tuning de `intfloat/multilingual-e5-large`, un encoder multilingüe de aproximadamente 560 millones de parámetros, al que se le añade una cabeza lineal de 12 clases: 10 intenciones de negocio soportadas y 2 clases OOS (`ID-OOS` para mensajes relacionados con la tienda pero fuera de las intenciones soportadas, y `OOD-OOS` para mensajes ajenos a la tienda).

Su relevancia radica en el diseño del rechazo: en lugar de forzar una de las 10 etiquetas ante cualquier entrada, el modelo calibra las probabilidades con una temperatura y aplica umbrales para decidir si el mensaje está fuera de alcance, y en caso contrario puede activar un modo `ask_back` que sugiere las tres intenciones más probables. Esto lo hace adecuado para enrutado de conversaciones en sistemas de atención al cliente donde las consultas no soportadas son frecuentes.

El repositorio incluye además una variante combinada en la carpeta `combo-qwen3-8b/` que añade un adaptador LoRA sobre `Qwen/Qwen3-8B` junto al encoder, elevando la memoria necesaria de unos 2 GB a unos 19 GB a cambio de una mejora de 3 puntos en macro-F1 de tres vías. La licencia es MIT tanto para el modelo como para su modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer (`intfloat/multilingual-e5-large`) con cabeza lineal de clasificación (1024 -> 12); variante opcional con adaptador LoRA sobre Qwen3-8B |
| Parámetros totales | No disponible de forma explícita; el modelo base e5-large ronda los 560 M y la cabeza añade 1024 x 12 pesos más sesgos |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantización | No disponible (entrenamiento en fp32; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | Vietnamita (`vi`); otros idiomas no probados |
| Licencia | MIT |
| Formato de pesos | `safetensors` para el encoder y el tokenizer; `head.pt` para la cabeza lineal; `meta.json` y `parity.json` con metadatos y pruebas de paridad; script `intent_classifier.py` |

## Arquitectura y entrenamiento

El modelo parte de `intfloat/multilingual-e5-large`, un encoder transformer multilingüe, y aplica un fine-tuning supervisado con una cabeza lineal de 1024 a 12 clases sobre representaciones obtenidas mediante mean pooling, con el prefijo `query: ` añadido a cada texto normalizado (NFC, espacios simples). El entrenamiento usa entropía cruzada sobre las 12 clases, 8 épocas, precisión fp32 y longitud máxima de 128 tokens sobre un conjunto propio de 4.435 mensajes etiquetados en vietnamita.

La innovación técnica principal está en la calibración posterior: los logits se dividen por una temperatura ajustada de 2,276 antes del softmax. Si la suma de probabilidades de `ID-OOS` y `OOD-OOS` alcanza o supera 0,1222, el mensaje se clasifica como fuera de alcance con la clase mayor de las dos; en caso contrario se elige la mejor de las 10 intenciones y se activa `ask_back` si la probabilidad renormalizada baja de 0,9137. La temperatura y los umbrales se ajustan sobre predicciones out-of-fold. La validación cruzada agrupa por clústeres `ID-OOS` y temas `OOD-OOS`, de modo que las métricas reportadas corresponden a temas no vistos durante el entrenamiento.

La variante `combo-qwen3-8b/` añade un adaptador LoRA sobre Qwen3-8B: las probabilidades OOS son la media de ambos modelos y las 10 intenciones provienen de Qwen3-8B. Usa su propia temperatura (2,257) y umbrales (OOS 0,3357, ask-back 0,9537), que no deben reutilizarse con el modelo base.

## Capacidades

- Clasificación de intenciones en vietnamita sobre 10 etiquetas de comercio electrónico: `cancel_order`, `checking`, `contact_support`, `modify_order`, `payment`, `product_issue`, `promotion`, `purchase`, `return_refund` y `shipping`.
- Detección de fuera de alcance en dos categorías: `ID-OOS` (relacionado con la tienda pero no soportado) y `OOD-OOS` (ajeno a la tienda).
- Modo `ask_back` con sugerencia de las tres intenciones más probables cuando la confianza es baja.
- Probabilidades calibradas mediante temperatura y umbrales ajustados sobre predicciones out-of-fold.
- Clasificación de un único mensaje en vietnamita, sin contexto conversacional previo.
- Variante combinada con Qwen3-8B (LoRA) para mejorar la precisión en intenciones a costa de mayor memoria.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento explícito; no es un modelo generativo.

## Casos de uso

- Enrutado de conversaciones en atención al cliente: el modelo clasifica cada mensaje entrante en una de las 10 intenciones y lo deriva al equipo correspondiente (devoluciones, pagos, envíos) sin invocar un LLM generativo, lo que reduce latencia y coste.
- Filtrado de mensajes fuera de tema en bandejas de entrada: con los umbrales OOS, los mensajes ajenos a la tienda (`OOD-OOS`) o no soportados (`ID-OOS`) se descartan o redirigen a un flujo genérico en lugar de clasificarse erróneamente.
- Sistemas de preguntas de aclaración: cuando `ask_back` se activa (en torno al 19,7 % de los mensajes en validación cruzada), la aplicación puede presentar las tres intenciones más probables para que el cliente desambigüe con un clic.
- Análisis de tickets históricos: procesar lotes de mensajes etiquetados para construir estadísticas de demanda por intención, detectar temas emergentes que caen en `ID-OOS` y priorizar el desarrollo de nuevas categorías.
- Preprocesado de pipelines de comercio conversacional: usar el modelo como primer filtro antes de un LLM generativo, evitando costes de inferencia en mensajes fuera de alcance o claramente clasificables.
- Control de calidad en centros de contacto: auditar conversaciones reales frente a las etiquetas asignadas por operadores y detectar discrepancias de forma automática.
- Integración en APIs de bajo coste: con unos 2 GB de memoria para el checkpoint `e5-large` y 128 tokens de longitud máxima, se puede desplegar en una única GPU de gama media junto a otros servicios.

## Benchmarks y rendimiento

Todas las cifras proceden de un conjunto propio de vietnamita (4.435 mensajes etiquetados, no publicado), en porcentaje. La validación cruzada agrupada de 5 folds reserva clústeres `ID-OOS` y temas `OOD-OOS` completos, de modo que se evalúan temas no vistos.

| Métrica | Media de 5 folds |
|---|---|
| Macro-F1 de tres vías (IS / `ID-OOS` / `OOD-OOS`) | 87,8 |
| Mensajes IS aceptados como dentro de alcance | 97,3 |
| Precisión de intención en mensajes IS aceptados | 90,0 |
| `ID-OOS` detectados como fuera de alcance | 89,5 (peor fold 77,4) |
| `OOD-OOS` detectados como fuera de alcance | 90,8 (peor fold 81,5) |
| Mensajes que activan `ask_back` | 19,7 |

Split de test separado (cinco modelos con la misma receta y semillas distintas, cada uno con clústeres `ID-OOS` reservados): macro-F1 de tres vías 91,28 ± 4,28 e intent top-1 91,32 ± 1,14. El autor advierte que este protocolo no es comparable con la tabla anterior.

Comparativa entre versiones sobre la misma validación cruzada:

| Métrica | `e5-large` solo | Con Qwen3-8B |
|---|---|---|
| Macro-F1 de tres vías | 87,8 | 90,8 |
| Mensajes IS aceptados | 97,3 | 98,0 |
| Precisión de intención en IS aceptados | 90,0 | 92,1 |
| `ID-OOS` detectados | 89,5 (peor fold 77,4) | 88,9 (peor fold 69,6) |
| `OOD-OOS` detectados | 90,8 (peor fold 81,5) | 93,4 (peor fold 80,8) |
| Mensajes con `ask_back` | 19,7 | 20,1 |

No constan resultados de benchmarks públicos estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para el checkpoint `e5-large` solo: unos 2 GB para los pesos en fp32; con cuantización a fp16 o int8 se reduce aproximadamente a 1 GB o 0,6 GB, aunque no se documentan cuantizaciones publicadas.
- VRAM estimada para la variante `combo-qwen3-8b`: unos 19 GB para los pesos de ambos modelos.
- GPU recomendadas: ninguna específica en la model card; para el checkpoint base basta cualquier GPU de gama media con 2-4 GB de VRAM, y para la variante combinada se requiere al menos 24 GB (A10, L4 24GB, RTX 3090/4090 o A100/H100).
- Cabe en GPU de consumo: sí para el checkpoint base (por ejemplo, RTX 3060, RTX 4060, RTX 4090); la variante combinada requiere GPUs de 24 GB o superiores.
- Opciones de despliegue: el autor indica que `pipeline()` y el widget de Inference no cargan el modelo por su estructura propia; se debe usar el script `intent_classifier.py` del repositorio con `torch` 2.11.0 y `transformers` 5.20.2. Para la variante combinada se usa `intent_classifier_combo.py` con `peft` y `accelerate`. No se documentan servidores de inferencia como vLLM, TGI o llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas frente a otros modelos de clasificación de intenciones en vietnamita en la información disponible. Una alternativa razonable del mismo autor y familia es el propio modelo base sin fine-tune, si bien no se reportan métricas para él en la model card.

| Modelo | Arquitectura | Contexto | Licencia | Rendimiento (macro-F1 3 vías, CV) |
|---|---|---|---|---|
| `phule777/viec-intent-e5-large` | Encoder transformer (e5-large) + cabeza lineal | 128 tokens | MIT | 87,8 |
| Variante `combo-qwen3-8b` | Encoder e5-large + LoRA sobre Qwen3-8B | 128 tokens para el encoder | MIT (adaptador; Qwen3-8B tiene su propia licencia) | 90,8 |
| Otros clasificadores de intención en vietnamita | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El checkpoint publicado se entrenó con los 4.435 mensajes completos, por lo que no dispone de conjunto de test propio; las métricas reportadas son estimaciones ligeramente optimistas, ya que el número de épocas se eligió sobre los folds reservados.
- Los temas `ID-OOS` no vistos son el punto débil: algunos mensajes relacionados con la tienda pero fuera de las intenciones soportadas se aceptan como dentro de alcance, con alta variabilidad entre temas.
- Confusión posible entre `modify_order` y `purchase`, por ejemplo cuando un cliente desea hacer un pedido parecido a uno anterior.
- Clasifica un único mensaje en vietnamita sin contexto conversacional previo; no se han probado otros idiomas ni dominios.
- Los umbrales están ajustados a los datos del autor y deben recalibrarse antes de usar el modelo con tráfico distinto.
- La variante con Qwen3-8B usa temperatura y umbrales propios; reutilizar los del modelo base produce resultados incorrectos. Además, la licencia del adaptador no exime de cumplir la licencia de Qwen3-8B.
- Riesgo de deriva en producción: el modelo no dispone de un mecanismo de abstinencia más allá de `ask_back` y de los umbrales OOS; los mensajes ambiguos en las clases de intención pueden clasificarse con confianza alta sin serlo.
- Sin datos publicados de sesgos, alucinaciones (no aplica a un clasificador) ni comportamientos en dominios ajenos al comercio electrónico vietnamita.
- Tamaño del repositorio de 2,4 GB, condicionado por la variante `combo-qwen3-8b`; el checkpoint base ocupa del orden de 2 GB.
- El modelo no tiene descargas ni valoraciones al día de la fecha, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/phule777/viec-intent-e5-large
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-large
- Qwen3-8B (variante combinada): https://huggingface.co/Qwen/Qwen3-8B
- Repositorio incluido en el modelo: carpeta con `encoder/`, `tokenizer/`, `head.pt`, `meta.json`, `parity.json`, `intent_classifier.py` y `combo-qwen3-8b/`
