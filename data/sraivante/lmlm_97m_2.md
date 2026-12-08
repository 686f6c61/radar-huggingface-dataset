# sraivante/LMLM_97M_2

## Resumen

LMLM_97M_2 es un modelo de lenguaje denso de 97,5 millones de parámetros entrenado desde cero por el autor independiente sraivante. Se trata de un GPT de tipo decoder-only con atención RoPE y normalización RMSNorm, implementado en PyTorch puro con código propio, sin depender de la librería `transformers`. El modelo se distribuye bajo licencia Apache 2.0 y está pensado como material de investigación y aprendizaje, no como un sistema listo para producción.

El modelo aborda la generación de texto en inglés combinando continuación de texto libre y formato conversacional mediante etiquetas especiales de usuario y asistente en un único conjunto de pesos, sin un fine-tune de chat separado. Se entrenó sobre una mezcla de nueve dominios que incluye texto web educativo (fineweb-edu), historias (TinyStories), diálogo (soda), Wikipedia simple, preguntas y respuestas, matemáticas, chat y respuestas basadas en contexto.

Su relevancia es acotada: con 97,5 millones de parámetros y un rendimiento modesto en benchmarks de sentido común (HellaSwag 32,14 %, MMLU 26,19 %), sirve como referencia reproducible de entrenamiento desde cero y como banco de pruebas de arquitecturas y recetas de datos a pequeña escala, no como alternativa a modelos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT, con RoPE y RMSNorm |
| Parametros totales | 97.536.768 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,4 GB), con código PyTorch propio |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only denso de aproximadamente 97,5 millones de parámetros con embeddings posicionales rotatorios (RoPE) y normalización RMSNorm, siguiendo el patrón de los GPT modernos. El modelo no utiliza la librería `transformers`, por lo que `AutoModelForCausalLM` no puede cargarlo; el repositorio incluye el código de inferencia necesario. Un mismo conjunto de pesos cubre continuación de texto y formato de chat mediante las etiquetas `<|user|>` y `<|assistant|>`.

El entrenamiento se realizó en dos fases. La fase 1 usó 10.000 millones de posiciones sobre 4 dominios sin matemáticas y produjo los pesos iniciales del modelo. La fase 2 añadió 14.200 millones de posiciones sobre 9 dominios (fineweb-edu, TinyStories, soda, Wikipedia, smoltalk, entre otros), sumando en total 14,2 mil millones de posiciones en la segunda etapa. El conjunto de datos exacto está publicado en `sraivante/LMLM_97M_2-data`. No se documenta el uso de RLHF ni DPO. La pérdida de validación reportada es 1,766, con una precisión de siguiente token del 60,8 % sobre el conjunto de validación de 9 dominios.

## Capacidades

- Generación de texto en inglés mediante continuación libre.
- Formato conversacional con etiquetas `<|user|>` y `<|assistant|>` en el mismo modelo, sin fine-tune de chat separado.
- Respuesta a preguntas simples y tareas de sentido común de nivel básico.
- Generación de historias y texto narrativo breve (influencia de TinyStories).
- Diálogo de dominio general (influencia de soda y smoltalk).
- Matemáticas elementales (incorporadas en la fase 2 de entrenamiento).
- Respuestas basadas en un contexto proporcionado (question answering con contexto).
- No dispone de tool calling ni function calling documentado.
- No dispone de capacidades de agente ni razonamiento multi-paso documentadas.
- Sin capacidades de visión ni audio.
- Sin modo de razonamiento (thinking mode).

## Casos de uso

- Investigación sobre entrenamiento desde cero: sirve como referencia reproducible para estudiar el efecto de mezclas de datos y fases de entrenamiento en modelos de menos de 100 millones de parámetros, con el dataset exacto publicado.
- Docencia y experimentación académica: permite ejecutar y modificar un GPT completo en PyTorch puro sin depender de `transformers`, útil para cursos de arquitecturas de lenguaje.
- Generación de texto creativo breve: adecuado para producir historias cortas y continuaciones narrativas, dado el peso de TinyStories en su mezcla de datos.
- Pruebas de formato conversacional: permite validar pipelines que consumen etiquetas de usuario y asistente en un modelo pequeño antes de escalar a modelos mayores.
- Evaluación de harnesses y scorers: útil para comparar metodologías de evaluación (por ejemplo, diferencias entre scorers de HellaSwag), ya que el autor documenta explícitamente discrepancias de puntuación.
- Prototipado de bajo coste: al ocupar 0,4 GB en safetensors, puede desplegarse en entornos con recursos mínimos para pruebas de integración de APIs de generación de texto.
- Respuesta a preguntas sobre un contexto dado: puede emplearse en experimentos de question answering extractivo de dominio simple, siempre con verificación humana.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| HellaSwag (validación, 10.042 items) | acc_norm (scorer propio) | 32,14 % |
| PIQA (validación, 1.838 items) | acc (zero-shot) | 62,73 % |
| PIQA (validación) | acc_norm (zero-shot) | 63,06 % |
| ARC-Easy (test, 2.376 items) | acc (zero-shot) | 50,67 % |
| ARC-Easy (test) | acc_norm (zero-shot) | 45,54 % |
| LAMBADA OpenAI (test, 5.153 items) | acc (zero-shot) | 34,02 % |
| LAMBADA OpenAI (test) | perplexity (zero-shot) | 40,40 |
| BLiMP (67 subtareas, 67.000 pares) | acc media | 77,32 % |
| Winogrande XL (validación, 1.267 items) | acc (zero-shot) | 53,35 % |
| OpenBookQA (test, 500 items) | acc (zero-shot) | 18,0 % |
| OpenBookQA (test) | acc_norm (zero-shot) | 29,8 % |
| CommonsenseQA (validación, 1.221 items) | acc (zero-shot) | 19,41 % |
| MMLU (test, 57 materias, 14.042 items) | acc (zero-shot, formato continuación) | 26,19 % |
| TriviaQA sin contexto (validación, 17.944 items) | exact match (zero-shot) | 0,25 % |

Comparativa interna de HellaSwag con el mismo scorer del repositorio (10.042 items, error estándar aproximado de 0,44 puntos):

| Modelo | Parametros | Texto de entrenamiento | HellaSwag |
|---|---|---|---|
| Adivinación aleatoria | - | - | 25,00 % |
| MoE 100M (4 expertos, 2 activos) | 99,7M | 6B posiciones, 5 dominios | 27,17 % |
| Denso, fase 1 (pesos iniciales) | 97,5M | 10B posiciones, 4 dominios, sin matemáticas | 28,91 % |
| LMLM_97M_1 base | 97,6M | 8,23B tokens | 31,42 % |
| LMLM_97M_2 (este modelo) | 97,5M | fase 1 + 14,2B posiciones, 9 dominios | 32,14 % |

El autor señala que la mejora de +3,2 puntos sobre la fase 1 es significativa (unas 5 veces el error estándar de la diferencia), mientras que la diferencia de +0,7 puntos frente a LMLM_97M_1 base está dentro del ruido. También advierte de una discrepancia de unos 2 puntos entre el scorer de este repositorio y el del proyecto LMLM_97M_1 (33,4 % frente a 31,42 % con los mismos pesos), sin explicación documentada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (97,5 millones de parámetros, unos 0,4 GB de pesos) y en torno a 0,2-0,25 GB en fp16/bf16, más el coste del contexto y del código de inferencia.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 4090 o incluso una GTX 1650 pueden ejecutarlo con holgura. Para lotes grandes, A100 o H100 no aportan ventaja significativa por el tamaño reducido del modelo.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: al no usar `transformers`, no es directamente compatible con vLLM, TGI ni Ollama sin adaptación; el despliegue requiere el código PyTorch propio incluido en el repositorio. La conversión a GGUF para llama.cpp requeriría trabajo adicional no documentado.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HellaSwag | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LMLM_97M_2 | 97,5M | no disponible | 32,14 % (scorer propio) | Apache 2.0 | Hugging Face |
| LMLM_97M_1 base | 97,6M | no disponible | 31,42 % (mismo scorer) / 33,4 % (scorer del proyecto) | Apache 2.0 (según repo del autor) | Hugging Face |
| MoE 100M (experimento previo del autor) | 99,7M (2 activos) | no disponible | 27,17 % (mismo scorer) | no disponible | no disponible como modelo publicado |
| GPT-2 small | 124M | 1.024 tokens | no disponible en la información | MIT | Hugging Face |

La comparación con GPT-2 small u otros modelos pequeños de referencia no puede establecerse con rigor porque el autor no ha re-puntuado esos modelos con su propio scorer y advierte explícitamente de que los números de distintos scorers no son comparables entre sí.

## Limitaciones y advertencias

- Modelo de investigación y aprendizaje: el propio autor advierte de que inventa datos y que sus respuestas deben verificarse.
- Riesgo elevado de alucinación: con MMLU del 26,19 % y TriviaQA exact match del 0,25 %, la fiabilidad factual es muy baja.
- Rendimiento débil en razonamiento de sentido común y conocimiento: OpenBookQA 18,0 % y CommonsenseQA 19,41 % están cerca o por debajo de niveles útiles.
- Solo inglés: no soporta castellano ni otros idiomas.
- Longitud de contexto no documentada: limita su uso en tareas que requieran ventanas largas.
- Sin soporte de `transformers`: no se integra con el ecosistema estándar (vLLM, TGI, Ollama) sin adaptación del código.
- Discrepancias de evaluación no resueltas: la diferencia de 2 puntos entre scorers en HellaSwag impide comparaciones fiables con cifras publicadas de otros modelos.
- Licencia Apache 2.0: permite uso comercial, pero el propio autor desaconseja implícitamente el uso en producción por la calidad del modelo.
- Sin datos de sesgos documentados: no hay evaluación de sesgos ni de seguridad en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sraivante/LMLM_97M_2
- Dataset de entrenamiento: https://huggingface.co/datasets/sraivante/LMLM_97M_2-data
- Modelo predecesor: https://huggingface.co/sraivante/LMLM_97M_1
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset soda: https://huggingface.co/datasets/allenai/soda
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
