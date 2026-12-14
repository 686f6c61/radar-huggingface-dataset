# rxavier/spica-ranker

## Resumen

Spica ranker es un modelo de ranking para recomendación musical de siguiente pista, desarrollado por rxavier y publicado bajo licencia MIT. No es un modelo generativo: recibe hasta seis pistas recientes como contexto y asigna una puntuación a cada pista candidata, de modo que la de mayor puntuación es la selección. Está entrenado sobre 1.094.969 filas de contexto correspondientes a 796.937 grabaciones de 28 fuentes de radio, listas de reproducción y programas de DJ.

El modelo tiene 1.785.137 parámetros y una arquitectura compacta basada en un codificador compartido de pistas, un transformer de dos capas sobre el contexto reciente y una cabeza de cross-attention que puntúa cada candidata. La entrada se compone de descriptores acústicos de bajo nivel de Essentia (377 dimensiones), un bloque vectorial de 133 dimensiones (mfcc, gfcc, barkbands, erbbands, melbands) y el año de publicación.

Su relevancia radica en que ofrece una alternativa ligera y desplegable en CPU para sistemas de recomendación de secuencias musicales, con un runner en numpy que evita depender de PyTorch en producción. El modelo está pensado para integrarse en catálogos de música codificados una sola vez, ya que la representación de candidatas es independiente del contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 2 capas sobre contexto + cross-attention + MLP de puntuación, con codificador compartido de pistas |
| Parametros totales | 1.785.137 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 6 pistas recientes |
| Tipos de cuantizacion | No disponible (pesos en safetensors en precisión original) |
| Idiomas soportados | No aplica (modelo de audio, no de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors) y config.json |

## Arquitectura y entrenamiento

La arquitectura se compone de tres bloques. Primero, un codificador compartido que transforma cada pista en un vector de 256 dimensiones a partir de 377 descriptores de bajo nivel de Essentia, 133 medias vectoriales y el año de publicación codificado como `[z, known]`. Segundo, un transformer de dos capas que procesa las hasta seis pistas recientes con embeddings posicionales y produce un resumen mediante media. Tercero, una cabeza de cross-attention que puntúa cada candidata contra el resumen del contexto mediante una MLP sobre la concatenación `[candidate, summary, candidate * summary]`.

El entrenamiento emplea un objetivo multi-positivo: cada contexto se puntúa contra todos los positivos del lote y cada sucesor real de la misma pista ancla presente en el lote también recibe masa objetivo, evitando tratar otras continuaciones reales como respuestas incorrectas. El corpus proviene de 28 fuentes (emisoras de radio, listas de reproducción y programas de DJ). Se descartaron las 71 probabilidades de clasificadores de alto nivel de Essentia como entrada, con una pérdida de solo el 1,4 % relativo en R@1 de validación. El bloque vectorial de timbre (133 dimensiones) aportó una mejora de hit@10 de .0982 a .1138 y hit@32 de .1668 a .1850. Eliminar el año supuso una caída del 33 % y eliminar las características de bajo nivel, del 25 %.

## Capacidades

- Ranking de pistas candidatas como continuación de una secuencia musical de hasta seis pistas.
- Puntuación de un catálogo completo reutilizando la codificación de candidatas, ya que su embedding es independiente del contexto.
- Inferencia sin PyTorch mediante `numpy_runner.py`, que lee directamente `model.safetensors` y `config.json` e implementa el codificador, el transformer de contexto y la cabeza de atención en numpy, con paridad de ~3e-6 de error absoluto máximo respecto al módulo de torch.
- Codificación de catálogo en lote: `encode(lowlevel, year)` transforma `(n, 377)` en `(n, 256)`.
- Puntuación por lotes: `score(context_emb, cand_emb)` acepta contexto de 1 a 6 pistas y n candidatas.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, por no ser un modelo de texto.
- No es un modelo generativo: produce una puntuación por candidata, no texto ni audio.

## Casos de uso

- Recomendación de siguiente pista en emisoras de radio: el modelo puntúa candidatas contra las últimas seis pistas emitidas, aprovechando que su R@1 aumenta con la longitud del contexto (.0820 con una pista, .1182 con tres o más).
- Listas de reproducción automáticas: codificar el catálogo una sola vez con el codificador compartido y reejecutar solo la cabeza por consulta, lo que reduce el coste a una proyección 256×256 y una multiplicación de matrices sobre el catálogo.
- Programas de DJ y sesiones curadas: el entrenamiento con fuentes de DJ-show permite capturar transiciones propias de sesiones, con R@1 de .295 en la fuente kpoo y .192 en kuyi.
- Sistemas de descubrimiento musical en producción: el runner en numpy permite desplegar el scoring en workers de análisis sin cargar PyTorch, reduciendo dependencias y huella de memoria.
- Filtrado y ordenación de candidatas en pipelines de recomendación existentes: el modelo actúa como etapa de ranking sobre un conjunto de candidatas preseleccionadas por otro sistema.
- Análisis de secuencias musicales en investigación: la separación entre codificador de catálogo y cabeza de contexto facilita experimentos de ablación sobre características acústicas (bajo nivel, timbre, año).
- Recomendación en emisoras de nicho: el modelo mantiene rendimiento en fuentes especializadas como jazz24 (.004) y wbgo (.011), aunque con menor precisión que en fuentes de radio generalista.

## Benchmarks y rendimiento

Evaluación pooled con 256 candidatas sobre el conjunto de validación completo separado por fuente (312.632 filas, 27 fuentes); el azar es 1/256 = .0039.

| Modelo o referencia | R@1 |
|---|---:|
| Aleatorio | .0039 |
| Coseno de Essentia al contexto | ~.01 |
| **Spica ranker** | **.0908** |
| Media macro por fuentes | .0920 |

Rendimiento por fuente (filas de validación, las más fuertes y las más débiles):

| Fuente | R@1 |
|---|---:|
| kpoo | .295 |
| kuyi | .192 |
| kkup | .179 |
| wevl | .157 |
| kcsm | .143 |
| wmbr | .117 |
| nts | .116 |
| ktuh | .116 |
| kbem | .101 |
| kexp | .100 |
| bbc1 | .089 |
| deezer | .081 |
| wqsv | .073 |
| wzrd | .065 |
| kuaa | .051 |
| wfmu | .051 |
| wxyc | .048 |
| abc | .040 |
| bbc6 | .035 |
| abcdoublej | .028 |
| bbc2 | .025 |
| wyep | .023 |
| wbgo | .011 |
| jazz24 | .004 |

Por longitud de contexto: una pista .0820, dos pistas .0982, tres o más .1182.

Ranking contra todos los sucesores observados de un ancla (mediana de 9 por ancla, 5.000 filas, catálogo completo):

| Métrica | Valor |
|---|---:|
| hit@1 | 4,9 % |
| hit@10 | 10,8 % |
| hit@32 | 16,9 % |
| hit@100 | 24,3 % |

La versión anterior, entrenada con 405.030 grabaciones, obtiene .0741 de R@1 pooled y 3,4 % / 7,4 % / 11,4 % / 16,7 % en las mismas filas de sucesores; el corpus ampliado aporta aproximadamente +23 % de R@1 y +45 % de hit@10.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 1,78 M de parámetros y el repositorio ocupa 0,1 GB, por lo que cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente.
- Cabe en GPU consumer: sí, en todas las gamas actuales, y también en entornos sin GPU.
- Opciones de despliegue: PyTorch (`SpicaRanker.from_pretrained`) o numpy puro (`numpy_runner.py`), que lee `model.safetensors` y `config.json` directamente sin torch ni onnxruntime.
- Latencia y throughput: no disponibles en la información proporcionada. El diseño permite codificar el catálogo una sola vez y reejecutar solo la cabeza por consulta (proyección 256×256 y una multiplicación de matrices sobre el catálogo).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de ranking musical en la documentación proporcionada.

| Modelo | Parámetros | Contexto | R@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spica ranker | 1,78 M | 6 pistas | .0908 | MIT | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo de ranking, no generativo: no produce texto, audio ni recomendaciones explicadas, solo una puntuación por candidata.
- El rendimiento varía mucho por fuente: desde .295 en kpoo hasta .004 en jazz24, por lo que la precisión en emisoras de nicho puede ser baja.
- El R@1 aumenta con la longitud del contexto; con una sola pista cae a .0820 frente a .1182 con tres o más.
- La métrica de hit depende del tamaño del pool de candidatas, por lo que las comparaciones deben hacerse dentro de la misma configuración.
- El bloque vectorial de 133 dimensiones es obligatorio; un modelo con `vector_dim: 0` en su configuración no lo acepta.
- El año de publicación es relevante: eliminarlo supone una caída del 33 % en validación.
- Riesgo de sesgo hacia las fuentes y el catálogo de entrenamiento (28 fuentes, principalmente radio y listas de reproducción), con posible infrarepresentación de géneros o regiones no cubiertos.
- No se han documentado sesgos específicos ni tasas de alucinación (no aplica al no ser generativo).
- Licencia MIT: permite uso comercial, pero se recomienda revisar las condiciones de los datos de Essentia y MusicBrainz empleados en la entrada.
- El modelo no incluye las 71 probabilidades de clasificadores de alto nivel de Essentia; si el pipeline de entrada las produce, deben descartarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rxavier/spica-ranker
