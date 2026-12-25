# sanjayrajakumar/kgqa-path-reranker-webqsp

## Resumen
`sanjayrajakumar/kgqa-path-reranker-webqsp` es un cross-encoder basado en `cross-encoder/ms-marco-MiniLM-L-6-v2` que puntúa cómo de bien responde una ruta de relaciones de Freebase a una pregunta en lenguaje natural. Forma parte del sistema KGQA de Jayy1287 (proyecto de fin de grado del NIT Calicut) para responder preguntas sobre grafos de conocimiento completos e incompletos, actuando como selector de ruta: recibe la pregunta y las rutas candidatas de uno o dos saltos que salen de la entidad tema y devuelve una puntuación por par (pregunta, ruta).

Con 22,7 millones de parámetros y una longitud máxima de entrada de 64 tokens, es un modelo muy ligero pensado para reranking dentro de un pipeline de KGQA, no para generación. Su relevancia radica en que mejora el Hits@1 estricto en WebQSP (75,7 en grafo completo y 56,7 en grafo reducido al 50 % de aristas) con un coste de entrenamiento de unos 9 minutos en cuatro hilos de CPU y una licencia Apache 2.0 permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT/MiniLM) para clasificación de secuencias, cross-encoder de dos entradas |
| Parametros totales | 22.713.601 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 tokens (max_length usado en entrenamiento e inferencia de ejemplo) |
| Tipos de cuantizacion | No disponible (pesos safetensors en fp32; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |
| Salida | Una puntuación sin normalizar por par (pregunta, ruta) |

## Arquitectura y entrenamiento
El modelo es un cross-encoder derivado de `cross-encoder/ms-marco-MiniLM-L-6-v2` (22 millones de parámetros). Recibe la pregunta normalizada (en minúsculas y sin puntuación) y la ruta verbalizada (relaciones de Freebase con puntos y guiones bajos sustituidos por espacios) como par de secuencias, y produce un único logit por par. La comparación de puntuaciones se hace dentro de las candidatas de una misma pregunta; aplicar softmax sobre ellas da una distribución sobre rutas.

El entrenamiento usa las 2.812 preguntas de entrenamiento de WebQSP cuya entidad tema está en el grafo, excluyendo un conjunto de desarrollo retenido de 285 preguntas y sin usar ninguna pregunta de test. Como positivos se toman la ruta anotada y cualquier ruta cuyas respuestas en el grafo coincidan con las respuestas gold (F1 ≥ 0,5), sumando 2.175 positivos equivalentes en respuesta. Los negativos son el resto de rutas de uno y dos saltos desde la entidad tema, con la mitad de las muestras formadas por negativos duros que comparten relación o la mayor parte de sus palabras con una ruta gold. La función de pérdida es entropía cruzada listwise con un positivo frente a 15 negativos por pregunta. Ajuste: 2 épocas, AdamW, tasa de aprendizaje 3e-5 con 10 % de calentamiento y decaimiento lineal, 8 preguntas por paso, longitud máxima 64, semilla 0.

## Capacidades
- Puntuación de rutas de relaciones de Freebase frente a preguntas en inglés (reranking de candidatos de uno y dos saltos).
- Selección de la ruta con mayor puntuación para seguirla hasta las respuestas en el grafo.
- Combinación con otros generadores de rutas (BeamQA, SPARQL) y con un ejecutor que recurre a link prediction cuando falta una arista.
- Salida numérica apta para comparar candidatas dentro de una misma pregunta o para aplicar softmax y obtener una distribución.
- No es un modelo generativo: no produce texto libre ni respuestas finales, solo puntuaciones.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés; no se documenta soporte de otros idiomas.
- Integración con `text-embeddings-inference` y endpoints compatibles, según las etiquetas del Hub.

## Casos de uso
- Selección de ruta en KGQA sobre Freebase: dado un tema y las rutas candidatas, el reranker elige la más probable y el ejecutor la recorre para obtener las respuestas; es su función principal y está validado en WebQSP.
- Atención al cliente sobre grafos de conocimiento internos: si el esquema es compatible con el de Freebase, sirve para enrutar preguntas de usuario hacia la relación correcta (por ejemplo, lugar de nacimiento o nacionalidad de una persona) en lugar de usar un LLM generativo.
- Reranking de resultados de búsqueda estructurada: en un pipeline que recupera muchas rutas candidatas, el cross-encoder reduce a unas pocas las que se ejecutan, ahorrando consultas al grafo.
- Evaluación comparativa de generadores de rutas: se usa para medir qué generador propone rutas mejor puntuadas y para combinar varios generadores con pesos basados en las puntuaciones del reranker.
- Detección de rutas en grafos incompletos: en el ajuste de grafo reducido al 50 % de aristas, el reranker alcanza 56,7 de Hits@1 estricto y 62,4 al combinarlo con completado por reglas y link prediction tipada, útil cuando faltan aristas.
- Prototipado de bajo coste: con 22,7 M de parámetros y entrenamiento en unos 9 minutos en cuatro hilos de CPU, sirve para experimentar con reranking de rutas antes de invertir en modelos mayores.
- Clasificación por defecto en el pipeline `text-classification` de Transformers: al estar integrado en el ecosistema del Hub, se puede desplegar con la API estándar `AutoModelForSequenceClassification`.

## Benchmarks y rendimiento
Resultados publicados en la model card sobre Hits@1 estricto en las 1.639 preguntas de test de WebQSP, sobre el subgrafo de Freebase publicado con BeamQA (el grafo a la mitad conserva un 50 % aleatorio de las aristas):

| Configuracion | Grafo completo | Grafo a la mitad |
|---|---|---|
| Reranker solo | 75.7 | 56.7 |
| Reranker + BeamQA + rutas SPARQL | 77.8 | 58.4 |
| + completado por reglas y link prediction tipada (solo grafo a la mitad) | – | 62.4 |

Además, la ruta top del reranker coincide con una ruta gold anotada en el 64,9 % de las preguntas de test del grafo completo. Los intervalos de confianza, tests de significación y ablaciones están en `research/RESEARCH.md` del repositorio. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: muy baja, aproximadamente entre 100 MB y 500 MB según el tamaño de lote y si se ejecuta en fp32 o fp16, dado que el repositorio pesa 0,1 GB y el modelo tiene 22,7 M de parámetros.
- GPU recomendadas: no es necesaria GPU; funciona en CPU. Cualquier GPU consumer reciente (RTX 3060, RTX 4090, etc.) es sobrada.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: `transformers` (usado en el ejemplo de la model card), `text-embeddings-inference` (etiqueta del Hub), endpoints compatibles; el modelo es pequeño y admitiría exportación a ONNX o a formatos de llama.cpp, aunque no se documenta.
- Latencia y throughput estimados: no disponible. Como referencia indirecta, el entrenamiento de 2 épocas sobre 2.812 preguntas con negativos tardó unos 9 minutos en cuatro hilos de CPU.
- Longitud máxima de entrada de 64 tokens: batching con `padding=True, truncation=True` según el ejemplo del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanjayrajakumar/kgqa-path-reranker-webqsp` | 22,7 M | 64 tokens | Reranking de rutas KGQA (Freebase/WebQSP) | Apache 2.0 | Hub de Hugging Face |
| `cross-encoder/ms-marco-MiniLM-L-6-v2` (base) | 22 M | 512 tokens (estándar MiniLM) | Reranking de pasajes en búsqueda web (MS MARCO) | Apache 2.0 | Hub de Hugging Face |
| BeamQA (Atif et al., SIGIR 2023) | No disponible | No disponible | Generación y ejecución de rutas sobre Freebase | No disponible | Referencia en paper |
| Modelos tipo LLM para KGQA (p. ej. variantes de Llama o GPT) | Decenas de miles de millones | Miles de tokens | Respuestas generativas sobre grafos | Según modelo | Múltiples proveedores |

Comparación cualitativa: frente a su modelo base, comparte arquitectura y tamaño pero se especializa en rutas de relaciones de Freebase verbalizadas en lugar de pasajes web; frente a BeamQA se usa como componente del ensamblaje (el propio sistema combina ambos); frente a LLM de KGQA es tres órdenes de magnitud más pequeño y no genera texto, pero requiere muchos menos recursos y da puntuaciones calibrables por ruta. No hay modelos de reranking específicos de KGQA ampliamente establecidos en la información disponible para una comparación más amplia.

## Limitaciones y advertencias
- Entrenado con nombres de relación de Freebase tal como aparecen en WebQSP; otros esquemas requieren reentrenamiento.
- Solo rankea rutas: no aplica restricciones como fechas, ordinales ni "primero"/"último", que algunas preguntas de WebQSP necesitan.
- Solo ve nombres de relación, no entidades: no puede distinguir dos rutas que se leen igual pero conectan entidades distintas.
- Entrada de 64 tokens: rutas y preguntas más largas se truncan, lo que puede degradar las puntuaciones.
- Dependencia de normalización y verbalización concretas: pregunta en minúsculas sin puntuación y ruta con puntos y guiones bajos convertidos en espacios; no aplicarlas altera los resultados.
- Idioma restringido al inglés; no se documenta rendimiento en otros idiomas.
- Sesgos: heredados de WebQSP y de Freebase (cobertura desigual de entidades y dominios), más los posibles sesgos de MS MARCO en el modelo base.
- Riesgo de alucinación: no aplica en sentido generativo, pero puede elegir rutas sinónimas o erróneas dentro de las candidatas y, al combinarse con link prediction, propagar errores a la respuesta final.
- Licencia Apache 2.0 permisiva, también para uso comercial; los datasets WebQSP y BeamQA tienen sus propios términos y no se redistribuyen en el repositorio.
- Cuidado en producción con las reglas de normalización, el truncado a 64 tokens y la falta de redondeo o calibración formal de las puntuaciones (comparar solo dentro de una misma pregunta).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/sanjayrajakumar/kgqa-path-reranker-webqsp
- Repositorio del sistema KGQA: https://github.com/Jayy1287/KGQA/tree/dev
- Script de entrenamiento: https://github.com/Jayy1287/KGQA/blob/dev/scripts/train_reranker.py
- Informe de investigación con intervalos de confianza y ablaciones: https://github.com/Jayy1287/KGQA/blob/dev/research/RESEARCH.md
- Citación: https://github.com/Jayy1287/KGQA/blob/main/CITATION.cff
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L-6-v2
- Paper de WebQSP (Yih et al., ACL 2016): no disponible como enlace en la información proporcionada
- Paper de WebQuestions (Berant et al., EMNLP 2013): no disponible como enlace en la información proporcionada
- Paper de BeamQA (Atif et al., SIGIR 2023): no disponible como enlace en la información proporcionada
