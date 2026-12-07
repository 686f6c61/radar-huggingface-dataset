# sraivante/LMLM_97M_1

## Resumen

LMLM_97M_1 es un modelo de lenguaje de 97,6 millones de parámetros entrenado desde cero por el desarrollador independiente sraivante, publicado bajo licencia Apache 2.0. Forma parte del proyecto QuickTalk (run 8) y está diseñado como modelo pequeño, abierto y educativo: un GPT decoder-only escrito en PyTorch puro, sin dependencia de la librería `transformers`, con todo el código de entrenamiento disponible. Se distribuye en dos variantes, una base preentrenada con 8,23 mil millones de tokens de texto en inglés y una versión chat afinada para conversación cotidiana breve y educada.

El modelo resuelve un problema concreto de la comunidad investigadora y docente: disponer de una línea base reproducible y de bajo coste (~9,8 horas de A100 para el preentrenamiento) para estudiar cómo se comporta un transformer de ~100M parámetros en tareas de conversación, extracción JSON sencilla, corrección gramatical y respuesta sobre texto proporcionado. No pretende competir con asistentes generales: el propio autor lo posiciona como herramienta de aprendizaje, comparación y punto de partida para fine-tuning.

Arquitectónicamente es un transformer decoder-only de 12 capas con RoPE, RMSNorm, MLP con GELU y embeddings atados. Su relevancia actual radica en la transparencia metodológica: incluye un experimento documentado de "width-stitching" progresivo (8,5M → 27,5M → 97,5M) y comparativas honestas frente a GPT-2 small y SmolLM2-135M.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT (12 capas, RoPE, RMSNorm, MLP GELU, embeddings atados) |
| Parámetros totales | 97.536.768 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en fp32, ~390 MB) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (código PyTorch propio, no compatible con `AutoModelForCausalLM`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 12 capas con atención de tipo RoPE (Rotary Position Embeddings), normalización RMSNorm, MLP con activación GELU y embeddings de entrada y salida atados. Está implementado en PyTorch puro y no utiliza la librería `transformers`, por lo que requiere cargar el código personalizado incluido en el repositorio. El tamaño del repositorio es de 1,3 GB y los pesos en fp32 ocupan aproximadamente 390 MB.

El preentrenamiento de la versión base consumió 8,23 mil millones de tokens de texto en inglés (una sola pasada, ~9 h 50 min en una A100), con un corpus compuesto por FineWeb-Edu, TinyStories, Wikipedia, SODA y GSM8K. La versión chat se afinó sobre 101.691 conversaciones (18,3 millones de tokens), en su mayoría escritas específicamente para el proyecto. El autor documenta además un experimento de "progressive width-stitching" en el que la misma forma de 97,5M se entrenó sobre una copia reconstruida del corpus (8,02B tokens) creciendo en dos stitches de anchura ×2 que preservan la función: el resultado consumió un 20% menos de tiempo de GPU (7,9 A100-h frente a ~9,8 A100-h) pero obtuvo 3,4 puntos menos en HellaSwag acc_norm (30,03% frente a 33,43%). No se menciona uso de RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto en inglés para conversación cotidiana breve y educada (saludos, small talk, preguntas de comportamiento o etiqueta).
- Respuesta a preguntas sobre un texto corto proporcionado en el contexto (avisos, notas, pasajes).
- Reconocimiento seguro de ignorancia: para hechos en vivo (noticias, horarios, resultados) y preguntas médicas indica que no puede saberlo y remite a la persona o lugar adecuado.
- Corrección gramatical simple de frases con un único error, incluyendo la denominación del tipo de error.
- Robustez ante preguntas desordenadas: tolera erratas, escritura tipo SMS y giros propios del inglés indio.
- Extracción JSON simple: convierte una frase en JSON con las claves indicadas (requiere verificación de la salida).
- Punto de partida para fine-tuning en tareas acotadas (FAQ de dominio, asistente de aula, NPC de videojuego).
- No dispone de tool calling ni function calling documentados.
- No dispone de capacidades de agente ni razonamiento multi-paso documentadas.
- No dispone de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Docencia sobre funcionamiento interno de LLM: al incluir el código de entrenamiento completo, la receta de datos y resultados de test, permite diseccionar capa por capa un GPT de ~100M parámetros en un curso o taller, ejecutándolo en CPU de portátil.
- Línea base de investigación para modelos pequeños: sirve para comparar mezclas de datos, tokenizadores o técnicas de fine-tuning contra un modelo conocido de ~100M con métricas reproducibles (HellaSwag con scorer incluido).
- Chat de cortesía en inglés para entornos educativos o demos: gestiona saludos, small talk y preguntas de etiqueta con un tono educado, adecuado para prototipos de interfaz conversacional sin requisitos de precisión factual.
- Extracción de campos JSON en pipelines ligeros: dada una frase y un conjunto de claves, genera un JSON simple que puede integrarse en un flujo de preprocesamiento, siempre con validación posterior del esquema.
- Corrección gramatical en herramientas de escritura: detecta y nombra un error por frase, útil como componente de bajo coste en correctores o asistentes de redacción para aprendices de inglés.
- Respuesta sobre documentos cortos en dispositivos sin conexión: al ocupar 390 MB en fp32, puede desplegarse en CPU, hardware de clase móvil o placas tipo Raspberry Pi para responder preguntas sobre avisos o notas locales sin depender de la nube.
- Fine-tuning para tareas de nicho: la versión base puede adaptarse a un FAQ de dominio, un ayudante de aula o el diálogo de un NPC de videojuego con presupuesto de cómputo reducido.
- Filtro de seguridad conversacional: su comportamiento de "no lo sé" ante temas médicos o hechos en vivo puede aprovecharse como ejemplo o componente de sistemas que deban declinar responder con elegancia.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre HellaSwag validation, 10.042 ítems, con el mismo scorer `hellaswag_eval.py` incluido en el repositorio de entrenamiento. El azar se sitúa en 25%.

| Modelo | Parámetros | Tokens de entrenamiento | acc | acc_norm |
|---|---|---|---|---|
| Azar | - | - | 25,0% | 25,0% |
| GPT-2 small (publicado) | 124M | ~10B | - | ~30% |
| Pythia-160M (publicado) | 160M | 300B | - | ~30% |
| QuickTalk run 7 chat (versión anterior) | 97,6M | ~2B | 27,95% | 29,8% |
| QuickTalk run 7c chat (versión anterior) | 97,6M | ~2B | 27,76% | 29,7% |
| **LMLM_97M_1 base** | 97,6M | 8,23B | 30,12% | **33,4%** |
| **LMLM_97M_1 chat** | 97,6M | 8,23B + chat | 30,47% | **33,6%** |
| MobileLLM-125M (publicado) | 125M | 1T | - | ~39% |
| SmolLM2-135M base | 135M | ~2T | 35,47% | **43,1%** |
| SmolLM2-135M-Instruct | 135M | ~2T | 34,97% | **42,9%** |

| Experimento width-stitching | Cómputo | acc | acc_norm |
|---|---|---|---|
| Stitched 97,5M (stage3) | 7,9 A100-h | 28,32% | 30,03% |
| LMLM_97M_1 base (pasada única) | ~9,8 A100-h | 30,12% | 33,43% |

El autor señala que el modelo supera a GPT-2 small con ~20% menos parámetros y una cantidad similar de texto de entrenamiento, y que la brecha de ~10 puntos con SmolLM2-135M se explica casi por completo por la diferencia de datos (~2 billones de tokens, unas 250 veces más) y su curación. El fine-tuning de chat apenas altera HellaSwag.

## Requisitos de hardware

- VRAM estimada para inferencia: ~390 MB en fp32; el modelo completo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: funciona en CPU; para entrenamiento o fine-tuning se usó una A100 (~9,8 h para el preentrenamiento base). Para inferencia basta una GTX 1650, RTX 3060 o superior, o incluso CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM; también en CPU de portátil, hardware de clase móvil y placas tipo Raspberry Pi.
- Opciones de despliegue: al no ser compatible con `AutoModelForCausalLM`, requiere el código PyTorch personalizado incluido en el repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HellaSwag acc_norm | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LMLM_97M_1 | 97,6M | no disponible | 33,6% (chat) / 33,4% (base) | Apache 2.0 | Hugging Face, código propio |
| GPT-2 small | 124M | 1.024 tokens | ~30% (publicado) | MIT | Hugging Face, `transformers` |
| Pythia-160M | 160M | 2.048 tokens | ~30% (publicado) | Apache 2.0 | Hugging Face, `transformers` |
| SmolLM2-135M | 135M | no disponible en la información | 43,1% (base) / 42,9% (instruct) | Apache 2.0 | Hugging Face, `transformers` |
| MobileLLM-125M | 125M | no disponible en la información | ~39% (publicado) | no disponible en la información | Hugging Face |

LMLM_97M_1 se sitúa por encima de GPT-2 small y Pythia-160M en HellaSwag pese a tener menos parámetros, pero por debajo de SmolLM2-135M y MobileLLM-125M, que han visto volúmenes de datos muy superiores. Su ventaja diferencial no es el rendimiento bruto sino la transparencia del código, la licencia permisiva y la facilidad de ejecución en hardware mínimo.

## Limitaciones y advertencias

- Débil en aritmética, recuperación de hechos y razonamiento largo; no es un asistente general.
- Riesgo de alucinación en preguntas factuales, aunque el modelo está afinado para declinar responder cuando no sabe.
- Solo soporta inglés; no se documenta multilingüismo.
- Longitud de contexto no especificada en la información disponible.
- No compatible con `AutoModelForCausalLM` ni con el ecosistema estándar de `transformers`; requiere cargar código personalizado, lo que complica su integración en pipelines convencionales.
- La salida JSON debe verificarse siempre; el autor lo advierte explícitamente.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es un experimento educativo sin garantías de calidad en producción.
- Los resultados de benchmarks están declarados por el autor y no verificados de forma independiente (`verified: false`).
- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre FineWeb-Edu, Wikipedia y TinyStories, es previsible que herede sesgos de esas fuentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sraivante/LMLM_97M_1
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset SODA: https://huggingface.co/datasets/allenai/soda
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset HellaSwag: https://huggingface.co/datasets/Rowan/hellaswag
- Informe del experimento width-stitching: `progressive_stitch_experiment.md` (incluido en el repositorio del modelo)
