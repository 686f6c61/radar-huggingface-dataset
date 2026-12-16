# yqtang/gemma-4-31b-extractor-sft450-mlx

## Resumen

SFT450 es un adaptador LoRA de extracción de información sobre el modelo base Gemma 4 31B IT, publicado por el usuario yqtang en formato MLX para Apple Silicon. El adaptador se entrenó mediante fine-tuning supervisado (SFT) a partir de un adaptador previo denominado ContractNLI124, añadiendo pasajes, peticiones, respuestas correctas y citas textuales del dataset `yqtang/document-extraction-84`. Su tarea concreta es convertir un pasaje de texto y una instrucción de extracción en un array JSON de afirmaciones autocontenidas, cada una acompañada de una cita literal contigua del texto fuente.

El adaptador cuenta con 1.998.848 parámetros entrenables (unos 8 MB en disco) y actúa sobre las proyecciones query y output de las ocho últimas capas de atención, con rango 8, escala 16 y dropout 0. No es un modelo autónomo: requiere cargar el base compartido de 3 bits (`yqtang/gemma-4-31b-it-text-3bit-mlx`, unos 13,46 GB) junto con el adaptador mediante MLX-LM en un Mac con chip de Apple Silicon. Su relevancia radica en que demuestra un flujo de trabajo de extracción documental estructurada y verificable (con citas textuales obligatorias) ejecutable en hardware de consumo con memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Gemma 4 31B IT (proyecciones query y output de las 8 últimas capas de atención; rank 8, escala 16, dropout 0) |
| Parametros totales | 1.998.848 parámetros entrenables en el adaptador (7.999.349 bytes en disco); el base subyacente es Gemma 4 31B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base compartido en 3 bits (MLX); el adaptador se distribuye en safetensors |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (`adapters.safetensors` + `adapter_config.json`); el base en formato MLX de 3 bits |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 aplicado sobre las proyecciones query y output de las ocho últimas capas de atención del modelo base Gemma 4 31B IT. El entrenamiento consistió en un SFT continuado desde el adaptador ContractNLI124, incorporando pasajes, peticiones, respuestas correctas y citas textuales de origen procedentes del dataset `yqtang/document-extraction-84` (84 ejemplos públicos de extracción). El objetivo de entrenamiento es que el modelo genere un array JSON donde cada objeto contiene un campo `text` con una afirmación autocontenida y un campo `source_quote` con una cita literal contigua que respalde toda la afirmación, preservando condiciones, participantes y grado de certeza del texto fuente, y devolviendo `[]` cuando no hay evidencia para la afirmación solicitada.

No se dispone de información sobre el número total de tokens de entrenamiento, la composición completa del dataset ni el uso de técnicas de alineación como RLHF o DPO. La innovación técnica destacable es el formato de salida con cita verificable: obliga al modelo a anclar cada afirmación extraída en un fragmento literal del pasaje, lo que facilita la validación automática contra el texto fuente y reduce el riesgo de afirmaciones no respaldadas.

## Capacidades

- Extracción de información estructurada: dado un pasaje (`source`) y una instrucción (`request`), devuelve un array JSON de afirmaciones con cita textual literal.
- Verificación de evidencia: devuelve `[]` cuando el pasaje no contiene evidencia para la afirmación solicitada, lo que permite distinguir entre ausencia de evidencia y extracción positiva.
- Preservación de matices: mantiene condiciones, participantes y grado de certeza del texto original en las afirmaciones extraídas.
- Generación de texto en inglés (idioma declarado: `en`).
- Ejecución en Apple Silicon mediante MLX-LM, con carga de adaptador sobre base cuantizado en 3 bits.
- No se declara soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Extracción de cláusulas contractuales: el modelo recibe un pasaje de contrato y una petición como "extrae obligaciones de pago" y devuelve afirmaciones con la cita literal que las respalda, lo que permite revisión humana y auditoría automática de cada extracción.
- Procesamiento de documentos financieros (por ejemplo, formularios 13F o listados de desembolsos): se le pasa el texto OCR de una tabla o sección y una instrucción de extracción de campos, y el modelo devuelve JSON con citas que permiten validar los valores contra el documento original.
- Verificación de ausencia de requisitos: ante una petición de extraer una obligación que no aparece en el pasaje (por ejemplo, "debe reintentar" cuando el texto solo dice "puede reintentar"), el modelo devuelve `[]`, útil en flujos de cumplimiento donde la ausencia de evidencia es tan importante como su presencia.
- Construcción de pipelines de extracción documental con OCR previo: el modelo está pensado para recibir texto ya extraído (por ejemplo, con Apple Vision OCR) y producir JSON estructurado, integrándose como paso intermedio entre el OCR y una base de datos o un validador de esquema.
- Evaluación de calidad de extracción: al exigir `source_quote` literal, el resultado puede verificarse automáticamente comprobando que la cita aparece en el pasaje, lo que facilita métricas de fidelidad en producción sin revisión manual exhaustiva.
- Prototipado local en Mac: con 12,52 GiB de memoria MLX activa tras la carga y 16,60 GiB de pico en una ejecución inicial de seis documentos sobre un M5 Max de 128 GiB, el modelo permite probar flujos de extracción documental en hardware de consumo sin depender de API externas.
- Extracción de datos de informes energéticos y listados públicos: el adaptador se evaluó sobre documentos de este tipo en ExtractBench, por lo que es adecuado para tareas de extracción de campos en documentos administrativos y regulatorios en inglés.

## Benchmarks y rendimiento

La model card menciona una evaluación sobre seis documentos de ExtractBench (una orden de compra, una tarifa de vehículos, un calendario de subvenciones, un formulario SEC 13F, un informe energético y una lista pública de desembolsos), puntuada con el verificador oficial sobre valores de campos de esquema, con igual peso por documento y comparando contra la columna LlamaExtract Agentic con predicciones publicadas por el proveedor. Sin embargo, en la información proporcionada no se incluyen los valores numéricos de esa tabla comparativa.

No se han publicado resultados numéricos de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 12,52 GiB de memoria MLX activa inmediatamente tras la carga del base de 3 bits con un adaptador, y 16,60 GiB de pico en la ejecución inicial de seis documentos sobre un Apple M5 Max con 128 GiB de memoria unificada. El consumo depende de la longitud de entrada y salida.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (probado en M5 Max de 128 GiB). Un Mac de 18 GB no ha sido probado según la model card.
- Compatibilidad con GPU de consumo: el formato es MLX, por lo que está orientado a Apple Silicon; no se indica soporte para GPU NVIDIA.
- Opciones de despliegue: MLX-LM (versiones indicadas: `mlx==0.31.2`, `mlx-lm==0.31.3`, `transformers==5.9.0`, `huggingface-hub==1.16.4`, Python 3.11). Ollama no puede ejecutar estos archivos directamente con `ollama run`, ya que su integración con Hugging Face espera un modelo GGUF.
- Descarga inicial: aproximadamente 13,47 GB de archivos de modelo (13,46 GB de base compartido y 8 MB de adaptador).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SFT450 (este adaptador) | LoRA de extracción sobre Gemma 4 31B IT, formato MLX | 1.998.848 entrenables (base 31B) | No disponible | Apache 2.0 | Hugging Face, requiere base compartido de 3 bits |
| ContractNLI124 | LoRA de extracción previo sobre el mismo base Gemma 4 31B IT, formato MLX | No disponible | No disponible | No disponible | Hugging Face (`yqtang/gemma-4-31b-extractor-contractnli124-mlx`) |
| LlamaExtract Agentic | Pipeline de extracción documental del proveedor LlamaIndex | No disponible | No disponible | No disponible | Predicciones publicadas en ExtractBench-results |

No se dispone de datos suficientes para comparar rendimiento numérico entre estas alternativas.

## Limitaciones y advertencias

- Solo soporta inglés (`language: en`); no se declara soporte multilingüe.
- Requiere texto ya extraído: las páginas escaneadas necesitan OCR previo antes de la extracción de texto.
- Dependencia del base: el adaptador no funciona de forma autónoma; necesita el base `yqtang/gemma-4-31b-it-text-3bit-mlx` en formato MLX de 3 bits y MLX-LM en Apple Silicon.
- No es ejecutable directamente con Ollama (`ollama run`), que espera GGUF.
- La cuantización de 3 bits del base puede afectar a la fidelidad de la extracción en comparación con el modelo en BF16; la model card indica que el dataset y la fuente BF16 son descargas separadas.
- Riesgo de alucinación en las citas: aunque el formato exige `source_quote` literal, no se documenta una tasa de error ni un mecanismo de verificación integrado en el adaptador; se recomienda validar que la cita aparece realmente en el pasaje.
- Memoria: un Mac de 18 GB no ha sido probado; el pico medido fue de 16,60 GiB en un M5 Max de 128 GiB, por lo que equipos con menos memoria unificada pueden no ser viables.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo se indica como 0.0 GB, lo que sugiere que los archivos del adaptador pueden no estar reflejados en esa métrica o que el repositorio es muy reciente.
- Licencia Apache 2.0 declarada en el adaptador; no se detallan restricciones adicionales del modelo base Gemma 4 más allá de lo indicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yqtang/gemma-4-31b-extractor-sft450-mlx
- Base compartido de 3 bits: https://huggingface.co/yqtang/gemma-4-31b-it-text-3bit-mlx
- Adaptador de referencia ContractNLI124: https://huggingface.co/yqtang/gemma-4-31b-extractor-contractnli124-mlx
- Dataset de 84 ejemplos públicos de extracción: https://huggingface.co/datasets/yqtang/document-extraction-84
- Integración de Ollama con Hugging Face: https://huggingface.co/docs/hub/ollama
- Benchmark ExtractBench y verificador: https://huggingface.co/datasets/llamaindex/ExtractBench/tree/f9b910906cd7e73cc9eb5379a8d5d935c67b92c4
- Predicciones publicadas de LlamaExtract Agentic: https://huggingface.co/datasets/llamaindex/ExtractBench-results/tree/9ca2c6ac9aff8b6c8bd359846d0090bfb739c050/results/llamaextract_agentic
