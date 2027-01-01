# rusting-studio/SparkV1.2-500M

## Resumen

SparkV1.2-500M es un modelo de lenguaje bilingüe (inglés y alemán) de 500 millones de parámetros anunciado por rusting-studio (RustingStudio) para uso local. Su objetivo declarado es responder preguntas sobre documentos, resumir conversaciones y extraer datos de texto cotidiano (por ejemplo, localizar un plazo de cancelación en una confirmación de reserva). La arquitectura, denominada MoR12, combina 12 bloques transformer densos con un enrutador de recursión que repite el paso por los bloques 6 y 7 para una selección de tokens, junto con tablas de memoria de n-gramas.

El estado del proyecto es de reinicio: el autor indica que el preentrenamiento volverá a empezar desde el paso cero con pesos inicializados de nuevo, porque el checkpoint anterior es incompatible con el diseño de 12 bloques. No existen todavía pesos publicados ni resultados de benchmark del propio modelo; el repositorio de Hugging Face ocupa 0,0 GB. El entrenamiento planificado cubre 8.283.045.888 posiciones de token (mitad inglés, mitad alemán), 442.645 actualizaciones y una ventana de contexto de hasta 65.536 tokens, en una única NVIDIA GeForce RTX 5060 Ti de 16 GB usando el framework RustingBrain.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoR12: 12 bloques transformer densos con enrutador Mixture of Recursions (bloques 6 y 7 repetidos para tokens seleccionados), GQA en 10 bloques y MLA en los bloques 4 y 11, más memoria de n-gramas |
| Parametros totales | 500.112.128 en el núcleo transformer; 800.117.120 valores aprendidos en total si se suman las tablas de n-gramas (300.004.992) |
| Parametros activos | no disponible (el enrutador apunta a una tasa de repetición del 50% en los bloques 6 y 7, sin cifra de parámetros activos publicada) |
| Longitud de contexto | 65.536 tokens (configurado); atención global vía MLA en bloques 4 y 11, ventana local de 2.048 tokens en los otros 10 bloques |
| Tipos de cuantizacion | no disponible (el entrenamiento usa BF16 con FP8 opcional para operaciones matriciales) |
| Idiomas soportados | en, de |
| Licencia | no disponible |
| Formato de pesos | no disponible (no hay pesos publicados; repositorio de 0,0 GB) |

## Arquitectura y entrenamiento

MoR12 combina 12 bloques transformer densos con un enrutador Mixture of Recursions: todos los tokens atraviesan los bloques 6 y 7 una vez y el enrutador selecciona un subconjunto para una segunda pasada por los mismos pesos, con un objetivo de tasa de repetición del 50%. Diez bloques usan grouped-query attention sobre los 2.048 tokens más recientes, mientras que los bloques 4 y 11 usan multi-head latent attention sobre todo el texto precedente, lo que da acceso a pasajes distantes tanto antes como después de los bloques repetidos. Antes de los bloques 3 y 9, cada token lee un subconjunto pequeño de tablas de búsqueda de bigramas y trigramas (300.004.992 valores aprendidos). El núcleo transformer suma 500.112.128 parámetros; en conjunto, 800.117.120 valores aprendidos.

El preentrenamiento planificado se ejecuta desde cero en una única RTX 5060 Ti de 16 GB con RustingBrain, AdamW con estados de optimizador en 8 bits y precisión mixta BF16 con operaciones FP8 opcionales. El plan abarca 8.283.045.888 posiciones de token en 442.645 actualizaciones, con 4.141.522.944 posiciones por idioma (inglés y alemán, incluidas las fronteras de documento). La mezcla incluye artículos educativos, libros, material de referencia y ejemplos resueltos; las secuencias cortas, de 8K, 32K y 64K se intercalan, y los documentos de 32K y 64K representan el 22,1% de las posiciones. El autor señala que falta verificar el entrenamiento a 64K en la GPU objetivo y medir la calidad de recuperación en ambos idiomas. En post-entrenamiento se prevé enseñar al modelo a razonar en pasos cortos y a responder directamente las peticiones simples, comparando ambos modos en precisión, longitud de respuesta y latencia.

## Capacidades

- Generación de texto y respuesta a preguntas sobre documentos en inglés y alemán.
- Extracción de datos de textos cotidianos y detección de información ausente en un documento (por ejemplo, un plazo de cancelación que no aparece).
- Resumen de conversaciones.
- Razonamiento en pasos cortos previsto para el post-entrenamiento, con modo de respuesta directa para peticiones simples (aún no entrenado en la fecha de la ficha).
- Ventana de contexto de hasta 65.536 tokens con acceso global vía MLA en los bloques 4 y 11.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible más allá del plan de post-entrenamiento.
- Capacidades multilingües: limitadas a inglés y alemán.
- Visión, audio y modo de pensamiento con etiquetas think: no disponible.

## Casos de uso

- Extracción de cláusulas en documentos administrativos: el modelo puede procesar contratos, confirmaciones de reserva o facturas de hasta 65.536 tokens y devolver campos concretos como fechas límite, importes o condiciones, o indicar que el dato falta.
- Resumen de hilos de conversación: con la ventana de 64K puede condensar hilos largos de correo o chat en inglés y alemán manteniendo los puntos accionables.
- Clasificación y verificación de inferencias en alemán e inglés: con entrenamiento paritario en ambos idiomas, es adecuado para tareas de tipo NLI (¿se deduce esta afirmación de esta premisa?) y de paráfrasis en entornos bilingües.
- Asistente local de documentación técnica: al ejecutarse en una RTX 5060 Ti de 16 GB y con pesos de 500M más tablas de n-gramas, puede desplegarse en estaciones de trabajo sin conexión para consultar manuales y referencias internas.
- Prototipado de pipelines RAG bilingües: su contexto de 64K y su coste de inferencia bajo permiten usarlo como generador en pruebas de recuperación aumentada antes de escalar a modelos mayores.
- Filtrado y anonimización de textos: extracción de entidades y detección de datos sensibles en documentos alemanes e ingleses en un equipo de escritorio.
- Evaluación de investigación en arquitecturas recursivas: el diseño MoR12 con repetición enrutada de bloques y memoria de n-gramas sirve como banco de pruebas reproducible para estudiar eficiencia de parámetros frente a calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo en la información disponible. La model card incluye únicamente una tabla comparativa de cinco modelos de referencia evaluados con los mismos 299 pares de preguntas en inglés y alemán (piloto de desarrollo, prompt zero-shot, respuesta de una sola letra):

| Modelo | Tarea | Pares | Inglés | Alemán | Diferencia (pp) | Intervalo 95% (pp) |
|---|---|---:|---:|---:|---:|---:|
| Qwen2.5-0.5B-Instruct | Global-MMLU | 100 | 50,0% | 31,0% | -19,0 | -30,0 a -8,0 |
| Qwen2.5-0.5B-Instruct | XNLI | 100 | 67,0% | 39,0% | -28,0 | -38,6 a -17,4 |
| Qwen2.5-0.5B-Instruct | PAWS-X | 99 | 70,7% | 47,5% | -23,2 | -38,1 a -8,4 |
| Qwen2.5-0.5B | Global-MMLU | 100 | 46,0% | 29,0% | -17,0 | -29,2 a -4,8 |
| Qwen2.5-0.5B | XNLI | 100 | 68,0% | 37,0% | -31,0 | -43,6 (resto de datos no incluido en la información disponible) |

Estos números corresponden a los modelos de referencia, no a SparkV1.2, y sirven como línea base para comparar la brecha inglés-alemán que el autor pretende reducir.

## Requisitos de hardware

- VRAM estimada: no disponible con cifras oficiales. Con 500M parámetros del núcleo, la inferencia en BF16 requeriría alrededor de 1 GB solo para pesos; en cuantización de 8 bits o 4 bits el peso baja a rangos de cientos de MB, pero las tablas de n-gramas (300M valores aprendidos) y la caché KV para 64K tokens añaden memoria no cuantificada en la información disponible.
- GPU de entrenamiento objetivo: una NVIDIA GeForce RTX 5060 Ti de 16 GB. El autor probó una actualización con un documento de 32.768 tokens en una RTX 3060 en BF16.
- GPU recomendadas para inferencia: no disponible; por tamaño, cabe en GPU de consumo tipo RTX 3060 o RTX 5060 Ti, siempre que la memoria alcance para las tablas y la caché KV a la longitud de contexto deseada.
- Opciones de despliegue: el autor usa el framework propio RustingBrain; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SparkV1.2-500M | 500M en el núcleo; 800,1M valores aprendidos con n-gramas | 65.536 tokens | en, de | no disponible | Sin pesos publicados (repositorio de 0,0 GB) |
| Qwen2.5-0.5B-Instruct | 0,5B | no disponible en esta ficha | multilingüe | no disponible en esta ficha | Referenciado en la model card como modelo de referencia evaluado |
| Qwen2.5-0.5B | 0,5B | no disponible en esta ficha | multilingüe | no disponible en esta ficha | Referenciado en la model card como modelo de referencia evaluado |

Los otros tres modelos de referencia mencionados en el piloto no aparecen identificados en la información disponible, de modo que la comparativa se limita a lo recogido en la model card. SparkV1.2 se posiciona como alternativa especializada en inglés-alemán frente a los Qwen2.5-0.5B, que muestran brechas de 17 a 31 puntos porcentuales entre inglés y alemán en el piloto.

## Limitaciones y advertencias

- No hay pesos publicados ni resultados propios: el autor indica que el preentrenamiento se reinicia desde el paso cero y que las puntuaciones mostradas pertenecen a modelos de referencia.
- Licencia no especificada, por lo que el uso comercial no puede darse por permitido hasta que se publique una licencia.
- Sesgos conocidos: no disponibles; no se documenta composición detallada del dataset ni filtrado de datos.
- Riesgo de alucinación: no medido; la tarea declarada de detectar datos ausentes en un documento exige verificación previa a producción.
- Restricción de idioma: solo inglés y alemán; no se menciona soporte de castellano ni de otros idiomas.
- La calidad de recuperación en 64K tokens aún no se ha medido y el entrenamiento a 64K no está verificado en la GPU objetivo.
- El soporte de tool calling, agentes y modo de pensamiento con etiquetas think está en el plan de post-entrenamiento, no verificado.
- El coste de memoria de las tablas de n-gramas (300M valores aprendidos) y de la caché KV a longitudes largas no se detalla en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/rusting-studio/SparkV1.2-500M
- Repositorio del framework RustingBrain: https://github.com/RustingStudio/RustingBrain/commit/5f5f07a32b5a93b0a000165018c7fc2f934a62ae
- Dataset Global-MMLU: https://huggingface.co/datasets/CohereLabs/Global-MMLU
- Paper XNLI: https://aclanthology.org/D18-1269/
- Paper PAWS-X: https://aclanthology.org/D19-1382/
