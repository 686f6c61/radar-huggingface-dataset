# veripazari/turkish-base-bert-capitalization-correction

## Resumen

El modelo `veripazari/turkish-base-bert-capitalization-correction` es un modelo de clasificación de tokens (token classification) basado en BERT, especializado en la corrección automática de mayúsculas y minúsculas en texto turco. Lo desarrolla originalmente el grupo ytu-ce-cosmos y ha sido reempaquetado y archivado por VeriPazarı con documentación traducida al turco. Resuelve un problema muy concreto del procesamiento del lenguaje natural en turco: la reconstrucción de la capitalización correcta en textos que han sido normalizados a minúsculas (por ejemplo, transcripciones ASR, texto de entrada de usuario o corpus preprocesados).

El modelo se construye sobre `ytu-ce-cosmos/turkish-base-bert-uncased`, un BERT base entrenado específicamente para turco. Con 110.029.059 parámetros, se enmarca en la categoría de modelos BERT base (arquitectura transformer encoder de 12 capas). Su función es etiquetar cada token con una de tres clases (`one` para capitalización inicial, `cap` para mayúsculas completas y el resto para minúsculas), lo que permite reconstruir la forma canónica del texto.

Es relevante porque forma parte de un pipeline más amplio de restauración de texto turco: junto con el modelo hermano `turkish-base-bert-punctuation-correction`, permite convertir texto plano sin mayúsculas ni puntuación en texto legible y bien formado. Ambos modelos se publicaron en el artículo "Scaling BERT Models for Turkish Automatic Punctuation and Capitalization Correction" (ASYU 2024).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base) |
| Parametros totales | 110.029.059 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (BERT base estándar, típicamente 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y TF) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors, TensorFlow (tf) |

## Arquitectura y entrenamiento

El modelo es un BERT base (transformer encoder con atención bidireccional) adaptado a clasificación de tokens. Parte del checkpoint `ytu-ce-cosmos/turkish-base-bert-uncased`, un BERT entrenado desde cero para turco, y se afina sobre una tarea de etiquetado secuencial donde cada token recibe una etiqueta de capitalización. La innovación principal no está en la arquitectura, sino en el pipeline de preprocesado y postprocesado que acompaña al modelo: el texto se normaliza (se eliminan signos, se convierte la `I` mayúscula turca a `ı`, se pasa a minúsculas) antes de la inferencia, y luego se reconstruye la capitalización token a token, incluyendo el manejo de subpalabras (prefijos `##`).

El entrenamiento se enmarca en el trabajo de Kesgin et al. (2023) sobre modelos BERT turcos de tamaño tiny a medium, y en el artículo de Saoud et al. (2024) sobre escalado de modelos BERT para corrección automática de puntuación y capitalización en turco. No se especifican en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (poco habituales en tareas de etiquetado). El modelo fue entrenado con apoyo de Google TensorFlow Research Cloud (TPU).

## Capacidades

- Clasificación de tokens para corrección de capitalización en turco: distingue entre minúsculas, capitalización inicial (`one`) y mayúsculas completas (`cap`).
- Reconstrucción de texto normalizado: integrado en un pipeline que devuelve el texto con mayúsculas correctas a partir de una versión en minúsculas.
- Manejo de subpalabras: el código de ejemplo gestiona tokens con prefijo `##` para reconstruir palabras completas en mayúsculas.
- Integración con el modelo de puntuación `turkish-base-bert-punctuation-correction` para un pipeline end-to-end de restauración de texto.
- Capacidad multilingüe: limitada al turco (entrenado específicamente para este idioma).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de etiquetado, no generativo.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Restauración de transcripciones ASR: los sistemas de reconocimiento de voz en turco suelen producir texto sin mayúsculas ni puntuación; este modelo, junto con el de puntuación, reconstruye la forma canónica para su publicación o archivado.
- Normalización de texto de entrada de usuario: en formularios, chats o comentarios donde el usuario escribe todo en minúsculas, el modelo puede restaurar la capitalización para presentación o indexación.
- Preprocesado para motores de búsqueda: la capitalización correcta mejora la coincidencia de entidades nombradas y la calidad de los índices en turco.
- Limpieza de corpus para entrenamiento de modelos: textos extraídos de web o de OCR que han perdido mayúsculas pueden restaurarse antes de usarse como datos de entrenamiento.
- Corrección editorial automatizada: en pipelines de publicación de contenido turco, el modelo detecta y corrige capitalización inconsistente en artículos o informes.
- Integración en herramientas de accesibilidad: para usuarios que escriben en minúsculas por rapidez o por discapacidad motora, el modelo restaura la forma correcta del texto antes de enviarlo.
- Enriquecimiento de datos para NLP: etiquetar capitalización permite generar pares de datos (texto normalizado, texto restaurado) útiles para tareas de aumento de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 110 millones de parámetros; en fp32 ocupa aproximadamente 440 MB, en fp16 unos 220 MB y en int8 unos 110 MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque para este tamaño no se necesita hardware de gama alta.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU consumer modernas e incluso en CPU para lotes pequeños.
- Opciones de despliegue: transformers (pipeline `ner`), TensorFlow, ONNX Runtime, y potencialmente llama.cpp no aplica (no es un modelo generativo). vLLM y TGI no están orientados a token classification, aunque podrían adaptarse.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, la inferencia en GPU es de milisegundos por secuencia corta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| veripazari/turkish-base-bert-capitalization-correction | 110 M | no disponible | Capitalización turca | MIT | Hugging Face |
| ytu-ce-cosmos/turkish-base-bert-punctuation-correction | no disponible | no disponible | Puntuación turca | no disponible | Hugging Face |
| ytu-ce-cosmos/turkish-base-bert-uncased | no disponible | no disponible | BERT base turco | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Especializado exclusivamente en turco: no funciona correctamente con otros idiomas.
- No es un modelo generativo: no puede producir texto libre, solo etiquetas por token.
- Depende del preprocesado correcto: el pipeline de ejemplo requiere normalizar el texto (minúsculas, eliminación de signos, conversión de `I` a `ı`) antes de la inferencia; un preprocesado incorrecto degrada los resultados.
- Riesgo de errores en nombres propios poco frecuentes o en texto con abreviaturas: el modelo puede fallar en la detección de mayúsculas en entidades raras.
- No se han publicado métricas de evaluación en la información disponible, por lo que no se puede cuantificar su precisión real.
- Licencia MIT: permite uso comercial, pero se recomienda citar el trabajo original (Saoud et al., 2024; Kesgin et al., 2023).
- El repositorio es un reempaquetado de VeriPazarı; para la versión canónica y posibles actualizaciones, conviene consultar el repositorio original de ytu-ce-cosmos.

## Enlaces

- Hugging Face: https://huggingface.co/veripazari/turkish-base-bert-capitalization-correction
- Repositorio original: https://huggingface.co/ytu-ce-cosmos/turkish-base-bert-capitalization-correction
- Modelo de puntuación complementario: https://huggingface.co/ytu-ce-cosmos/turkish-base-bert-punctuation-correction
- Modelo base: https://huggingface.co/ytu-ce-cosmos/turkish-base-bert-uncased
- Paper (ASYU 2024): Saoud, Alomeyr, Amasyali, Kesgin, "Scaling BERT Models for Turkish Automatic Punctuation and Capitalization Correction"
- Paper (arXiv 2307.14134): Kesgin, Yuce, Amasyali, "Developing and Evaluating Tiny to Medium-Sized Turkish BERT Models"
- Plataforma del reempaquetado: https://veripazari.com.tr
- Google TensorFlow Research Cloud: https://sites.research.google/trc/about/
