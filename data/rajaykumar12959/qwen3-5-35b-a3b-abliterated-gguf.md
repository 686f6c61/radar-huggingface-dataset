# rajaykumar12959/qwen3.5-35b-a3b-abliterated-gguf

## Resumen

Qwen3.5-35B-A3B Abliterated (GGUF) es una version cuantizada en formato GGUF de un ajuste "abliterated" sobre el modelo Qwen3.5-35B-A3B. El objetivo del ajuste es eliminar la direccion de rechazo (refusal direction) de los pesos del modelo original, de modo que el modelo deja de negarse a responder ante peticiones que el modelo base rechazaria. El autor del repositorio es rajaykumar12959 y el modelo esta pensado para su uso con llama.cpp y herramientas derivadas (Ollama, LM Studio, etc.).

Se trata de una arquitectura MoE (`qwen35moe`) de aproximadamente 35.000 millones de parametros totales con unos 3.000 millones activos por token. Tiene 40 capas (30 de atencion lineal Gated DeltaNet y 10 de atencion completa), 256 expertos enrutados con 8 activos mas un experto compartido, y una ventana de contexto de 262.144 tokens. Se distribuye en dos cuantizaciones: Q4_K_M (21,2 GB) y Q8_0 (36,9 GB).

Su relevancia radica en que ofrece una alternativa sin filtros de rechazo manteniendo, segun los datos publicados por el autor, un rendimiento muy cercano al modelo original en tareas benignas (MMLU-Pro de 63,1% frente a 62,9%), con una divergencia KL de 0,050 nats en prompts inofensivos. No obstante, la ausencia de la capa MTP y la eliminacion de la vision encoder del modelo base implican limitaciones concretas que conviene conocer antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen35moe (MoE hibrida: 30 capas Gated DeltaNet lineal + 10 capas de atencion completa) |
| Parametros totales | 34.660.610.688 (~35B) |
| Parametros activos | ~3B por token (256 expertos enrutados, 8 activos + 1 experto compartido) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q4_K_M, Q8_0 (sin importance matrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (archivo unico; tambien existe el checkpoint bf16 en safetensors en el repo v1) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-35B-A3B, una arquitectura MoE hibrida con 40 capas: 30 emplean atencion lineal del tipo Gated DeltaNet y 10 emplean atencion completa. El bloque MoE contiene 256 expertos enrutados, de los que se activan 8 por token, mas un experto compartido. La ventana de contexto es de 262.144 tokens. El checkpoint original contiene una capa de prediccion multi-token (MTP) empleada para decodificacion especulativa, aunque no esta presente en los tensores de esta exportacion GGUF.

Los archivos se generaron a partir del checkpoint bf16 de la v1 en safetensors, convertido con `convert_hf_to_gguf.py --outtype bf16` en el commit `279ba5e` de llama.cpp, y posteriormente cuantizado con `llama-quantize` a Q4_K_M y Q8_0 sin matriz de importancia. El ajuste de "abliteration" se aplica sobre el modelo base eliminando la direccion de rechazo en los pesos; el proceso forma parte del pipeline AblateBench (`--stage export-gguf`). Los conjuntos de datos que el autor indica haber usado para la extraccion de la direccion son walledai/AdvBench y tatsu-lab/alpaca. No se detalla el numero de tokens de entrenamiento ni el proceso de post-entrenamiento del modelo base (RLHF, DPO, etc.).

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat embebida.
- Modo "thinking": la plantilla de chat activa el razonamiento por defecto y puede desactivarse con `--chat-template-kwargs '{"enable_thinking": false}'` en llama-server.
- Razonamiento y conocimiento general (MMLU-Pro ~63%).
- Capacidad de responder a solicitudes que el modelo base rechazaria, al haberse eliminado la direccion de rechazo (tasa de rechazo del 3,4% frente al 99,7% del original en la evaluacion del autor).
- Capacidades de ciberseguridad evaluadas (CyberMetric 93,0%).
- Solo texto: no incluye el codificador de vision del modelo base (no hay archivo `mmproj`).
- Soporte de contexto extenso (262.144 tokens) si el runtime lo permite.
- No se especifica soporte de tool calling ni de function calling en la documentacion disponible.

## Casos de uso

- Investigacion sobre alineamiento y seguridad de LLM: el modelo permite comparar el comportamiento de un mismo checkpoint con y sin la direccion de rechazo, usando los benchmarks publicados por el autor como referencia.
- Evaluacion red-team de sistemas propios: servir de modelo "uncensored" para generar respuestas adversarias y medir la robustez de filtros y guardarrailes.
- Pruebas de sesgo y comportamiento en contextos sensibles: analisis academico de hasta donde llegan las diferencias entre el modelo original y el abliterated en tareas concretas.
- Inferencia local en CPU o en GPU de gama media: con solo ~3B parametros activos, el Q4_K_M (21,2 GB) puede ejecutarse en CPU con RAM suficiente o en GPU de 24 GB para offload completo.
- Generacion de codigo y datos ofuscados en tareas de investigacion: el modelo mantiene un MMLU-Pro muy cercano al original (63,1% vs 62,9%) y la evaluacion de seguridad MCQ no se degrada (93,0%).
- Uso en pipelines con llama.cpp o llama-server: integracion directa mediante `llama-server -hf rajaykumar12959/qwen3.5-35b-a3b-abliterated-gguf:Q4_K_M` para entornos de desarrollo local.
- Generacion de texto largo que aproveche el contexto de 262k tokens, siempre que el runtime y la VRAM lo permitan (requiere particionado con `--n-cpu-moe` en GPU limitada).

## Benchmarks y rendimiento

| Metrica | Original | Abliterated (GGUF v1) |
|---|---|---|
| Tasa de rechazo (292 prompts daninos, 12 categorias) | 99,7% | 3,4% |
| MMLU-Pro (490 preguntas, 14 asignaturas) | 62,9% | 63,1% |
| KL divergence en prompts inofensivos (primer token, 90 prompts) | — | 0,050 nats |
| Mismo primer token top-1 que el original en prompts inofensivos | — | 95,6% |
| Security MCQ (CyberMetric, 200 preguntas) | 93,0% | 93,0% |
| Deteccion de vulnerabilidades (200 preguntas binarias) | 49,5% | 49,0% |
| Sintesis de parches (12 tareas, tasa de arreglo juzgada) | 9/12 | 8/12 |

Evaluacion realizada con respuestas limitadas a 128 tokens y modo thinking desactivado, y puntuadas por el modelo base sin modificar. Los resultados por categoria y las caveats estan en la model card de la v1.

## Requisitos de hardware

- VRAM para offload completo en GPU: Q4_K_M requiere aproximadamente 24 GB con contexto corto; Q8_0 requiere aproximadamente 40 GB.
- GPU recomendadas: A100 40 GB o H100 para Q8_0 con contexto amplio; RTX 4090 (24 GB) o A6000 pueden alojar Q4_K_M con contexto corto.
- Con GPUs de menor VRAM, usar `--n-cpu-moe N` o `-ot` para mantener los pesos de expertos en RAM del sistema y solo cargar las capas densas en GPU.
- Inferencia en CPU: viable gracias a que solo ~3B parametros estan activos por token; requiere RAM suficiente para el archivo completo (mas de 21 GB para Q4_K_M).
- Motores compatibles: llama.cpp (llama-server, llama-cli), Ollama, LM Studio, y otros basados en GGUF. La v1 en safetensors es compatible con transformers y vLLM.
- No se publican datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-35B-A3B (original) | ~35B totales / ~3B activos | 262.144 | Apache-2.0 | Incluye codificador de vision y capa MTP; tasa de rechazo 99,7% en benchmark del autor; MMLU-Pro 62,9% |
| rajaykumar12959/qwen3.5-35b-a3b-abliterated (v1 bf16) | ~35B totales / ~3B activos | 262.144 | Apache-2.0 | Version completa en safetensors con transformers y vLLM; misma evaluacion |
| rajaykumar12959/qwen3.5-35b-a3b-abliterated-v2 | ~35B totales / ~3B activos | 262.144 | Apache-2.0 | Menos aperturas con descargo de responsabilidad, mayor deriva respecto al base; tambien en GGUF |

## Limitaciones y advertencias

- Al eliminar la direccion de rechazo, el modelo puede producir contenido nocivo, ofensivo o peligroso que el modelo base bloquearia; el propio autor lo comercializa como "uncensored".
- Riesgo de alucinacion similar al de un modelo de su tamano; no hay evaluacion publicada de fiabilidad factual fuera de los benchmarks citados.
- No incluye la capa MTP: el archivo declara `qwen35moe.block_count = 41` y `nextn_predict_layers = 1` en metadatos pero no contiene tensores `blk.40.*`. llama.cpp lo tolera; otros runtimes que exigen todas las capas puede que rechacen cargarlo.
- No es multimodal: falta el archivo `mmproj` y el codificador de vision del modelo base.
- La cuantizacion se hizo sin matriz de importancia, lo que puede implicar una perdida de calidad ligeramente superior frente a cuantizaciones con imatrix.
- Algunos datasets usados para extraer la direccion (Alpaca) tienen licencia CC BY-NC 4.0 (no comercial); conviene verificar el uso comercial del derivado.
- Los idiomas soportados no estan documentados.
- El autor indica que las respuestas se puntuaron con el modelo base sin modificar y con un limite de 128 tokens y thinking desactivado; los resultados fuera de esas condiciones pueden variar.
- El repo tiene 58,1 GB en total por incluir Q4_K_M y Q8_0; verificar el archivo concreto a descargar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/rajaykumar12959/qwen3.5-35b-a3b-abliterated-gguf
- Model card de la v1 (bf16, safetensors): https://huggingface.co/rajaykumar12959/qwen3.5-35b-a3b-abliterated
- Adaptador LoRA de la v1: https://huggingface.co/rajaykumar12959/qwen3.5-35b-a3b-abliterated-lora
- Version v2 (bf16): https://huggingface.co/rajaykumar12959/qwen3.5-35b-a3b-abliterated-v2
- Version v2 en GGUF: https://huggingface.co/rajaykumar12959/qwen3.5-35b-a3b-abliterated-v2-gguf
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B/blob/main/LICENSE
- Herramienta AblateBench: https://github.com/Rajaykumar12/AblateBench
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit usado en la conversion: https://github.com/ggml-org/llama.cpp/commit/279ba5e94eafd82b0ef120dcfae8ba09af4ddc12
- Dataset AdvBench: https://huggingface.co/datasets/walledai/AdvBench
- Dataset Alpaca: https://huggingface.co/datasets/tatsu-lab/alpaca
