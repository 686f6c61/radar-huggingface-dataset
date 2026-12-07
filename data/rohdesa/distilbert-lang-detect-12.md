# rohdesa/distilbert-lang-detect-12

## Resumen

distilbert-lang-detect-12 es un modelo de clasificación de texto derivado de distilbert-base-multilingual-cased, publicado por el usuario rohdesa en Hugging Face. Su propósito es la detección automática del idioma en fragmentos cortos de texto (short snippets), un caso de uso especialmente sensible porque los clasificadores de idioma suelen fallar cuando disponen de pocas palabras de contexto. El autor indica que fue entrenado sobre frases de Wikipedia depuradas y que detecta 12 idiomas, aunque no especifica cuáles en la información disponible.

Arquitectura y tamaño: al derivar de DistilBERT multilingüe, se trata de un transformer encoder destilado de BERT, con aproximadamente 135 millones de parámetros (cifra estándar de la familia DistilBERT; no confirmada explícitamente en la model card). La ventana de contexto típica de esta arquitectura es de 512 tokens, aunque el modelo está pensado para fragmentos mucho más cortos. La relevancia actual del modelo es limitada: se trata de un checkpoint recién creado, con cero descargas y cero likes en el momento de la consulta, y con una model card mínima que solo aporta la pérdida de evaluación (0,22).

La licencia MIT facilita su uso comercial e integración en pipelines, pero la ausencia de documentación sobre el dataset, los idiomas concretos y las métricas por clase obliga a validarlo empíricamente antes de llevarlo a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT) |
| Parametros totales | ~66 millones (cifra estandar de DistilBERT; no confirmada en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (maximo arquitectonico de DistilBERT; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (compatible con cuantizacion dinamica de PyTorch y ONNX en la practica) |
| Idiomas soportados | 12 idiomas segun el autor, sin listado explicito |
| Licencia | MIT |
| Formato de pesos | safetensors / PyTorch (formato estandar de transformers; no detallado en la model card) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de distilbert-base-multilingual-cased para clasificación de secuencias (pipeline text-classification). DistilBERT es un transformer encoder con 6 capas, destilado del BERT-base multilingüe, que conserva aproximadamente el 97 % del rendimiento de BERT con un 40 % menos de parámetros y una inferencia un 60 % más rápida. La cabeza de clasificación se entrena para predecir la etiqueta de idioma a partir del token [CLS].

Según la model card, el entrenamiento se realizó sobre frases de Wikipedia depuradas ("cleaned Wikipedia sentences") y el modelo reporta una pérdida de evaluación de 0,22. No se especifican el número de ejemplos, la composición del dataset, el reparto train/validation/test, la lista exacta de los 12 idiomas, ni si se aplicaron técnicas de aumento de datos o balanceo de clases. Tampoco se documenta el uso de RLHF ni de DPO, algo esperable en un clasificador de este tipo. La innovación declarada es el enfoque en fragmentos cortos, que es precisamente donde los detectores de idioma basados en vocabulario y n-gramas rinden peor.

## Capacidades

- Clasificación de idioma en fragmentos cortos de texto (el caso de uso declarado por el autor).
- Detección entre 12 idiomas, aunque el listado concreto no está publicado.
- Clasificación de texto de propósito general vía pipeline de transformers (text-classification).
- Inferencia rápida y ligera gracias a la arquitectura destilada.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- No soporta tool calling ni function calling: es un clasificador, no un modelo generativo.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Capacidades multilingües limitadas a los 12 idiomas de entrenamiento, sin garantía fuera de ellos.

## Casos de uso

- Enrutamiento de idioma en pipelines de NLP: clasificar cada consulta entrante para dirigirla al modelo o al recurso adecuado (por ejemplo, un modelo de traducción o un agente específico por idioma), aprovechando la velocidad de un encoder destilado.
- Moderación de contenido multilingüe: etiquetar el idioma de comentarios y mensajes cortos antes de aplicar reglas o filtros específicos por comunidad lingüística.
- Preprocesado de datasets: anotar automáticamente el idioma de grandes volúmenes de frases cortas extraídas de web o redes sociales para construir corpus filtrados por lengua.
- Detección de idioma en formularios y atención al cliente: identificar el idioma de un mensaje breve del usuario para activar respuestas o plantillas en la lengua correcta.
- Filtrado de ruido en pipelines de scraping: descartar fragmentos que no están en el idioma objetivo antes de alimentar un modelo mayor, reduciendo coste computacional.
- Clasificación en dispositivos con recursos limitados: al ser un modelo pequeño, puede ejecutarse en CPU o en GPUs de gama baja para tareas de etiquetado en tiempo real.
- Análisis de logs y telemetría: detectar el idioma de cadenas cortas registradas en sistemas distribuidos para segmentar analíticas por región.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta una pérdida de evaluación de 0,22, sin precisar el conjunto de validación ni la métrica de accuracy por idioma.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3-0,6 GB en fp32 para el modelo completo (~66 M de parámetros), y menos de 0,2 GB con cuantización dinámica int8.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100 ni H100. Una RTX 4090, RTX 3090 o incluso una T4 sobran para el despliegue.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU con latencias de milisegundos por fragmento.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, Hugging Face Inference Endpoints, FastAPI con torch, y exportación a llama.cpp no aplica (no es un modelo generativo). vLLM y TGI no están pensados para clasificadores de este tamaño, aunque TGI podría servir con configuración específica.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por la arquitectura, se espera un throughput de miles de fragmentos por segundo en GPU y cientos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| distilbert-lang-detect-12 | ~66 M | 512 tokens | Detección de idioma (12 idiomas) | MIT | Hugging Face |
| papluca/xlm-roberta-base-language-detection | ~278 M | 512 tokens | Detección de idioma (20 idiomas) | MIT | Hugging Face |
| facebook/fasttext-language-identification | ~no disponible | no aplica (n-gramas) | Detección de idioma (170+ idiomas) | MIT | Hugging Face / fastText |
| distilbert-base-multilingual-cased | ~135 M | 512 tokens | Modelo base multilingüe | Apache 2.0 | Hugging Face |

La comparativa se basa en características públicas de los modelos alternativos; no se dispone de métricas comparativas de rendimiento para distilbert-lang-detect-12.

## Limitaciones y advertencias

- Model card mínima: no se documentan los 12 idiomas concretos, el dataset de entrenamiento ni las métricas por clase, lo que impide evaluar su cobertura real.
- Sin descargas ni validación comunitaria: cero descargas y cero likes en el momento de la consulta, por lo que no hay evidencia externa de su calidad.
- Riesgo de sesgo hacia los idiomas y dominios presentes en Wikipedia, que no representan el registro coloquial, el argot ni el texto de redes sociales.
- Riesgo de confusión en fragmentos muy cortos o en lenguas cercanas (por ejemplo, español y portugués, o lenguas eslavas), algo inherente a la tarea.
- Riesgo de alucinación no aplica en sentido estricto (es un clasificador), pero sí de clasificaciones erróneas con alta confianza.
- Licencia MIT: permite uso comercial sin restricciones, pero sin garantías por parte del autor.
- No apto para generación de texto, razonamiento, código ni tareas conversacionales.
- Recomendación: validar con un conjunto propio antes de producción, dado que la pérdida de 0,22 no viene acompañada de accuracy ni de matriz de confusión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rohdesa/distilbert-lang-detect-12
- Modelo base: https://huggingface.co/distilbert/distilbert-base-multilingual-cased
- Documentación de DistilBERT (paper): https://arxiv.org/abs/1910.01108
- Documentación de transformers: https://huggingface.co/docs/transformers
