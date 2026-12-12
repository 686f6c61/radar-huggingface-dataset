# QUASAR-QAT/Qwen3.5-4B-QUASAR-Q4_0-GGUF

## Resumen

Qwen3.5-4B-QUASAR-Q4_0-GGUF es una cuantizacion GGUF de 4 bits del modelo multimodal Qwen/Qwen3.5-4B, publicada por QUASAR-QAT. No es una cuantizacion post-entrenamiento (PTQ) al uso: las 200 proyecciones del decodificador se han entrenado directamente sobre la retícula Q4_0 mediante quantizacion-aware training (QAT) con auto-destilacion desde el modelo BF16 congelado. El resultado se empaqueta en GGUF sin un segundo redondeo, de modo que los codigos INT4 y las escalas almacenadas son exactamente los que se optimizaron durante el entrenamiento.

El modelo base es un transformer de 4.205.751.296 parametros (aproximadamente 4,2 mil millones) con capacidades de vision-lenguaje, razonamiento con etiquetas think, contexto largo y decodificacion especulativa mediante un bloque MTP (multi-token prediction) opcional. La cuantizacion ocupa 2,70 GB en su variante por defecto, lo que la hace ejecutable en GPU de consumo y en equipos Apple Silicon con llama.cpp, Ollama o LM Studio.

Su relevancia practica es que cierra buena parte de la brecha entre un Q4_0 y el original en BF16: obtiene un KL medio de 0,235 frente a 0,319 de un Q4_K_M del original, con un 91,3 % de acuerdo top-1. Para quien despliega modelos de 4B en local, esto supone una alternativa mas fiel que las cuantizaciones Q4_0 convencionales al mismo coste de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (vision-lenguaje) con bloque MTP opcional para decodificacion especulativa; detalles internos de Qwen3.5 no disponibles en la informacion proporcionada |
| Parametros totales | 4.205.751.296 (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base se etiqueta como long-context, sin cifra concreta) |
| Tipos de cuantizacion | Q4_0 (proyecciones del decodificador), Q8_0 (embeddings en el archivo por defecto), F16 (embeddings en variante, proyector de vision, normas, kernels conv1d y vectores de compuerta delta-net) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 9,6 GB con cuatro archivos |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B es un transformer decoder-only con capacidad multimodal image-text-to-text, proyector de vision y soporte de razonamiento explicito mediante etiquetas think. Incluye un bloque MTP (multi-token prediction) que permite decodificacion especulativa en compilaciones de llama.cpp que lo soporten. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo original.

La innovacion de esta publicacion esta en la cuantizacion. QUASAR entrena las 200 proyecciones del decodificador directamente sobre la retícula Q4_0 mediante auto-destilacion desde el modelo BF16 congelado, en lugar de redondear pesos ya entrenados. El entrenamiento reduce el KL respecto al profesor de 0,0383 (redondeo Q4_0 simple) a 0,0142. Los codigos INT4 entrenados se empaquetan en el GGUF sin pasar por `llama-quantize`, y los bloques se verificaron byte a byte contra la exportacion del entrenamiento. Los embeddings se mantienen en Q8_0 en el archivo por defecto, y normas, kernels conv1d y vectores de compuerta delta-net permanecen en F16.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento explicito con etiquetas think (modo thinking).
- Comprension de imagenes y texto combinados (pipeline image-text-to-text) mediante el proyector de vision `mmproj-Qwen3.5-4B-F16.gguf`.
- Contexto largo, segun la etiqueta long-context del modelo base.
- Decodificacion especulativa mediante el bloque MTP opcional en compilaciones de llama.cpp compatibles.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.

## Casos de uso

- Inferencia local en portatil: con 2,70 GB en Q4_0, el modelo cabe en GPU integradas y equipos Apple Silicon, permitiendo asistentes conversacionales sin conexion mediante Ollama o LM Studio.
- Descripcion y analisis de imagenes en local: cargando el proyector de vision junto al modelo en `llama-server`, se pueden construir flujos de etiquetado de imagenes, extraccion de texto de capturas o moderacion visual sin enviar datos a la nube.
- Razonamiento con traza visible: el modo thinking permite generar justificaciones paso a paso utiles en entornos educativos o de auditoria de decisiones.
- Prototipado de pipelines multimodales: el formato GGUF y la compatibilidad con llama.cpp facilitan integrar el modelo en scripts y servicios HTTP (`llama-server`) para pruebas de concepto antes de escalar a variantes NVFP4 con vLLM.
- Despliegue en entornos con memoria limitada: las variantes de 2,70 GB a 3,30 GB permiten elegir entre embeddings Q8_0 o F16 segun el presupuesto de VRAM y la fidelidad requerida.
- Generacion asistida con decodificacion especulativa: usando el archivo MTP en compilaciones compatibles se reduce la latencia por token en tareas de generacion larga.
- Sustitucion de cuantizaciones Q4_0 convencionales: al tener menor KL frente al BF16, es un reemplazo directo en despliegues existentes que ya usan llama.cpp con Q4_0.

## Benchmarks y rendimiento

Evaluacion con `llama-perplexity --kl-divergence` frente al original BF16 (GGUF F16) sobre 774 prompts reservados renderizados con la plantilla de chat, en fragmentos de 4096 tokens:

| GGUF | Tamano | KL medio (menor mejor) | KL mediana | Top-1 (mayor mejor) |
|---|---:|---:|---:|---:|
| QUASAR Q4_0 | 2,70 GB | 0,235 | 0,0053 | 91,3 % |
| bartowski Q4_0 | 2,78 GB | 0,284 | 0,0075 | 90,4 % |
| Unsloth Q4_0 | 2,58 GB | 0,300 | 0,0077 | 90,2 % |
| YoozLabs QAT Q4_0 | 2,54 GB | 0,363 | 0,0147 | 88,4 % |
| Q4_K_M del original BF16 | 2,78 GB | 0,319 | 0,0072 | 90,3 % |
| Redondeo Q4_0 simple | 2,61 GB | 0,372 | 0,0108 | 89,0 % |

QUASAR presenta el KL mas bajo y el mayor acuerdo top-1 entre los archivos Q4_0 evaluados, tanto PTQ como QAT, y supera al Q4_K_M de mayor tamano usando un 3 % menos de bytes. No se han publicado resultados en benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3 GB para el archivo por defecto (2,70 GB de pesos mas overhead de contexto y cache KV); unos 3,3 GB con la variante F16 de embeddings; 0,67 GB adicionales si se carga el proyector de vision.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sobradamente. El modelo esta pensado para hardware modesto.
- GPU de consumo: si, cabe en practicamente todas las GPU de consumo actuales y en Apple Silicon con memoria unificada.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (`ollama run hf.co/QUASAR-QAT/Qwen3.5-4B-QUASAR-Q4_0-GGUF:Q4_0`), LM Studio (buscar `QUASAR-QAT Qwen3.5-4B`). Para entrada de imagen, cargar `mmproj-Qwen3.5-4B-F16.gguf` con `--mmproj`.
- Latencia y throughput: no disponibles en la informacion proporcionada. El bloque MTP permite decodificacion especulativa en compilaciones compatibles, lo que reduce la latencia por token, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KL medio vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QUASAR Q4_0 (este) | 4,2B | No disponible | 0,235 | Apache 2.0 | GGUF, llama.cpp/Ollama/LM Studio |
| bartowski Q4_0 | 4,2B | No disponible | 0,284 | Apache 2.0 | GGUF |
| Unsloth Q4_0 | 4,2B | No disponible | 0,300 | Apache 2.0 | GGUF |
| YoozLabs QAT Q4_0 | 4,2B | No disponible | 0,363 | No disponible | GGUF |

Todas las alternativas derivan del mismo modelo base Qwen3.5-4B, por lo que comparten parametros y capacidades; la diferencia esta en la fidelidad de la cuantizacion y el tamano del archivo. No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una cuantizacion de 4 bits, introduce perdida de fidelidad frente al BF16: el KL medio de 0,235 implica divergencias en la distribucion de probabilidad, con un 8,7 % de desacuerdo top-1.
- Las capacidades multimodales dependen de cargar el proyector de vision por separado; sin el, el modelo solo procesa texto.
- La decodificacion especulativa con MTP requiere compilaciones de llama.cpp que soporten la funcionalidad; en otras, el archivo MTP no aporta ventaja.
- No se documentan sesgos conocidos, tasas de alucinacion ni idiomas soportados en la informacion disponible; conviene evaluar el modelo base Qwen3.5-4B para esos aspectos.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base; consultar el archivo LICENSE del repositorio de Qwen.
- El rendimiento en tareas concretas (codigo, matematicas, agentes) no esta medido en la informacion disponible; los datos publicados solo cubren fidelidad de cuantizacion.
- Verificar la integridad de los archivos GGUF tras la descarga, dado que el empaquetado de codigos INT4 sin re-redondeo es sensible a corrupciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/QUASAR-QAT/Qwen3.5-4B-QUASAR-Q4_0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Pagina del proyecto: https://quasar-qat.github.io/
- Codigo: https://github.com/vincentcounathe/quasar-qat
- Paper QUASAR (arXiv:2608.13966): https://arxiv.org/abs/2608.13966
- Detalles de evaluacion: https://huggingface.co/QUASAR-QAT/Qwen3.5-4B-QUASAR-Q4_0-GGUF/blob/main/EVAL.md
- Coleccion QUASAR-QAT: https://huggingface.co/collections/QUASAR-QAT/quasar-qat-models-6aa3452a0caa78ce72bbbe0f
- Variante NVFP4 W4A16 para vLLM: https://huggingface.co/QUASAR-QAT/Qwen3.5-4B-QUASAR-NVFP4
- Variante NVFP4 W4A4 para Blackwell: https://huggingface.co/QUASAR-QAT/Qwen3.5-4B-QUASAR-NVFP4-W4A4
- Cuantizacion bartowski Q4_0: https://huggingface.co/bartowski/Qwen_Qwen3.5-4B-GGUF
- Cuantizacion Unsloth: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Cuantizacion YoozLabs QAT: https://huggingface.co/YoozLabs/Qwen3.5-4B-qat-GGUF
- Qwen4-35B-A3B GGUF (mismo autor): https://huggingface.co/QUASAR-QAT/Qwen4-35B-A3B-GGUF
- Inkling 2 Mini GGUF (mismo autor): https://huggingface.co/QUASAR-QAT/Inkling-2-Mini-GGUF
