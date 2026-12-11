# theideaisthere/Qwen4-35B-A3B-Unbound-MLX-Serve-4.5bpw

## Resumen

Qwen4-35B-A3B-Unbound-MLX-Serve-4.5bpw es un empaquetado cuantizado del modelo nokeepai/Qwen4-35B-A3B-Unbound, una variante "uncensored" del Qwen4-35B-A3B de Qwen, preparada por el usuario theideaisthere para su uso con la librería mlx-serve en hardware Apple Silicon. Se trata de una arquitectura MoE (`qwen4_moe`) de 40 capas con 256 expertos enrutados y top-8 routing, complementada con atención lineal gated-delta en 30 capas y atención completa con indexador QSA en las 10 restantes. El pack incluye también una torre de visión, por lo que el pipeline declarado es image-text-to-text.

La particularidad de este empaquetado es su calibración imatrix: a diferencia de otros packs iQ-MLX de Qwen4 publicados, la matriz de importancia se recogió sobre los propios pesos BF16 de este checkpoint con un corpus que incluye un 24,9% de tokens de código (100.383 de 403.371), lo que según el autor ajusta mejor las escalas de los expertos enrutados para tráfico de código y tool-calling. Los expertos enrutados son la única masa cuantizada a 4 bits; el resto de componentes (hyper-connections, indexador QSA, shared expert, cabezas MTP, embeddings) se mantienen a 8 bits o en BF16.

El resultado ocupa 46,02 GB en disco, con un conjunto residente de 22,95 GB al cargar (el sidecar ngram_table.bin de 23,04 GB se mapea en memoria en lugar de residir). Requiere mlx-serve ≥ 26.11.4 y está pensado para inferencia local en equipos Apple con memoria unificada suficiente. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4_moe` (MoE con atención híbrida: gated-delta linear attention + full attention con indexador QSA) |
| Parametros totales | 6.534.556.307 (según safetensors del repo); el modelo base se denomina 35B-A3B |
| Parametros activos | top-8 de 256 expertos enrutados por capa (no se especifica el total activo exacto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit g8 (expertos enrutados), 8-bit g16 (mayoría de proyecciones), 8-bit g32 (tabla ngram), BF16 (normas, router, gates, conv1d, visión); 4,5 bits por peso de media |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), más sidecar `ngram_table.bin` |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 40 capas con dimensión oculta 2048, 256 expertos enrutados y routing top-8. La atención es híbrida: 30 capas usan una ruta de atención lineal gated-delta (GDN) y 10 capas usan atención completa con un indexador QSA (`index_qk_proj`). Incorpora además hyper-connections (`input_mix_weight_*`, `hc_norm`, `block_inject_weight`), un shared expert con su gate, una cabeza MTP (multi-token prediction) de 70 tensores y una tabla ngram como sidecar para decodificación asistida. La torre de visión añade 333 tensores en BF16.

El proceso de cuantización parte de los pesos BF16 fusionados del modelo Unbound (113,65 GB, 33 shards), que a su vez deriva del Qwen4-35B-A3B original mediante ablación direccional de rango 3 más 11 adaptadores. La conversión iQ-MLX usa cuantización afín ponderada por una imatrix de 725 entradas recogida sobre 403.371 tokens (agent 100.193, code 100.383, prose 102.004, math 100.791) con retención de cada décimo documento como holdout. El algoritmo `weighted_affine_quant` resuelve los pares (scale, bias) por mínimos cuadrados ponderados por la activación media cuadrática por canal de entrada. Los expertos enrutados (120 tensores `gate_proj`/`up_proj`/`down_proj`) son los únicos a 4 bits, con grupo de tamaño 8; el resto de componentes cuantizados usan 8 bits con grupo 16. No se documentan detalles sobre el entrenamiento original (número de tokens, composición del dataset, RLHF/DPO) más allá de la ablación direccional y los adaptadores del modelo Unbound.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text, torre de visión incluida).
- Razonamiento y matemáticas (el corpus de calibración incluye un slice de matemáticas de 100.791 tokens).
- Generación de código y soporte de tool-calling (slice de código de 100.383 tokens en la calibración).
- Cabeza MTP (multi-token prediction) para decodificación especulativa.
- Tabla ngram como sidecar para decodificación asistida.
- Variante "uncensored" derivada de la ablación direccional del modelo Unbound.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistencia de código en local: el pack está calibrado con un 24,9% de tokens de código, lo que ajusta las escalas de los expertos enrutados a las activaciones típicas de generación de código y tool-calling; se usaría vía mlx-serve en un Mac con memoria unificada suficiente.
- Agentes con tool-calling: la cabeza MTP y la tabla ngram permiten decodificación especulativa que reduce la latencia en bucles de agente multi-paso, donde el modelo alterna llamadas a herramientas y generación.
- Procesamiento de documentos con imagen: la torre de visión en BF16 permite tareas image-text-to-text como descripción de capturas, extracción de datos de formularios o respuesta a preguntas sobre imágenes.
- Razonamiento matemático asistido: el corpus de calibración incluye matemáticas, por lo que el modelo es adecuado para resolución de problemas paso a paso en entornos sin conexión.
- Despliegue local privado: al ejecutarse con mlx-serve sobre Apple Silicon, permite inferencia sin enviar datos a la nube, útil para datos sensibles.
- Prototipado de investigación sobre MoE con atención híbrida: la combinación de GDN, QSA, hyper-connections y MTP en un solo checkpoint permite experimentar con estas técnicas en hardware de consumo Apple.
- Generación de texto sin restricciones editoriales: la variante Unbound está pensada para escenarios donde se requiere menor filtrado, con las advertencias de seguridad correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta mediciones de calibración (tokens, composición del corpus, tiempo de recolección de 32,9 minutos) y el desglose de tamaño en disco, no métricas de calidad como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/memoria unificada: conjunto residente de 22,95 GB al cargar; el sidecar `ngram_table.bin` (23,04 GB) se mapea en memoria, por lo que el pico puede acercarse a los 46 GB si el sistema lo pagina.
- Hardware objetivo: Apple Silicon con memoria unificada; la librería mlx-serve solo funciona en macOS con chip Apple.
- Cabe en equipos con 32 GB de memoria unificada en el límite (22,95 GB residentes más overhead del runtime); recomendable 48 GB o más para margen con el sidecar mapeado.
- GPU dedicadas (A100, H100, RTX 4090): no aplicable, el formato es MLX y no se ejecuta en CUDA.
- Despliegue: `mlx-serve --model theideaisthere/Qwen4-35B-A3B-Unbound-MLX-Serve-4.5bpw --serve`, requiere mlx-serve ≥ 26.11.4.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-MLX-Serve-4.5bpw (este) | 6.534.556.307 en safetensors; base 35B-A3B | no disponible | 4,5 bpw iQ-MLX con imatrix | Apache 2.0 | MLX / Apple Silicon |
| nokeepai/Qwen4-35B-A3B-Unbound (base) | 35B-A3B | no disponible | BF16 | Apache 2.0 (heredada) | safetensors BF16 |
| Qwen/Qwen4-35B-A3B (stock) | 35B-A3B | no disponible | BF16 | Apache 2.0 | safetensors BF16 |
| Otros packs iQ-MLX de Qwen4 (sin slice de código) | 35B-A3B | no disponible | 4-bit iQ-MLX | Apache 2.0 | MLX / Apple Silicon |

La diferencia principal frente a otros packs iQ-MLX de Qwen4 es la composición del corpus de calibración (incluye código) y la conservación íntegra de la cabeza MTP de 70 tensores. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Modelo "uncensored": la ablación direccional del modelo Unbound reduce los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido dañino o inapropiado; requiere filtrado externo en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad.
- Solo funciona en Apple Silicon con mlx-serve ≥ 26.11.4; no es portable a CUDA ni a otros runtimes sin reconversión.
- El sidecar `ngram_table.bin` de 23,04 GB se mapea en memoria; en equipos con poca memoria unificada puede provocar swapping y degradar la latencia.
- La cuantización a 4 bits de los expertos enrutados introduce pérdida de precisión; el autor la mitiga con imatrix, pero no hay benchmarks que cuantifiquen la degradación.
- Idiomas soportados no documentados; no se garantiza un rendimiento uniforme fuera del inglés.
- Longitud de contexto no documentada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Unbound puede tener condiciones adicionales no reflejadas en esta ficha.
- Repo con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/theideaisthere/Qwen4-35B-A3B-Unbound-MLX-Serve-4.5bpw
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Librería mlx-serve: no disponible en la información proporcionada
- Paper, blog o demo: no disponible en la información proporcionada
