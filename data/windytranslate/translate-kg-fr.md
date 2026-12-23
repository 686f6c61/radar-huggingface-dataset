# WindyTranslate/translate-kg-fr

## Resumen

WindyTranslate/translate-kg-fr es un modelo de traducción automática neuronal especializado en la dirección kikongo (kg) a francés (fr), publicado por Windstorm Labs dentro de su catálogo abierto WindyTranslate. Se trata de un fine-tune mediante LoRA fusionado sobre el modelo base Helsinki-NLP/opus-mt-kg-fr, que emplea la arquitectura Marian (transformer encoder-decoder para secuencias) con aproximadamente 69 millones de parámetros.

El modelo resuelve la traducción de un par de idiomas de bajos recursos: el kikongo, lengua bantú hablada en la República Democrática del Congo, Angola y la República del Congo, hacia el francés. Su relevancia radica en que amplía la disponibilidad de traducción automática para una lengua africana con escasos recursos digitales, aunque los propios resultados de evaluación del autor indican un rendimiento limitado.

El repositorio contiene un único build en formato safetensors, cargable directamente con la librería transformers mediante AutoModelForSeq2SeqLM, con un tamaño de repositorio de 0,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parametros totales | 69.218.040 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en este repositorio (el autor menciona builds CTranslate2 INT8 fuera del repo) |
| Idiomas soportados | Kikongo (kg) como origen y frances (fr) como destino |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Marian, un transformer encoder-decoder diseñado específicamente para traducción automática, heredado del modelo Helsinki-NLP/opus-mt-kg-fr. El modelo original fue entrenado por el grupo de investigación de la Universidad de Helsinki (Language Technology Research Group) usando el corpus OPUS, una colección de textos paralelos multilingües.

Windstorm Labs no entrenó el modelo original, sino que aplicó un fine-tune con LoRA sobre datos de corpus paralelos y fusionó los pesos resultantes en los pesos base. Según la model card, el método se denomina "windy-hallmark" y modificó 36 de los 254 tensores del modelo, con un delta máximo absoluto de peso de 6,778e-05. El autor verificó tensor por tensor frente al original el 26 de julio de 2026. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Traducción automática de texto de kikongo a francés en una única dirección.
- Generación de texto secuencia a secuencia mediante el pipeline de traducción de transformers.
- Carga directa con AutoTokenizer y AutoModelForSeq2SeqLM.
- Compatible con endpoints de inferencia (tag endpoints_compatible).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada exclusivamente al par kg-fr.

## Casos de uso

- Traducción de documentos administrativos y legales en la República Democrática del Congo: el modelo puede traducir textos de kikongo a francés para su uso en contextos oficiales donde el francés es lengua administrativa, aunque debe revisarse por su calidad limitada.
- Localización de contenido web y aplicaciones: integración en pipelines de traducción automática para convertir contenido en kikongo a francés antes de su publicación, aprovechando la carga sencilla con transformers.
- Atención al ciudadano en servicios públicos: apoyo a la comunicación entre hablantes de kikongo y personal francófono en oficinas de atención, con supervisión humana dado el rendimiento limitado.
- Procesamiento de corpus para investigación lingüística: generación de traducciones preliminares de textos en kikongo para estudios comparativos o construcción de datasets paralelos, siempre con validación posterior.
- Traducción de comunicados sanitarios o humanitarios: conversión rápida de mensajes en kikongo a francés en contextos de ONG y organismos internacionales que operan en África central.
- Integración en sistemas de traducción asistida por ordenador (CAT): uso como motor de sugerencias en herramientas de traducción profesional donde un traductor humano revisa y corrige la salida del modelo.
- Prototipado de aplicaciones de traducción: gracias a su tamaño reducido (69 millones de parámetros, 0,3 GB), puede desplegarse en entornos con recursos limitados para pruebas de concepto.

## Benchmarks y rendimiento

| Benchmark | chrF++ | BLEU | Banda |
|---|---:|---:|---|
| FLORES-200 dev, 48 frases (kikongo → frances) | 20,81 | 3,00 | Limitada |

El autor clasifica el resultado en la banda "Limited" (chrF++ entre 15 y 30) según su propia escala: Excellent ≥60, Good 45-60, Usable 30-45, Limited 15-30, Not recommended <15. La evaluación se realizó el 4 de agosto de 2026 y se describe como una puntuación de cribado, no como un resultado de publicación. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 0,28 GB para los pesos (69 millones de parámetros × 4 bytes), más overhead de activaciones; en la práctica, menos de 1 GB.
- VRAM estimada en fp16: aproximadamente 0,14 GB para los pesos.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1050, RTX 2060, RTX 3060, RTX 4090, así como en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU con al menos 1 GB de VRAM es suficiente. Para despliegue en producción con alto throughput, una T4 o A10 es más que suficiente.
- Opciones de despliegue: transformers (nativo, según la model card), y el autor menciona builds CTranslate2 INT8 fuera de este repositorio. No se confirma soporte directo de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-kg-fr | 69,2 M | No disponible | chrF++ 20,81 / BLEU 3,00 (FLORES-200 dev, 48 frases) | Apache-2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-kg-fr | 69,2 M (modelo base) | No disponible | No disponible en la información | Apache-2.0 | Hugging Face |
| Otros modelos de traducción kg-fr | No disponible | No disponible | No disponible | No disponible | No disponible |

El único comparable directo identificable es el modelo base Helsinki-NLP/opus-mt-kg-fr, del que deriva. No se dispone de datos de benchmarks del modelo base en la información proporcionada para comparar el efecto del fine-tune. No se conocen otros modelos comparables de traducción kikongo-francés en la información disponible.

## Limitaciones y advertencias

- Dirección única: el modelo solo traduce de kikongo a francés, no en sentido inverso.
- Calidad limitada: la evaluación de cribado sobre 48 frases de FLORES-200 dev arroja chrF++ de 20,81 y BLEU de 3,00, clasificados como "Limited" por el propio autor. No es apto para traducción sin revisión humana en contextos críticos.
- La evaluación es una puntuación de cribado de 48 frases, no un resultado de publicación con validez estadística robusta.
- El autor advierte de que la calidad no es monótona con el tamaño del modelo ni con la cantidad de fine-tuning aplicado.
- Sesgos conocidos: no disponibles en la información proporcionada; al tratarse de un modelo entrenado sobre corpus OPUS, es probable que herede sesgos de dominio y de representación de los datos de entrenamiento, pero no se documentan.
- Riesgo de alucinación en traducción: como todo modelo seq2seq, puede generar traducciones fluidas pero incorrectas, especialmente en segmentos con vocabulario fuera de dominio.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución, con obligación de mantener el aviso de atribución a Helsinki-NLP/opus-mt-kg-fr.
- En producción, se recomienda validación humana y monitorización de calidad, dado el rendimiento limitado documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-kg-fr
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-kg-fr
- Catálogo y puntuaciones del autor: https://windytranslate.com/models/translate-kg-fr
- Aplicación web del autor: https://windytraveler.com
