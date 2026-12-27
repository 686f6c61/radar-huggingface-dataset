# vyacheslav114514/PlatonicGram-SentenceMax-Dense-v1

## Resumen

PlatonicGram-SentenceMax-Dense-v1 es un adaptador de recuperación de documentos largos en inglés que implementa interacción tardía (late interaction) a nivel de frase sobre el codificador congelado intfloat/multilingual-e5-small. Lo desarrolla el usuario vyacheslav114514 y se publica como un paquete ligero que incluye el adaptador, el código de entrenamiento e inferencia, el registro local de MTEB y un punto de entrada de verificación en CPU, sin incluir el modelo base ni el tokenizador.

El modelo aborda la recuperación de información en documentos extensos sin truncado global: divide el texto en frases, codifica cada una por separado y puntúa la consulta sumando los máximos de producto interno (MaxSim) entre frases de consulta y documento. Sobre las tareas sintéticas de LongEmbed, el modelo obtiene un 95,75% en Needle y un 100% en Passkey, frente al 97,50% y 100% respectivamente del codificador congelado sin adaptador.

Su relevancia radica en que documenta de forma transparente una ablación densa preseleccionada: el adaptador no supera al modelo base congelado en esos benchmarks, y el propio autor lo reconoce explícitamente. Es un ejemplo útil de evaluación rigurosa de adaptadores de interacción tardía y de sus costes asociados en memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador dense sobre encoder transformer (intfloat/multilingual-e5-small), con interacción tardía a nivel de frase por MaxSim |
| Parametros totales | No disponible (el adaptador aplica `unit(x + unit(x + (x − μ)W))` sobre vectores frase; dimensiones de W no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 512 subtokens por frase, sin truncado global del documento |
| Tipos de cuantizacion | No disponible (inferencia en NumPy con float32) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `mitnc-1.0` (categoría "other", enlace incluido en el repo) |
| Formato de pesos | Adaptador NumPy; no se distribuyen pesos del modelo base ni del tokenizador |

## Arquitectura y entrenamiento

El modelo se apoya en el codificador congelado `intfloat/multilingual-e5-small`. Cada frase del documento y de la consulta se codifica de forma independiente con el mismo tokenizador y modelo, con prefijo de consulta fijo en ambos lados, límite de 512 subtokens por frase y pooling por media de máscara de atención seguida de normalización unitaria. Sobre cada vector de frase se aplica un adaptador denso de la forma `unit(x + unit(x + (x − μ)W))`, donde μ se calcula únicamente con las anclas de entrenamiento del adaptador. La puntuación de consulta-documento se obtiene mediante MaxSim a nivel de frase: para cada frase de la consulta se toma el máximo producto interno frente a todas las frases del documento y se suman dichos máximos, preservando la multiplicidad de la consulta.

El entrenamiento utiliza un procedimiento NumPy sin modificar en `shared_rule.py`, con objetivo contrastivo simétrico por pares a escala 75 y un gradiente de relación adicional reescalado a 0,25 veces la norma del gradiente contrastivo, derivado de la matriz de Gram del profesor normalizada y centrada. El profesor combina tres renderizaciones alternativas del mismo pasaje, que también actúan como positivos. Se emplean cinco épocas, tamaño de lote 128 y optimizador Adam. La semilla publicada es 753001 (la primera de 753001–753008) y la semilla de muestreo 763451 selecciona 1024 grupos entre 29 176 pasajes alineados elegibles, generando 4096 entradas con 4066 frases distintas.

## Capacidades

- Recuperación de documentos largos en inglés mediante interacción tardía a nivel de frase, sin truncado global del documento.
- Codificación independiente de frases con reutilización de vectores memorizados sin normalización cruzada entre documentos.
- Puntuación exacta de MaxSim con deduplicación opcional de frases repetidas dentro de un documento.
- Interfaz MTEB para recuperación completa sobre texto plano.
- Verificación en CPU mediante un punto de entrada incluido en el paquete.
- No implementa reranking, clasificación, clustering ni embeddings de documento completo de dimensión fija.
- No soporta tool calling, agentes ni razonamiento multi-paso: no es un modelo generativo.

## Casos de uso

- Recuperación de pasajes en documentos extensos: el modelo permite puntuar consultas contra documentos de más de 1000 frases sin truncado, dividiendo el texto en frases y aplicando MaxSim, lo que resulta adecuado cuando el fragmento relevante puede estar en cualquier posición del documento.
- Búsqueda de aguja en pajar ("needle in a haystack"): el modelo está específicamente evaluado en la tarea Needle de LongEmbed, donde alcanza un 95,75%, por lo que puede usarse para localizar un pasaje concreto dentro de un documento muy largo.
- Verificación de passkeys o cadenas de credenciales: la tarea Passkey de LongEmbed obtiene un 100%, de modo que el modelo es válido para localizar claves o cadenas de identificación insertadas en documentos largos.
- Experimentación académica con interacción tardía: el paquete incluye el código de entrenamiento e inferencia y el registro local de MTEB, lo que permite reproducir el adaptador y comparar variantes a nivel de frase.
- Prototipado en entornos con recursos limitados: al ejecutarse en NumPy y verificarse en CPU, el adaptador puede integrarse en pipelines ligeros sin GPU y con reutilización de vectores memorizados.
- Evaluación comparativa de adaptadores sobre encoder congelado: el modelo sirve como referencia de ablación documentada (adaptador denso frente a contraste ordinario, profesor barajado, una vista de profesor y tres vistas) para estudiar el impacto de diseños de entrenamiento equivalentes.

## Benchmarks y rendimiento

| Configuración (mismo MaxSim a nivel de frase) | Needle | Passkey | Media Needle en 8 semillas |
|---|---:|---:|---:|
| Frozen mE5-small | 97,50% | 100% | Sin entrenamiento |
| Contraste ordinario por pares | 96,50% | 100% | 96,031% |
| Profesor de relación barajado | 95,75% | 100% | 95,938% |
| Una vista del profesor | 95,75% | 100% | 95,750% |
| PlatonicGram, tres vistas del profesor | 95,75% | 100% | 95,750% |
| Mejor ejecución pública completa (referencia independiente) | 93,25% | 100% | No disponible |

Los datos provienen del archivo de puntuaciones publicado de MTEB (188 entradas completas para Needle y 217 para Passkey tras deduplicación). Según el autor, la primera semilla publicada gana cero y pierde siete casos Needle frente al modelo congelado, con un intervalo bootstrap pareado del 95% de −4,56 a 0,00 puntos porcentuales. Frente al contraste ordinario por pares, la diferencia es de −0,75 puntos con cero victorias y tres derrotas. El autor advierte además de que la configuración inicial de adaptador de texto completo puntuó un 93,00% y la variante principal de interacción tardía (vector disperso concatenado con el semántico) un 90,75%.

## Requisitos de hardware

- Inferencia en CPU con NumPy: el punto de entrada de verificación incluido en el paquete está diseñado para ejecutarse en CPU sin GPU.
- Memoria para vectores: el mayor documento Needle observado contiene 1467 filas distintas, aproximadamente 2,15 MiB solo para vectores float32 contiguos; el almacenamiento escala con el número de frases del corpus.
- Modelo base requerido: el paquete no incluye `intfloat/multilingual-e5-small` ni el tokenizador, que deben descargarse aparte; sus requisitos de VRAM no están disponibles en la información proporcionada.
- Aceleración GPU: no se especifican GPU recomendadas ni medidas de latencia y throughput en la información disponible.
- Opciones de despliegue: integración mediante la interfaz MTEB registrada localmente; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un adaptador de recuperación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Needle | Passkey | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PlatonicGram-SentenceMax-Dense-v1 | Adaptador sobre encoder congelado | 512 subtokens por frase, sin truncado global | 95,75% | 100% | mitnc-1.0 | Hugging Face (repo 0,0 GB) |
| Frozen mE5-small (intfloat/multilingual-e5-small) | No disponible | No disponible | 97,50% | 100% | No disponible | Hugging Face |
| Mejor ejecución pública completa del archivo MTEB (referencia independiente) | No disponible | No disponible | 93,25% | 100% | No disponible | Archivo de resultados MTEB |

La comparación con modelo congelado indica que el adaptador no mejora la recuperación en Needle y mantiene Passkey al 100%. El autor señala que el archivo público contiene 188 entradas para Needle y 217 para Passkey, con ocho entradas públicas de Passkey ya en el 100%, y que las diferencias observadas no permiten afirmar significancia estadística.

## Limitaciones y advertencias

- El adaptador no supera al modelo base congelado en Needle (95,75% frente a 97,50%) y el autor lo declara explícitamente como una ablación densa preseleccionada tras la comparación agregada.
- El coste en memoria crece con el número de frases del documento (hasta 1467 filas y ~2,15 MiB por documento en Needle), lo que lo hace menos compacto que un codificador de un solo vector.
- La división en frases es heurística (saltos de línea o espacios tras punto, interrogación o exclamación) y los títulos de consulta y documento deben incluirse en el texto.
- No implementa reranking, clasificación, clustering ni embedding de documento completo de dimensión fija.
- El rendimiento en documentos largos reales y la transferencia multilingüe no están establecidos; la evaluación usa solo tareas sintéticas de LongEmbed en inglés.
- Las diferencias por lotes en CPU pueden inducir pequeñas variaciones en coma flotante.
- La licencia `mitnc-1.0` es de categoría "other"; conviene revisar el archivo LICENSE del repositorio antes de un uso comercial.
- Riesgo de sesgos y de alucinación propios del encoder base congelado: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vyacheslav114514/PlatonicGram-SentenceMax-Dense-v1
- Licencia: https://huggingface.co/vyacheslav114514/PlatonicGram-SentenceMax-Dense-v1/blob/main/LICENSE
- Paper de LongEmbed: https://arxiv.org/abs/2404.12096
- Paper sobre el principio de late interaction: https://arxiv.org/abs/2004.12832
- Tarea Needle en MTEB: https://leaderboard.mteb.org/tasks/LEMBNeedleRetrieval
- Tarea Passkey en MTEB: https://leaderboard.mteb.org/tasks/LEMBPasskeyRetrieval
- Archivo de resultados MTEB: https://huggingface.co/datasets/mteb/results/tree/d95fc0e5d26c5b0a0b752d00d69becabca3751ef
