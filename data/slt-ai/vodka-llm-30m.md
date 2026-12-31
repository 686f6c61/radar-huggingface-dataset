# SLT-AI/vodka-llm-30M

## Resumen

SLT-AI/vodka-llm-30M es un modelo de generación de texto de arquitectura LlamaForCausalLM con 29.390.208 parámetros (aproximadamente 30M) desarrollado por SLT-AI. Se presenta como una versión "ampliada" mediante la técnica de Depth Upcycling de un modelo anterior (SLT-AI/vodka-llm-25M), aunque la propia model card indica que el número de parámetros y de capas no cambia respecto a la versión previa (29.390.208 parámetros y 12 capas en ambos casos, con lista de índices de capas insertadas vacía). El modelo está especializado en ruso coloquial: humor, chistes, anécdotas, jerga y comentarios tóxicos o malsonantes.

El problema que aborda es la generación de texto conversacional informal en ruso con un modelo de huella muy reducida (el archivo `model.safetensors` pesa 112,13 MB y el repositorio 0,4 GB), lo que permite ejecutarlo en CPU o GPU de gama básica. Es relevante ahora como pieza experimental de bajo coste para estudiar ajuste fino sobre corpus de toxicidad y humor en ruso, y porque su licencia Apache 2.0 permite uso comercial sin restricciones de atribución adicionales.

No se dispone de información sobre la longitud de contexto soportada en la documentación proporcionada, por lo que se indica como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 29.390.208 (~30M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; existe una versión GGUF en SLT-AI/vodka-llm-30M-GGUF |
| Idiomas soportados | ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (112,13 MB para `model.safetensors`); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only de tipo Llama (`LlamaForCausalLM`) con 12 capas y 12 cabezas de atención (cabezas de clave/valor), gestionando una modestia de aproximadamente 29M de parámetros. La model card describe una ampliación mediante Depth Upcycling consistente en insertar capas intermedias clonadas con proyecciones de salida inicializadas a cero; sin embargo, la propia tabla comparativa del autor registra 12 capas antes y 12 capas después, con la lista de índices de capas insertadas vacía (`[]`), y el número de parámetros se mantiene en 29.390.208. Es decir, el resultado práctico es un ajuste fino adicional sobre la base de 25M, no un aumento efectivo de profundidad.

El ajuste fino se realizó sobre tres "cubos" de datos en ruso: `toxic` (78.636 textos, 23,8% de marcadores malsonantes) extraídos de datasets como `AlexSham/Toxic_Russian_Comments`, `IvanFed/russian-toxic-comments-multilabel`, `Mnwa/russian-toxic`, `dbrovkin/toxic-russian-comments-multilabel`, `klamas/russian-toxic` y `Wayfarer017/russian-toxic-support`; `jokes` (76.898 textos, 19,5% de marcadores) de `samedad/mem-and-russian-jokes-dataset`, `ScoutieAutoML/russian_jokes_with_vectors` y `d0rj/anekdot`; y `chat` (94.019 textos, 8,0% de marcadores) de `Den4ikAI/russian_dialogues`, `GlayAI/Tiny-Russian-Dialogs`, `chuvash-ai/chuvash-ru-dialogues-synthetic` y `Hoaxer2000/samantha-dialogues-ru`. El entrenamiento duró 1.201 pasos, 39.354.368 tokens y 20,3 minutos. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generación de texto en ruso coloquial, orientada a conversación informal y humor.
- Producción de chistes, anécdotas ("anekdot") y réplicas con jerga y malsonante, coherente con los datos de ajuste.
- Continuación libre de prompts y diálogos multi-turno de longitud corta.
- Repetición baja en el ajuste: los ejemplos de la model card reportan distinct-2 de 1,00 y rep-4 de 0,00 en las pruebas publicadas.
- Ejemplos de salida mayoritariamente en cirílico (media del 83,2% de caracteres cirílicos en las pruebas), con un caso de salida sin cirílico.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del ruso; los tags solo declaran `ru`.
- No se documenta visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Generación experimental de respuestas humorísticas en ruso: el modelo produce chistes y anécdotas a partir de un prompt como "Расскажи короткую смешную шутку:", útil para prototipos de bots de entretenimiento de bajo coste.
- Simulación de conversación coloquial en ruso: sirve para generar datos sintéticos de diálogo informal en tareas de aumento de dataset, gracias a su bajo coste de ejecución (48,4 tok/s en CPU, 63,9 tok/s en GPU según el autor).
- Investigación sobre toxicidad y sesgo en modelos pequeños: al estar entrenado explícitamente sobre corpus tóxicos en ruso, es un caso de estudio controlado para medir propagación de léxico malsonante y evaluar filtros de moderación.
- Evaluación comparativa de Depth Upcycling: investigadores pueden reproducir el procedimiento descrito (inserción de capas clonadas con inicialización a cero y posterior ajuste) sobre una base de ~29M para validar la técnica en condiciones de recursos limitados.
- Demostración educativa de ajuste fino en transformers: el script de la model card y el tamaño reducido (112,13 MB de safetensors) permiten ilustrar el flujo completo de `AutoTokenizer`/`AutoModelForCausalLM`, generación con parámetros de muestreo y despliegue local.
- Despliegue en infraestructura mínima: con 48,4 tok/s en CPU y 0,4 GB de repositorio, puede ejecutarse en contenedores sin GPU para pruebas de integración de endpoints compatibles con text-generation-inference.
- Generación de memes y textos cortos de tono coloquial: útil para prototipar asistentes de contenido informal o pruebas de formato de respuesta en ruso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo reporta métricas propias de pérdida y velocidad.

| Metrica | Valor |
|---|---|
| Val loss / PPL base 25M | 4,2958 / 73,39 |
| Val loss / PPL tras upcycling | 4,2958 / 73,39 |
| Val loss / PPL tras fine-tuning (30M) | 3,8041 / 44,89 |
| Val loss / PPL cubo `toxic` (antes → después) | 5,3803 (217,08) → 4,9204 (137,06) |
| Val loss / PPL cubo `jokes` (antes → después) | 4,2576 (70,64) → 3,7414 (42,16) |
| Val loss / PPL cubo `chat` (antes → después) | 3,7276 (41,58) → 3,2447 (25,65) |
| Pasos / tokens / tiempo de fine-tuning | 1.201 / 39.354.368 / 20,3 min |
| Porcentaje medio de cirílico en pruebas | 83,2% |
| distinct-2 / rep-4 medios | 1,00 / 0,00 |
| Velocidad PyTorch (GPU) | 63,9 tok/s (15,66 ms/tok) |
| Velocidad PyTorch (CPU) | 48,4 tok/s (20,65 ms/tok) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 29,39M de parámetros en fp32 (~112 MB de pesos) o fp16 (~59 MB), la inferencia cabe holgadamente en cualquier GPU con más de 1 GB de VRAM y en CPU.
- GPU recomendadas: no se indican modelos concretos; por tamaño, cualquier GPU consumer (RTX 3060, RTX 4090, incluso iGPU con memoria compartida) es suficiente. No requiere A100 ni H100.
- Cabe en GPU consumer: sí, en todas las gamas actuales; el rendimiento medido en GPU es de 63,9 tok/s.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), text-generation-inference (el repo declara `text-generation-inference` y `endpoints_compatible`), llama.cpp/Ollama mediante la versión GGUF publicada en SLT-AI/vodka-llm-30M-GGUF.
- Latencia y throughput: 15,66 ms/token en GPU y 20,65 ms/token en CPU; 63,9 tok/s y 48,4 tok/s respectivamente, según las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SLT-AI/vodka-llm-30M | 29,39M | no disponible | Val loss 3,8041 / PPL 44,89 tras FT | Apache 2.0 | Hugging Face (transformers, GGUF) |
| SLT-AI/vodka-llm-25M (predecesor) | 29,39M | no disponible | Val loss 4,2958 / PPL 73,39 | no disponible en la informacion | Hugging Face |
| Modelos comparables de ~30M parámetros para ruso | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoría no está disponible en la información proporcionada; la única referencia directa es el modelo predecesor del mismo autor.

## Limitaciones y advertencias

- Modelo experimental y de entretenimiento: la propia model card lo describe como inadecuado para preguntas factuales, programación y razonamiento complejo.
- Genera léxico grosero, tóxico y malsonante por diseño, dado el corpus de ajuste (23,8% de marcadores en el cubo `toxic`).
- Solo se declara soporte de ruso; la salida puede mezclar cirílico con otros caracteres (uno de los ejemplos publicados tiene 0% de cirílico).
- Sesgos conocidos: no se documentan evaluaciones de sesgo; el entrenamiento sobre comentarios tóxicos puede reforzar estereotipos y agresividad.
- Riesgo de alucinación alto en contenido factual debido al tamaño (29M) y a la naturaleza del corpus de ajuste.
- Inconsistencia documental: la Depth Upcycling no modifica el número de capas ni de parámetros según la propia tabla del autor, por lo que la supuesta ampliación de 25M a 30M no se refleja en las métricas arquitectónicas.
- Longitud de contexto no documentada, lo que impide planificar usos con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado puede ser ofensivo y requerir moderación.
- Caveat para producción: 0 descargas y 1 like en el momento de la ficha; el modelo no tiene validación comunitaria.

## Enlaces

- [Hugging Face: SLT-AI/vodka-llm-30M](https://huggingface.co/SLT-AI/vodka-llm-30M)
- [Versión GGUF: SLT-AI/vodka-llm-30M-GGUF](https://huggingface.co/SLT-AI/vodka-llm-30M-GGUF)
- [Predecesor: SLT-AI/vodka-llm-25M](https://huggingface.co/SLT-AI/vodka-llm-25M)
- No se han encontrado en la información disponible artículos, papers, blogs, repositorios adicionales ni demos del modelo.
