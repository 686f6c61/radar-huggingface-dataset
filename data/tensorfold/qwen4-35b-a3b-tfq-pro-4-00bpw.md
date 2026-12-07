# TensorFold/Qwen4-35B-A3B-TFQ-Pro-4.00bpw

## Resumen

Qwen4-35B-A3B-TFQ-Pro-4.00bpw es una cuantizacion del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por TensorFold mediante su formato propietario TFQ (TensorFold Quantization), en su variante TFP6 v6. Se trata de un checkpoint de tipo image-text-to-text con arquitectura MoE (Mixture of Experts) que combina capas de atencion lineal Gated DeltaNet con atencion completa GQA, e incluye torre de vision y un drafter MTP nativo para decodificacion especulativa. El objetivo del modelo es reducir drasticamente el peso del BF16 original (113,6 GB) hasta un footprint activo de unos 19,46 GB de VRAM de texto, permitiendo ejecutar un MoE de gran tamano en GPUs de consumo de 24 GB.

La relevancia actual de esta ficha reside en que demuestra la viabilidad de servir un modelo MoE de ~35B parametros (24,48B reales en safetensors) en hardware asequible como una RTX 3090 o RTX 4090, manteniendo una fidelidad de distribucion (KL) muy cercana al modelo base segun las metricas del autor. El checkpoint se publica bajo licencia Apache-2.0 y esta etiquetado para Apple Silicon y CUDA.

Es importante subrayar que los datos de rendimiento disponibles son metricas de divergencia KL frente al BF16 de referencia, no resultados de benchmarks de tareas (MMLU, HumanEval, etc.), y que el modelo base Qwen4-35B-A3B no aporta en la informacion proporcionada sus especificaciones oficiales completas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 40 capas decoder (30 Gated DeltaNet + 10 atencion completa GQA con indexadores dispersos), 4-stream Hyper-Connections, torre de vision, drafter MTP |
| Parametros totales | 24.485.178.003 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (indicado en el nombre del modelo base, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ TFP6 v6 (zero-LUT, int8 con signo nativo, FLAG_A8_HADAMARD) a 4,05 bpw; PLE en FP8 E4M3; no-MoE en Q8_g64 afín; routers, norms y GDN in_proj_a/b en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato TFQ propietario) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 256 expertos enrutados (top-8) mas un experto compartido con compuerta, distribuidos en 40 capas decoder: 30 de ellas usan Gated DeltaNet (atencion lineal) y 10 usan atencion completa GQA con indexadores dispersos. Incorpora ademas 4-stream Hyper-Connections, una tabla PLE (n-gram) en la capa 1, una torre de vision de 27 capas y un drafter MTP nativo. Esta combinacion busca eficiencia en contexto largo mediante atencion lineal en la mayoria de capas.

El checkpoint TFQ no reentrena el modelo, sino que cuantiza los pesos. La cuantizacion MoE usa "water-filled SwiGLU-Jacobian MCKP" a 4,05 bpw (16,57 GB), el PLE se mantiene en FP8 oficial de Qwen (20,48 GB, alojado en host RAM o NVMe) y los pesos no-MoE (dense, atencion, vocab) se cuantizan a Q8_g64 afín (2,89 GB). Los routers, norms y las proyecciones GDN in_proj_a/b permanecen en BF16. El autor reporta verificacion XXH64 de los 40 shards y un KL de 0,035108 en WikiText-2 64x4K (Top-1 92,53%), comparable al EXLR8 K4 publicado (0,034835) con 2,38 GB menos de VRAM.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno.
- Generacion de codigo (etiqueta "coding" en el repo).
- Capacidades multimodales image-text-to-text gracias a la torre de vision de 27 capas.
- Razonamiento multi-paso y uso como agente (soporte de tool calling no confirmado explicitamente en la informacion).
- Decodificacion especulativa mediante drafter MTP nativo.
- Capacidades multilingues: no disponibles en la informacion.
- Modo thinking: no confirmado en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local: el modelo puede ejecutarse en una RTX 4090 (19,46 GB de VRAM de texto) para autocompletado y generacion de codigo en entornos sin conexion, aprovechando la etiqueta "coding" y el soporte CUDA.
- Analisis de documentos con imagenes: al ser image-text-to-text, permite extraer informacion de capturas, diagramas o PDFs escaneados combinando la torre de vision con el decoder de texto.
- Prototipado de agentes en estacion de trabajo: el drafter MTP y el contexto gestionado por atencion lineal Gated DeltaNet facilitan iteraciones rapidas en pipelines de agentes sobre hardware de consumo.
- Despliegue en Apple Silicon: el checkpoint esta etiquetado para Apple Silicon y cabe en Macs de 48-64 GB, lo que permite inferencia local en portatiles de gama alta.
- Investigacion sobre cuantizacion: util como referencia para estudiar el impacto de TFQ TFP6 v6 frente a BF16 mediante las metricas KL publicadas.
- Servicio de chat multi-turno de bajo coste: al reducir el footprint a 19,46 GB, se puede servir en una unica GPU de 24 GB con cuantizacion agresiva para cargas de conversacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor unicamente publica metricas de divergencia KL frente al BF16 de referencia:

| Metrica | TFQ 4.05 | EXLR8 K4 (referencia) | TFQ 4.60 |
|---|---|---|---|
| VRAM texto GPU | 19,46 GB | 21,84 GB | 21,68 GB |
| Texto + PLE | 39,94 GB | 42,32 GB | 42,16 GB |
| WT2 64x4K KL (Top-1) | 0,035108 (92,53%) | 0,034835 (92,56%) | 0,028773 (93,18%) |
| WT2 64x4K Top-5 | 99,835% | 99,82% | 99,876% |
| WT2 16x2K KL (Top-1) | 0,043808 (91,76%) | 0,0430 (92,15%) | 0,037067 (92,43%) |
| 40x4K 5-dominios KL (Top-1) | 0,022252 (94,78%) | no disponible | 0,018488 (95,26%) |

## Requisitos de hardware

- VRAM de texto en GPU: 19,46 GB (16,57 GB MoE + 2,89 GB dense/atencion/vocab), mas routers, norms y GDN in_proj_a/b en BF16.
- Texto + PLE en host: 39,94 GB (el PLE de 20,48 GB se sirve desde RAM o NVMe sin ocupar VRAM).
- Repo completo: 42,22 GB (incluye 1,68 GB de drafter MTP y 0,60 GB de torre de vision).
- GPU recomendadas: RTX 3090 y RTX 4090 (24 GB) segun el autor; tambien Macs de 48-64 GB.
- Cabe en GPU de consumo de 24 GB; las variantes TFQ 3.00 y 2.50 caben en 16 GB y 12-16 GB respectivamente.
- Opciones de despliegue: el formato TFQ es propietario; el autor referencia el repositorio TensorFold y TFQ en GitHub. No se confirma soporte de vLLM, llama.cpp u Ollama en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM texto | Licencia | Formato |
|---|---|---|---|---|---|
| TFQ 4.05 (este) | 24,48B (safetensors) | no disponible | 19,46 GB | Apache-2.0 | TFQ safetensors |
| TFQ 4.60 | 24,48B | no disponible | 21,68 GB | Apache-2.0 | TFQ safetensors |
| EXLR8 K4 | no disponible | no disponible | 21,84 GB | no disponible | EXLR8 |
| Qwen4-35B-A3B BF16 (base) | ~35B (nominal) | no disponible | 113,6 GB | Apache-2.0 | safetensors BF16 |

## Limitaciones y advertencias

- El formato TFQ es propietario y requiere el runtime del autor; no hay confirmacion de compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Las metricas publicadas son KL frente al BF16, no evaluaciones de tareas; el rendimiento real en MMLU, HumanEval o GSM8K no esta verificado.
- El checkpoint tiene solo 140 descargas y 1 like, por lo que la validacion comunitaria es practicamente nula.
- El PLE requiere 20,48 GB adicionales en host RAM o NVMe; sin ese almacenamiento el modelo no funciona correctamente.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico de esta cuantizacion.
- Aunque la licencia es Apache-2.0, conviene verificar la licencia del modelo base Qwen4-35B-A3B antes de uso comercial.
- La cuantizacion a 4,05 bpw introduce divergencia respecto al BF16 (KL 0,035 en WT2 64x4K), lo que puede degradar tareas sensibles a la precision numerica.

## Enlaces

- Hugging Face: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-Pro-4.00bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante TFQ 4.60: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-4.60
- Variante TFQ 3.55: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-3.55
- Variante TFQ 3.00: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-3.00
- Variante TFQ 2.50: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-2.50
- Variante TFQ 2.00: https://huggingface.co/TensorFold/Qwen4-35B-A3B-TFQ-2.00
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Web de Qwen: https://qwenlm.github.io/
