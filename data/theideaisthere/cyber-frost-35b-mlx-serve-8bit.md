# theideaisthere/Cyber-Frost-35B-MLX-Serve-8bit

## Resumen

Cyber-Frost-35B-MLX-Serve-8bit es un empaquetado cuantizado del modelo Blackfrost-AI/Cyber-Frost-35B, un ajuste de tipo cyber-heal (orientado a ciberseguridad y red-team) derivado a su vez de Qwen/Qwen4-35B-A3B. Lo publica el usuario theideaisthere como pack MLX de 8 bits uniforme calibrado con imatrix, pensado para ejecutarse con la librería mlx-serve en hardware Apple Silicon. No es un modelo nuevo: es una conversión de cuantización sobre los pesos BF16 fusionados del modelo base, sin delta aplicado.

El modelo subyacente es un transformer MoE de 40 capas con hidden 2048, 256 expertos enrutados y enrutamiento top-8, que combina atención lineal gated-delta en 30 capas con atención completa y un indexador QSA en las otras 10. Incorpora además un cabezal MTP (multi-token prediction) de 70 tensores y un sidecar de n-gramas para decodificación especulativa. El pack tiene 36.342.803.091 parámetros y una ventana de contexto que no se especifica en la información disponible.

Su relevancia ahora es doble: por un lado, ofrece una referencia de calidad de cuantización (8,5 bits por peso efectivos) frente al hermano de 4,9 bpw del mismo autor; por otro, preserva íntegro el cabezal MTP y el sidecar de n-gramas, lo que permite decodificación especulativa en MLX. La calibración imatrix se recolectó sobre los propios pesos BF16 del checkpoint con un corpus que incluye un 25,2 % de código, un detalle relevante porque los expertos enrutados concentran el 89,8 % de los valores cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE `qwen4_moe` (40 capas, hidden 2048, 256 expertos enrutados, top-8), atención lineal gated-delta en 30 capas y atención completa con indexador QSA en 10, más cabezal MTP |
| Parametros totales | 36.342.803.091 |
| Parametros activos | no disponible (el nombre del base sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits uniforme g16 (625 tensores); resto en BF16; sidecar de n-gramas en 8 bits g32 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), más `ngram_table.bin` como sidecar |

## Arquitectura y entrenamiento

La arquitectura es un MoE disperso de 40 capas con 256 expertos enrutados y top-8, hidden 2048, que mezcla dos tipos de atención: 30 capas con ruta de atención lineal gated-delta (GDN) y 10 capas con atención completa más un indexador QSA. Incluye hiper-conexiones (hyper-connections), un experto compartido, proyecciones PLE y un cabezal MTP de 70 tensores para predicción multi-token. El tag `ngram-embedding` y el sidecar `ngram_table.bin` apuntan a decodificación especulativa basada en n-gramas.

El entrenamiento original corresponde a Qwen4-35B-A3B (BF16, 1.466 tensores), sobre el que Blackfrost-AI aplicó un proceso descrito como "native BF16 DWM + Zero-Gemini xhigh cyber-heal", fusionado en BF16 (113,65 GB, 33 shards). No se detallan en la información disponible el número de tokens de preentrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica documentada de este pack es la cuantización: conversión iQ-MLX con búsqueda de `(scale, bias)` por mínimos cuadrados ponderados por la activación media cuadrática por canal de entrada, calibrada con un imatrix de 725 entradas y 402.618 tokens (agent 100.344 · code 101.281 · prose 100.804 · math 100.189), con las 40 capas reportando 255–256 de 256 expertos alcanzados. El conversor reporta `weighted 605 / plain 20`.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `image-text-to-text`).
- Procesamiento de imagen y texto combinados: incluye torre de visión (`model-vision.safetensors`, 446.571.248 valores en BF16).
- Razonamiento orientado a ciberseguridad y red-team, por el ajuste cyber-heal del modelo base.
- Generación de código: el corpus de calibración incluye un 25,2 % de código, lo que preserva mejor los canales que activa el tráfico de código y tool-calls.
- Decodificación especulativa mediante cabezal MTP (70 tensores) y sidecar de n-gramas de 8 bits.
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.

## Casos de uso

- Análisis de tráfico y logs de seguridad: el ajuste cyber-heal y la ventana MoE permiten resumir y clasificar eventos de red o alertas SIEM en un equipo Apple Silicon, sin GPU dedicada.
- Red-team asistido: generación de hipótesis de ataque, revisión de configuraciones y borradores de informes de pentesting, aprovechando el ajuste específico del modelo base.
- Revisión de código con contexto visual: al aceptar imagen y texto, puede analizar capturas de pantalla de errores o diagramas junto con el código fuente en la misma conversación.
- Asistente de desarrollo en local: con decodificación especulativa vía MTP y n-gramas, ofrece latencia reducida en Mac para autocompletado y explicación de fragmentos de código.
- Documentación técnica y prosa: el corpus de calibración incluye prosa y matemáticas, lo que respalda la redacción de informes técnicos y explicaciones de conceptos.
- Despliegue de referencia para validar cuantizaciones: al ser el pack de calidad (8,5 bpw) frente al hermano de 4,9 bpw, sirve para comparar la degradación introducida por cuantizaciones más agresivas antes de pasar a producción.
- Prototipado de agentes con herramientas en MLX: el soporte de mlx-serve y el cabezal MTP permiten iterar sobre flujos de agente en local antes de migrar a infraestructura con GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Carga en memoria: 39,06 GB según la model card (38,16 GB en 23 shards del tronco, 0,89 GB de visión y 23,04 GB de sidecar `ngram_table.bin` mapeado en memoria, no residente).
- Espacio en disco: 62,10 GB en total; el repo de Hugging Face ocupa 39,1 GB.
- Hardware objetivo: Apple Silicon con memoria unificada; se requiere al menos ~40 GB de RAM unificada para cargar el pack completo, más margen para el contexto.
- GPU dedicadas (A100, H100, RTX 4090): no aplicable directamente, ya que el formato es MLX; para CUDA haría falta reconvertir a otro formato.
- Cabe en GPU de consumo: no en GPUs de 24 GB; sí en equipos Apple con 64 GB o más de memoria unificada.
- Despliegue: mlx-serve ≥ 26.11.4 (`mlx-serve --model theideaisthere/Cyber-Frost-35B-MLX-Serve-8bit --serve`). No se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este pack.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cyber-Frost-35B-MLX-Serve-8bit | 36,34 B (MoE) | no disponible | 8 bits g16 uniforme | apache-2.0 | MLX (mlx-serve) |
| Blackfrost-AI/Cyber-Frost-35B | no disponible | no disponible | BF16 | no disponible | safetensors |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | BF16 | no disponible | safetensors |
| Hermano 4,9 bpw del mismo autor (referencia en la model card) | 36,34 B (MoE) | no disponible | ~4,9 bpw | apache-2.0 (presumible) | MLX |

La comparación relevante es interna: este pack ocupa 16,11 GB más de disco que el hermano de 4,9 bpw a cambio de eliminar todo tensor de 4 bits, lo que lo convierte en la referencia de calidad para validar la versión más agresiva.

## Limitaciones y advertencias

- Es una cuantización, no un modelo nuevo: hereda todos los sesgos y limitaciones del ajuste cyber-heal de Blackfrost-AI y de Qwen4-35B-A3B, que no se documentan en la información disponible.
- Riesgo de alucinación no evaluado: no hay benchmarks publicados que permitan cuantificar la degradación respecto al BF16.
- El ajuste está orientado a ciberseguridad y red-team; su comportamiento en dominios generales puede estar sesgado hacia ese registro.
- Idiomas soportados no declarados: no se puede garantizar calidad fuera del inglés sin evaluación propia.
- Longitud de contexto no especificada: hay que verificarla en el `config.json` del modelo base antes de diseñar aplicaciones con contexto largo.
- Dependencia estricta de mlx-serve ≥ 26.11.4 y de hardware Apple Silicon; no hay ruta de despliegue CUDA documentada para este pack.
- Requiere ~40 GB de memoria unificada, lo que excluye la mayoría de portátiles de consumo.
- El sidecar de n-gramas (23,04 GB) debe estar presente para la decodificación especulativa; si se omite, se pierde esa ventaja de latencia.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni informes independientes de calidad.
- Licencia apache-2.0 declarada en el pack, pero conviene verificar la licencia del modelo base y del ajuste intermedio antes de uso comercial.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/theideaisthere/Cyber-Frost-35B-MLX-Serve-8bit
- Modelo base ajustado: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
