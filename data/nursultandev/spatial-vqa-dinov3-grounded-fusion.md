# nursultandev/spatial-vqa-dinov3-grounded-fusion

## Resumen

El modelo `spatial-vqa-dinov3-grounded-fusion` es un sistema de respuesta visual a preguntas (VQA) especializado en razonamiento espacial, desarrollado por el usuario independiente nursultandev. Resuelve una tarea acotada: dada una fotografía y una pregunta en inglés, selecciona una respuesta corta entre un vocabulario cerrado de 1.833 clases extraído del conjunto de datos GQA. No genera texto libre, sino que actúa como un clasificador de respuestas sobre un espacio finito.

Técnicamente combina dos codificadores congelados: un backbone visual DINOv3 ViT-B/16 (de Meta) y un codificador de texto RoBERTa-base (de Facebook AI), unidos mediante una cabeza de fusión con dos bloques de atención cruzada bidireccional de 384 dimensiones. El sistema completo suma 24.195.113 parámetros, de los cuales 10.018.217 corresponden a la cabeza de fusión y 14.175.744 a las dos capas de RoBERTa adaptadas (capas 10 y 11).

Es relevante como ejemplo de arquitectura de fusión multimodal ligera y de bajo coste computacional para tareas de razonamiento espacial, con resultados medidos en GQA balanced test-dev (57,26% de exactitud global y 68,89% en el subconjunto espacial) y en el benchmark de transferencia What'sUp (73,11% de exactitud balanceada). El modelo tiene cero descargas y cero likes en el momento de la consulta, lo que indica que es un artefacto de investigación reciente y sin validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fusión multimodal: DINOv3 ViT-B/16 (visión, congelado) + RoBERTa-base (texto, capas 10 y 11 ajustadas) + cabeza de fusión con 2 bloques de atención cruzada bidireccional de 384 dimensiones |
| Parametros totales | 24.195.113 (10.018.217 cabeza de fusión + 14.175.744 capas de texto adaptadas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 tokens de RoBERTa para la pregunta (incluyendo tokens especiales); imagen redimensionada a 384 × 384 con rejilla de 24 × 24 (576 características visuales) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible para el modelo; el backbone DINOv3 requiere aprobación de Meta y se rige por la licencia DINOv3 |
| Formato de pesos | safetensors (model.safetensors) + answers.json + fusion_config.json |

## Arquitectura y entrenamiento

La arquitectura es un sistema de fusión tardía con atención cruzada. El codificador visual DINOv3 ViT-B/16 procesa la imagen a 384 × 384 y produce 576 características sobre una rejilla de 24 × 24. El codificador de texto RoBERTa-base procesa la pregunta (hasta 64 tokens) y se ajustan únicamente las capas 10 y 11. Una cabeza de fusión de 10 millones de parámetros, compuesta por dos bloques de atención cruzada bidireccional de 384 dimensiones, combina ambas modalidades y alimenta un clasificador de 1.833 vías que devuelve la respuesta con mayor puntuación.

El entrenamiento se realizó en dos etapas sobre 943.000 preguntas de entrenamiento de GQA. En la primera etapa (tres épocas) ambos codificadores permanecieron congelados y solo se entrenó la cabeza. En la segunda etapa (tres épocas) se entrenaron la cabeza y las capas 10 y 11 de RoBERTa, manteniendo el codificador visual congelado en todo momento. La función de pérdida principal fue entropía cruzada sobre la respuesta; adicionalmente, para las frases anotadas se aplicó una pérdida auxiliar con coeficiente 0,1 que alinea la atención palabra-a-parche del primer bloque con la región de solapamiento entre cada parche y la caja delimitadora del objeto. El checkpoint publicado se seleccionó por exactitud en validación de GQA, con la exactitud espacial y la época más temprana como criterios de desempate sucesivos. Las cajas delimitadoras solo se usan como supervisión durante el entrenamiento, no en inferencia.

## Capacidades

- Respuesta visual a preguntas en inglés sobre una imagen, seleccionando una respuesta entre 1.833 clases del vocabulario GQA.
- Razonamiento espacial: relaciones como "a la izquierda de", "encima de", "detrás de", con un subconjunto espacial evaluado en GQA (68,89% de exactitud).
- Comprensión de relaciones entre objetos y atributos dentro de escenas fotográficas.
- Transferencia a otros conjuntos con vocabulario fijo: evaluación en What'sUp A+B con 73,11% de exactitud balanceada en pares opuestos del mismo eje.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es multilingüe: solo inglés.
- No tiene modo de razonamiento explícito (thinking mode), ni visión generativa, ni audio.
- No genera texto libre: la salida es siempre una clase del vocabulario cerrado.

## Casos de uso

- Evaluación de razonamiento espacial en investigación: el modelo sirve como baseline ligero para medir hasta qué punto una arquitectura de fusión con backbone congelado captura relaciones espaciales, comparando con modelos generativos de mayor tamaño sobre el subconjunto espacial de GQA.
- Anotación asistida de relaciones espaciales en datasets: dado un conjunto de imágenes con preguntas predefinidas, el modelo puede predecir respuestas de forma masiva y barata para tareas de etiquetado de relaciones objeto-objeto.
- Sistemas de accesibilidad para descripción de escenas: integrado en una tubería que formule preguntas espaciales sobre una imagen (por ejemplo, "¿qué hay a la izquierda de la bicicleta?"), el modelo devuelve respuestas cortas que pueden convertirse en texto para usuarios con discapacidad visual.
- Verificación de pipelines de visión-lenguaje: por su tamaño reducido (24,2 M de parámetros) y su vocabulario cerrado, es útil como componente de test en sistemas que necesitan comprobar la coherencia de un módulo de razonamiento visual antes de desplegar modelos mayores.
- Robótica educativa y de bajo coste: en entornos con restricciones de cómputo, el modelo puede ejecutarse en CPU o GPU modesta para responder preguntas espaciales sobre imágenes capturadas por una cámara fija, como parte de un bucle de percepción simple.
- Investigación en alineación atención-región: la pérdida auxiliar de alineación palabra-parche con cajas delimitadoras lo convierte en un banco de pruebas para estudiar cómo la supervisión de regiones afecta a la atención cruzada en modelos multimodales pequeños.

## Benchmarks y rendimiento

| Evaluación | Métrica | Resultado |
|---|---|---:|
| GQA balanced test-dev, todas las preguntas | Exactitud de respuesta exacta | 7.202 / 12.578 · 57,26% |
| GQA balanced test-dev, subconjunto espacial | Exactitud de respuesta exacta | 1.712 / 2.485 · 68,89% |
| What'sUp A+B, pares opuestos del mismo eje | Exactitud balanceada | 73,11% |

La evaluación de What'sUp utiliza 1.640 juicios binarios sobre 820 fotografías, con vocabulario de respuestas fijo y la misma decodificación de vocabulario completo que en GQA. No se han publicado en la información disponible resultados comparativos con otros modelos en forma de tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo (cabeza de fusión + capas de texto adaptadas) ocupa aproximadamente 0,1 GB en FP32; sumando los backbones DINOv3 ViT-B/16 y RoBERTa-base, el consumo total en FP32 se estima en torno a 1-2 GB, aunque no se proporciona una cifra oficial.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; se puede usar RTX 3060, RTX 4090, A100 o H100 sin problema. El cuello de botella es el backbone visual, no la cabeza de fusión.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con 4 GB o más; también es viable en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: el autor proporciona un paquete Python (`spatial_vqa.predict`) con instalación vía pip (`.[fusion]`). No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI; el formato safetensors y la naturaleza de clasificador cerrado hacen que estas herramientas no sean directamente aplicables.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| spatial-vqa-dinov3-grounded-fusion | 24,2 M (cabeza + capas texto) | 64 tokens texto, 384×384 imagen | VQA espacial con vocabulario cerrado (1.833 clases) | No disponible; backbone DINOv3 con licencia de Meta | Hugging Face, requiere aprobación para DINOv3 |
| Modelos VQA generativos tipo BLIP-2 / LLaVA | Cientos de millones a miles de millones | Mayor (texto libre) | VQA generativa de texto libre | Varía (a menudo Apache 2.0 o similar) | Hugging Face |
| Modelos de fusión ligera tipo ViLT | ~100 M | Limitado | VQA y tareas multimodales | Varía | Hugging Face |

No se dispone de datos comparativos de rendimiento entre este modelo y alternativas en la información proporcionada; la comparativa anterior es cualitativa y basada en categorías generales, no en mediciones directas.

## Limitaciones y advertencias

- El vocabulario de salida está cerrado a 1.833 clases de GQA; el modelo no puede responder preguntas cuya respuesta no esté en ese vocabulario.
- Solo soporta inglés; no hay capacidades multilingües.
- La longitud de la pregunta está limitada a 64 tokens de RoBERTa; preguntas más largas se truncan.
- La imagen se redimensiona directamente a 384 × 384, lo que puede perder detalle en escenas con objetos pequeños.
- Riesgo de sesgo heredado de GQA y de los backbones DINOv3 y RoBERTa-base; no se documentan análisis de sesgo específicos.
- Riesgo de alucinación limitado por el vocabulario cerrado, pero el modelo puede seleccionar una clase incorrecta con alta confianza; no se proporcionan calibraciones de probabilidad.
- La licencia del modelo no está disponible; el uso comercial queda condicionado a la licencia del backbone DINOv3 de Meta, que requiere aprobación y tiene términos específicos.
- El acceso al backbone visual DINOv3 requiere aprobación de Meta en Hugging Face; sin esa aprobación el modelo no se puede ejecutar.
- El modelo tiene cero descargas y cero likes, sin validación externa ni reportes de la comunidad.
- No se han publicado análisis de robustez ante dominios distintos de GQA y What'sUp.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nursultandev/spatial-vqa-dinov3-grounded-fusion
- Código y evaluación: https://github.com/nursultanamanzholdev/Spatial-VQA-Project/tree/f0256a41b031d27163492629341bbb119625ba38
- RoBERTa-base: https://huggingface.co/FacebookAI/roberta-base
- DINOv3 ViT-B/16: https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license/
- Dataset GQA: https://cs.stanford.edu/people/dorarad/gqa/
- Dataset What'sUp: https://github.com/amitakamath/whatsup_vlms
