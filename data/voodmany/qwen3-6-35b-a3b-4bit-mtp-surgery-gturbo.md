# voodmany/Qwen3.6-35B-A3B-4bit-MTP-Surgery-GTurbo

## Resumen

Qwen3.6-35B-A3B-4bit-MTP-Surgery-GTurbo es una conversión cuantizada a 4 bits del modelo Qwen/Qwen3.6-35B-A3B, publicada por el usuario voodmany y empaquetada en formato propietario `.gturbo` para el runtime Mference 2.0. El objetivo del autor es ejecutar un modelo MoE de 35 000 millones de parámetros (con 3 000 millones activos) en un Mac Apple Silicon de 16 GB de memoria unificada mediante Swift 6.1 y Metal 3, añadiendo decodificación especulativa nativa con Multi-Token Prediction (MTP) y una cirugía de pesos sin pérdida sobre los tensores INT4.

La conversión combina tres técnicas: la integración de un sidecar MTP de 19 tensores y 256 expertos empaquetados para acelerar la decodificación, una cirugía de pesos aplicada exclusivamente sobre las tablas de escala y sesgo en BF16 (sin desempaquetar ni recuantizar los nibbles INT4), y un sidecar opcional de visión y PDF visual que carga los 333 tensores del vision tower bajo demanda mediante peticiones HTTP Range. El autor reporta mejoras significativas en precisión y velocidad frente a la línea base INT4 sin cirugía en un benchmark interno de 8 tareas.

El modelo base Qwen3.6-35B-A3B emplea arquitectura híbrida con 40 capas Gated-DeltaNet y full-attention, 256 expertos por capa con top-8 enrutados más un experto compartido, y capacidades multimodales (visión y PDF). La relevancia de esta ficha radica en que documenta una de las primeras integraciones prácticas de MTP con decodificación especulativa sobre un runtime no estándar para Apple Silicon, aunque con un ecosistema muy incipiente y datos de validación limitados al benchmark del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 40 capas Gated-DeltaNet + full-attention, MoE con 256 expertos por capa (top-8 enrutados + 1 compartido) |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | 3B (según nombre del modelo base, sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (grupos de 64, afinidad MLX), BF16 para escalas, sesgos y normas |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.gturbo` (formato propietario de Mference 2.0); `model_weights.bin`, `packed_experts_mtp/layer_00.bin`, `vision_weights.bin` opcional |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B emplea una arquitectura híbrida que combina capas Gated-DeltaNet (un mecanismo de atención lineal/SSM) con capas de full-attention, organizadas en 40 capas totales. Es un modelo de mezcla de expertos (MoE) con 256 expertos por capa, de los cuales se enrutan los 8 más relevantes más un experto compartido, lo que resulta en aproximadamente 3 000 millones de parámetros activos sobre un total de 35 000 millones. Incluye además un vision tower de 27 capas ViT con un merger espacial 2×2 que produce embeddings de 2048 dimensiones.

No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO). La conversión de voodmany aplica una "cirugía de pesos" sobre el modelo cuantizado: aprovechando que los pesos INT4 con afinidad MLX grupo-64 satisfacen w = s·q + b, las proyecciones se escalan por un factor α transformando linealmente (α·s)·q + (α·b) dentro de las tablas BF16, sin desempaquetar los nibbles INT4. Los perfiles de calibración aplicados incluyen `--surgery-final-norm 1.02`, `--surgery-qk-norm 1.03` con ratio de inicio 0.5, `--surgery-router-temp 0.96` con ratio tardío 0.75, `--surgery-late-residual 0.98`, `--surgery-shared-expert 1.025` con ratio de inicio 0.5, y co-adaptación automática del MTP. El sidecar MTP añade 17 tensores residentes `mtp.*` más un fichero de expertos empaquetados de 452 984 832 bytes. La decodificación especulativa usa un arena de rollback Gated-DeltaNet de 4 slots, poda de borrador topK=6, truncación EVICT top-2 exacta dentro de bloque, sincronización de aceptación asíncrona y PLD híbrido de n-gramas 6/5/4/3.

## Capacidades

- Generación de texto y razonamiento en modo "thinking" (etiquetas think), con un benchmark interno que reporta una reducción del 69,5 % en tokens de razonamiento desperdiciados.
- Generación de código en Python y Swift, con tareas de coding evaluadas en el scorecard del autor.
- Matemáticas y física (tareas AIME y GPQA en el benchmark del autor).
- Seguimiento de instrucciones (IFBench en el benchmark del autor).
- Tool calling / function calling (tarea de tool-calling incluida en el scorecard).
- Capacidades multimodales: visión y PDF visual mediante el sidecar opcional `vision_weights.bin`, con un ViT de 27 capas y merger espacial 2×2.
- Decodificación especulativa nativa con MTP (hasta 64 tokens de borrador configurables, top-k 1...64).
- Ejecución en Apple Silicon con memoria unificada de 16 GB mediante Metal 3 y Swift 6.1.
- Capacidades multilingües: no disponible (los idiomas del modelo base no se detallan en la información proporcionada).

## Casos de uso

- Asistente de programación local en Mac: el modelo puede generar y revisar código Python y Swift en un portátil Apple Silicon de 16 GB sin conexión a la nube, aprovechando la decodificación especulativa MTP para reducir la latencia percibida en autocompletado y refactorización.
- Atención al cliente con tool calling: el soporte de function calling y el modo thinking permiten construir agentes que consultan APIs internas y gestionan conversaciones multi-turno, aunque la longitud de contexto no está documentada y debe validarse antes de producción.
- Análisis de documentos PDF con visión: el sidecar de visión permite extraer información de PDFs visuales (facturas, formularios, gráficos) en local, cargando el vision tower solo cuando hay prompts con imagen para no consumir RAM en prompts de texto.
- Razonamiento matemático y científico asistido: las tareas AIME y GPQA del benchmark del autor sugieren uso en resolución de problemas de matemáticas y física, con el modo thinking activado para cadenas de razonamiento largas.
- Prototipado de agentes multi-paso en investigación: el soporte de tool calling, el modo thinking y la decodificación especulativa lo hacen adecuado para experimentar con agentes que encadenan llamadas a herramientas en entornos de investigación locales.
- Evaluación de técnicas de cuantización y cirugía de pesos: el repositorio documenta un perfil de calibración reproducible (con SHA-256 verificado) que sirve como caso de estudio para investigadores que quieran replicar la cirugía de pesos sin pérdida sobre modelos MoE cuantizados.
- Despliegue de servidor OpenAI-compatible local: Mference 2.0 expone un servidor en el puerto 8080 y una interfaz Open WebUI en el 3000, lo que permite integrar el modelo en flujos de trabajo locales que esperan la API de OpenAI.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen del benchmark interno del autor (`benchmarks/aa-scorecard-v2.json`), ejecutado en un Mac de 16 GB con 32 slots de caché de expertos y temperatura 0, sobre 8 tareas de coding, matemáticas/física, seguimiento de instrucciones y tool calling. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Metrica | Baseline INT4 | Mference 2.0 (cirugia + MTP hibrido) | Impacto |
|---|---:|---:|---|
| Pass@1 | 25,0 % (2/8) | 100,0 % (8/8) | +75,0 puntos |
| Velocidad media de decodificacion | 15,96 tok/s | 16,47 tok/s (hasta 18,36 tok/s en Swift; 17,88 tok/s en AIME) | Mejora moderada |
| Aceptacion MTP | 79,1 % estatico | 83,1 % adaptativo hibrido (94,3 % en AIME, 2,55 tokens/ronda) | Mejora |
| Tiempo medio por tarea | 32,14 s | 25,31 s (13,11 s TTFAT medio) | -21,3 % |
| Tokens de razonamiento desperdiciados | 413,4 de media | 126,1 de media | -69,5 % |

Advertencia: estos datos provienen exclusivamente del autor del modelo, con un conjunto de evaluación de solo 8 tareas, sin comparación con modelos de referencia externos y sin reproducibilidad independiente. Deben interpretarse como indicativos, no como evidencia de rendimiento general.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 16 GB de memoria unificada en Apple Silicon (requisito mínimo reportado por el autor para el modelo 4-bit con 32 slots de caché de expertos).
- GPU recomendadas: Apple Silicon con al menos 16 GB de memoria unificada (M1/M2/M3/M4 en configuraciones de 16 GB o superiores). No se reportan requisitos para GPUs NVIDIA o AMD, ya que el runtime es específico de Metal.
- Compatibilidad con GPU de consumo: sí, en Macs Apple Silicon de 16 GB; no hay datos para GPUs de consumo NVIDIA.
- Opciones de despliegue: Mference 2.0 (runtime propietario en Swift 6.1 + Metal 3, con servidor OpenAI-compatible en el puerto 8080 y Open WebUI en el 3000). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 16,47 tok/s de media en decodificación, hasta 18,36 tok/s en Swift y 17,88 tok/s en AIME; 13,11 s de TTFAT medio; 25,31 s de tiempo medio por tarea en el benchmark del autor.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estándar para comparar directamente con alternativas. A continuación se comparan características estructurales con modelos de la misma categoría (MoE de ~30-40B con cuantización 4-bit para hardware de consumo):

| Modelo | Parametros | Contexto | Licencia | Formato / Runtime | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-4bit-MTP-Surgery-GTurbo | 35B totales, 3B activos | no disponible | Apache-2.0 | `.gturbo` / Mference 2.0 (Apple Silicon) | Hugging Face, 0 descargas, 1 like |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales, 3B activos | no disponible | Apache-2.0 / Qwen License | safetensors / transformers | Hugging Face oficial |
| mlx-community/Qwen3.6-35B-A3B-4bit | 35B totales, 3B activos | no disponible | Apache-2.0 | MLX 4-bit | Hugging Face (comunidad MLX) |
| guru87/Qwen3.6-35B-A3B-MTP | no disponible | no disponible | no disponible | MTP draft sidecar | Hugging Face |

La comparativa de rendimiento entre estas variantes no está disponible más allá del A/B interno del autor (baseline INT4 frente a Mference 2.0 con cirugía y MTP).

## Limitaciones y advertencias

- Los benchmarks reportados provienen únicamente del autor, con 8 tareas y sin validación independiente; el salto de 25 % a 100 % en Pass@1 debe tratarse con cautela.
- El repositorio tiene 0 descargas y 1 like, lo que indica una adopción prácticamente nula y ausencia de validación por la comunidad.
- El formato `.gturbo` y el runtime Mference 2.0 son propietarios y específicos de Apple Silicon; no hay soporte documentado para vLLM, llama.cpp, Ollama, TGI ni GPUs NVIDIA.
- La longitud de contexto no está documentada, lo que impide planificar casos de uso que requieran ventanas largas.
- Los idiomas soportados no están documentados; no se puede asumir un rendimiento multilingüe sin validación.
- El modelo base se distribuye bajo "Qwen Apache-2.0 / Qwen License" según el autor; conviene verificar los términos exactos de la licencia del modelo base antes de uso comercial, ya que la model card cita ambas.
- La cirugía de pesos aplica factores de escala calibrados (por ejemplo, router-temp 0,96, late-residual 0,98) que modifican el comportamiento del modelo respecto al original; no hay garantía de que estos ajustes generalicen fuera del benchmark del autor.
- El sidecar de visión requiere una descarga adicional de 333 tensores BF16 bajo demanda; el rendimiento con prompts visuales no está medido en la información disponible.
- Riesgo de alucinación y sesgos: no hay información específica; al tratarse de un modelo de 4 bits con cirugía de pesos, la cuantización puede degradar la fidelidad en tareas de razonamiento largo.
- El runtime Mference 2.0 es un fork de NeelM0906/Mference, derivado de TurboFieldfare; la madurez y el mantenimiento del proyecto no están documentados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/voodmany/Qwen3.6-35B-A3B-4bit-MTP-Surgery-GTurbo
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Cuantización MLX de referencia: https://huggingface.co/mlx-community/Qwen3.6-35B-A3B-4bit
- Sidecar MTP: https://huggingface.co/guru87/Qwen3.6-35B-A3B-MTP
- Runtime Mference 2.0: https://github.com/mference-ai/Mference
- Release v2.1.0 de Mference: https://github.com/mference-ai/Mference/releases/tag/v2.1.0
- Benchmark scorecard: https://github.com/mference-ai/Mference/blob/main/benchmarks/aa-scorecard-v2.json
- Fork original de Mference: https://github.com/NeelM0906/Mference
- Proyecto TurboFieldfare: https://github.com/drumih/turbo-fieldfare
