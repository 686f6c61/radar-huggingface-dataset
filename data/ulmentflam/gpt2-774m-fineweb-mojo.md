# ulmentflam/gpt2-774m-fineweb-mojo

## Resumen

GPT-2 774M (bf16) es un modelo de lenguaje entrenado desde cero por el autor ulmentflam sobre la muestra clásica de 10.000 millones de tokens de FineWeb, utilizando llm.mojo, un port en Mojo/MAX del proyecto llm.c de Andrej Karpathy. Se trata de un artefacto de ejecución de entrenamiento y referencia de reproducibilidad, no de un modelo de última generación: el propio autor advierte que a esta escala y presupuesto de datos GPT-2 produce texto localmente coherente pero poco capaz.

La arquitectura es un transformer decoder-only GPT-2 de 36 capas, 20 cabezas de atención y 1280 canales (configuración d36), con 774.030.080 parámetros en total. Se entrenó una única época sobre el sample-10BT de FineWeb con precisión mixta bf16, alcanzando una pérdida de validación final de 2.9859 y un 37,25% de precisión en HellaSwag.

Su relevancia ahora es doble: por un lado sirve como referencia reproducible de un pipeline de entrenamiento completo en Mojo; por otro, documenta un caso real de depuración de un bug silencioso en un kernel de gradientes de sesgo (un desbordamiento de buffer scratch que dejaba varios tensores de bias sin gradiente) y la política de exportación que se añadió para evitar publicar checkpoints con sesgos sin actualizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only GPT-2 (36 capas, 20 cabezas, 1280 canales, d36) |
| Parametros totales | 774.030.080 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (no especificada en la model card; GPT-2 estándar usa 1024 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan cuantizaciones GGUF ni int8/int4) |
| Idiomas soportados | inglés (en) |
| Licencia | MITNC-1.0 (MIT + NO CLAUDE) |
| Formato de pesos | safetensors (model.safetensors, compatible con GPT2LMHeadModel) y checkpoint binario raw llm.mojo/llm.c (model_22345.bin) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 clásica de 774M: 36 capas transformer con 20 cabezas de atención y dimensión de modelo de 1280 (d36), inicializado aleatoriamente sin warm-start desde los pesos originales de GPT-2. El entrenamiento se realizó con llm.mojo, un port en Mojo/MAX de llm.c, sobre el sample-10BT clásico del dataset FineWeb con tokenizador BPE de GPT-2, durante una época equivalente a 22.345 pasos de optimizador.

Los detalles de entrenamiento documentados son: precisión mixta bf16 (parámetros, activaciones y gradientes en bf16; pesos maestros y momentos de AdamW en fp32), batch de 458.752 tokens por paso (7 réplicas con acumulación de gradientes), learning rate coseno con pico de 2,5e-4, 700 pasos de warmup y decaimiento hasta 0, weight decay de 0,1, y paralelismo de datos ZeRO-1 sobre 7 GPU RTX PRO 6000 Blackwell Max-Q. El throughput medido fue de aproximadamente 133.296 tokens por segundo (3441,1 ms por paso, mediana de los últimos 500 pasos).

Una innovación técnica destacable no está en la arquitectura sino en el proceso de entrenamiento: una versión anterior del repositorio contenía un checkpoint con un defecto en el kernel fusionado de gradientes de sesgo (desbordamiento de buffer scratch) que dejaba varios tensores de bias sin gradiente en ningún paso. Como GPT-2 inicializa los sesgos a cero, la comprobación de que un sesgo seguía siendo exactamente cero tras 22.345 pasos reveló el bug. El kernel se corrigió y el export ahora rechaza publicar cualquier checkpoint cuyos sesgos de matmul sean todos cero. Los pesos anteriores siguen accesibles en el historial de commits del repositorio.

## Capacidades

- Generación de texto autoregresiva en inglés, con coherencia local en ventanas cortas pero capacidad limitada a esta escala y presupuesto de datos.
- Razonamiento y conocimiento factual limitados, coherentes con el tamaño y el hecho de haberse entrenado solo una época sobre 10B tokens.
- Generación de código y matemáticas: no se documenta ningún soporte específico ni entrenamiento orientado a estas tareas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: únicamente inglés según los metadatos del modelo.
- Capacidades especiales: no se documentan modo de razonamiento, visión ni audio.
- Compatibilidad de despliegue: exportación safetensors compatible con `GPT2LMHeadModel` de transformers y checkpoint binario propio cargable con `infer_gpt2.mojo`.

## Casos de uso

- Referencia de reproducibilidad en investigación: el repositorio incluye el pipeline completo (descarga de FineWeb, build bf16, script launcher) para reproducir exactamente el entrenamiento de 22.345 pasos y verificar la pérdida de validación de 2.9859.
- Validación de infraestructura de entrenamiento en Mojo/MAX: sirve como test de extremo a extremo de kernels, precisión mixta bf16, ZeRO-1 y exportación a safetensors frente a implementaciones en C/CUDA.
- Base para experimentos de escalado o ablaciones: al ser un entrenamiento desde cero con configuración GPT-2 bien definida, es un punto de partida controlado para comparar cambios de datos, learning rate o longitud de entrenamiento.
- Pruebas de integración con el ecosistema transformers: el `model.safetensors` permite cargar el modelo con `GPT2LMHeadModel` en scripts de pipelines y comprobar compatibilidad de API sin depender de pesos de terceros.
- Docencia y divulgación sobre entrenamiento de LLM: el caso del kernel de gradientes de sesgo documentado en el repositorio es un ejemplo concreto y medible de depuración de entrenamientos, útil en cursos de sistemas de ML.
- Evaluación de estrategias de exportación segura: el guard que rechaza checkpoints con sesgos a cero se puede reutilizar como plantilla para pipelines de publicación de modelos en otros proyectos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Pérdida de validación final | 2,9859 |
| Pérdida de entrenamiento final | 2,9619 |
| HellaSwag (acc_norm) | 3741/10042 = 37,25% (IC 95% de Wilson [36,3%, 38,2%]) |
| Throughput de entrenamiento | ~133.296 tok/s (3441,1 ms/paso, mediana de los últimos 500 pasos) |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; como referencia, 774M parámetros en bf16 ocupan aproximadamente 1,5 GB de pesos, por lo que la inferencia en bf16 requiere del orden de 2-3 GB incluyendo overhead (estimación orientativa, no publicada por el autor).
- GPU recomendadas: no documentadas para inferencia. El entrenamiento se realizó sobre 7 GPU RTX PRO 6000 Blackwell Max-Q con ZeRO-1.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo moderna con 4 GB o más de VRAM en bf16 (estimación orientativa no confirmada por el autor).
- Opciones de despliegue: transformers (carga directa de `model.safetensors` con `GPT2LMHeadModel`), pipeline text-generation, text-generation-inference y endpoints compatibles según las etiquetas del Hub; además, el script propio `infer_gpt2.mojo` soporta `--hf ulmentflam/gpt2-774m-fineweb-mojo`. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput de inferencia: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ulmentflam/gpt2-774m-fineweb-mojo | 774M | no disponible | inglés | MITNC-1.0 | Hugging Face, 36 descargas |
| GPT-2 774M original (OpenAI) | 774M | 1024 | inglés | MIT | Hugging Face y repositorios |
| GPT-2 355M original (OpenAI) | 355M | 1024 | inglés | MIT | Hugging Face |
| Pythia 410M (EleutherAI) | 410M | 2048 | inglés | Apache 2.0 | Hugging Face |

La diferencia frente al GPT-2 original es el entrenamiento desde cero sobre FineWeb (10B tokens, una época) y el corpus documentado; frente a Pythia o modelos similares, este checkpoint destaca por su trazabilidad total del pipeline en Mojo y por las métricas de entrenamiento publicadas, aunque no se han publicado comparaciones directas de rendimiento con esas alternativas.

## Limitaciones y advertencias

- El autor indica explícitamente que es un artefacto de entrenamiento y no un modelo de última generación: a escala 774M y 10B tokens de una época, la generación es localmente coherente pero poco capaz.
- Idioma limitado a inglés; no se documenta rendimiento en otros idiomas.
- Longitud de contexto no especificada en la model card.
- Riesgo de alucinación y conocimiento factual obsoleto o incompleto por la escala y el entrenamiento de una sola época.
- Sesgos: no se han publicado evaluaciones de sesgo; el modelo comparte los posibles sesgos de FineWeb.
- Licencia MITNC-1.0: licencia source-available con permisos tipo MIT y una exclusión explícita para Anthropic; los usuarios independientes conservan la libertad de elección de herramientas según la sección 2(c). Es necesario revisar el archivo LICENSE antes de uso comercial.
- FineWeb y los archivos del tokenizador de terceros mantienen sus términos y requisitos de atribución originales.
- El repositorio tiene un historial con un checkpoint anterior defectuoso (sesgos sin actualizar); si se descargan versiones antiguas hay que tener en cuenta ese defecto.
- No hay datos publicados de cuantizaciones ni de throughput de inferencia, lo que dificulta la planificación de despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ulmentflam/gpt2-774m-fineweb-mojo
- Repositorio llm.mojo: https://github.com/ulmentflam/llm.mojo
- Repositorio llm.c de referencia: https://github.com/karpathy/llm.c
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Informe del bug de sesgos: https://github.com/ulmentflam/llm.mojo/blob/main/docs/ai/dbias_scratch_overrun_silent_zero_bug.md
- Licencia del modelo: https://huggingface.co/ulmentflam/gpt2-774m-fineweb-mojo/blob/main/LICENSE
