# pambifreeman404/hinglish-scam-detector

## Resumen

Hinglish-scam-detector es un modelo de clasificación de texto basado en BERT, desarrollado por el usuario pambifreeman404, que fine-tunea el modelo base HingBERT de L3Cube-Pune para etiquetar mensajes cortos (estilo SMS, en inglés o en hinglish con escritura latina) como "no deseados" (estafa o spam promocional) o "legítimos". El modelo resuelve el problema de la detección de spam y estafas en entornos de código mixto hindi-inglés, un caso infrarepresentado en los clasificadores convencionales de spam entrenados solo en inglés.

Con 109.483.778 parámetros y un tamaño de repositorio de 0,4 GB, el modelo se presenta explícitamente como una demo de investigación y educación, no como un producto de seguridad. Su relevancia actual radica en que aborda la detección de smishing y spam en hinglish, un idioma híbrido ampliamente usado en la India y en comunidades de diáspora, donde los modelos de clasificación estándar tienen un rendimiento limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder, fine-tune de HingBERT) |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; no especificada en la ficha) |
| Tipos de cuantizacion | no disponible (pesos safetensors; cuantizacion no documentada) |
| Idiomas soportados | en, hi (hinglish en escritura latina) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune de HingBERT (L3Cube-Pune), un transformer encoder tipo BERT adaptado a código mixto hindi-inglés. La tarea es clasificación binaria de secuencias: etiqueta 1 para mensajes no deseados (estafa o spam promocional) y etiqueta 0 para mensajes legítimos. Antes de la inferencia se aplica un normalizador simple que deshace letras espaciadas, patrones `a_b_c` y leetspeak.

Los datos de entrenamiento provienen de una mezcla pública de mensajes en inglés y hinglish compilados en `sidzzz07/scamshield-dataset`, complementada con 222 ejemplos dirigidos (alertas legítimas y enlaces, avisos de estafa, enlaces falsos similares a los reales) generados con un LLM y repetidos 5 veces. Las filas de hinglish de esa mezcla son en gran medida sintéticas o generadas por plantillas, y la fuente de plantillas se limitó a 3 mensajes por frase subyacente. El split se realizó manteniendo juntos los grupos de casi-duplicados. No se documenta el número total de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Clasificación binaria de mensajes cortos (estilo SMS) en inglés y hinglish: no deseado (estafa o promo) frente a legítimo.
- Procesamiento de texto en escritura latina con código mixto hindi-inglés.
- Normalización previa de texto: deshace letras espaciadas, patrones `a_b_c` y leetspeak.
- Integración con la librería transformers y pipeline `text-classification`.
- Compatible con Text Embeddings Inference y endpoints.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales (visión, audio).
- No distingue entre spam promocional y estafa: ambos caen en la clase "no deseado".

## Casos de uso

- Filtrado previo de SMS en aplicaciones de mensajería: el modelo puede clasificar mensajes entrantes en inglés o hinglish antes de mostrarlos, usando la etiqueta de no deseado como señal para marcar o mover a una carpeta de spam, siempre con revisión humana.
- Moderación de comentarios y mensajes en comunidades de la diáspora india: permite detectar mensajes promocionales o fraudulentos en hinglish, un idioma que los clasificadores solo-inglés no cubren bien.
- Investigación académica sobre detección de smishing en código mixto: sirve como línea base reproducible (seed 42, normalización incluida) para comparar enfoques en hinglish.
- Análisis de corpus de mensajes para estudios de seguridad: permite etiquetar grandes volúmenes de SMS o mensajes de chat y cuantificar la prevalencia de spam y estafa por idioma.
- Prototipado de asistentes de alerta al usuario: el modelo puede señalar mensajes sospechosos en una demo o prueba de concepto, con la advertencia de que no es un producto de seguridad.
- Evaluación de pipelines de normalización de texto: al incluir un normalizador explícito, sirve para medir el impacto del preprocesado (letras espaciadas, leetspeak) en la precisión de clasificación.

## Benchmarks y rendimiento

Resultados publicados en la model card (todos sobre conjuntos held-out; 1 = no deseado):

| Conjunto | Mensajes | Recall | Tasa de falsas alarmas | Balanced accuracy |
|---|---|---|---|---|
| Test público (familias de plantillas limitadas) | 1.384 (1.196 inglés + 188 hinglish) | 0,971 | 0,052 | 0,960 |
| Gold v1 (asistido por LLM, deliberadamente difícil) | 326 | 0,814 | 0,161 | 0,827 |
| dev_hard (60 mensajes reales) | 60 | 0,875 | 0,556 | 0,660 |

Los datos corresponden al modelo seed-42 con normalización. Promediado sobre 3 semillas, la balanced accuracy fue de aproximadamente 0,82 en gold y 0,63 en dev_hard. Los intervalos de confianza en gold son de aproximadamente ±0,05; dev_hard solo tiene 60 mensajes, por lo que debe tratarse como indicativo.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,4-0,5 GB en fp32 para los 109 M de parámetros; menos de 0,25 GB en fp16 o cuantización de 8 bits.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es más que suficiente; también funciona en CPU para volúmenes moderados.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers, Text Embeddings Inference (TEI), endpoints de Hugging Face; no se documenta soporte para vLLM, llama.cpp ni Ollama (no son formatos GGUF).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hinglish-scam-detector | 109,5 M | no disponible | Clasificación spam/estafa en hinglish | cc-by-4.0 | Hugging Face |
| l3cube-pune/hing-bert (base) | no disponible en la ficha | no disponible | Modelo base BERT hinglish | cc-by-4.0 | Hugging Face |
| Clasificadores SMS spam solo-inglés (p. ej. basados en BERT) | ~110 M | ~512 tokens típicos | Clasificación spam en inglés | variable | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, tarea y licencia.

## Limitaciones y advertencias

- En 60 mensajes reales, 20 de 36 mensajes legítimos (56%) fueron marcados como no deseados, principalmente recordatorios de servicios con tono oficial (a menudo en hinglish), avisos de operadores y fintech, y advertencias de estafa; algunos eran mensajes de marketing cerca del límite de la definición de "no deseado". Las estafas se detectaron bien (21 de 24).
- Los datos públicos de entrenamiento en hinglish son en su mayoría sintéticos y el conjunto gold está asistido por LLM, por lo que el rendimiento en el mundo real es probablemente inferior a la cifra de gold.
- Los mensajes promocionales y las estafas forman una sola clase; el modelo no los distingue.
- No maneja caracteres Unicode similares (look-alike), caracteres ocultos ni texto en imágenes.
- Los datos de entrenamiento contienen algunos mensajes mal etiquetados (citas reenviadas, saludos etiquetados como spam).
- Restricciones de licencia: la licencia cc-by-4.0 se aplica a los pesos; la compilación ScamShield redistribuye datasets upstream (por ejemplo, UCI SMS Spam Collection y un dataset público de smishing) cuyos términos propios no figuran en su página. Hay que revisar los términos upstream antes de reutilizar los datos de entrenamiento.
- Uso previsto: investigación y educación. No es un producto de seguridad; no debe usarse para bloquear mensajes automáticamente ni para decisiones legales o de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pambifreeman404/hinglish-scam-detector
- Demo (Space): https://huggingface.co/spaces/pambifreeman404/hinglish-scam-detector-demo
- Modelo base HingBERT: https://huggingface.co/l3cube-pune/hing-bert
- Dataset de entrenamiento: https://huggingface.co/datasets/sidzzz07/scamshield-dataset
- Paper de HingBERT (Nayak & Joshi, 2022, WILDRE-6, LREC 2022): https://aclanthology.org/2022.wildre-1.2
