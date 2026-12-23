# SceneWorks/muse-glimmer-1.5-30b-mlx-q8-v2

## Resumen

Muse Glimmer 1.5 30B es un modelo de lenguaje de 30.000 millones de parámetros publicado por Meta (identificador `meta-models/Muse-Glimmer-1.5-30B`). El repositorio analizado, `SceneWorks/muse-glimmer-1.5-30b-mlx-q8-v2`, es una conversión comunitaria realizada por SceneWorks del release original en BF16 a un formato cuantizado Q8 afin de 8 bits para el runtime MLX de Apple, orientado a inferencia en hardware Apple Silicon.

La conversión aplica una cuantización afin por grupos de 32 filas con intermedios en FP32, escalas y sesgos almacenados en BF16 y códigos de 8 bits empaquetados en palabras U32 (cuatro códigos por palabra, byte bajo primero). El repositorio incluye ficheros de trazabilidad (`PRECISION.json` y `SOURCE_REVISION.json`) que documentan cada matriz modificada y las revisiones de origen. La licencia declarada es Apache 2.0, heredada del modelo base, y el snapshot se distribuye bajo el formato de pesos safetensors con un tamaño de repositorio de 33,6 GB.

Su relevancia es acotada: se trata de un artefacto de conversión con 1 descarga y 0 likes en el momento de la consulta, cuya cualificación en runtime es responsabilidad del usuario ("Runtime qualification is separate"). No sustituye al modelo original de Meta, sino que facilita su despliegue en entornos MLX con requisitos de memoria reducidos respecto al BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base es de Meta; la model card no detalla la arquitectura) |
| Parametros totales | 30B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8 afin (grupos de 32, escalas y sesgos BF16, codigos de 8 bits en U32); el modelo base se publica en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (conversion MLX Q8 v2) |

## Arquitectura y entrenamiento

La model card del repositorio no describe la arquitectura interna del modelo base ni los datos de entrenamiento: no se especifica si es un transformer denso, MoE o híbrido, ni el número de tokens de entrenamiento, la composición del dataset o si hubo fases de RLHF o DPO. Toda esa información correspondería al release original de Meta, no incluido en la información disponible.

La única innovación técnica documentada en este repositorio es el esquema de cuantización MLX CPU affine Q8 v2. Para cada grupo de 32 filas se calculan `s = max((max-min)/255, 1e-7)` y un punto extremo `edge` (el mínimo si `abs(min) > abs(max)`, en caso contrario el máximo con `s` negado). El código `q = RNE(edge/s)` determina la escala final: si `q` es distinto de cero, `s = edge/q` y `b = edge`; en caso contrario, `b = 0`. Los valores se almacenan como `clamp(RNE((x-b)/s), 0, 255)` en el byte bajo de palabras U32, cuatro códigos por palabra, seguidos de escalas `s` y sesgos `b` en BF16. RNE redondea al más cercano con empates al par. El repositorio exige un lector MLX Glimmer Q8 compatible y no garantiza la cualificación en runtime.

## Capacidades

- Generación de texto: capacidad esperable de un modelo de lenguaje de 30B, aunque no documentada en la información disponible.
- Razonamiento, código y matemáticas: no disponible; la model card no enumera capacidades.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; los idiomas no están listados.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Ejecución en Apple Silicon mediante MLX: sí, es el propósito explícito de esta conversión Q8.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX Q8 reduce el peso en memoria respecto al BF16 del modelo base (33,6 GB de repositorio frente a los aproximadamente 60 GB que ocuparía un 30B en BF16), lo que permite cargar el modelo en equipos con memoria unificada de 48 GB o superior usando el runtime MLX.
- Prototipado de aplicaciones de lenguaje en entornos de desarrollo macOS: al estar en safetensors y con un lector MLX dedicado, se integra en scripts de Python con MLX para experimentar con prompts y evaluar calidad antes de migrar a producción.
- Evaluación comparativa de cuantización: los ficheros `PRECISION.json` y `SOURCE_REVISION.json` permiten auditar qué matrices se cuantizaron y con qué revisión de origen, útil para estudios de degradación de calidad Q8 frente a BF16.
- Despliegue en estaciones de trabajo sin GPU NVIDIA: al no requerir CUDA, el modelo puede ejecutarse en portátiles y equipos de sobremesa Apple con memoria unificada, cubriendo escenarios de análisis de documentos o generación de borradores offline.
- Investigación reproducible: la licencia Apache 2.0 y la trazabilidad de revisiones facilitan reproducir experimentos y comparar resultados con el release de Meta.
- Base para futuras conversiones: el esquema de cuantización documentado sirve como referencia para producir variantes Q4 o Q6 del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 33,6 GB en disco; en inferencia Q8 se requiere aproximadamente esa cifra más overhead de activaciones y KV cache, por lo que se recomienda al menos 40-48 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: no aplica GPU NVIDIA; el formato MLX está orientado a Apple Silicon (series M). No se documentan requisitos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: en el ecosistema Apple, sí en equipos con 48 GB o más de memoria unificada (por ejemplo, Mac Studio o MacBook Pro de gama alta); no se garantiza en configuraciones de 32 GB.
- Opciones de despliegue: runtime MLX con lector Glimmer Q8 compatible; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este snapshot.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| SceneWorks/muse-glimmer-1.5-30b-mlx-q8-v2 | 30B (sin verificar) | no disponible | Apache 2.0 | safetensors MLX Q8 | 1 descarga, 0 likes |
| meta-models/Muse-Glimmer-1.5-30B (modelo base) | 30B | no disponible | Apache 2.0 | safetensors BF16 | release oficial de Meta |
| Otros modelos de 30B de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que la información disponible no identifica alternativas concretas de la misma categoría ni sus especificaciones.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta sesgos.
- Riesgo de alucinación: no evaluado en la información disponible; el autor recomienda verificar calidad y seguridad para cada aplicación.
- Limitaciones de contexto o idioma: no disponible; no se especifican ni la ventana de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor remite además a la política de uso de Meta (`USAGE_POLICY.md`), que puede imponer condiciones adicionales al uso del modelo base.
- Cualificación en runtime: la model card advierte explícitamente de que se requiere un lector MLX Glimmer Q8 compatible y que la cualificación en runtime es responsabilidad del usuario.
- Recuento de parámetros sin verificar: el tamaño de 30B proviene del nombre del modelo; no debe inferirse VRAM ni tamaño de pesos a partir de él.
- Artefacto comunitario de bajo uso: con 1 descarga y 0 likes, no hay evidencia pública de validación extensa de la conversión.
- La cuantización Q8 introduce degradación respecto al BF16 original; no se publican métricas de esa pérdida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SceneWorks/muse-glimmer-1.5-30b-mlx-q8-v2
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Revisión de origen citada en la model card: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Ficheros de trazabilidad del repositorio: `PRECISION.json`, `SOURCE_REVISION.json`, `LICENSE`, `USAGE_POLICY.md` (en la raíz del repositorio).
