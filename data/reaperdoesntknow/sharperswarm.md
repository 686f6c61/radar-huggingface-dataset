# reaperdoesntknow/SharperSwarm

## Resumen
SharperSwarm es un modelo de generación de texto publicado por el usuario `reaperdoesntknow` (Convergent Intelligence LLC, división de investigación) bajo el identificador `reaperdoesntknow/SharperSwarm`. Según su model card, se presenta como la versión 3.2 de una línea denominada SAGI (Swarm AGI), que combina dinámicas de inteligencia de enjambre con una arquitectura transformer: la cognición se modela como varios "agentes" internos que colaboran mediante enrutado diferenciable, mecanismos de confianza y memoria compartida. La versión descrita añade una capa de autoevaluación orientada a predecir el rendimiento propio, detectar carencias de habilidades y generar currículos de aprendizaje.

El repositorio ocupa aproximadamente 0,4 GB y los metadatos del Hub contabilizan 103.177.597 parámetros de pesos completos. Se distribuye en formato safetensors, está etiquetado para inglés (`en`), usa la librería `transformers` y declara compatibilidad con endpoints. La licencia es Apache 2.0 y el pipeline es `text-generation`.

Su relevancia práctica es limitada: se trata de un prototipo de investigación experimental, con 2.291 descargas y 1 like en el momento de la consulta, cuyo propio autor advierte de que no está pensado para uso en producción. La model card menciona además una versión posterior denominada `reaperdoesntknow/CasualSwarms` como `new_version`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de lenguaje causal con "Swarm Core" de agentes internos y enrutado diferenciable (según model card) |
| Parametros totales | 103.177.597 (metadatos de pesos completos del Hub) |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el repositorio se etiqueta con fp32 en la model card |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento
La model card describe una arquitectura en tres bloques: una capa de autoevaluación (predictor de rendimiento, analizador de brechas de habilidad, generador automático de currículo, detector de errores en tiempo real y detector de límites de capacidad), un núcleo AGI con siete subsistemas (memoria jerárquica, modelo causal del mundo, meta-aprendiz, biblioteca de conceptos, motor de reflexión, razonador de incertidumbre y auto-juego adversario) y un Swarm Core de 20 agentes con enrutado diferenciable, gestión dinámica de recursos y activación basada en confianza. No se publican detalles verificables sobre número de capas, dimensión oculta, cabezas de atención ni mecanismo de atención concreto.

Los conjuntos de datos declarados en las etiquetas del repositorio son `roneneldan/TinyStories`, `openai/gsm8k`, `MuskumPillerum/General-Knowledge`, `agentica-org/DeepCoder-Preview-Dataset` y `tangyuhang/KnowLogic`. No se indica el número de tokens de entrenamiento, la composición porcentual del dataset, ni si se aplicaron fases de RLHF, DPO u otro ajuste por preferencias. Tampoco se documentan innovaciones verificables como decodificación especulativa o atención lineal; las afirmaciones sobre "conciencia de sí mismo" y "AGI" proceden únicamente del texto promocional de la model card y no van acompañadas de resultados experimentales.

## Capacidades
- Generación de texto autoregresiva en inglés mediante `AutoModelForCausalLM` y `AutoTokenizer`.
- Razonamiento y matemáticas: el autor declara entrenamiento con `openai/gsm8k`, aunque no publica métricas que lo respalden.
- Código: se declara el uso de `agentica-org/DeepCoder-Preview-Dataset`; la model card menciona capacidades de uso de herramientas con un sandbox de Python.
- Planificación y descomposición de objetivos, según la taxonomía de 24 habilidades descrita (cognición, conocimiento, código, creatividad, planificación y metacognición).
- Autoevaluación declarada: predicción de probabilidad de éxito, detección de errores durante la generación y cuantificación de incertidumbre.
- Soporte multilingüe: no disponible; solo se declara inglés.
- Modo de razonamiento extendido o etiquetas think: no disponible.
- Visión y audio: no disponibles.

## Casos de uso
- Investigación académica sobre enrutado diferenciable y sistemas multiagente internos: el modelo sirve como banco de pruebas reproducible de 103 millones de parámetros para estudiar si el enrutado por confianza aporta ventajas frente a un transformer denso equivalente.
- Experimentos educativos de ajuste fino: con 0,4 GB de pesos en fp32 cabe en una GPU de consumo y permite ejecutar ejercicios de fine-tuning supervisado sobre datasets pequeños sin infraestructura dedicada.
- Evaluación comparativa de prototipos: útil para contrastar afirmaciones de model cards (taxonomía de habilidades, autoevaluación) con mediciones reales en tareas de razonamiento y código antes de adoptar arquitecturas similares.
- Generación de texto breve en inglés para pruebas de integración: el pipeline `text-generation` de `transformers` permite validar extremo a extremo un servicio de inferencia con un modelo pequeño y de licencia permisiva.
- Base para destilación o investigación de mecánicas de memoria jerárquica: los subsistemas descritos (memoria jerárquica, biblioteca de conceptos) pueden servir de hipótesis a validar en entornos controlados.
- Prototipado de agentes con sandbox de Python en entornos aislados: la model card declara capacidades de uso de herramientas, por lo que puede probarse en un contenedor sin acceso a red para estudiar flujos de ejecución de código, siempre con supervisión y sin exposición a producción.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: aproximadamente 0,41 GB solo para pesos (103,2 M de parámetros a 4 bytes), más el estado de la caché KV y las activaciones; en la práctica, menos de 2 GB en total para contextos moderados.
- VRAM estimada en fp16/bf16: en torno a 0,21 GB de pesos; en cuantización de 8 bits, unos 0,10 GB; en 4 bits, unos 0,05 GB, aunque el repositorio no publica versiones cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo está etiquetado con `cpu`, por lo que la inferencia en CPU es viable.
- Cabe en GPU de consumo: sí, en modelos como GTX 1060 6 GB, RTX 2060, RTX 3060, RTX 4060 o superiores, y también en Apple Silicon.
- Opciones de despliegue: `transformers` (librería declarada), endpoints compatibles del Hub; vLLM, llama.cpp, Ollama y TGI no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SharperSwarm (`reaperdoesntknow`) | 103,2 M | No disponible | Apache 2.0 | Hugging Face, `transformers` | Prototipo experimental, solo inglés |
| GPT-2 small (OpenAI) | 124 M | 1.024 tokens | MIT / modificada según versión | Hugging Face, `transformers` | Referencia densa clásica en este rango de tamaño |
| SmolLM2-135M (Hugging Face) | 135 M | 8.192 tokens | Apache 2.0 | Hugging Face, `transformers`, llama.cpp | Modelo pequeño moderno con benchmarks publicados |
| Qwen2.5-0.5B | 494 M | 32.768 tokens | Apache 2.0 | Hugging Face, `transformers`, vLLM, Ollama | Multilingüe y con métricas publicadas |

La comparación se basa en datos públicos de los modelos alternativos; para SharperSwarm no hay métricas de rendimiento publicadas que permitan contrastar calidad.

## Limitaciones y advertencias
- La model card lo califica explícitamente como prototipo de investigación experimental no destinado a producción.
- Las afirmaciones de "AGI", "autoconciencia" y "aprendizaje autónomo" no están respaldadas por benchmarks ni evaluaciones publicadas; deben tratarse como hipótesis del autor, no como capacidades demostradas.
- Riesgo elevado de alucinación y de texto incoherente: el tamaño (103 M de parámetros) y la inclusión de `TinyStories` en el entrenamiento apuntan a un dataset con cuentos infantiles sintéticos, poco adecuado para conocimiento factual fiable.
- Solo se declara inglés; no hay soporte multilingüe verificado.
- La model card advierte de que el modelo incluye capacidades de uso de herramientas con un sandbox de Python; debe ejecutarse en entornos aislados y sin acceso a red.
- La model card menciona "motivación intrínseca" y patrones de crecimiento impredecibles en sistemas auto-mejorables; si existen bucles de autoactualización en el código, deben desactivarse en cualquier uso real.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de pruebas de calidad y seguridad desaconseja su empleo en aplicaciones con usuarios finales.
- Existe un identificador `new_version` (`reaperdoesntknow/CasualSwarms`) que sugiere que esta versión puede quedar obsoleta.

## Enlaces
- Hugging Face: https://huggingface.co/reaperdoesntknow/SharperSwarm
- Version posterior declarada: https://huggingface.co/reaperdoesntknow/CasualSwarms
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset General-Knowledge: https://huggingface.co/datasets/MuskumPillerum/General-Knowledge
- Dataset DeepCoder-Preview-Dataset: https://huggingface.co/datasets/agentica-org/DeepCoder-Preview-Dataset
- Dataset KnowLogic: https://huggingface.co/datasets/tangyuhang/KnowLogic
