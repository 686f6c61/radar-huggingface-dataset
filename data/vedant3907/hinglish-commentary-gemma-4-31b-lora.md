# Vedant3907/Hinglish-Commentary-Gemma-4-31B-LoRA

## Resumen

Hinglish-Commentary-Gemma-4-31B-LoRA es un adaptador LoRA de tipo PEFT desarrollado por el usuario Vedant3907 sobre el modelo base `unsloth/gemma-4-31B-it-unsloth-bnb-4bit` (Gemma 4 31B instruct cuantizado a 4 bits). El modelo transforma cualquier anécdota cotidiana que le proporcione el usuario en un diálogo de dos comentaristas indios que narran la situación como si fuera un partido de críquet, empleando hinglish en escritura latina (mezcla de hindi y inglés en alfabeto romano). Resuelve un problema muy específico de generación creativa: producir humor code-mixed con dos voces diferenciadas (una enérgica y otra seca, elegida mediante el system prompt).

El adaptador se entrenó en dos fases: primero un ajuste supervisado (SFT) sobre 565 ejemplos de diálogos de dos comentaristas y después una optimización por preferencias directas (DPO) sobre 188 pares de respuestas propias del modelo, seleccionando las mejores y peores. El resultado es un adaptador de aproximadamente 122 millones de parámetros entrenados (rango 16, alpha 16, sobre capas de atención y MLP) que ocupa 490 MB en disco. El modelo base completo en 4 bits requiere unos 19 GB, por lo que el conjunto necesita alrededor de 24 GB de VRAM para inferencia.

Es relevante para quienes trabajan con modelos en lenguas indias y generación creativa code-mixed, ya que demuestra una tubería completa de SFT + DPO sobre un modelo grande de 31B con recursos modestos (el autor lo entrenó y evaluó con 2x T4 gratuitas de Kaggle). La licencia es Apache 2.0, aunque el contenido generado incluye lenguaje soez frecuente en hindi coloquial, lo que limita su uso en entornos sensibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Gemma 4 31B instruct, cuantizado a 4 bits (bnb) |
| Parametros totales | Adaptador: ~122 M entrenados; modelo base: 31B (no se especifica el desglose exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de uso fija `max_seq_length=1024`) |
| Tipos de cuantizacion | Base en 4 bits (bnb-4bit); el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | Hindi e inglés en escritura latina (hinglish); el autor indica que se puede escribir en inglés o hinglish |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT); el modelo base en formato Unsloth/bnb-4bit |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Gemma 4 31B instruct, un transformer denso de 31.000 millones de parámetros. La técnica empleada es QLoRA: el modelo base se mantiene cuantizado a 4 bits y se entrenan adaptadores de bajo rango (r=16, alpha=16) sobre las capas de atención y MLP, sumando unos 122 millones de parámetros entrenables. El entrenamiento se realizó con la librería Unsloth, que optimiza el uso de memoria y permite ejecutar el ajuste en GPUs de consumo o en instancias gratuitas como las 2x T4 de Kaggle.

El proceso tuvo dos etapas. Primero, un SFT sobre 565 ejemplos del dataset `Vedant3907/Hinglish-Commentary`, compuesto por situaciones cotidianas y sus correspondientes diálogos de dos comentaristas en hinglish. Después, una fase de DPO sobre 188 pares de respuestas generadas por el propio modelo SFT, donde el autor seleccionó las mejores y peores según calidad humorística y coherencia de las dos voces. Esta segunda fase buscó alinear el estilo deadpan del comentarista 2 y la estructura de "setup + remate" del comentarista 1. No se documentan innovaciones arquitectónicas adicionales (decodificación especulativa, atención lineal, etc.) más allá del uso de QLoRA y DPO.

## Capacidades

- Generación de texto creativo en hinglish (hindi + inglés en alfabeto romano), con estructura de diálogo etiquetada como "Commentator 1:" y "Commentator 2:".
- Dos registros de voz seleccionables mediante el system prompt: enérgico y calmado, ambos con un comentarista seco y deadpan.
- Transformación de anécdotas cotidianas en narración humorística tipo retransmisión deportiva.
- Comprensión de entradas en inglés o en hinglish; el autor indica que se puede escribir en cualquiera de los dos.
- Generación de humor con lenguaje coloquial y tacos en hindi (el autor advierte que 26 de 40 respuestas de prueba contenían tacos).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada a hindi e inglés en escritura latina; no se mencionan otros idiomas.

## Casos de uso

- Generación de contenido humorístico para redes sociales: el modelo convierte una anécdota breve del usuario en un sketch de dos comentaristas con estructura de remate, adecuado para publicaciones en Instagram, X o YouTube Shorts dirigidas a audiencia india o diáspora.
- Creación de guiones para podcasts o vídeos de comedia: se puede usar como generador de borradores de diálogo entre dos personajes con voces diferenciadas, ajustando el registro mediante el system prompt.
- Pruebas de estilo y tono en localización de contenido: sirve para evaluar cómo suena un texto en hinglish coloquial antes de contratar a un guionista humano.
- Generación de respuestas creativas en chatbots de entretenimiento: integrado en una app de ocio, puede responder a entradas del usuario con un sketch cómico breve, siempre que el contexto permita lenguaje soez.
- Investigación sobre DPO y ajuste de estilo: el repositorio documenta la comparación entre SFT solo y SFT+DPO con jueces automáticos, lo que lo convierte en un caso de estudio reproducible para quienes investigan alineación de estilo en modelos grandes.
- Creación de datasets sintéticos de hinglish: el modelo puede generar diálogos etiquetados por turnos que sirvan como datos de entrenamiento para modelos más pequeños o para tareas de clasificación de code-mixing.
- Demostraciones educativas de QLoRA en GPUs modestas: el ejemplo de uso con 2x T4 de Kaggle permite mostrar el ciclo completo de carga de adaptador, plantilla de chat y generación en un taller o tutorial.

## Benchmarks y rendimiento

El autor publica una evaluación ciega sobre 40 situaciones no vistas en entrenamiento, puntuadas de 1 a 10 por dos jueces automáticos (Claude Sonnet y Claude Haiku) sin conocer el modelo de origen.

| Modelo | Puntuacion media | Votado mejor | Votado peor |
|---|---|---|---|
| Este modelo (SFT + DPO) | 6,51 | 41 | 20 |
| Solo SFT | 5,74 | 17 | 48 |

En comparación situación por situación, este modelo ganó 25, perdió 6 y empató 9 frente a la versión solo SFT. En el subconjunto de 20 situaciones con respuesta revisada por el autor, las puntuaciones fueron: este modelo 6,65, respuesta revisada por el autor 6,40 y solo SFT 5,53. En una comparación manual de 10 pares aleatorios, este modelo fue mejor en 4, solo SFT en 1 y 5 fueron equivalentes. El propio autor advierte que la prueba es pequeña, que los jueces son automáticos y que uno de ellos (Sonnet) participó en la selección de pares DPO, por lo que los resultados deben leerse como "mejor que solo SFT", no como una puntuación absoluta.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 24 GB en total (modelo base en 4 bits ~19 GB más el adaptador y el contexto). El autor indica que funciona en las 2x T4 gratuitas de Kaggle.
- GPU recomendadas: 2x T4 (16 GB cada una, con `device_map="balanced"`), RTX 4090 (24 GB), A100 40 GB, H100.
- En GPU de consumo: cabe en una RTX 4090 de 24 GB si se ajusta la longitud de contexto; en GPUs de 16 GB es necesario repartir el modelo entre varias unidades.
- Opciones de despliegue: el ejemplo oficial usa `unsloth.FastModel` + `peft.PeftModel` + `transformers`. No se documenta soporte directo en vLLM, llama.cpp, Ollama ni TGI para este adaptador concreto; al ser un adaptador PEFT sobre un modelo cuantizado bnb-4bit, la integración con esos motores requeriría conversión adicional.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hinglish-Commentary-Gemma-4-31B-LoRA | 31B base + 122 M adaptador | No disponible | Humor hinglish con dos voces, SFT + DPO | Apache 2.0 | Hugging Face (adaptador) |
| Gemma 4 31B-it (base) | 31B | No disponible | Instrucción general multilingüe | Términos de Gemma | Hugging Face |
| Solo SFT (misma base) | 31B base + adaptador | No disponible | Humor hinglish sin DPO | Apache 2.0 | No distribuido públicamente en la información disponible |

No se dispone de información sobre otros adaptadores de hinglish comparables en la documentación proporcionada. La comparación más directa es con el modelo base sin ajustar y con la variante solo SFT evaluada por el autor.

## Limitaciones y advertencias

- Lenguaje soez frecuente: el autor advierte que 26 de 40 respuestas de prueba contenían tacos en hindi coloquial. No debe usarse en entornos infantiles, corporativos formales o plataformas con políticas de contenido estricto.
- La etiqueta `not-for-all-audiences` indica contenido no apto para todas las audiencias.
- Riesgo de alucinación: al ser un modelo generativo de 31B, puede inventar detalles o mezclar registros; el autor no documenta mitigaciones específicas.
- Idiomas limitados: solo hindi e inglés en escritura latina; no se garantiza calidad en devanagari ni en otras lenguas indias.
- Contexto limitado en el ejemplo de uso (`max_seq_length=1024`); no se especifica la ventana máxima real del modelo base.
- Evaluación pequeña y con jueces automáticos, uno de los cuales participó en la selección de pares DPO; los resultados no deben interpretarse como una medida robusta de calidad.
- El repositorio contiene solo el adaptador (490 MB); es imprescindible descargar el modelo base `unsloth/gemma-4-31B-it-unsloth-bnb-4bit` (~19 GB) y aceptar sus términos.
- Licencia Apache 2.0 para el adaptador, pero el uso del modelo base está sujeto a los términos de Gemma; conviene revisarlos antes de un despliegue comercial.
- Sin soporte documentado de tool calling, agentes ni multimodalidad; no es adecuado para tareas de razonamiento estructurado o integración con herramientas.

## Enlaces

- Hugging Face: https://huggingface.co/Vedant3907/Hinglish-Commentary-Gemma-4-31B-LoRA
- Dataset de entrenamiento: https://huggingface.co/datasets/Vedant3907/Hinglish-Commentary
- Modelo base: https://huggingface.co/unsloth/gemma-4-31B-it-unsloth-bnb-4bit
- Unsloth (librería de entrenamiento): https://github.com/unslothai/unsloth
- PEFT (librería de adaptadores): https://github.com/huggingface/peft
