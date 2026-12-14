# TilQazyna/kazakh-term-domain-classifier

## Resumen

El kazakh-term-domain-classifier es un modelo de clasificación de texto multi-etiqueta desarrollado por TilQazyna, diseñado para asignar dominios temáticos a términos en kazajo. Se construye mediante fine-tuning de jhu-clsp/mmBERT-base, un encoder multilingüe derivado de ModernBERT, sobre el dataset TilQazyna/kazakh-term-domains. El modelo resuelve un problema concreto de la ingeniería terminológica en kazajo: dada una entrada léxica (un término y, presumiblemente, su contexto), devuelve las categorías de dominio a las que pertenece, lo que resulta útil para construir glosarios, bases terminológicas y sistemas de recuperación especializada.

Con 307.553.310 parámetros, se sitúa en la gama de encoders de tamaño medio, lo que lo hace viable para inferencia en CPU y GPU de consumo. Su relevancia actual radica en dos factores: por un lado, el kazajo es un idioma de bajos recursos donde los clasificadores especializados escasean; por otro, el uso de una base ModernBERT multilingüe (mmBERT) aporta una ventana de contexto amplia y eficiencia computacional respecto a arquitecturas BERT clásicas.

La ficha se basa exclusivamente en los metadatos públicos del Hub y en la información disponible; no se han encontrado resultados de benchmarks ni detalles de entrenamiento publicados más allá de la identificación del modelo base y del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), base mmBERT multilingüe |
| Parametros totales | 307.553.310 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (mmBERT-base soporta ventanas largas, pero el valor exacto no se detalla) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estándar de transformers) |
| Idiomas soportados | kk (kazajo), ru (ruso), en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, inicializado desde jhu-clsp/mmBERT-base. ModernBERT introduce mejoras sobre el BERT original: atención con rotary positional embeddings (RoPE), alternancia entre atención local y global, y capas sin sesgo, lo que permite contextos más largos con menor coste. Al ser un modelo de clasificación, la cabeza de salida es lineal sobre el token de clasificación (CLS) y produce logits multi-etiqueta, ya que la tarea se define como multi-label-classification.

El fine-tuning se realizó sobre el dataset TilQazyna/kazakh-term-domains, un corpus propio del autor orientado a dominios terminológicos. No se dispone de información pública sobre el número de ejemplos, la composición exacta del dataset, el esquema de etiquetas ni si se aplicaron técnicas de regularización, aumento de datos o ajuste de umbrales. Tampoco consta el uso de RLHF/DPO, algo esperable en un clasificador supervisado. La innovación principal es el propio enfoque: adaptar un encoder multilingüe de última generación a una tarea terminológica en kazajo, un idioma con escasa cobertura en modelos especializados.

## Capacidades

- Clasificación de texto multi-etiqueta: asigna una o varias etiquetas de dominio a un término o entrada léxica.
- Especialización en terminología kazaja, con soporte declarado también para ruso e inglés.
- Procesamiento de entradas cortas (términos, definiciones o fragmentos), típico de tareas de clasificación de secuencias.
- Integración con la librería transformers y con text-embeddings-inference, según los tags del Hub.
- Compatibilidad con endpoints de inferencia (endpoints_compatible).
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso, visión ni audio; es un encoder de clasificación, no un modelo generativo.

## Casos de uso

- Construcción de bases terminológicas: clasificar automáticamente términos kazajos en dominios (medicina, derecho, tecnología, etc.) para organizar glosarios y facilitar búsquedas facetadas.
- Enriquecimiento de diccionarios y memorias de traducción: etiquetar entradas léxicas existentes con dominios para mejorar la recuperación en herramientas de traducción asistida.
- Filtrado y enrutamiento documental: dado un término o fragmento, dirigirlo al módulo o experto correspondiente según su dominio temático.
- Anotación asistida de corpus: pre-etiquetar términos en corpus kazajos antes de la revisión humana, reduciendo el coste de anotación.
- Sistemas de recuperación especializada: usar las etiquetas de dominio como señal de filtrado en motores de búsqueda sobre documentación técnica en kazajo.
- Normalización terminológica en administración pública o educación: detectar y agrupar términos por área para mantener coherencia en publicaciones oficiales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 307 M de parámetros en fp32, aproximadamente 1,2 GB de pesos; en fp16, unos 0,6 GB; en int8, unos 0,3 GB. A ello hay que sumar la memoria de activaciones, reducida para entradas cortas.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente (T4, RTX 3060, RTX 4090, A10, A100). Para lotes grandes, A100 o H100 aportan mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: transformers (pipeline de text-classification), text-embeddings-inference, y servidores de inferencia compatibles con endpoints. Al ser un encoder, también puede exportarse a ONNX para inferencia en CPU.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamaño del modelo, se espera latencia de milisegundos por muestra en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TilQazyna/kazakh-term-domain-classifier | 307 M | no disponible | Clasificación multi-etiqueta de dominios terminológicos en kazajo | apache-2.0 | Hugging Face (gated) |
| jhu-clsp/mmBERT-base (modelo base) | ~307 M | ventana larga (valor exacto no disponible) | Encoder multilingüe general | no disponible en la informacion | Hugging Face |
| BERT-base multilingüe | ~178 M | 512 tokens | Encoder multilingüe general | apache-2.0 | Hugging Face |

La comparativa se limita a la arquitectura base, ya que no se han encontrado clasificadores terminológicos comparables para kazajo con datos públicos de rendimiento. El modelo se distingue por su especialización y por partir de mmBERT, más eficiente y con mayor contexto que BERT-base.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos, lo que puede complicar pipelines automatizados.
- Sesgos: al entrenarse sobre un dataset terminológico propio, las etiquetas reflejan la taxonomía y los criterios del autor; pueden existir sesgos de cobertura hacia ciertos dominios y escasez en otros.
- Riesgo de alucinación: aunque es un clasificador y no genera texto, puede asignar etiquetas incorrectas o incompletas ante términos ambiguos, neologismos o entradas fuera de dominio.
- Limitaciones de idioma: el rendimiento fuera de kazajo, ruso e inglés no está garantizado; el kazajo es el idioma principal y los demás pueden tener cobertura desigual.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero conviene verificar las condiciones adicionales del acceso gated y la licencia del dataset.
- Caveats para producción: no se han publicado métricas de validación, umbrales recomendados ni tamaño del dataset; es aconsejable evaluar el modelo en el dominio objetivo antes de desplegarlo y calibrar los umbrales de decisión multi-etiqueta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TilQazyna/kazakh-term-domain-classifier
- Dataset: https://huggingface.co/datasets/TilQazyna/kazakh-term-domains
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
