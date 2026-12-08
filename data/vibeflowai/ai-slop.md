# vibeflowai/ai-slop

## Resumen

AI Slop Detector es un modelo de clasificación de texto desarrollado por VibeFlow (vibeflowai) que distingue entre escritura humana, texto generado por IA y texto asistido por IA en pasajes en inglés. Se trata de un fine-tuning del modelo base Qwen3.5-4B-Base, con 4.205.751.296 parámetros, publicado bajo licencia Apache 2.0 y distribuido tanto en formato safetensors como GGUF. Su propósito es servir como herramienta de detección de contenido sintético, un problema creciente a medida que aumentan los borradores generados automáticamente en la web.

El modelo clasifica cada pasaje en una de tres categorías (Human, AI o AI-assisted) y devuelve una etiqueta junto con un margen de decisión y un umbral de corte. Está pensado para ejecutarse en CPU mediante una build GGUF Q8_0 de 4,48 GB, aunque también ofrece pesos nativos en PyTorch con código de inferencia CUDA. Su ventana de contexto no está especificada en la información disponible, y el modelo está entrenado exclusivamente para inglés.

La relevancia actual del modelo radica en su enfoque conservador: en su benchmark interno no marcó ningún pasaje humano como IA (0 de 158), lo que lo orienta a minimizar falsos positivos en escritura humana, a costa de una tasa de detección moderada en borradores de IA (73,8 %) y baja en reescrituras humanizadas (29,7 %). Es una versión de vista previa temprana ("early preview") orientada a pruebas internas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning de Qwen3.5-4B-Base) con cabeza de clasificación |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 (4,48 GB) y F16 (8,42 GB); pesos nativos en safetensors/PyTorch |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF, PyTorch nativo |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base, un transformer de 4.205.751.296 parámetros, al que se le añade una cabeza de clasificación para la tarea de detección de texto. No se especifica en la información disponible si la arquitectura interna del base es densa o MoE, ni detalles sobre atención lineal u otras innovaciones del backbone; lo único confirmado es que el modelo resultante se usa como clasificador de tres clases (Human, AI, AI-assisted) con umbrales de corte ajustados.

El entrenamiento se realizó en noviembre de 2026 mediante fine-tuning sobre escritura humana y borradores sintéticos generados con modelos de lenguaje contemporáneos. Para parte de los pares de entrenamiento se pidió a un modelo que escribiera un pasaje nuevo imitando el tema, formato y longitud aproximada de un ejemplo humano. Los datos humanos incluyeron pasajes de FineWeb, el dataset de web en inglés de Hugging Face construido a partir de Common Crawl, bajo licencia Open Data Commons Attribution 1.0. No se especifica el número total de tokens de entrenamiento ni si se emplearon RLHF o DPO; la información disponible no detalla esas fases.

## Capacidades

- Clasificación de texto en tres clases: Human, AI y AI-assisted.
- Detección de borradores generados por IA a partir de un prompt básico.
- Detección parcial de reescrituras humanizadas y parafraseadas (tasas más bajas).
- Salida con etiqueta, recuento de palabras y, para pasajes elegibles, margen de decisión y umbral de corte.
- Ejecución en CPU mediante build GGUF Q8_0 con runner incluido.
- Inferencia nativa en PyTorch con código CUDA disponible.
- Compatible con endpoints (tag endpoints_compatible).
- Capacidad conversacional declarada en los tags, aunque la tarea principal es clasificación.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Moderación de contenido en plataformas editoriales: el modelo puede clasificar pasajes enviados por usuarios y marcar posibles borradores generados por IA antes de revisión humana, con la ventaja de que en su benchmark interno no marcó ningún texto humano (0 de 158), lo que reduce fricción con autores legítimos.
- Filtrado de contenido en datasets de entrenamiento: integrado en pipelines de curación de datos, puede etiquetar pasajes de web (como los de FineWeb) para separar presumiblemente humanos de sintéticos, usando el umbral de corte para ajustar la agresividad del filtro.
- Verificación editorial en medios y blogs: como paso previo a publicación, el detector señala borradores de IA o asistidos por IA, permitiendo al editor decidir si requiere revisión adicional; su bajo falso positivo en escritura humana lo hace adecuado como primera barrera.
- Detección en foros y comunidades: clasificación de publicaciones para identificar respuestas generadas automáticamente, con salida JSON que facilita la integración en sistemas de moderación existentes.
- Investigación sobre detección de texto sintético: el modelo y sus benchmarks publicados (FineWeb Human Benchmark 18K, Epoch AI, DetectRL) sirven como línea base reproducible para estudiar falsos positivos y robustez frente a reescrituras.
- Análisis de respuestas de asistentes: dado que detectó el 100 % de las respuestas de siete modelos de 2026 en su prueba interna (2.900 de 2.900), puede emplearse para auditar salidas de chatbots o sistemas de QA en inglés.
- Despliegue en entornos sin GPU: la build GGUF Q8_0 de 4,48 GB permite ejecutar la detección en CPU con Python 3.10 o superior, útil para integraciones ligeras o servidores sin acelerador.

## Benchmarks y rendimiento

Resultados publicados por el autor (los veredictos AI y AI-assisted cuentan como detección; en escritura humana, una marca es falso positivo):

| Conjunto de evaluación | Marcados / total | Tasa |
|---|---:|---:|
| Benchmark interno · pasajes humanos | 0 / 158 | 0,0 % |
| Benchmark interno · borradores de IA sin procesar | 110 / 149 | 73,8 % |
| Benchmark interno · borradores de IA parafraseados | 5 / 10 | 50,0 % |
| Benchmark interno · reescrituras humanizadas | 22 / 74 | 29,7 % |
| Muestra web reservada anterior · presuntamente humano | 24 / 18.000 | 0,13 % |
| FineWeb Human Benchmark 18K v1.0.0 · presuntamente humano | 14 / 18.000 | 0,078 % |
| Respuestas de siete modelos de 2026 | 2.900 / 2.900 | 100 % |

Benchmark Epoch AI (checkpoint nativo PyTorch con umbrales de serie, 1.089 pasajes en inglés):

| Tipo de pasaje | Resultado | Tasa |
|---|---:|---:|
| Escritura humana | 0 de 495 marcados falsamente | 0,0 % |
| Escritura de IA con prompt básico | 297 de 297 detectados | 100,0 % |
| Escritura de IA imitando a un autor | 292 de 297 detectados | 98,3 % |

Benchmark DetectRL (checkpoint nativo, 34 ficheros de test, 38.038 pasajes; AUROC por panel):

| Panel | AUROC (%) | Humanos marcados falsamente | Pasajes de IA detectados |
|---|---:|---:|---:|
| Multi-domain | 99,94 | 3 / 4.000 | 3.730 / 3.978 |
| Multi-LLM | 99,90 | 3 / 4.000 | 3.761 / 3.986 |
| Multi-attack | 99,55 | 95 / 4.032 | 3.735 / 4.001 |
| Human writing | 95,57 | 709 / 4.025 | 3.889 / 3.974 |
| Varying length | 98,13 | 16 / 7.009 | 6.474 / 6.984 |

En el panel de escritura humana de DetectRL, 558 de los 709 falsos positivos provinieron del fichero de paráfrasis y 150 del fichero de escritura mixta. Los pasajes de menos de 50 palabras solo contribuyen al AUROC.

## Requisitos de hardware

- VRAM estimada para inferencia: la build GGUF Q8_0 ocupa 4,48 GB y la F16 8,42 GB; la F16 requiere al menos ~8,5 GB de memoria si se carga completa.
- GPU recomendadas: no se especifican modelos concretos; se documenta código CUDA para el checkpoint nativo, por lo que cabría esperar compatibilidad con GPUs NVIDIA, aunque la información disponible no detalla cuáles.
- Cabe en GPU de consumo: la build Q8_0 (4,48 GB) es apta para GPUs consumer con 6-8 GB de VRAM; la F16 requiere GPUs con 8-12 GB o más. La ejecución en CPU es la vía recomendada por el autor.
- Opciones de despliegue: runner propio incluido (build.sh + detect.py con Python 3.10+, numpy y tokenizers), GGUF para CPU, y checkpoint nativo PyTorch con código CUDA. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor solo indica que la build F16 devolvió el mismo veredicto que la Q8_0 en los 391 pasajes del benchmark interno.

## Comparativa con modelos similares

La información proporcionada no incluye comparaciones con otros detectores de texto. Como referencia de categoría, se puede situar frente a clasificadores genéricos de texto y detectores comerciales, pero no se dispone de datos de parámetros, contexto ni rendimiento de alternativas concretas en la información disponible.

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vibeflowai/ai-slop | 4.205.751.296 | no disponible | Detección de texto IA (3 clases, inglés) | apache-2.0 | Hugging Face (safetensors + GGUF) |
| Alternativas de la misma categoría | no disponible | no disponible | Detección de texto IA | no disponible | no disponible |

## Limitaciones y advertencias

- Es una versión de vista previa temprana ("early preview") construida para pruebas internas; el propio autor advierte que puede marcar escritura humana y dejar pasar borradores generados por IA.
- La detección de reescrituras humanizadas es baja: solo marcó 22 de 74 (29,7 %) en el benchmark interno, por lo que un texto de IA reescrito puede pasar desapercibido.
- En el panel de escritura humana de DetectRL se marcaron falsamente 709 de 4.025 pasajes (17,6 %), concentrados en paráfrasis y escritura mixta; el rendimiento depende fuertemente del tipo de texto.
- El modelo solo soporta inglés; no se documenta rendimiento en otros idiomas.
- No se ha verificado el solapamiento entre los pasajes de evaluación y el corpus de entrenamiento o el preentrenamiento del modelo base, lo que puede inflar los resultados publicados.
- El margen de decisión es una puntuación, no una probabilidad; no debe interpretarse como confianza calibrada.
- No se especifica la longitud de contexto soportada; los pasajes de menos de 50 palabras solo contribuyen al AUROC en DetectRL, lo que sugiere limitaciones en textos muy cortos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B-Base puede tener sus propias condiciones que conviene revisar.
- El uso como prueba definitiva de autoría presenta riesgo ético y legal; debe emplearse como señal orientativa y no como veredicto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vibeflowai/ai-slop
- Carpeta PyTorch del repositorio: https://huggingface.co/vibeflowai/ai-slop/tree/main/pytorch
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Licencia Open Data Commons Attribution 1.0: https://opendatacommons.org/licenses/by/1-0/
- Benchmark FineWeb Human Benchmark 18K: https://huggingface.co/datasets/vibeflowai/fineweb-human-benchmark-18k/tree/517fc64fb9327ef141a8706e6cf6bb19a363a917
- Benchmark y protocolo Epoch AI: https://github.com/jaeholee-brown/ai-text-detectors/tree/3f5ed200e212ef5ca957b6f5675d99ed29ff3c3c
- Modelo base Qwen3.5-4B-Base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
