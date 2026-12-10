# Vivek-Reddy18/xlm-roberta-large-tweets-ood-llama

## Resumen

xlm-roberta-large-tweets-ood-llama es un clasificador de texto afinado a partir de FacebookAI/xlm-roberta-large (560M parámetros) por Vivekananda Reddy Tippireddy (usuario Vivek-Reddy18). Su tarea es la detección binaria de texto generado por máquina (humano frente a IA) en tuits cortos, con un enfoque explícito en la generalización fuera de dominio: el modelo se entrena con textos humanos y generaciones de las familias Qwen3 y Mistral-7B, y se evalúa en cero disparos sobre generaciones de la familia Llama3, que nunca vio durante el entrenamiento.

El problema que aborda es la atribución de autoría de LLM y la detección de texto sintético cuando el generador es desconocido, un escenario realista en moderación de contenidos y verificación en redes sociales. La relevancia actual radica en que la mayoría de detectores se degradan drásticamente ante generadores no vistos; este checkpoint se presenta como parte de un estudio empírico multi-dataset (Tweets, Ghostbuster, MGTBench y el benchmark portugués Oliveira) que compara transformadores afinados con detectores estadísticos de cero disparos.

Arquitectura transformer encoder (XLM-RoBERTa-large), 559.897.607 parámetros totales, contexto máximo de entrenamiento de 512 tokens y licencia MIT. El repositorio ocupa 2,3 GB y el modelo tiene un uso declarado de solo 0 descargas y 0 likes en el momento de la consulta, por lo que debe considerarse un artefacto de investigación más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-large) para clasificación de texto |
| Parametros totales | 559.897.607 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (longitud máxima de secuencia en entrenamiento, con truncación) |
| Tipos de cuantizacion | no disponible (pesos safetensors en FP32/FP16; compatible con cuantización estándar de transformers, no documentada por el autor) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de XLM-RoBERTa-large, un encoder transformer multilingüe de 560M parámetros. La cabeza de clasificación se entrena sobre etiquetas finas de autor (humano más variantes concretas de Qwen3 4B/8B/14B y Mistral-7B v1/v2/v3) y en evaluación se colapsan a binario (humano frente a cualquier etiqueta de LLM). El protocolo es leave-one-family-out: se reserva por completo la familia Llama3 (1B/3B/8B) para el conjunto de test, de modo que el modelo nunca ve ese generador ni en entrenamiento ni en validación.

Los datos de entrenamiento y validación suman 23.706 y 2.619 ejemplos respectivamente (humanos más Qwen3 y Mistral), y el test contiene 2.478 ejemplos (650 humanos y 1.828 de Llama3). La configuración usa optimizador Adafactor con scale_parameter, relative_step y warmup_init, tamaño de lote efectivo 64 (16 con acumulación de 4), longitud máxima de 512 tokens, hasta 10 épocas con parada temprana de paciencia 5 seleccionando el mejor checkpoint por Macro F1 de validación, weight decay 0.01, precisión FP16 con gradient checkpointing y semilla 42. No se documenta RLHF, DPO ni innovaciones de decodificación; es un ajuste supervisado clásico de clasificación.

## Capacidades

- Clasificación binaria de texto: distingue texto humano de texto generado por IA en publicaciones cortas de redes sociales.
- Atribución de autoría de LLM: devuelve la etiqueta fina más cercana entre las vistas en entrenamiento (humano, variantes de Qwen3 y Mistral-7B), que luego se mapea a binario.
- Generalización fuera de dominio: diseñado y evaluado para detectar generadores no vistos (Llama3) en cero disparos.
- Salida con puntuación de confianza por etiqueta, apta para umbralización en pipelines de moderación.
- Procesamiento de textos de hasta 512 tokens, suficiente para tuits y fragmentos cortos.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo thinking: es un clasificador, no un modelo generativo.
- Capacidad multilingüe limitada: aunque la base XLM-RoBERTa es multilingüe, el ajuste fino y la evaluación se declaran solo en inglés.

## Casos de uso

- Moderación de contenido en redes sociales: clasificar respuestas y publicaciones cortas como humanas o sintéticas antes de aplicar políticas anti-spam o anti-bots, aprovechando que el modelo está entrenado específicamente con tuits de ~23 palabras.
- Investigación sobre atribución de LLM: usar el checkpoint como línea base de transformador afinado en estudios de detección de texto generado, comparándolo con detectores estadísticos de cero disparos.
- Evaluación de robustez ante generadores desconocidos: emplearlo como referencia en experimentos leave-one-family-out para medir la caída de rendimiento al cambiar de familia de modelo.
- Filtrado de datasets sintéticos: marcar muestras sospechosas de ser generadas por IA en corpus de redes sociales antes de usarlas en entrenamiento o análisis.
- Educación y divulgación: demostrar de forma práctica las limitaciones de los detectores automáticos de texto IA en textos cortos, con métricas reproducibles.
- Auditoría de comunidades online: estimar la proporción de contenido generado por máquina en un foro o hilo, siempre como señal agregada y nunca como prueba individual (ver limitaciones).

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el benchmark propio "Tweets Cross-Family OOD Benchmark (Unseen Llama3)", evaluación en cero disparos sobre 2.478 ejemplos:

| Metrica | Valor |
|---|---|
| Macro F1 binario | 0.5562 |
| Accuracy | 0.5751 |
| F1 ponderado | 0.5997 |
| Precisión ponderada | 0.7061 |
| Recall ponderado | 0.5751 |
| F1 clase IA / F1 clase humana | 0.65 / 0.46 |

El autor indica que es el mejor de seis transformadores afinados en esta prueba, por delante de mBERT (0.506), RoBERTa-OpenAI (0.450), ELECTRA-large (0.429) y GPT-2 Medium (0.420) en Macro F1. No se han publicado en la información disponible resultados en benchmarks estándar como MMLU, HumanEval o GSM8K, que además no aplican a un clasificador.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en FP16 (560M parámetros) y alrededor de 2,2 GB en FP32; con cuantización INT8 baja a ~0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 4090, A100 o H100 sobredimensionan claramente el modelo, que está pensado para GPUs modesta.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, GTX 1660 o superiores, e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: pipeline de transformers, Text Embeddings Inference (etiqueta text-embeddings-inference y endpoints_compatible en el repo), ONNX Runtime y servidores de inferencia estándar; no se documenta soporte GGUF/llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos por muestra en GPU y throughput alto con batching, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro F1 (Llama3 OOD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xlm-roberta-large-tweets-ood-llama | 560M | 512 | 0.5562 | MIT | Hugging Face |
| mBERT afinado (según el autor) | ~178M | 512 | 0.506 | según checkpoint base | no disponible como checkpoint concreto |
| RoBERTa-OpenAI afinado (según el autor) | ~125M | 512 | 0.450 | según checkpoint base | no disponible como checkpoint concreto |
| ELECTRA-large afinado (según el autor) | ~335M | 512 | 0.429 | según checkpoint base | no disponible como checkpoint concreto |

Los tres comparadores se citan tal como los reporta el autor en su model card; no se dispone de sus enlaces ni de sus configuraciones exactas en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento modesto: 57,51% de accuracy y 0,5562 de Macro F1 en el escenario fuera de dominio implican una tasa de error muy alta para uso automatizado sin revisión humana.
- Fuerte desequilibrio entre clases: F1 de 0,65 para IA frente a 0,46 para humano, lo que sugiere sesgo hacia predecir "IA" y riesgo de falsos positivos sobre textos humanos.
- Textos cortos: el propio autor advierte que en pasajes de 20-30 palabras la señal estilística es escasa y que la precisión mejora con textos más largos.
- Solo inglés: aunque la base es multilingüe, el ajuste y la evaluación se limitan a inglés; el rendimiento en castellano no está validado.
- Riesgo de alucinación de etiqueta: como clasificador puede asignar con alta confianza una etiqueta fina (Qwen3, Mistral) a texto de otro generador; el mapeo binario mitiga pero no elimina este problema.
- Licencia MIT: permite uso comercial, pero el autor restringe el uso previsto a investigación, benchmarking y educación, y desaconseja explícitamente usar detectores como única evidencia en integridad académica, moderación o decisiones disciplinarias.
- Adopción nula: 0 descargas y 0 likes en el momento de la consulta, sin resultados verificados; trátese como artefacto de investigación no validado por terceros.
- Sin datos de sesgos demográficos ni de calibración; no se documenta evaluación por subgrupos de usuarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vivek-Reddy18/xlm-roberta-large-tweets-ood-llama
- Perfil del autor (suite de 8 checkpoints): https://huggingface.co/Vivek-Reddy18
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
