# tos-isw/modernbert-ja-130m-b1.58-experiments

## Resumen

`modernbert-ja-130m-b1.58-experiments` es un repositorio experimental publicado por el usuario `tos-isw` que recoge una serie de modificaciones estructurales y de entrenamiento aplicadas sobre un modelo ModernBERT de 130 millones de parámetros con pesos ternarios (BitNet b1.58). El punto de partida es `tos-isw/modernbert-ja-130m-b1.58-jaen`, un ModernBERT-ja-130m cuyos pesos se triterualizaron a valores {-1, 0, +1} y que se continuó preentrenando con Wikipedia en japonés e inglés. Sobre él, el autor prueba cambios en la cuantización de las activaciones (de 8 bits a ternario) y en la topología de conexiones entre capas, registrando todos los resultados, incluidos los negativos.

La relevancia es metodológica más que de rendimiento: los experimentos miden cuánta precisión se pierde al llevar también las activaciones a ternario (cálculo con sumas y restas puras) y qué efecto tiene sustituir la lectura de la capa anterior por una combinación ponderada de todas las salidas previas (Depth-Weighted-Average, al estilo DenseFormer). El autor documenta un hallazgo práctico relevante: el uso de STE estándar con activaciones ternarias provoca una explosión de gradientes de hasta 10^10 veces por capa, que se corrige con un STE recortado (clipped STE).

El modelo es compatible con la librería `transformers`, tiene licencia MIT, soporta japonés e inglés, y su pipeline declarado es `fill-mask` con una longitud máxima de contexto de 8192 tokens. El repositorio ocupa 3.2 GB e incluye código y registros de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con atención de orden lineal y RoPE), pesos ternarios estilo BitNet b1.58; variantes con y sin Depth-Weighted-Average |
| Parametros totales | 130M (heredados de `modernbert-ja-130m`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (experimentos 1-3 entrenados con 1024 tokens; experimento 4 con 8192) |
| Tipos de cuantizacion | Pesos ternarios (-1, 0, +1) con multiplicador por tensor; activaciones en int8 (variantes `int8-*`) o ternarias (-1, 0, +1 con multiplicador por token, variantes `tact*`) |
| Idiomas soportados | Japonés e inglés |
| Licencia | MIT |
| Formato de pesos | safetensors (vía `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `ModernBERT-ja-130m` (modelo base de `sbintuitions`), al que se aplicó triterualización de pesos y un preentrenamiento continuado sobre Wikipedia japonés-inglés (dump 20231101, aproximadamente 1100 millones de tokens, 57% inglés). Los experimentos añaden dos modificaciones: cuantización ternaria de las activaciones de entrada a cada capa lineal, y sustitución de la conexión residual por una media ponderada aprendida sobre el embedding y las salidas de todas las capas anteriores (Depth-Weighted-Average de DenseFormer), inicializada de forma que reproduce exactamente la red original.

El régimen de entrenamiento es de preentrenamiento continuado con objetivo MLM al 30% de máscaras y destilación desde el modelo de precisión original (0.5 × MLM + 0.5 × KL contra `sbintuitions/modernbert-ja-130m`), optimizador AdamW con lr 2e-4 (10× para los pesos de Depth-Weighted-Average), warmup del 2% y decaimiento coseno hasta 0.1×. Cada paso procesa 65 536 tokens (8 secuencias × 1024 tokens × acumulación 8) en los experimentos 1-3. La innovación técnica más destacable es el hallazgo de que el STE estándar no es viable con activaciones ternarias: los valores atípicos de 20-38× la media en los vectores de token hacen que los gradientes se amplifiquen ~10× por capa hasta alcanzar 10^10 en la capa 0; aplicar STE recortado (gradiente cero cuando |x| > 1.5 × multiplicador) reduce la amplificación a ~600× a nivel global y permite converger. La implementación está en `code/bitnet.py`, función `act_quant_ternary`.

## Capacidades

- Relleno de máscaras (`fill-mask`) en japonés e inglés: es la tarea declarada en el pipeline y la métrica usada en todos los experimentos.
- Clasificación y extracción de características mediante fine-tuning sobre las representaciones del encoder.
- Comprensión de contexto largo de hasta 8192 tokens (experimento 4), con mejora medible de la señal de contexto lejano (métrica `gain` = tail@8k − tail@1k).
- Codificación bidireccional, apta para tareas de embedding, reranking y búsqueda semántica tras el fine-tuning correspondiente.
- No es un modelo generativo de texto: no hace chat, no tiene modo razonamiento ni soporte de tool calling o agentes.
- No dispone de capacidades multimodales (visión, audio) ni de decodificación especulativa.
- Inferencia con aritmética entera o terciaria en GPUs con aceleración de 1.58-bit; en PyTorch estándar la ventaja de velocidad solo se simula.

## Casos de uso

- Relleno de huecos y autocompletado de texto japonés: el modelo está entrenado específicamente con MLM al 30% de máscaras sobre Wikipedia ja/en, por lo que sirve como base para autocorrección de texto y sugerencias en editores.
- Base para fine-tuning de clasificación de documentos en japonés: los 8192 tokens de contexto permiten clasificar contratos, artículos de prensa o informes extensos en una sola pasada sin fragmentar.
- Búsqueda semántica y reranking en corpus bilingües ja/en: el encoder produce representaciones densas que, tras fine-tuning con pares de consulta-documento, alimentan índices vectoriales en un buscador o en un sistema RAG.
- Extracción de información de artículos largos: con contexto de 8192, se pueden localizar entidades o fechas en documentos extensos sin truncar (la tarea de extracción se realiza tras añadir una cabeza específica).
- Evaluación de tareas de longitud de contexto: como punto de partida para investigaciones que comparan el uso real de contexto largo frente a ventanas cortas mediante las métricas `tail@8k`, `tail@1k` y `gain` incluidas en `code/eval_long.py`.
- Investigación en cuantización de bajo bit: la documentación y el código de `act_quant_ternary` sirven como referencia reproducible para explorar entrenamiento de redes ternarias en GPU de consumo (el autor entrenó con una AMD RX 9070 XT).
- Prototipado de modelos ligeros para dispositivos con presupuesto de memoria muy reducido: al ocupar 130M parámetros en formato ternario, el modelo cabe en GPUs de consumo y permite experimentar con inference en CPU.

## Benchmarks y rendimiento

Los benchmarks propios del autor consisten en precisión de relleno con 30% de máscaras sobre 512 tokens × 64 secuencias no vistas.

| Modelo | Input | Depth-Weighted-Average | Japonés | Inglés | Velocidad (tok/s) |
|---|---|---|---|---|---|
| `modernbert-ja-130m-b1.58-jaen` (punto de partida) | int8 | no | 52.8% | 56.1% | — |
| `int8-more` (1 500 pasos extra) | int8 | no | 53.7% | 57.5% | 14 800 |
| `tact` | ternario | no | 42.8% | 49.0% | 12 800 |
| `tact-dense` | ternario | sí (19 capas) | 42.5% | 48.4–48.8% | 10 800 |
| `tact-dense13` | ternario | sí (capas 13-18) | 42.7% | 49.5% | 12 100 |
| `int8-full` (1 época completa, 17 418 pasos) | int8 | no | 58.5% | 61.9% | — |

Nota: la velocidad es con cuantización simulada en PyTorch; la ganancia real de las activaciones ternarias solo se manifiesta con un motor de inferencia dedicado. Las medidas tienen una variación de ±0.3–0.4 puntos.

| Verificación de `tact-dense` | Japonés | Inglés |
|---|---|---|
| Sin modificar | 42.6% | 48.8% |
| Restaurando capas 0-12 | 29.6% | 36.8% |
| Restaurando capas 13-18 | 35.5% | 43.0% |
| Restaurando solo capa 18 | 41.8% | 48.1% |
| Restaurando todas las capas | 25.4% | 32.7% |

Estos números muestran dependencia, no utilidad: `tact` obtiene la misma precisión que `tact-dense13` sin Depth-Weighted-Average.

## Requisitos de hardware

- Punto de partida y variantes int8: 130M parámetros, aproximadamente 0.5 GB en fp16, ~0.15 GB con pesos ternarios empaquetados más overhead. Compatible con GPUs de consumo como GTX 1660, RTX 3060, RTX 4090, así como con Apple Silicon y CPUs.
- Entrenamiento: el autor realizó un experimento completo (17 418 pasos + 7 107 pasos) en una única AMD RX 9070 XT en ~21 horas; por tanto, una GPU con 16 GB de VRAM es suficiente para continuar preentrenamiento con batch 8 × 1024 tokens y acumulación 8.
- Inference: `transformers` está soportado; para la aceleración real de la cuantización 1.58-bit se recomienda un runtime compatible con BitNet (por ejemplo, el repositorio oficial `microsoft/BitNet`, no listado explícitamente por el autor).
- Opciones de servicio: `transformers` (directo), `llama.cpp`/Ollama no aplican porque el modelo es de tipo encoder y no generativo; TGI y vLLM solo para pipelines MLM si el despliegue lo admite.
- Latencia y throughput no publicados más allá de los valores de entrenamiento (10 800–14 800 tok/s) mostrados arriba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Nota |
|---|---|---|---|---|---|
| `tos-isw/modernbert-ja-130m-b1.58-experiments` | 130M | 8192 | ja, en | MIT | Pesos ternarios y experimentos estructurales |
| `tos-isw/modernbert-ja-130m-b1.58-jaen` | 130M | 8192 | ja, en | MIT | Punto de partida, mismos pesos triterualizados |
| `sbintuitions/modernbert-ja-130m` | 130M | 8192 | ja | no disponible | Modelo de precisión original, profesor en la destilación |
| ModernBERT estándar (130M) | 130M | 8192 | en (principalmente) | MIT (Apache 2.0 en el release original) | Base arquitectónica del experimento, encoder estándar sin cuantizar |

No se tienen datos comparativos de benchmarks con modelos de terceros distintos de los citados; la comparación señalada es la que el autor aporta en el propio repositorio.

## Limitaciones y advertencias

- Las variantes ternarias de entrada (`tact*`) pierden ~11 puntos en japonés y ~8.5 en inglés respecto a las variantes con activaciones int8; son resultados exploratorios, no modelos recomendados para producción.
- La cuantización ternaria no acelera la inference en PyTorch estándar; el throughput solo mejora en motores especializados.
- La destilación y el entrenamiento usan Wikipedia como única fuente, con un 57% de inglés; el sesgo hacia ese dominio es probable.
- El sesgo propio de Wikipedia (japonés y sesgo temático) sigue presente: la cobertura en japonés de dominios especializados o texto informal será peor que la de un modelo entrenado en más fuentes.
- Riesgo de alucinación limitado porque no es un modelo generativo, pero la precisión de relleno publicada (52–62% según variante) permite errores en tareas de clasificación o extracción.
- El repositorio incluye experimentos fallidos (como `tact-dense` y `tact-dense13`) y pesos que deben tratarse como referencia de investigación; cargar un checkpoint sin revisar el README puede producir resultados inesperados.
- La licencia MIT permite uso comercial, pero no hay garantía del autor sobre el rendimiento o la calidad del modelo.
- El tamaño del repo (3.2 GB) incluye código, registros de entrenamiento y pesos de los experimentos; revisar antes de la descarga en entornos con cuota de disco.
- No se declara ninguna política de uso responsable más allá de la licencia; el modelo no ha sido evaluado en seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tos-isw/modernbert-ja-130m-b1.58-experiments
- Modelo base en Hugging Face: https://huggingface.co/tos-isw/modernbert-ja-130m-b1.58-jaen
- Modelo profesor de la destilación: https://huggingface.co/sbintuitions/modernbert-ja-130m
- Conjunto de datos: https://huggingface.co/datasets/wikimedia/wikipedia
- Código de cuantización (`code/bitnet.py`), evaluación (`code/eval_long.py`, `code/eval_mlm.py`) y registros (`training_log.jsonl`): incluidos en el propio repositorio
