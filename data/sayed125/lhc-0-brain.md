# sayed125/lhc-0-brain

## Resumen

LHC-0 Brain (publicado también como LHC-0 W4) es un sistema de recuperación semántica bilingüe árabe-inglés desarrollado por el usuario independiente sayed125. No es un modelo generativo de lenguaje: su función principal es el emparejamiento de frases mediante un codificador contrastivo que proyecta texto a un espacio vectorial compartido, sobre el que se realiza búsqueda por similitud coseno contra una base de conocimiento. La arquitectura se presenta como "zero-stacked-layers" (sin capas apiladas), con la profundidad delegada a un mecanismo de iteración temporal, e incorpora componentes simbólicos (calculadora BODMAS) y un módulo de confianza calibrada.

El proyecto se enmarca en una "arquitectura cognitiva" inspirada en el hemisferio izquierdo, con nombres de componentes tomados de la neuroanatomía (Broca, Wernicke, hipocampo) que el propio autor aclara que son metáforas funcionales, no afirmaciones biológicas. El repositorio ocupa 0.2 GB y no registra descargas ni interacciones en el momento de la consulta.

Su relevancia es limitada y de nicho: se trata de un trabajo de investigación personal, con licencia restrictiva y sin benchmarks publicados frente a referencias estándar salvo los recogidos en su propia model card, que el autor documenta con un nivel de autocrítica inusual (advertencias explícitas sobre fugas de datos y sobre la no generalización de ciertos resultados).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador contrastivo con "zero-stacked-layers"; profundidad mediante iteración temporal; componentes simbólicos auxiliares |
| Parámetros totales | Aproximadamente 4,2 M en el codificador (matriz W de 32768×128); total del sistema no disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el sufijo W4 no se documenta como cuantización) |
| Idiomas soportados | Árabe (ar) e inglés (en) |
| Licencia | Mixed-sources-research-use (uso de investigación; no es una licencia open source estándar) |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento

El núcleo es un codificador contrastivo que opera sobre características de slots con hashing (hashed slot features) mediante una matriz de proyección de 32768×128, es decir, unos 4,2 millones de parámetros. La profundidad no proviene del apilamiento de capas transformer, sino de la iteración temporal sobre una única etapa de transformación. El entrenamiento usa la pérdida InfoNCE combinada con una penalización de "hermanos" (repulsión entre ejemplos próximos), sobre 300.000 ejemplos muestreados con semilla fija de un pool de 3.605.197 pares construido a partir de 16 fuentes. La composición del muestreo es 40 % pares paralelos reales, 25 % aislados aumentados, 20 % slot-aware y 15 % de protección sintética, con 40.000 pasos y batch de 128 (unos 5,12 millones de exposiciones).

El sistema se completa con una base de conocimiento de 243 hechos (151 KB) consultada por similitud coseno, una calculadora simbólica BODMAS escrita a mano (no aprendida) y un módulo de confianza calculado como media ponderada del top-1 y del margen entre top-1 y top-2, con umbral 0,45, o alternativamente mediante calibración de Platt. La model card incluye una auditoría de contaminación poco habitual: distingue entre "disponibilidad" de un ítem en el pool, "exposición" efectiva durante el muestreo (3,32 % global) y "memorización", y concluye que las diferencias observadas en Tanzil y Bible son atribuibles a selección de ítems, no a memorización, tras comparar con un control no entrenado en esos conjuntos.

## Capacidades

- Recuperación semántica bilingüe árabe-inglés sobre una base de conocimiento propia, con respuesta por top-1.
- Búsqueda por similitud vectorial sobre documentos del usuario (caso de uso previsto en la versión 2).
- Cálculo aritmético simbólico con precedencia de operadores (BODMAS), no neuronal.
- Estimación de confianza por consulta, con umbral o calibración de Platt.
- No genera texto: no hay capacidades de generación, razonamiento libre, código ni matemáticas más allá de la calculadora simbólica.
- Sin soporte documentado de tool calling, function calling ni razonamiento multi-paso agéntico.
- Sin capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Búsqueda semántica en bases de conocimiento internas bilingües: el sistema indexa pares de frases o documentos y devuelve el más próximo por similitud coseno, adecuado para catálogos de preguntas frecuentes en árabe e inglés.
- Emparejamiento de frases en corpus paralelos: útil para alinear oraciones en proyectos de traducción o creación de memorias de traducción, dado que su tarea nativa es el twin-retrieval.
- Enrutamiento de consultas a artículos de ayuda: con 243 hechos en la base de demostración, sirve como prototipo de asistente de soporte que devuelve el artículo más relevante en lugar de una respuesta generada.
- Deduplicación y detección de paráfrasis en árabe: el espacio vectorial compartido permite identificar oraciones equivalentes entre ambos idiomas.
- Filtro de recuperación previo a un modelo generativo: como primera etapa de un pipeline RAG, seleccionando candidatos que después procesaría un LLM, aunque su tamaño de base es reducido.
- Investigación en arquitecturas cognitivas: el código y la metodología de auditoría de contaminación sirven como material de estudio para quienes trabajan en codificadores contrastivos de bajo parámetro.

## Benchmarks y rendimiento

Resultados de la model card en FLORES-101 devtest (n=1.012), recuperación R@1 / R@5 / MRR:

| Sistema | ar→en R@1 / R@5 / MRR | en→ar R@1 / R@5 / MRR |
|---|---|---|
| LHC-0 W4 | 0,9358 / 0,9802 / 0,9561 | 0,9338 / 0,9832 / 0,9549 |
| LHC-0 W4.1 | 0,9348 / 0,9802 / 0,9545 | 0,9476 / 0,9792 / 0,9636 |
| LaBSE (referencia) | 0,9980 / 0,9990 / 0,9985 | 0,9990 / 0,9990 / 0,9990 |
| multilingual-e5-small (referencia) | 0,9417 / 0,9921 / 0,9637 | 0,9684 / 0,9970 / 0,9802 |
| fastText+Procrustes (entrenado en el mismo pool) | 0,9101 / 0,9704 / 0,9379 | 0,6818 / 0,8498 / 0,7599 |

Resultados en conjuntos propios (n=300, 300 candidatos, semilla 41), sobre conjuntos completos antes de depuración:

| Conjunto | W4 ar→en / en→ar | W4.1-Robust ar→en / en→ar |
|---|---|---|
| Tanzil | 0,230 / 0,247 | 0,240 / 0,243 |
| Bible | 0,497 / 0,477 | 0,560 / 0,520 |
| NeuLab-TED (no generalizable) | 0,917 / 0,903 | 0,913 / 0,910 |
| ALL (mezcla triple) | 0,590 / 0,610 | 0,623 / 0,597 |

El propio autor advierte que los resultados de NeuLab-TED no son generalizables por contaminación de disponibilidad (99,2 %) y que el agregado sin TED es 0,393 / 0,367.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para el codificador de 4,2 M de parámetros; el sistema completo, con base de conocimiento de 151 KB, cabe en CPU.
- GPU recomendadas: ninguna en particular; cualquier GPU consumer (GTX 1060 en adelante) es suficiente. A100 o H100 no aportan ventaja para este tamaño.
- Cabe holgadamente en GPU consumer y en entornos sin GPU.
- Opciones de despliegue: inferencia directa con el código del repositorio; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | FLORES ar→en R@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LHC-0 W4 | ~4,2 M (codificador) | No disponible | 0,9358 | Mixed-sources-research-use | Hugging Face |
| LaBSE | ~471 M | 256 tokens | 0,9980 | Apache 2.0 | Hugging Face |
| multilingual-e5-small | ~118 M | 512 tokens | 0,9417 | MIT | Hugging Face |
| fastText+Procrustes | No disponible | No aplica | 0,9101 | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, no responde preguntas fuera de su base de conocimiento y no debe presentarse como asistente conversacional.
- La base de conocimiento de demostración contiene solo 243 hechos; su utilidad real depende de la base que aporte el usuario.
- Resultados débiles en dominios clásicos y religiosos (Tanzil 0,23; Bible 0,50 en R@1), lejos de las referencias multilingües.
- El autor documenta contaminación por disponibilidad en NeuLab-TED (99,2 %) y exposición efectiva del 7,2 %; esos resultados no deben citarse como generalización.
- La licencia "mixed-sources-research-use" no es una licencia open source estándar y restringe el uso comercial; conviene revisar el fichero LICENSE.txt antes de cualquier despliegue en producción.
- Los datos de entrenamiento provienen de 16 fuentes con licencias heterogéneas, lo que añade incertidumbre jurídica para uso comercial.
- Sesgos conocidos: no documentados; el corpus incluye textos religiosos y clásicos que pueden introducir sesgos de dominio.
- Riesgo de alucinación bajo en el sentido generativo (no genera texto), pero riesgo de recuperación incorrecta cuando la confianza supera el umbral sin que el resultado sea relevante.
- Sin métricas publicadas de latencia ni de rendimiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sayed125/lhc-0-brain
- Licencia: https://huggingface.co/sayed125/lhc-0-w4/blob/main/LICENSE.txt
- Dataset ATHAR: https://huggingface.co/datasets/mohamed-khalil/ATHAR
