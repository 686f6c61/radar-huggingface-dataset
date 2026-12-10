# yojun313/korean-name-pattern-classification

## Resumen

`yojun313/korean-name-pattern-classification` es un paquete de clasificación de nombres personales romanizados que determina a qué patrón de nomenclatura corresponde una cadena de texto. Lo publica el autor yojun313 sobre el modelo base Qwen3-0.6B-Base, y resuelve un problema concreto de desambiguación: distinguir un nombre coreano (Kim Minsoo, Min-soo Kim) de un nombre occidental con apellido coreano (David Kim) y de un nombre no coreano (Wei Zhang, Susan Gilbert). El resultado es una etiqueta de tres clases que describe la forma de escritura, no la nacionalidad ni la etnia de la persona.

El repositorio no contiene un único modelo, sino tres artefactos entrenados sobre los mismos datos y evaluados sobre el mismo conjunto de test: un adaptador LoRA de rango 16 sobre Qwen3-0.6B con cabeza de tres clases (pesos fusionados, cargable con `transformers`), un SVM lineal sobre TF-IDF de caracteres y un modelo de lenguaje de n-gramas de caracteres. El modelo Qwen es el de mayor tamaño y el único que requiere GPU para un rendimiento cómodo; el SVM ocupa unos 10 MB y el n-gramas unos 400 MB, ambos ejecutables solo en CPU.

La relevancia práctica está en la separación explícita de la clase 2, que permite al consumidor aplicar dos políticas binarias distintas: una política inclusiva (clases 1 y 2) que trata como coreanos también los nombres de estilo occidental con apellido coreano, y una política exclusiva (solo clase 1). El paquete se distribuye con licencia Apache 2.0 y soporta inglés y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3-0.6B-Base) con adaptador LoRA rango 16 y cabeza de clasificación de 3 clases; pesos fusionados. Alternativas: SVM lineal sobre TF-IDF de caracteres y LM de n-gramas de caracteres (7-gramas) con regresión logística |
| Parametros totales | 0,6 mil millones (Qwen3-0.6B-Base); SVM ~10 MB; charLM ~400 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el clasificador lee el último token no de padding de la secuencia de entrada) |
| Tipos de cuantizacion | no disponible (pesos fusionados en safetensors; el ejemplo de carga usa `dtype=torch.float32`); SVM y charLM son artefactos serializados (`joblib`, `pickle`) |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Qwen3 + LoRA fusionado); `model.joblib` (SVM); `model.pkl` (charLM) |

## Arquitectura y entrenamiento

El componente principal es un Qwen3-0.6B-Base adaptado mediante LoRA de rango 16 y una cabeza de clasificación de tres clases, con los pesos fusionados para que el modelo se cargue con `transformers` estándar mediante `AutoModelForSequenceClassification`. El clasificador no procesa el prompt completo como un generador: lee el último token no de padding de la secuencia, por lo que la tokenización debe hacerse con `add_special_tokens=False` y padding a la derecha. El modelo devuelve probabilidades por clase vía softmax sobre los logits. Los otros dos artefactos son alternativas ligeras: un SVM lineal sobre TF-IDF de caracteres, características de rol del apellido y seis puntuaciones de perfil de estilo, y un modelo de lenguaje de 7-gramas de caracteres por clase combinado con puntuaciones por palabra y una regresión logística.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO. La model card sí advierte que el 79 % del conjunto de test es sintético y que sus etiquetas siguen las mismas reglas que los datos de entrenamiento, lo que condiciona la interpretación de las métricas. El conjunto de test es equilibrado 1:1:1 con 30.000 nombres (10.000 por clase) y sin solapamiento de nombres ni grupos de nombres con el entrenamiento.

## Capacidades

- Clasificación de nombres romanizados en tres patrones: no coreano (0), coreano (1) y nombre de pila occidental con apellido coreano en último lugar (2).
- Salida de probabilidades por clase en el modelo Qwen y en el charLM; el SVM devuelve márgenes, no probabilidades calibradas.
- Soporte de dos políticas binarias derivadas: inclusiva (clases 1 y 2) y exclusiva (solo clase 1), con métricas de recall y precisión reportadas para cada una.
- Procesamiento por lotes de listas de nombres mediante tokenización con padding.
- Ejecución en CPU para el SVM y el charLM; el modelo Qwen puede ejecutarse en GPU o CPU.
- Idiomas de trabajo: inglés y coreano (nombres romanizados).
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni modos de pensamiento. La model card no menciona etiquetas think.

## Casos de uso

- Desambiguación en pipelines de datos de clientes: clasificar listas de nombres romanizados antes de aplicar reglas de formato o de normalización, usando la política inclusiva o exclusiva según el criterio del sistema consumidor.
- Enriquecimiento de CRM y bases de datos: etiquetar registros con el patrón de nombre para segmentar comunicaciones o adaptar plantillas de saludo, aprovechando que el SVM de 10 MB puede ejecutarse en CPU dentro del mismo proceso.
- Filtrado previo en motores de búsqueda de personas: separar candidatos con apellido coreano compartido con apellidos chinos o taiwaneses (Lee, Lim, Song) antes de una revisión manual, dado que la model card identifica estos casos como fuente de error.
- Deduplicación y resolución de identidades: usar la clase 2 para detectar variantes de estilo occidental de un mismo nombre coreano (David Kim frente a Kim Minsoo) y decidir si se agrupan bajo la política inclusiva.
- Moderación y análisis de contenido multilingüe: clasificar nombres citados en textos en inglés y coreano para estudios sociolingüísticos o de representación, con la advertencia de que la etiqueta describe la forma de escritura y no la identidad de la persona.
- Evaluación comparativa de clasificadores ligeros: el repositorio incluye tres implementaciones con el mismo conjunto de test y matrices de confusión, lo que permite usar el paquete como referencia para comparar un transformer pequeño frente a un SVM y un modelo de n-gramas en una tarea de clasificación de texto corto.

## Benchmarks y rendimiento

Datos publicados en la model card sobre el conjunto de test compartido (30.000 nombres, 10.000 por clase, sin solapamiento con entrenamiento):

| Modelo | Macro F1 | Errores | Recall (política inclusiva) | Precisión (política exclusiva) |
|---|---:|---:|---:|---:|
| Qwen3-0.6B + LoRA | 0,9944 | 169 | 0,9950 | 0,9935 |
| SVM lineal | 0,9927 | 220 | 0,9986 | 0,9819 |
| CharLM (7-gramas) | 0,9892 | 323 | 0,9902 | 0,9898 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas anteriores corresponden exclusivamente a la tarea de clasificación de nombres y deben interpretarse con la advertencia de que el 79 % del test es sintético.

## Requisitos de hardware

- Modelo Qwen3-0.6B + LoRA: con 0,6 mil millones de parámetros, la inferencia en fp32 requiere del orden de 2,4 GB de memoria para los pesos, más el overhead de activaciones y tokenizador; en fp16 o bf16 se reduce a aproximadamente 1,2 GB. Cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090, y también puede ejecutarse en CPU.
- SVM lineal: unos 10 MB, solo CPU, sin requisitos de GPU.
- CharLM: unos 400 MB, solo CPU.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` para el modelo Qwen (carga directa desde el Hub con `subfolder="qwen3_lora"`); scripts `predict.py` incluidos en cada carpeta del repositorio. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no ser un modelo generativo estas herramientas no aplican de forma directa.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro F1 (tarea) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B + LoRA (este) | 0,6 B | no disponible | 0,9944 | Apache 2.0 | Hugging Face, pesos fusionados |
| SVM lineal (este) | ~10 MB | no aplica | 0,9927 | Apache 2.0 | Hugging Face, `joblib` |
| CharLM 7-gramas (este) | ~400 MB | no aplica | 0,9892 | Apache 2.0 | Hugging Face, `pickle` |
| Qwen3-0.6B-Base (modelo base) | 0,6 B | no disponible | no aplica (modelo generativo) | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros clasificadores públicos de nombres coreanos romanizados con los que establecer una comparación externa; indíquese como no disponible.

## Limitaciones y advertencias

- El 79 % del conjunto de test es sintético y sus etiquetas siguen las mismas reglas que los datos de entrenamiento, por lo que las métricas no son extrapolables a nombres de otras fuentes.
- El test está equilibrado 1:1:1; en entornos donde dominan los nombres no coreanos, la precisión será menor que la reportada.
- Solo 11 personas reales aparecen en la clase 2 del test, por lo que el rendimiento sobre nombres coreanos de ultramar reales es desconocido.
- La clase 2 cubre únicamente el orden "nombre de pila + apellido"; un nombre escrito con apellido primero y nombre de pila occidental ("Lee Vicki") queda fuera de los datos de entrenamiento.
- Los errores se concentran en nombres de pila occidentales vistos en entrenamiento solo dentro de nombres no coreanos (Paulina, Yessenia), en nombres que se parecen a sílabas coreanas (Mirna) y en nombres taiwaneses y chinos con apellido compartido con el coreano (Lee, Lim, Song).
- La etiqueta describe la forma de escritura del nombre, no la nacionalidad ni la etnia; no debe usarse para tomar decisiones sobre personas individuales.
- `svm/model.joblib` y `charlm/model.pkl` son serializaciones de Python: al deserializarlas se ejecuta código, por lo que solo deben cargarse desde una fuente de confianza.
- La licencia Apache 2.0 permite uso comercial, pero las advertencias anteriores sobre sesgo y validez externa deben tenerse en cuenta en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yojun313/korean-name-pattern-classification
- Repositorio de código, descripción de datos, paper y listas de errores: https://github.com/yojun313/NameClassfier
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
