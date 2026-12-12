# shiqianyan/SafetyRAISE-TS-Qwen3

## Resumen

SafetyRAISE-TS-Qwen3 es un modelo de lenguaje de 4.022 millones de parámetros (4B) especializado en el análisis de accidentes de tráfico en chino. Lo desarrolla el usuario shiqianyan como componente experto dentro del sistema SafetyRAISE, un pipeline de generación de informes de siniestralidad vial. Se construye mediante ajuste fino supervisado (SFT) y optimización por preferencias (DPO) sobre la base Qwen3-4B, y su función es recibir campos estructurados de un accidente (descripción del proceso, elementos de vehículo, vía, participantes e infracciones) y producir opiniones expertas preliminares, puntos clave de verificación y ejes analíticos orientados a la recuperación de conocimiento.

El modelo no es un asistente conversacional generalista: está diseñado como un nodo intermedio de apoyo a la decisión dentro de un flujo que combina recuperación aumentada (RAG) y revisión humana. Su relevancia radica en la especialización vertical: aplica la arquitectura densa de Qwen3-4B (hidden_size 2560, 36 capas) a un dominio regulado donde la precisión terminológica y la trazabilidad de las conclusiones importan más que la amplitud de conocimiento.

La licencia Apache-2.0 y el formato estándar de pesos (safetensors en dos fragmentos, 7,51 GiB en FP16) facilitan su despliegue en infraestructura propia. El modelo se publicó en mayo de 2026 y se actualizó en diciembre del mismo año.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (derivado de Qwen3-4B; hidden_size 2560, 36 capas) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (se publican pesos FP16; el autor menciona Ollama y vLLM como opciones de despliegue) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (2 fragmentos: 4,63 GiB + 2,87 GiB), con tokenizer.json, chat_template.jinja y Modelfile |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer causal denso con 36 capas y dimensión oculta de 2560. Sobre esa base se aplica un proceso de dos etapas: ajuste fino supervisado (SFT) con el archivo `ts-sft.parquet` del dataset `shiqianyan/TS-Dataset`, seguido de optimización por preferencias (DPO) con `ts-dpo.parquet`. El dataset cubre tres tareas concretas: extracción de elementos del accidente, destilación de puntos de verificación y generación de opiniones auxiliares de análisis de responsabilidad.

El entrenamiento es estrictamente de dominio: no se documenta un volumen de tokens ni una composición detallada del corpus más allá de las tareas citadas. La model card no menciona innovaciones arquitectónicas propias (atención lineal, decodificación especulativa ni mezcla de expertos); las capacidades heredadas de Qwen3-4B, como el modo de razonamiento, no se detallan para esta variante. El autor indica que el modelo se valida dentro del flujo completo de SafetyRAISE con RAG y revisión humana, no mediante benchmarks aislados.

## Capacidades

- Generación de opiniones expertas preliminares sobre accidentes de tráfico a partir de hechos estructurados y narrativas.
- Extracción y organización de hechos del siniestro: vehículos, vía, participantes e infracciones.
- Identificación de puntos de verificación pendientes (datos que deben confirmarse antes de concluir).
- Generación de ejes analíticos orientados a la recuperación de conocimiento (consultas y términos para RAG).
- Producción de borradores de análisis de responsabilidad como insumo, no como dictamen.
- Comprensión de entradas estructuradas combinadas con descripción libre del proceso del accidente.
- Integración con servicios compatibles con OpenAI Chat Completions (vLLM, SGLang, LM Studio) y con Ollama mediante Modelfile.
- Soporte de plantilla de chat propia (`chat_template.jinja`).
- No se documentan tool calling, capacidades de agente autónomo, visión, audio ni multilingüismo más allá del chino.

## Casos de uso

- Generación de borradores de informes de siniestralidad: el modelo recibe los campos estructurados del accidente y produce un texto preliminar que un perito revisa y completa, reduciendo el tiempo de redacción inicial en el pipeline SafetyRAISE.
- Destilación de puntos de verificación: a partir de una narrativa incompleta, el modelo enumera qué datos faltan o son contradictorios antes de emitir cualquier conclusión, lo que ayuda a priorizar la investigación de campo.
- Construcción de consultas para recuperación aumentada: el modelo genera términos y ejes analíticos que alimentan el motor de búsqueda documental del sistema, mejorando la pertinencia de los fragmentos recuperados.
- Análisis de responsabilidad asistido: dado un conjunto de hechos y infracciones, produce un razonamiento estructurado sobre posibles atribuciones de responsabilidad que sirve como material de discusión para el equipo humano.
- Formación y simulación: instructores pueden introducir casos sintéticos y comparar la salida del modelo con la resolución real para entrenar a analistas noveles.
- Control de calidad de expedientes: el modelo detecta incoherencias entre los campos estructurados y la descripción narrativa, señalando discrepancias que un revisor humano debe resolver.
- Preprocesamiento en lote: al ser un modelo de 4B desplegable en una sola GPU, permite procesar grandes volúmenes de expedientes históricos para clasificarlos y extraer metadatos de forma automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que el modelo se valida dentro del flujo completo de SafetyRAISE con recuperación aumentada y revisión humana, y que no se han publicado puntuaciones en rankings de referencia públicos.

## Requisitos de hardware

- VRAM estimada en FP16: aproximadamente 8 GB para los pesos (7,51 GiB) más overhead de activaciones y caché KV, en torno a 10-12 GB en total según longitud de contexto.
- En cuantización de 8 bits: aproximadamente 4-5 GB de pesos; en 4 bits, alrededor de 2,5-3 GB (estimaciones, no confirmadas por el autor).
- GPU recomendadas: una RTX 4090 (24 GB) o RTX 3090 (24 GB) cubren FP16 con holgura; A100 o H100 para despliegues concurrentes de alto throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en FP16, y en tarjetas de 8 GB con cuantización.
- Opciones de despliegue: Transformers, vLLM, SGLang, LM Studio, Ollama (Modelfile incluido) y cualquier servidor compatible con OpenAI Chat Completions.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| SafetyRAISE-TS-Qwen3 | 4B | no disponible | Apache-2.0 | Experto en accidentes de tráfico (chino) |
| Qwen/Qwen3-4B (base) | 4B | no disponible | Apache-2.0 | Modelo generalista multilingüe |
| SafetyRAISE-MainAgent-Exp | no disponible | no disponible | no disponible | Agente principal del sistema SafetyRAISE |

No se dispone de datos de rendimiento comparativo entre estas variantes. La comparación se limita a parámetros, licencia y propósito declarado.

## Limitaciones y advertencias

- La calidad de salida depende críticamente de la integridad de los hechos de entrada; es sensible a elementos faltantes, descripciones ambiguas y materiales contradictorios.
- No es un modelo de conversación general: fuera del dominio de accidentes de tráfico no hay garantía de calidad.
- Las salidas son exclusivamente material de apoyo; el autor prohíbe explícitamente usarlas como conclusión legal o de responsabilidad sin recuperación aumentada y revisión humana.
- Solo soporta chino; no se documenta capacidad multilingüe.
- Riesgo de alucinación inherente a un modelo de 4B ajustado con SFT y DPO: puede generar referencias normativas o hechos no presentes en la entrada.
- Licencia Apache-2.0 permite uso comercial, pero debe respetarse también la licencia de Qwen3-4B y de las dependencias.
- El repositorio registra 15 descargas y 1 like, lo que indica una validación comunitaria muy limitada; conviene evaluar el modelo con casos propios antes de producción.
- No se documentan sesgos específicos del dominio ni evaluaciones de robustez frente a entradas adversarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shiqianyan/SafetyRAISE-TS-Qwen3
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/shiqianyan/TS-Dataset
- Visor del dataset: https://huggingface.co/spaces/shiqianyan/TS-Dataset-Markdown-Viewer
- Aplicación SafetyRAISE-OS: https://github.com/QianYan-Art/SafetyRAISE-OS
- Motor de inferencia SafetyRAISE-LMEngine: https://github.com/QianYan-Art/SafetyRAISE-LMEngine
- Modelo del agente principal: https://huggingface.co/shiqianyan/SafetyRAISE-MainAgent-Exp
