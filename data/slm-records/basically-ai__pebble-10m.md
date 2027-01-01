# SLM-Records/basically-ai__Pebble-10M

## Resumen

Pebble-10M es un modelo de lenguaje autoregresivo de aproximadamente 10 millones de parámetros desarrollado por basically-ai y distribuido en el Hub a través de la cuenta SLM-Records. Su propuesta principal es arquitectónica: combina bloques Mamba2 (modelos de espacio de estados) con bloques de atención Transformer en un patrón repetido de 3:1, lo que reduce el coste computacional frente a un Transformer puro manteniendo capas de atención para el modelado de dependencias.

El modelo está pensado para investigación y experimentación con arquitecturas híbridas a escala muy pequeña: se entrenó con unos 25 000 millones de tokens sobre una mezcla de FineWeb-Edu, DCLM, Cosmopedia-v2, FineMath-4+, FinePhrase y NPset, con un vocabulario reducido de 2048 tokens (BPE a nivel de byte) y una ventana de contexto de 512 tokens. Es relevante ahora como referencia reproducible de un pipeline híbrido Mamba2/Transformer con optimizador Muon + AdamW, no como un modelo utilizable en producción.

Conviene ser explícito: con 11,07 millones de parámetros y contexto de 512 tokens, sus resultados en benchmarks apenas superan (o igualan/bajan de) la línea base aleatoria en varias tareas. Su valor es académico y educativo, no operativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2 / Transformer (patrón 3 bloques Mamba2 : 1 bloque de atención, repetido) |
| Parametros totales | 11.068.176 (metadatos del Hub); ~10M según la model card |
| Parametros activos | no disponible (no es MoE; todos los parámetros son activos) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (la model card solo documenta pesos maestros en fp32 con autocast en bf16) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (código de arquitectura propio, requiere `trust_remote_code=True`) |

Detalles adicionales de configuración: dimensión oculta 384, 8 capas en total (6 Mamba2 y 2 de atención), vocabulario de 2048 tokens con BPE a nivel de byte personalizado, entrenamiento en fp32 maestro con bf16 autocast, optimizador Muon para pesos ocultos 2D y AdamW para embeddings, normalizaciones y escalares.

## Arquitectura y entrenamiento

El modelo sigue el esquema híbrido Mamba2/Transformer: la capa se repite en un patrón de tres bloques de Mamba2 por cada bloque de atención. Los bloques Mamba2 aportan un escalado aproximadamente lineal en longitud de secuencia mediante su mecanización de espacio de estados, mientras que las dos capas de atención (en 8 capas totales) se encargan de las interacciones globales que los SSM capturan con más dificultad a este tamaño. La implementación incluida depende de kernels CUDA/Triton (`causal-conv1d` y `mamba-ssm`), por lo que la ejecución está pensada para GPU CUDA de clase Ampere o superior.

El entrenamiento consumió unos 25 000 millones de tokens muestreados de seis fuentes: FineWeb-Edu (7,50 B, 30%), DCLM (5,00 B, 20%), Cosmopedia-v2 (3,75 B, 15%), FineMath-4+ (3,75 B, 15%), FinePhrase (3,00 B, 12%) y NPset (2,00 B, 8%). La optimización emplea Muon para matrices ocultas 2D y AdamW para el resto de parámetros. No se menciona en la documentación disponible ninguna fase de RLHF, DPO, SFT ni instrucción-tuning; los tags indican `base-model`, lo que encaja con un modelo preentrenado sin alineamiento. El vocabulario de 2048 tokens es una decisión deliberada para un modelo de 10M, que reduce el coste de la capa de embeddings, aunque limita la compresión del texto en inglés.

## Capacidades

- Generación de texto autoregresiva en inglés, con prompts libres y decodificación por muestreo (temperatura, top-k, top-p y penalización de repetición, según el script de ejemplo de la model card).
- Modelado de lenguaje base: continuación de texto y cálculo de verosimilitud; la model card indica evaluación zero-shot de opción múltiple.
- Capacidad matemática embrionaria: el dataset incluye un 15% de FineMath-4+, y se reporta un 32,80% en ArithMark-3.0 frente a un 25% de azar.
- Capacidad de razonamiento de sentido común muy limitada: 58,43% en PIQA frente a 50% de azar.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento (etiquetas think).
- Multilingüe: únicamente inglés declarado; no hay evidencia de capacidades en castellano ni en otros idiomas.
- No es un modelo de chat: no hay plantilla de conversación ni ajuste por instrucciones documentados.

## Casos de uso

Dado su tamaño y sus métricas, los casos realistas son de investigación, docencia y validación de infraestructura, no de producto:

- Docencia de arquitecturas SSM híbridas: el modelo sirve como ejemplo mínimo y ejecutable de un patrón Mamba2/Transformer 3:1, con código de carga y generación incluido, para explicar en clase cómo se combinan bloques de atención y de espacio de estados.
- Ablación y experimentación académica: con 8 capas y dimensión 384, permite estudiar el efecto de cambiar la proporción Mamba2:atención (por ejemplo 7:1 o 1:1) con coste de entrenamiento reducido y comparar frente a un Transformer puro del mismo presupuesto de parámetros.
- Pruebas de integración de kernels CUDA/Triton: al depender de `causal-conv1d` y `mamba-ssm`, es útil como banco de pruebas ligero para validar entornos con versiones concretas de PyTorch, CUDA y Triton antes de desplegar modelos Mamba2 mayores.
- Benchmarking de pipelines de evaluación zero-shot: su reducido tamaño permite ejecutar suites de opción múltiple (PIQA, ARC, HellaSwag, ArithMark) en segundos, sirviendo de smoke test para arneses de evaluación propios.
- Estudio de optimizadores Muon + AdamW: el entrenamiento con partición de optimizador (Muon para pesos 2D, AdamW para el resto) es un caso reproducible para analizar estabilidad y curvas de pérdida a escala pequeña.
- Exploración de tokenizadores de vocabulario reducido: el BPE a nivel de byte con 2048 tokens permite medir el impacto de un vocabulario muy comprimido en la calidad de un modelo de 10M y en la longitud efectiva del contexto.
- Generación de texto de relleno en demos técnicas: puede usarse para ilustrar el flujo completo de carga con `trust_remote_code=True` y generación con muestreo en talleres y tutoriales, dejando claro que la calidad del texto será muy baja.

## Benchmarks y rendimiento

Resultados publicados por el autor (evaluación zero-shot de opción múltiple, sin fine-tuning específico por tarea):

| Benchmark | Precisión | Línea base aleatoria | Nota |
|---|---|---|---|
| PIQA | 58,43% | 50,00% | Split de test |
| ARC-Easy | 37,29% | 25,00% | Split de test |
| ARC-Challenge | 18,60% | 25,00% | Split de test; por debajo del azar |
| HellaSwag | 26,81% | 25,00% | Split de test |
| ArithMark-2.0 | 27,64% | 25,00% | Evaluado en split de entrenamiento |
| ArithMark-3.0 | 32,80% | 25,00% | Evaluado en split de entrenamiento |

Advertencias metodológicas declaradas por el autor: ArithMark-2.0 y ArithMark-3.0 se evaluaron sobre su split de entrenamiento ante la ausencia de un split de test adecuado, por lo que esas cifras no son comparables con evaluaciones estándar. ARC-Challenge queda por debajo del azar. No hay datos publicados de MMLU, HumanEval, GSM8K ni perplejidad.

## Requisitos de hardware

- VRAM estimada para inferencia: el propio script de la model card carga los pesos en fp32, lo que supone aproximadamente 45 MB de pesos (11,07 M de parámetros × 4 bytes) más las cachés de activación y los buffers de los kernels; en la práctica el consumo dominante es el overhead de CUDA y de las librerías `mamba-ssm`/`causal-conv1d`, del orden de unos cientos de MB a 1 GB en total. Con autocast en bf16 los pesos bajarían a unos 22 MB.
- GPU recomendadas: la model card indica GPU con CUDA y clase Ampere o superior (por ejemplo A100, H100, RTX 3090/4090, L4, A10). No se documenta soporte en CPU ni en Apple Silicon, ya que la implementación Mamba2 depende de kernels CUDA/Triton.
- Cabe en GPU de consumo: sí, en cualquier GPU NVIDIA compatible con CUDA Ampere o posterior; el límite no es la memoria sino la disponibilidad de kernels.
- Opciones de despliegue: carga directa con `transformers` (`AutoModelForCausalLM` y `AutoTokenizer` con `trust_remote_code=True`) más `causal-conv1d` y `mamba-ssm`. No hay evidencia de soporte en vLLM, llama.cpp, Ollama ni TGI; al tratarse de una arquitectura híbrida con código propio, la compatibilidad con esos motores no está garantizada.
- Latencia y throughput estimados: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

No se han publicado comparativas del autor frente a modelos de la misma categoría, y no hay datos de rendimiento cruzados en la información disponible. Los únicos puntos de referencia objetivos son las líneas base aleatorias incluidas en la propia tabla de benchmarks.

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| Pebble-10M (SLM-Records / basically-ai) | 11,07 M | 512 | Híbrida Mamba2/Transformer (3:1) | Apache 2.0 | PIQA 58,43%; ARC-E 37,29%; HellaSwag 26,81% |
| Alternativas de tamaño comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Escala mínima: 11,07 millones de parámetros y 25 000 millones de tokens de entrenamiento son insuficientes para uso de producción; el modelo no supera de forma consistente el azar en varias tareas (ARC-Challenge 18,60% frente a 25% de azar; HellaSwag 26,81% frente a 25%).
- Riesgo de alucinación y texto incoherente muy alto: al ser un modelo base sin alineamiento ni instrucción, no sigue instrucciones y produce continuaciones plausibles pero factualmente no fiables.
- Contexto muy corto: 512 tokens impiden tareas de razonamiento de contexto largo, resumen de documentos extensos o conversaciones multi-turno.
- Vocabulario reducido de 2048 tokens: limita la calidad de la representación del inglés y hace inviable cualquier uso multilingüe; el modelo solo declara inglés y no se ha evaluado en castellano.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución y avisos de cambios, pero las dependencias de terceros (`mamba-ssm`, `causal-conv1d`, implementaciones CUDA/Triton) tienen sus propias licencias que deben revisarse.
- Riesgo de seguridad por `trust_remote_code=True`: la carga implica ejecutar código del repositorio; hay que auditar `modeling_*.py` y `configuration_*.py` antes de usarlo en entornos compartidos o con datos sensibles.
- Dependencia de hardware específico: requiere CUDA y kernels Triton; sin GPU NVIDIA Ampere o posterior no hay una vía de ejecución documentada.
- Adopción nula: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo aparece como 0.0 GB, lo que sugiere que los pesos pueden no estar disponibles o no haberse publicado correctamente. Verificar el contenido real del repositorio antes de intentar cargarlo.
- Inconsistencia de nomenclatura: el identificador del Hub es `SLM-Records/basically-ai__Pebble-10M`, mientras que el script de ejemplo usa `basically-ai/Pebble-10M`; habrá que ajustar el `MODEL_ID` al identificador real.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/basically-ai__Pebble-10M
- Model card (README del repositorio): incluida en la página anterior
- Repositorio de `mamba-ssm`: no disponible en la información proporcionada
- Repositorio de `causal-conv1d`: no disponible en la información proporcionada
- Paper, blog, demo o repositorio del autor: no disponibles en la información proporcionada
