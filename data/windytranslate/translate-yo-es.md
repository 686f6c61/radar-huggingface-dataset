# WindyTranslate/translate-yo-es

## Resumen

translate-yo-es es un modelo de traducción automática neuronal yoruba → español publicado por Windstorm Labs bajo el identificador WindyTranslate/translate-yo-es en Hugging Face. Se trata de un fine-tune del modelo Helsinki-NLP/opus-mt-yo-es (familia OPUS-MT de la Universidad de Helsinki), una arquitectura Marian de tipo encoder-decoder para traducción secuencia a secuencia. El modelo tiene 74.772.804 parámetros y un tamaño de repositorio de 0,2 GB en formato safetensors.

El autor declara haber aplicado un ajuste fino con LoRA sobre el modelo base, fusionado posteriormente en los pesos, modificando 36 de los 254 tensores con un delta absoluto máximo de 6,211e-05. La licencia es Apache 2.0 y el modelo está pensado para un único par de idiomas: yoruba como origen y español como destino.

Su relevancia es limitada pero concreta: cubre un par lingüístico de bajos recursos (yoruba → español) para el que existen pocas alternativas abiertas, y lo hace con un modelo ligero, desplegable en CPU y con pesos en safetensors compatibles con la librería transformers. La evaluación publicada es una prueba de cribado de 48 frases con chrF++ de 17,88 y BLEU de 0,97, lo que sitúa la calidad en la banda "Limited" según los propios criterios del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder, seq2seq) |
| Parametros totales | 74.772.804 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en el repositorio; el autor indica que otras builds, incluida CTranslate2 INT8, no estan incluidas |
| Idiomas soportados | yoruba (yo) como origen y espanol (es) como destino; unica direccion |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (unica build de transformers incluida) |

## Arquitectura y entrenamiento

El modelo es un Marian de tipo encoder-decoder, la arquitectura estándar de la familia OPUS-MT de Helsinki-NLP para traducción neuronal. El modelo base Helsinki-NLP/opus-mt-yo-es fue entrenado originalmente por Helsinki-NLP sobre corpus paralelos; Windstorm Labs no entrenó el modelo original, según indica la propia model card.

Sobre ese modelo base, Windstorm Labs aplicó un ajuste fino con LoRA entrenado con datos de corpus paralelo y lo fusionó en los pesos base mediante el método que denominan `windy-hallmark`. La model card documenta que se modificaron 36 de los 254 tensores, con un delta absoluto máximo de 6,211e-05, y que la verificación se hizo tensor a tensor contra el original el 2026-08-01. No se especifica el número de tokens de entrenamiento, la composición del corpus paralelo ni si hubo etapas de RLHF o DPO; esos datos no están disponibles en la información proporcionada.

## Capacidades

- Traducción automática de texto de yoruba a español, en una única dirección.
- Generación de texto secuencia a secuencia mediante `AutoModelForSeq2SeqLM` de transformers.
- Compatible con el pipeline `translation` de Hugging Face y con endpoints compatibles.
- Procesamiento por lotes con padding mediante el tokenizador del modelo.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No se documentan capacidades multilingües más allá del par yo → es.

## Casos de uso

- Traducción de documentación y materiales comunitarios yoruba → español: el modelo permite convertir textos de organizaciones, ONG o administraciones escritos en yoruba a español con un despliegue ligero en CPU o GPU de gama baja, adecuado para volúmenes moderados.
- Pretraducción asistida por traductor humano: al ser un modelo de 74,7 M de parámetros y 0,2 GB, se puede ejecutar en local para generar borradores que un traductor revise, reduciendo el coste frente a traducir desde cero.
- Integración en pipelines de datos multilingües: el modelo se carga con `AutoModelForSeq2SeqLM` y puede incorporarse a procesos de normalización o enriquecimiento de corpus que necesiten una capa de traducción yo → es por lotes.
- Prototipado de aplicaciones de traducción en navegador o servicios ligeros: el tamaño reducido permite servir el modelo junto a un backend sencillo en entornos con recursos limitados.
- Investigación sobre pares lingüísticos de bajos recursos: sirve como línea base reproducible (con pesos verificados frente al original) para comparar técnicas de ajuste fino como LoRA en yoruba → español.
- Evaluación comparativa de calidad en dominio específico: dado que la evaluación publicada es un cribado de 48 frases, el modelo puede usarse como punto de partida para medir chrF++ y BLEU en corpus propios antes de decidir si se necesita un modelo mayor.

## Benchmarks y rendimiento

| Benchmark | chrF++ | BLEU | Banda |
|---|---:|---:|---|
| FLORES-200 dev, 48 frases (yoruba → español) | 17,88 | 0,97 | Limited |

Los datos proceden de la model card del autor, medidos el 2026-08-04. El propio autor indica que es una puntuación de cribado y no un resultado de publicación. Las bandas definidas por el autor son: Excellent ≥60, Good 45–60, Usable 30–45, Limited 15–30, Not recommended <15 (chrF++). No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (FP32): aproximadamente 300 MB para los 74,7 M de parámetros, más overhead de activaciones; cabe holgadamente en cualquier GPU consumer.
- En cuantización de 8 bits o 16 bits el consumo de pesos baja de forma proporcional; el autor no incluye builds cuantizadas en el repositorio, por lo que habría que generarlas.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo RTX 3060, RTX 4090) es más que suficiente; también funciona en CPU para volúmenes bajos o moderados.
- Opciones de despliegue: transformers con `AutoModelForSeq2SeqLM`, pipeline `translation` de Hugging Face y endpoints compatibles. El autor menciona que otras builds, incluida CTranslate2 INT8, no están incluidas en el repositorio, aunque podrían generarse a partir de los pesos safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-yo-es | 74,77 M | no disponible | chrF++ 17,88 / BLEU 0,97 (FLORES-200 dev, 48 frases) | Apache 2.0 | Hugging Face, safetensors |
| Helsinki-NLP/opus-mt-yo-es (modelo base) | no disponible en la informacion | no disponible | no disponible en la informacion | Apache 2.0 | Hugging Face |
| Otros modelos de traduccion yo → es | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es con el modelo base del que deriva: translate-yo-es es un fine-tune de Helsinki-NLP/opus-mt-yo-es con 36 de 254 tensores modificados. No se dispone de datos de benchmarks del modelo base ni de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Una sola dirección de traducción: yoruba → español; no cubre español → yoruba.
- La evaluación es un cribado de 48 frases de FLORES-200 dev, no un resultado de publicación; la banda de calidad es "Limited" según los criterios del propio autor.
- La verificación tensor a tensor documentada demuestra procedencia (que los pesos difieren del original), no calidad de traducción.
- El autor advierte de que la calidad no es monótona con el tamaño del modelo ni con la cantidad de ajuste fino aplicado.
- No se documentan sesgos conocidos ni tasas de alucinación; en un modelo de traducción seq2seq el riesgo principal es la omisión o deformación de contenido, especialmente en textos largos o fuera de dominio.
- No se especifica la longitud máxima de secuencia de entrada/salida; conviene validarla antes de usar el modelo con documentos extensos.
- Licencia Apache 2.0: permite uso comercial con atribución; la model card incluye el aviso de atribución exigido a Helsinki-NLP/opus-mt-yo-es.
- No se incluyen builds cuantizadas (por ejemplo CTranslate2 INT8) en el repositorio; si se necesitan, deben generarse.
- El número de descargas (18) y de likes (0) indica un modelo con muy poca validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WindyTranslate/translate-yo-es
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-yo-es
- Ficha del catálogo del autor: https://windytranslate.com/models/translate-yo-es
- Aplicación del autor: https://windytraveler.com
