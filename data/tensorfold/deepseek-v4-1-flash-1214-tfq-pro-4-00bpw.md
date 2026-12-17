# TensorFold/DeepSeek-V4.1-Flash-1214-TFQ-Pro-4.00bpw

## Resumen

DeepSeek-V4.1-Flash-1214-TFQ-Pro-4.00bpw es una cuantización de precisión mixta del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por TensorFold el 17 de diciembre de 2026. Se trata de un checkpoint MoE (mixture of experts) con arquitectura deepseek_v41 y capacidad multimodal image-text-to-text, comprimido mediante el esquema propietario TFQ v6 (TFP6) a una tasa exacta de 4,0000 bits por peso (bpw) en los tensores MoE enrutados.

El objetivo de esta versión es reducir la huella de memoria del modelo base hasta 271,0 GiB de GPU residente, de modo que pueda ejecutarse en estaciones de trabajo con memoria unificada de 384-512 GB y nodos multi-GPU, dejando margen para un contexto de hasta 1M tokens. La cuantización afecta únicamente a los tensores MoE enrutados (46.080 tensores, 40/40 shards verificados con XXH64); el resto de componentes (atención CSA2/SWA, indexadores dispersos, expertos compartidos FP8, Hyper-Connections, Engram, embeddings, LM head, torre de visión y drafter DSpark) se mantienen sin tocar respecto a la release oficial.

Su relevancia radica en que demuestra que es posible comprimir un MoE de gran escala a 4 bpw con una pérdida de calidad medida muy baja (KL global de 0,0264 y 95,93 % de Top-1 frente a la referencia), lo que habilita el despliegue local de modelos frontera en hardware de gama alta no distribuido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | deepseek_v41 (MoE con atención CSA2/SWA, Hyper-Connections, Engram y drafter DSpark) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1M tokens (mencionado en la model card) |
| Tipos de cuantizacion | TFQ v6 / TFP6 (zero-LUT, int8 con signo nativo, FLAG_A8_HADAMARD); variantes A8, A16 y Metal 4 Q4a/Q5 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors y .tffp6 (40 shards, 494,1 GB de repo) |

## Arquitectura y entrenamiento

El checkpoint deriva del modelo base DeepSeek-V4.1-Flash-1214, un transformer MoE con mecanismos de atención CSA2/SWA, indexadores dispersos, expertos compartidos en FP8, Hyper-Connections y módulos Engram en las capas L01 y L14. Incluye además un drafter DSpark (mtp.0..2) para decodificación especulativa y una torre de visión que habilita la entrada image-text-to-text. No se dispone de datos sobre el número total de parámetros, parámetros activos ni el volumen de tokens de entrenamiento del modelo base en la información proporcionada.

La cuantización TFQ Pro 4.00bpw se ha generado con una calibración LDLQ-H secuencial de 40 capas en dos etapas, con Hessians por experto ponderados por w² sobre 196.608 tokens balanceados en cuatro dominios (code, math, prose, chat). Se aplicó un reparto MCKP temperado por el jacobiano de SwiGLU con tasas entre 3,0 y 6,0 bpw (sin expertos por debajo de 3,0 bpw) y opciones de pulido (`--polish`, `--polish-su`, `--polish-sv`, `--scale-search`, `--share-su-groups`, `--a8`). El resultado es una SNR de capa MoE con mínimo de 23,43 dB, mediana de 32,40 dB, media de 32,80 dB y máximo de 46,14 dB.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Procesamiento multimodal image-text-to-text (torre de visión intacta respecto al modelo base).
- Razonamiento y matemáticas (evaluado con KL específico de math: 0,0168 y 97,61 % Top-1 en la variante A8).
- Generación de código (KL de code: 0,0156 y 97,33 % Top-1 en la variante A8).
- Decodificación especulativa mediante el drafter DSpark (mtp.0..2) incluido en el checkpoint.
- Ejecución en Apple Silicon, CUDA y Metal 4 (variantes Q4a/Q5 documentadas).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking): no disponible en la información proporcionada.

## Casos de uso

- Despliegue local de un modelo frontera en estaciones de trabajo con 384-512 GB de memoria unificada: la huella residente de 271,0 GiB permite cargar el modelo completo en un único nodo Apple Silicon de gama alta, con margen para contexto largo.
- Procesamiento de documentos extensos y análisis de repositorios completos: el contexto de hasta 1M tokens permite ingerir codebases o contratos largos sin troceado agresivo.
- Asistencia de programación en local: el modelo mantiene un KL de código de 0,0156 y 97,33 % de Top-1, adecuado para autocompletado y generación de código en entornos con requisitos de privacidad.
- Análisis multimodal de capturas y diagramas: la torre de visión sin cuantizar permite tareas image-text-to-text como descripción de interfaces, extracción de información de figuras o revisión de diagramas técnicos.
- Investigación en cuantización: el checkpoint sirve como referencia reproducible para estudiar el impacto de TFQ v6 a 4 bpw frente a la release oficial, con métricas KL y SNR publicadas por capa.
- Servicio de inferencia multi-GPU en nodos con CUDA: el formato .tffp6 con FLAG_A8_HADAMARD está pensado para kernels nativos int8, lo que reduce el ancho de banda de memoria frente a FP8/FP16.
- Evaluación comparativa de esquemas de cuantización: las variantes A8, A16 y Metal 4 Q4a/Q5 publicadas permiten medir el trade-off entre precisión y velocidad en distintos backends.

## Benchmarks y rendimiento

Evaluación KL en FP64 con 49.104 tokens y vocabulario de 129.280 entradas:

| Variante | GPU residente | MoE bpw | KL global ↓ | Code KL / Top-1 | Math KL / Top-1 | Top-1 ↑ | Top-5 ↑ | PPL (ref 2,8082) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| TFQ Pro 4.00bpw (A8) | 271,0 GiB | 4,0000 | 0,0264 | 0,0156 / 97,33 % | 0,0168 / 97,61 % | 95,93 % | 99,89 % | 2,8182 (+0,36 %) |
| TFQ Pro 4.00bpw (A16) | 271,0 GiB | 4,0000 | 0,0266 | 0,0157 / 97,43 % | 0,0164 / 97,67 % | 96,14 % | 99,90 % | 2,8168 (+0,31 %) |
| TFQ Pro 4.00bpw (Metal 4 Q4a/Q5) | 271,0 GiB | 4,0000 | 0,0514 | 0,0294 / 96,04 % | 0,0394 / 96,66 % | 94,48 % | 99,74 % | 2,8618 (+1,91 %) |
| TFQ Ultra 4.60bpw (A8) | 308,9 GiB | 4,6000 | 0,0228 | — | — | 96,34 % | 99,83 % | 2,8386 (+1,08 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores son de fidelidad de cuantización frente al modelo base, no de capacidad de tarea.

## Requisitos de hardware

- VRAM estimada: 271,0 GiB residentes en GPU para la variante Pro 4.00bpw (253,83 GiB de MoE enrutado en .tffp6 más 17,17 GiB de componentes no-MoE y DSpark). Los shards Engram (model-00047/48) se transmiten desde disco sin ocupar VRAM.
- GPU recomendadas: nodos multi-GPU con CUDA (A100/H100 80 GB en configuraciones de 4 o más unidades) o estaciones de trabajo Apple Silicon con 384-512 GB de memoria unificada.
- Cabe en GPU de consumo: no, la huella de 271,0 GiB excede cualquier GPU consumer actual (RTX 4090 con 24 GB, etc.).
- Opciones de despliegue: el motor TensorFold (binario Zig para Apple Silicon, NVIDIA y AMD, con API compatible con OpenAI) es el backend de referencia; el formato .tffp6 no es compatible con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (KL / Top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-TFQ-Pro-4.00bpw (este) | no disponible | hasta 1M | 0,0264 / 95,93 % | MIT | Hugging Face, motor TensorFold |
| TFQ Ultra 4.60bpw (mismo base) | no disponible | hasta 1M | 0,0228 / 96,34 % | MIT | Hugging Face, 308,9 GiB |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | referencia (KL 0) | no disponible | Hugging Face |

No se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce una pérdida medible de fidelidad: KL global de 0,0264 y Top-1 del 95,93 % en la variante A8, con descenso adicional en la variante Metal 4 Q4a/Q5 (KL 0,0514, Top-1 94,48 %).
- El formato .tffp6 es propietario de TensorFold; no hay soporte documentado en motores estándar como vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- La huella de 271,0 GiB impide su ejecución en GPU de consumo y exige hardware de gama alta (multi-GPU o estaciones con memoria unificada de 384-512 GB).
- El campo `inference: false` en la model card indica que la inferencia no está habilitada en el Hub de Hugging Face; requiere el motor TensorFold.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño del modelo a partir de él.
- No se dispone de información sobre sesgos, riesgo de alucinación, cobertura de idiomas ni restricciones adicionales más allá de la licencia MIT.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; se trata de una publicación reciente sin validación comunitaria.
- La licencia MIT cubre el checkpoint, pero el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 tiene su propia licencia no detallada en la información disponible; conviene verificarla antes de uso comercial.

## Enlaces

- Hugging Face (checkpoint cuantizado): https://huggingface.co/TensorFold/DeepSeek-V4.1-Flash-1214-TFQ-Pro-4.00bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Organización TensorFold en Hugging Face: https://huggingface.co/TensorFold
- Motor TensorFold (web): https://tensorfold.dev/
- Recetas de ejecución: https://tensorfold.dev/recipes/
- Repositorio GitHub: https://github.com/ashhart/TensorFold
- Sitio corporativo: https://tensorfold.ai/
