# Targoyle/edama-petit-0.1-31b-a3b-one-value-edit-GGUF

## Resumen

`edama-petit-0.1-31b-a3b-one-value-edit-GGUF` es una edición experimental, publicada por el usuario Targoyle, de los pesos GGUF cuantizados en Q4_0 del modelo `third-intelligence/edama-petit-0.1-31b-a3b-gguf`, un transformer híbrido con arquitectura Mamba-2 y mezcla de expertos (MoE) de unos 31.200 millones de parámetros totales. La modificación consiste en cambiar un único valor numérico (4 bytes dentro de un archivo de 17,8 GB): el parámetro de un head de Mamba-2 que determina la constante de tiempo de olvido de la memoria de estado, reduciéndola de 313.792 a 2.500 tokens.

El objetivo es mitigar la degradación abrupta que sufre el modelo original al procesar entradas largas: a partir de unos 60K tokens, la pérdida de predicción del siguiente token se dispara (hasta +9,72 nat a 128K en Q4_0, según las mediciones del autor). El modelo resultante es relevante como caso de estudio de edición de pesos ("weight editing") aplicada a modelos de estado recurrente: una intervención mínima sobre un solo parámetro ya presente en el archivo permite extender el uso práctico hasta 120K tokens, sin reentrenar y con un parche reversible de pocos kilobytes.

Se trata de un "research preview" independiente, sin validación ni recomendación por parte del desarrollador original, distribuido bajo licencia Apache 2.0 con soporte declarado de japonés e inglés. Las mediciones indican mejoras sustanciales en recuperación de información en documentos largos (de 0 a ~50% de aciertos con 88K-115K tokens), junto con trade-offs que el propio autor documenta explícitamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Mamba-2 (state space) y mezcla de expertos (MoE); inferencia vía llama.cpp |
| Parámetros totales | 31.224.242.496 (según metadatos del Hub) |
| Parámetros activos | ~3B (sufijo "a3b" del nombre; dato no desglosado en la información) |
| Longitud de contexto | No especificada oficialmente; el desarrollador original valida ~60-64K. La edición demuestra pérdida estable hasta ~128K en Q4_0 (144K+ con degradación leve, +0.19 a +0.28 nat) |
| Tipos de cuantización | Q4_0 (publicada, 17,8 GB); Q8_0 y BF16 mencionados en evaluaciones del autor; patch aplicable sobre la Q4_0 original |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo principal `edama-petit-0.1-31b-a3b-one-value-edit-Q4_0.gguf`) + parche en Python (`patch_edama_petit.py`, `edit_spec.json`) aplicable sobre la Q4_0 del modelo base |

## Arquitectura y entrenamiento

El modelo base `edama-petit-0.1-31b-a3b` emplea una arquitectura híbrida que combina capas de Mamba-2 —un modelo de espacio de estados (SSM) cuyo estado decae de forma exponencial con el tiempo— con una mezcla de expertos que activa aproximadamente 3.000 millones de parámetros por token. En Mamba-2, cada head mantiene un estado recurrente con un parámetro `dt`/A que fija una constante de tiempo (τ): cuántos tokens permanece "vivo" el contenido memorizado. El modelo original tenía configurado un valor de 313.792 tokens (según la interpretación del editor), un horizonte de memoria efectivo muy superior a lo que el modelo aprendió a explotar, lo que provoca que la información antigua contamine la predicción en entradas largas y se materialice en la "caída" observada a partir de 60K.

La edición modifica un único float del tensor del head en las capas Mamba-2, reduciendo τ a 2.500 tokens. Es decir: no se entrena nada, no se añaden datos, no hay RLHF/DPO ni decodificación especulativa. El autor llevó a cabo una evaluación pre-registrada en dos rondas sobre datos públicos de texto, midiendo pérdida incremental (full context vs. últimos 12K tokens), recuperación de hechos embebidos en documentos de 16K a 180K tokens, preguntas sobre artículos de Wikipedia concatenados y baterías de capacidades generales (matemáticas, código, japonés, posición/orden, tool calling, thinking mode). Los resultados se reportan en el README del repo y están referenciados a papers con arXiv (2410.07145, entre otros).

## Capacidades

- Generación de texto conversacional en japonés e inglés.
- Razonamiento con modo de pensamiento (thinking mode): el modelo emite tokens de razonamiento previos a la respuesta; el README menciona "etiquetas think" asociadas a este modo.
- Comprensión y respuesta sobre documentos largos: alcanza respuestas correctas hasta ~120K tokens (con limitaciones descritas en sección de advertencias).
- Tool calling: incluido entre los cinco dominios evaluados sin degradación significativa (≤3 puntos).
- Capacidades de código, matemáticas y japonés: evaluadas con baterías específicas; no se observa degradación ≥3 puntos tras la edición.
- Posición, orden y seguimiento de instrucciones a corto plazo: evaluados; sin degradación ≥3 puntos.
- Escritura de texto largo estructurado (p. ej., guías de 12 secciones): completa las salidas sin colapsar en repeticiones, aunque con leve caída en adherencia a reglas iniciales.
- No se documentan capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Análisis de documentos extensos (60K-120K tokens): resúmenes, localización de pasajes y preguntas sobre artículos técnicos o legales concatenados. La edición corrige la caída de pérdida que impedía al base funcionar a partir de 60K; idónea para casos donde la salida no dependa de recuperar números exactos.
- Sistemas RAG con contexto amplio: consolidar decenas de fragmentos recuperados (hasta ~100K) en una sola pasada en lugar de múltiples llamadas, reduciendo latencia de agentes documentales.
- Investigación en edición de pesos: caso reproducible de "single-parameter edit" sobre modelos SSM/MoE, con parche reversible y métricas antes/después, útil para estudiar cómo los parámetros de decaimiento en Mamba-2 afectan a la degradación con contexto largo.
- Evaluación de trade-offs de cuantización: la versión Q4_0 permite ejecutar en hardware consumer el modelo y comparar con Q8_0/BF16 las curvas de pérdida en contexto largo.
- Procesamiento de textos japoneses largos: chats, foros o transcripciones en japonés de más de 50K tokens que requieran resumen o preguntas de comprensión (con verificación humana si hay valores críticos).
- Asistente con tool calling en producción ligera: dado que la edición no degrada los dominios medidos y la cuantización Q4_0 reduce el tamaño, es viable en un servidor con una sola GPU de gama alta para agentes de varios pasos.
- Generación de documentación con formato: redacción de guías seccionadas y conversión masiva de registros; el modelo no entra en bucles repetitivos, aunque la adherencia a reglas iniciales cae ~3,7 puntos (73,8% → 70,1%).

## Benchmarks y rendimiento

Resultados obtenidos por el editor (pre-registrados, Q4_0, llama.cpp, según README):

| Métrica | Original | Tras edición | Notas |
|---|---|---|---|
| Pérdida incremental a 60K (nat/token, reintroduce vs 12K) | +1,55 | ~0 | Media de 12 textos públicos |
| Pérdida incremental a 128K | +9,72 | ~0 | Idem |
| Pérdida incremental 144K+ | no medido | +0,19 a +0,28 | Degradación leve residual |
| Recuperación de hechos embebidos, 64K (96 preguntas) | 8/96 | 75/96 | Aprox. 8% → 78% |
| Recuperación de hechos embebidos, 120K | 0/96 | 66/96 | Aprox. 0% → 69%; 2-3 de cada 10 confunden con otro hecho del mismo documento |
| Recuperación de hechos, 180K | 0/96 | 43/96 | 44,8%; CI95 inferior 0,355 < 0,50 → prueba **no superada** |
| Preguntas sobre Wikipedia concatenada, 88K-115K (269 preguntas) | 0,0% | 49,4% | Solo preguntas de respuesta corta |
| Preguntas sobre docs de 20K-39K (1.006 preguntas) | Sin degradación ≥3 pts | Sin degradación ≥3 pts | Máx. caída entre 0,50 y 1,96 pts |
| Guía de 12 secciones, adherencia a reglas (480 reglas, 80 casos) | 73,8% | 70,1% | Diferencia estadísticamente significativa (p=0,041 unilateral) |
| Dominios capacidades (posición/orden, japonés, código, matemáticas, tool calling) | Base | Sin caída ≥3 pts | En matemáticas cambian 140/1.000 respuestas (105/1.000 sin editar por no determinismo) |
| Recuperación 32K en 8-bit | Base | -3 pts (IC95 -8 a +2) | Pequeña degradación no descartable |

No se ha encontrado tabla comparativa con otros modelos en la información disponible; todas las cifras anteriores son comparativas antes/después del propio modelo.

## Requisitos de hardware

- VRAM estimada solo con cuantización: Q4_0 ≈ 17,8 GB de pesos; se recomienda ≥20-24 GB de VRAM para KV cache + overhead a 64K-120K de contexto (aumenta con la longitud). Q8_0 ~34 GB; BF16 ~62 GB (no publicado en este repo).
- GPU recomendadas: una NVIDIA RTX 4090 (24 GB) puede ejecutar Q4_0 con contexto moderado; RTX A6000 48 GB, L40S, A100 40/80 GB o H100 para contextos de hasta 120K; en server-grade con vLLM, una A100 80 GB como mínimo.
- En consumer GPU: sí cabe en RTX 4090 24 GB (Q4_0) con contexto limitado; en 16 GB no sin offloading a RAM/swap.
- Opciones de despliegue: llama.cpp (soporte oficial documentado y backend usado en las mediciones), vLLM (el autor solo verificó la edición en una condición con vLLM y no publica pesos para vLLM), Ollama (formato GGUF compatible, aunque no se menciona explícitamente en el README), transformers (solo evaluación de pérdida). El modelo base es GGUF nativo; no hay safetensors en este repo.
- Latencia y throughput: no disponibles. El autor indica que no comparó velocidad antes/después.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto práctico | Licencia | Estado |
|---|---|---|---|---|
| `Targoyle/edama-petit-0.1-31b-a3b-one-value-edit-GGUF` (este) | ~31,2B totales / ~3B activos | ~128K (Q4_0, pérdida estable) | Apache 2.0 | Research preview; sin respaldo del desarrollador |
| `third-intelligence/edama-petit-0.1-31b-a3b-gguf` (base) | ~31,2B / ~3B | ~60K (degradación abrupta desde aquí) | Apache 2.0 | Soporte oficial hasta ~64K |
| Otros modelos Mamba-2/MoE híbridos de tamaño similar | No disponible en la información | No disponible | No disponible | No disponible |

No se dispone de benchmarks comparables publicados frente a modelos de referencia tipo Qwen2.5/LLaMA 3 en el material proporcionado, por lo que la comparativa se limita a la versión base y esta edición.

## Limitaciones y advertencias

- Edición independiente sin revisión ni respaldo de `third-intelligence`; los resultados son del propio editor.
- A 180K tokens la prueba de recuperación falla el criterio pre-registrado (0,448 de acierto, IC95 inferior 0,355 frente a umbral 0,50). No es fiable más allá de ~120K.
- Incluso entre 64K y 120K, un 20-30% de respuestas confunden el valor con otro hecho del mismo documento, con salidas plausibles en apariencia. Inviable donde los números deban ser exactos.
- La medición de preguntas largas (88K-115K) solo cubre preguntas de respuesta corta; no mide resumen ni razonamiento global.
- No usar si solo se necesita <40K tokens: el archivo base es suficiente y evita posibles efectos secundarios.
- La adherencia a reglas en escritura estructurada empeora de forma estadísticamente significativa (73,8% → 70,1%, p=0,041 unilateral).
- El valor τ=2.500 se eligió antes de validar; no está demostrado que sea óptimo. No existe búsqueda de hiperparámetros publicada.
- En matemáticas las respuestas individuales cambian (140/1.000 respuestas distintas); conviene fijar semilla y no asumir determinismo.
- El efecto solo está medido en Q4_0 (efectos secundarios) y parcialmente en Q8_0/BF16 (aunque el autor indica que la degradación se evita en esos formatos). No hay pesos Q8_0 publicados en este repo.
- El soporte en vLLM es mínimo (una condición); para producción, usar llama.cpp es la ruta con más evidencia.
- Idiomas limitados a japonés e inglés; no se ha medido español ni otros idiomas.
- Riesgo de alucinación en documentos largos: los errores toman la forma de valores incorrectos pero coherentes (números de otro hecho), un patrón difícil de detectar sin verificación externa.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantía del desarrollador y el estado "research preview" desaconsejan uso productivo sin validación propia.

## Enlaces

- Hugging Face (repo de esta edición): https://huggingface.co/Targoyle/edama-petit-0.1-31b-a3b-one-value-edit-GGUF
- Modelo base: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b-gguf
- Paper Mamba-2 referenciado (arXiv:2410.07145): https://arxiv.org/abs/2410.07145
- Papers adicionales citados en los tags: arXiv:2611.06828, arXiv:2611.40077, arXiv:2612.19633 (no verificados en la información disponible)
