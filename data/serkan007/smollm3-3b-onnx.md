# Serkan007/SmolLM3-3B-ONNX

## Resumen

SmolLM3-3B-ONNX es la conversión a formato ONNX del modelo SmolLM3-3B de Hugging Face, publicada por el usuario Serkan007 para su uso con transformers.js y ONNXRuntime. Se trata de un transformer decoder-only de 3.000 millones de parámetros diseñado para ofrecer razonamiento híbrido, contexto largo y soporte multilingüe en el rango de 3B-4B, con pesos completamente abiertos y detalles de entrenamiento públicos.

El modelo base fue preentrenado sobre 11,2 billones de tokens con un currículo por fases de datos web, código, matemáticas y razonamiento, seguido de un midtraining con 140.000 millones de tokens de razonamiento y un ajuste final mediante supervisión y Anchored Preference Optimization (APO). Esta versión ONNX está pensada para ejecución en navegador (WebGPU) y en entornos sin PyTorch, lo que la hace relevante para despliegues ligeros en cliente y aplicaciones web.

La ficha se centra en la variante ONNX publicada por Serkan007, que hereda las características del modelo base SmolLM3-3B de HuggingFaceTB. El repositorio ocupa 32,4 GB e incluye múltiples grafos y cuantizaciones; las descargas registradas en el momento de la consulta son 131.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA y NoPE (ratio 3:1) |
| Parametros totales | 3B (3.000 millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Entrenado en 64k; soporta hasta 128k mediante extrapolación YARN |
| Tipos de cuantizacion | ONNX con cuantizaciones q4, q4f16 y otras variantes del repo (32,4 GB totales) |
| Idiomas soportados | Inglés, francés, español, italiano, portugués, chino, árabe y ruso (tags del repo); la model card cita 6 idiomas nativos: inglés, francés, español, alemán, italiano y portugués |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos y ficheros .onnx_data) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only que emplea Grouped Query Attention (GQA) y NoPE (No Positional Embeddings) en una proporción 3:1, es decir, tres capas con atención de posición estándar por cada capa sin codificación posicional explícita. Esta combinación reduce el coste de atención y facilita la extrapolación de contexto mediante YARN hasta 128.000 tokens.

El preentrenamiento se realizó sobre 11,2 billones de tokens con un currículo por fases que combina datos web, código, matemáticas y razonamiento. La fase de post-entrenamiento incluyó un midtraining con 140.000 millones de tokens de razonamiento, seguido de supervised fine-tuning y alineación mediante Anchored Preference Optimization (APO). La model card destaca que el modelo es completamente abierto, incluyendo la mezcla de datos públicos y las configuraciones de entrenamiento.

La variante ONNX conserva la arquitectura del modelo base, pero exporta los grafos para ejecución con ONNXRuntime y transformers.js. El repositorio incluye ficheros separados de pesos (.onnx_data) y grafos cuantizados, lo que permite cargar el modelo en entornos JavaScript/WebGPU o en Python sin dependencias de PyTorch.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat.
- Razonamiento híbrido: modo de pensamiento extendido activable mediante las etiquetas think en el prompt de sistema (por ejemplo, `/think` y `/no_think`).
- Razonamiento matemático y resolución de problemas de competición (AIME, GSM-Plus).
- Programación competitiva y generación de código (LiveCodeBench v4).
- Razonamiento de nivel graduado (GPQA Diamond).
- Seguimiento de instrucciones (IFEval).
- Soporte multilingüe en inglés, francés, español, italiano, portugués, chino, árabe y ruso según los tags del repositorio; la model card cita seis idiomas nativos.
- Contexto largo de hasta 128.000 tokens con extrapolación YARN.
- Ejecución en navegador mediante transformers.js con WebGPU y en Python mediante ONNXRuntime.
- No se menciona soporte explícito de tool calling, function calling, visión ni audio en la información disponible.

## Casos de uso

- Asistentes conversacionales en navegador: el modelo puede ejecutarse íntegramente en el cliente con transformers.js y WebGPU, gestionando conversaciones multi-turno con contexto de hasta 128k tokens sin enviar datos a un servidor.
- Generación de código en herramientas web: su rendimiento en LiveCodeBench v4 (15,2 en modo sin pensamiento) y su formato ONNX permiten integrarlo en editores o IDE ligeros basados en navegador para autocompletado y explicación de código.
- Tutoría matemática interactiva: el modo de razonamiento híbrido permite activar cadenas de pensamiento para resolver ecuaciones y problemas de nivel escolar y de competición, con la opción de desactivarlas para respuestas rápidas.
- Atención al cliente multilingüe: con soporte para ocho idiomas en los tags del repo, puede gestionar consultas en español, francés, italiano, portugués, chino, árabe y ruso desde una única instancia cuantizada.
- Procesamiento de documentos largos: la ventana de 128k tokens con YARN permite resumir, extraer información y responder preguntas sobre contratos, informes o artículos extensos sin fragmentación agresiva.
- Despliegue en dispositivos con recursos limitados: las cuantizaciones q4 y q4f16 reducen el peso del modelo a unos pocos gigabytes, permitiendo inferencia local en portátiles con GPU consumer o incluso en entornos edge con ONNXRuntime.
- Evaluación y prototipado de agentes de razonamiento: el modo think permite comparar el comportamiento con y sin cadena de pensamiento en pipelines de investigación sin necesidad de infraestructura GPU dedicada.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden al modelo base SmolLM3-3B en modo sin pensamiento extendido (no extended thinking), evaluados con lighteval en zero-shot. No se han publicado resultados específicos de la variante ONNX.

| Categoría | Métrica | SmolLM3-3B | Qwen2.5-3B | Llama3.1-3B | Qwen3-1.7B | Qwen3-4B |
|---|---|---|---|---|---|---|
| Matemáticas de competición | AIME 2025 | 9,3 | 2,9 | 0,3 | 8,0 | 17,1 |
| Resolución de problemas | GSM-Plus | 72,8 | 74,1 | 59,2 | 68,3 | 82,1 |
| Programación competitiva | LiveCodeBench v4 | 15,2 | 10,5 | 3,4 | 15,0 | 24,9 |
| Razonamiento graduado | GPQA Diamond | 35,7 | 32,2 | 29,4 | 31,8 | 44,4 |
| Seguimiento de instrucciones | IFEval | 7 (dato truncado en la información disponible) | no disponible | no disponible | no disponible | no disponible |

Los datos de IFEval aparecen truncados en la información proporcionada ("7"), por lo que no se puede confirmar el valor completo. No se han publicado resultados de benchmarks específicos para la versión ONNX en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en fp16 requiere aproximadamente 6 GB; en cuantización q4f16 se reduce a unos 2-3 GB, y en q4 a unos 2 GB. El repositorio completo ocupa 32,4 GB por incluir múltiples variantes.
- GPU recomendadas: para fp16, GPU con 8 GB o más (RTX 3060 Ti, RTX 4060, A10); para cuantizaciones q4/q4f16, GPU consumer con 4-6 GB (RTX 3050, GTX 1660) o incluso iGPU con WebGPU.
- Cabe en GPU consumer: sí, en cuantizaciones q4 y q4f16 en tarjetas con 4 GB o más de VRAM.
- Opciones de despliegue: transformers.js con WebGPU (navegador), ONNXRuntime (Python/C++), y conversión adicional a GGUF para llama.cpp u Ollama si se requiere.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento destacado |
|---|---|---|---|---|---|
| SmolLM3-3B (ONNX) | 3B | 64k entrenado, 128k con YARN | Apache 2.0 | Hugging Face (ONNX, transformers.js) | AIME 2025: 9,3; GSM-Plus: 72,8; GPQA Diamond: 35,7 |
| Qwen2.5-3B | 3B | 32k (típico) | Apache 2.0 | Hugging Face | AIME 2025: 2,9; GSM-Plus: 74,1; GPQA Diamond: 32,2 |
| Llama3.1-3B | 3B | 128k | Llama 3.1 Community License | Hugging Face | AIME 2025: 0,3; GSM-Plus: 59,2; GPQA Diamond: 29,4 |
| Qwen3-1.7B | 1,7B | 32k (típico) | Apache 2.0 | Hugging Face | AIME 2025: 8,0; GSM-Plus: 68,3; GPQA Diamond: 31,8 |
| Qwen3-4B | 4B | 32k (típico) | Apache 2.0 | Hugging Face | AIME 2025: 17,1; GSM-Plus: 82,1; GPQA Diamond: 44,4 |

SmolLM3-3B destaca frente a Qwen2.5-3B y Llama3.1-3B en matemáticas de competición, programación competitiva y razonamiento graduado, aunque Qwen3-4B supera al modelo en todas las métricas reportadas. La ventaja diferencial de esta variante es la disponibilidad en ONNX para ejecución en navegador, que no está documentada para las alternativas en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan sesgos específicos en la información proporcionada; como modelo entrenado con datos web, es probable que herede sesgos de dichas fuentes.
- Riesgo de alucinación: no se cuantifica en la model card; el modo de razonamiento extendido puede mitigarlo parcialmente, pero no eliminarlo.
- Limitaciones de contexto: el contexto de 64k es el entrenado; el uso de 128k requiere extrapolación YARN y puede degradar la calidad en los extremos.
- Limitaciones de idioma: la model card cita seis idiomas nativos (inglés, francés, español, alemán, italiano y portugués), mientras que los tags del repositorio incluyen chino, árabe y ruso sin confirmación de calidad nativa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no hay restricciones adicionales documentadas.
- Caveats para producción: la variante ONNX está publicada por un usuario tercero (Serkan007) y no por Hugging Face; las descargas son bajas (131) y no hay validación comunitaria extensa. El repositorio de 32,4 GB incluye múltiples variantes, por lo que conviene descargar solo el grafo y los pesos necesarios. No se han publicado benchmarks específicos de la versión ONNX, por lo que el rendimiento puede diferir del modelo base en fp16.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Serkan007/SmolLM3-3B-ONNX
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Blog de SmolLM3: https://hf.co/blog/smollm3
- Repositorio de evaluación lighteval: https://github.com/huggingface/lighteval
- Documentación de transformers.js: https://huggingface.co/docs/transformers.js
