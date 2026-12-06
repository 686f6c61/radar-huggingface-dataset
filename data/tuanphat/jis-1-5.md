# TuanPhat/JIS-1.5

## Resumen

JIS-1.5 es un modelo de decisión (decision model) desarrollado por TuanPhat que, en lugar de generar texto, puntúa opciones suministradas por el usuario a partir de un estado y una pregunta tipada. Devuelve una distribución de probabilidad sobre las opciones candidatas, lo que lo sitúa en la categoría de modelos de clasificación y enrutamiento más que en la de modelos generativos. Su backbone es un encoder bidireccional derivado de jhu-clsp/mmBERT-base, con un bloque compartido de 12 capas que se repite en bucle.

El modelo resuelve un problema concreto: tomar decisiones estructuradas (elección entre alternativas, preguntas booleanas y escalas ordinales) dentro de un único checkpoint y sin generación autoregresiva. Admite hasta 8.192 tokens completos por pregunta, incluyendo estado, opciones, marcadores y tokens especiales, y ofrece tres modos de inferencia (Fast, Deep y Adaptive) que ejecutan una, tres o un número variable de rondas del bloque compartido.

Es relevante porque propone una alternativa compacta (310,9 millones de parámetros) a los LLM generativos para tareas de clasificación y enrutamiento multilingüe (inglés, vietnamita y chino), con inferencia local en CPU y CUDA y pesos autocontenidos. La versión 1.5 sustituye el backbone GPT-2 de JIS-1.0 por un encoder multilingüe y eleva el contexto de 1.024 a 8.192 tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder bidireccional mmBERT-base con bloque compartido de 12 capas en bucle (6 capas de entrada, 12 capas repetidas, 4 capas de salida) y cabeza de puntuación de opciones |
| Parámetros totales | 310.885.654 (incluye router y cabezas auxiliares) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 8.192 tokens completos por pregunta (estado, opciones, marcadores y tokens especiales) |
| Tipos de cuantización | No disponible (pesos en FP16 y F32 mixtos; autocast FP16 en CUDA, upcast a F32 en CPU) |
| Idiomas soportados | Inglés, vietnamita, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un único archivo de 629.695.824 bytes, ~600,52 MiB) |

## Arquitectura y entrenamiento

JIS-1.5 se construye sobre jhu-clsp/mmBERT-base, un encoder bidireccional multilingüe. La arquitectura aplica seis capas de entrada, repite un bloque compartido de 12 capas un número configurable de veces y ejecuta cuatro capas de salida antes de que la cabeza de opciones puntúe los candidatos. Los tres modos ejecutan 22, 34 y 46 aplicaciones de capa respectivamente (una, dos y tres rondas). El modo Adaptive utiliza la representación de la primera ronda para decidir cuántas rondas adicionales aplicar por pregunta.

La cabeza de opciones es un scorer lineal compartido de 769 parámetros en F32 que opera sobre el token que contiene el corchete de cierre de cada marcador candidato. Cada pregunta empaqueta su estado y sus candidatos en una única secuencia, lo que permite puntuar todas las opciones de una vez en lugar de forma secuencial como hacía JIS-1.0. El tokenizador incluido tiene un vocabulario de 256.000 tokens. Los pesos se distribuyen en un solo archivo safetensors con 306.939.648 parámetros en FP16 y 3.946.006 en F32. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Decisiones tipadas en una sola secuencia empaquetada: los tipos `choice` (elección entre al menos dos opciones), `noul` (probabilidad de verdadero/falso) y `score` (índice esperado sobre niveles ordenados).
- Devolución de distribución de probabilidad sobre las opciones, con confianza superior, profundidad ejecutada y recuento de tokens de entrada.
- Tres modos de inferencia (Fast, Deep, Adaptive) desde un único checkpoint, con enrutamiento adaptativo por pregunta.
- Procesamiento de estados en texto plano o valores serializables en JSON.
- Soporte multilingüe en inglés, vietnamita y chino.
- Contexto largo de hasta 8.192 tokens completos por pregunta, con rechazo mediante `ValueError` de entradas sobredimensionadas (nunca trunca).
- Inferencia local en CPU (upcast a F32) y en CUDA con autocast FP16.
- Pesos, configuración y tokenizador autocontenidos, sin descarga del checkpoint base en tiempo de inferencia.

## Casos de uso

- Enrutamiento de tickets de soporte: el tipo `choice` permite clasificar un mensaje entrante en equipos (facturación, técnico, etc.) devolviendo la opción de mayor probabilidad, con la ventaja de que no genera texto y el coste por decisión es bajo.
- Triaje de urgencia: el tipo `score` sobre niveles ordenados ("puede esperar", "mismo día", "inmediato") devuelve el índice esperado, útil para priorizar colas de atención con una señal calibrada.
- Moderación y filtros booleanos: el tipo `noul` responde preguntas de sí/no (por ejemplo, "¿el cliente solicita un reembolso?") con P(verdadero), lo que encaja en pipelines de reglas y automatizaciones.
- Clasificación de documentación médica en chino: los resultados de CJ Medical (66,26% en Deep sobre 200.000 decisiones) indican uso viable en tareas de decisión clínica estructurada, siempre con supervisión humana.
- Preguntas de opción múltiple en vietnamita: el modelo se evaluó en VM14K (38,20% en Fast), por lo que puede emplearse como componente de selección de respuesta en sistemas de evaluación o tutoría.
- Enrutamiento dentro de agentes: al devolver probabilidades y profundidad ejecutada, puede actuar como selector de herramienta o de siguiente paso en un pipeline multi-etapa, con el modo Adaptive ajustando el coste por consulta.
- Extracción de decisiones en formularios y encuestas: convertir respuestas libres en etiquetas tipadas (choice/noul/score) para bases de datos estructuradas, aprovechando el contexto de 8.192 tokens para estados largos.

## Benchmarks y rendimiento

| Suite | Decisiones | Fast | Deep | Adaptive |
|---|---:|---:|---:|---:|
| Typed Decisions test | 2.000 | 33,90% | 35,15% | 35,85% |
| Hanno DecisionBench standard eval | 23.900 | 33,03% | 33,70% | 34,08% |
| JevBench public fixtures | 231 | 54,11% | 48,92% | 50,22% |
| Fast Decisions dev, por decisión | 4.800 | 50,29% | 49,79% | 49,79% |
| CJ Medical, todos los tipos | 200.000 | 65,37% | 66,26% | 66,22% |
| VM14K, opción múltiple en vietnamita | 12.471 | 38,20% | 36,91% | 37,27% |

| CJ Medical por tipo de decisión | Decisiones | Fast | Deep | Adaptive |
|---|---:|---:|---:|---:|
| Choice | 98.543 | 35,86% | 36,87% | 36,56% |
| Noul | 98.544 | 95,16% | 95,82% | 96,04% |
| Score | 2.913 | 56,06% | 60,56% | 60,35% |

La cobertura de Hanno fue del 95,49% en cada modo y su precisión principal cuenta 1.078 entradas no codificables como fallos. La precisión médica global está muy influida por los resultados de Noul. La precisión de JevBench cubre los fixtures públicos sin los casos sellados del leaderboard. Fast Decisions usa los datos públicos de desarrollo y reporta decisiones individuales, incluidas conversiones binarias de cabezas multietiqueta.

## Requisitos de hardware

- VRAM estimada: el archivo de pesos ocupa ~600,52 MiB, por lo que la inferencia en FP16 requiere aproximadamente 0,6-1 GB de VRAM más el overhead de activaciones; en CPU el modelo se upcastea a F32 (~1,2 GB de RAM).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; los benchmarks se ejecutaron en una Kaggle Tesla T4 con batch 1 y autocast FP16.
- Cabe en GPU de consumo: sí, en cualquier RTX o GTX moderna con 2 GB o más; también en CPU.
- Opciones de despliegue: inferencia local mediante el script incluido (`profile_jis.py`, `inference.py`) con `pip install -r requirements.txt`; al ser un modelo de transformers con código personalizado, requiere `trust_remote_code` o el repositorio clonado. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no se proporcionan cifras concretas de latencia o throughput en la información disponible; las mediciones de velocidad se realizaron en T4, batch 1, FP16, con 32 decisiones pre-tokenizadas de CJ Medical e incluyen collation, transferencia a GPU e inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---:|---|---|---|
| JIS-1.5 | 310,9 M | 8.192 tokens | Decision model (choice/noul/score) con encoder en bucle | Apache 2.0 |
| JIS-1.0 | No disponible | 1.024 tokens | Decision model con backbone GPT-2 de 12 capas y puntuación secuencial | No disponible |
| jhu-clsp/mmBERT-base | No disponible | No disponible | Encoder multilingüe base (modelo del que deriva) | No disponible |

La comparación con modelos generativos de propósito general no resulta directa, ya que JIS-1.5 no produce texto y su métrica es la precisión en decisiones tipadas. Frente a JIS-1.0, la versión 1.5 multiplica por ocho el contexto, pasa a un encoder multilingüe y puntúa todas las opciones en una sola secuencia. El dato de 53,70% en Typed Decisions de JIS-1.0 corresponde a un protocolo de evaluación distinto y no es comparable con el 35,85% de JIS-1.5.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, solo distribuciones sobre opciones suministradas.
- Rendimiento modesto en varias suites: 33-36% en Typed Decisions y Hanno, y 38,20% en VM14K en el mejor modo, lo que limita su uso autónomo en producción sin validación adicional.
- La precisión global en dominios médicos está inflada por los resultados de Noul (95-96%); en Choice y Score los valores son mucho más bajos (35-37% y 56-61%).
- Entradas que superan los 8.192 tokens provocan `ValueError`; el modelo no trunca, por lo que el pipeline debe gestionar el recorte.
- El presupuesto de tokens limita el número de opciones que pueden evaluarse en una misma pregunta.
- Cada pregunta se evalúa por separado; no hay procesamiento conjunto de múltiples preguntas en una sola llamada.
- Idiomas cubiertos limitados a inglés, vietnamita y chino; el rendimiento en castellano no está evaluado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo depende de código personalizado (`custom-code`), lo que exige revisar el repositorio antes de integrarlo.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de calibración deficiente: las probabilidades devueltas no garantizan una confianza bien calibrada en dominios fuera de los evaluados.
- No se documentan sesgos específicos ni composición del dataset de entrenamiento, lo que dificulta auditar comportamientos indeseados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TuanPhat/JIS-1.5
- Versión anterior JIS-1.0: https://huggingface.co/TuanPhat/JIS-1.0
- Modelo base mmBERT: https://huggingface.co/jhu-clsp/mmBERT-base
