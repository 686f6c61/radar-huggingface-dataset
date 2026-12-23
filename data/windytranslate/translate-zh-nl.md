# WindyTranslate/translate-zh-nl

## Resumen

`translate-zh-nl` es un modelo de traducción automática neuronal del par chino → neerlandés publicado por Windstorm Labs bajo el identificador `WindyTranslate/translate-zh-nl`. Se trata de un fine-tune con LoRA fusionado sobre el modelo base `Helsinki-NLP/opus-mt-zh-nl`, de arquitectura Marian (transformer encoder-decoder seq2seq), con 77,48 millones de parámetros y un tamaño de repositorio de 0,3 GB en formato safetensors.

El modelo resuelve una tarea muy acotada: traducción de texto de chino a neerlandés en una única dirección. Su relevancia es limitada pero concreta: ofrece una alternativa empaquetada y lista para usar con la librería `transformers` (clase `AutoModelForSeq2SeqLM`), con licencia Apache 2.0 y trazabilidad explícita del fine-tune aplicado (36 de 254 tensores modificados, delta máximo absoluto de 6,933e-05).

El proyecto forma parte del catálogo abierto de Windstorm Labs, que documenta puntuaciones, licencias y atribución de cada modelo en su web. El modelo registra 25 descargas y 0 likes en el Hub en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parametros totales | 77.484.009 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repositorio (la model card menciona que otras builds, incluida CTranslate2 INT8, no se incluyen) |
| Idiomas soportados | Chino (zh) como origen y neerlandés (nl) como destino; el metadato de idiomas del Hub figura como no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (build único de transformers) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Marian, un transformer encoder-decoder estándar para traducción automática neuronal, heredada del modelo base `Helsinki-NLP/opus-mt-zh-nl`. El autor no entrenó el modelo original: aplicó un fine-tune con LoRA sobre datos de corpus paralelo y fusionó los adaptadores en los pesos base mediante un método denominado `windy-hallmark`.

La modificación es muy contenida: solo 36 de los 254 tensores fueron alterados, con un delta máximo absoluto de peso de 6,933e-05. La verificación se realizó tensor a tensor frente al original upstream el 26 de julio de 2026, comparación a nivel de tensor y no de fichero, porque los contenedores safetensors y PyTorch `.bin` generan hashes distintos aunque los tensores sean idénticos. No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del corpus paralelo ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Traducción automática de texto de chino a neerlandés en una única dirección.
- Generación seq2seq mediante `AutoModelForSeq2SeqLM` y `AutoTokenizer` de la librería `transformers`.
- Procesamiento por lotes con padding (`tok([...], return_tensors="pt", padding=True)`).
- Compatibilidad con endpoints de inferencia del Hub (`endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento.
- No se documenta soporte multilingüe más allá del par zh → nl.

## Casos de uso

- Traducción de documentación técnica china a neerlandés: el modelo puede procesar lotes de párrafos con `padding=True` para traducir manuales o fichas de producto destinadas a mercados neerlandófonos, aprovechando que el pipeline de traducción de `transformers` lo carga directamente.
- Localización de catálogos de comercio electrónico: integrado en un pipeline de preprocesado que segmenta descripciones de producto en chino y las traduce por lotes a neerlandés antes de la revisión humana.
- Atención al cliente en mercados neerlandófonos: traducción de consultas o mensajes escritos en chino para que un agente humano neerlandés pueda leerlas, como paso previo a la respuesta.
- Traducción de contenido editorial o notas de prensa: el modelo sirve como primera pasada para textos cortos y de dominio general, con revisión posterior por un traductor nativo dada la calidad limitada medida en benchmarks.
- Generación de subtítulos o transcripciones traducidas: al ser un modelo seq2seq ligero (77 M de parámetros), puede desplegarse en CPU para traducir segmentos de subtítulos en un pipeline de postproducción.
- Prototipado e investigación en traducción automática de bajos recursos: el modelo y su model card documentan el método de fine-tune LoRA fusionado y la verificación tensor a tensor, lo que lo convierte en un ejemplo reproducible para estudiar el impacto de ajustes mínimos en modelos Marian.
- Filtrado o enriquecimiento de datasets: traducción automática de corpus en chino a neerlandés para construir conjuntos de datos paralelos de forma rápida en entornos con recursos limitados.

## Benchmarks y rendimiento

| Benchmark | chrF++ | BLEU | Banda |
|---|---:|---:|---|
| FLORES-200 dev, 48 frases (chino → neerlandés) | 30,70 | 7,15 | Usable |

La evaluación se midió el 4 de agosto de 2026 y el propio autor la califica como una puntuación de cribado (screening), no un resultado de publicación. Las bandas definidas por el autor son: Excelente ≥60, Buena 45–60, Usable 30–45, Limitada 15–30, No recomendada <15 (chrF++). Con 30,70 chrF++ el modelo se sitúa en el límite inferior de la banda "Usable". No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 77,48 millones de parámetros en fp32 los pesos ocupan aproximadamente 0,3 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1–2 GB de VRAM libre es suficiente; no se requieren A100 ni H100.
- Cabe en GPU consumer: sí, en prácticamente cualquier tarjeta (GTX 1050, RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: `transformers` con `AutoModelForSeq2SeqLM` (build incluido en el repositorio); el autor indica que otras builds como CTranslate2 INT8 no están incluidas en este repositorio. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | chrF++ (FLORES-200 zh→nl) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-zh-nl | 77,48 M | No disponible | 30,70 (48 frases, cribado) | Apache 2.0 | Hugging Face, safetensors |
| Helsinki-NLP/opus-mt-zh-nl (base) | No disponible en la información | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Otros modelos Marian zh→nl | No disponible | No disponible | No disponible | No disponible | No disponible |

El único comparable documentado es el modelo base `Helsinki-NLP/opus-mt-zh-nl`, del que este repositorio deriva mediante LoRA fusionado. No se dispone de datos de benchmarks del base ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Dirección única: solo traduce de chino a neerlandés; no soporta la dirección inversa ni otros pares de idiomas.
- La evaluación es una puntuación de cribado sobre 48 frases, no un resultado de publicación; la calidad real en producción puede diferir.
- El BLEU medido (7,15) es bajo, lo que sugiere que la salida requiere revisión humana en contextos de calidad exigente.
- La verificación tensor a tensor demuestra que los pesos difieren del original, pero es una afirmación sobre procedencia, no sobre mejora de calidad.
- El propio autor advierte de que la calidad no es monótona con el tamaño del modelo ni con la cantidad de fine-tuning aplicado.
- No se documentan sesgos conocidos ni riesgos específicos de alucinación, aunque al ser un modelo de traducción seq2seq puede producir omisiones, repeticiones o traducciones inventadas en entradas ambiguas o fuera de dominio.
- Licencia Apache 2.0: permite uso comercial con atribución; el autor incluye el aviso de atribución exigido por la licencia respecto al modelo base.
- No se incluyen builds cuantizadas (CTranslate2 INT8) en el repositorio, lo que limita el despliegue en entornos que requieran esos formatos.
- No se dispone de información sobre longitud máxima de contexto ni sobre el corpus de entrenamiento, lo que dificulta estimar el comportamiento en documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-zh-nl
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-zh-nl
- Catálogo de modelos de Windstorm Labs: https://windytranslate.com/models/translate-zh-nl
- Aplicación web Windy Traveler: https://windytraveler.com
