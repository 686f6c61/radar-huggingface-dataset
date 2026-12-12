# pitcany/Qwen4-35B-A3B-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-oQ4e-mtp es una cuantizacion mixta en formato MLX del modelo Qwen4-35B-A3B, un modelo de lenguaje y vision con arquitectura de mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. Esta version concreta la publica el usuario pitcany mediante la herramienta oQ (oMLX v0.8.5), que asigna precision por capas segun su sensibilidad medida y refina el redondeo con una matriz de importancia. El checkpoint incluye el backbone de lenguaje, un encoder de vision, una tabla de embeddings n-gram de 20.480 millones de parametros logicos y una cabeza de prediccion multi-token (MTP) de 0.859 mil millones.

El modelo base combina Gated DeltaNet con Qwen Sparse Attention (QSA) y flujos residuales con compuertas (Gated Residual streams), una arquitectura hibrida que busca reducir el coste de atencion en contextos largos. Segun los metadatos de safetensors, el checkpoint completo suma 56.823.261.843 parametros, de los cuales el backbone activa aproximadamente 3 mil millones por token (de ahi el sufijo A3B del modelo original de 35B).

La relevancia de esta ficha es practica: ofrece un checkpoint de ~35 GB que puede ejecutarse en Apple Silicon mediante MLX, con la opcion de mantener la tabla n-gram en SSD y reducir el peso en memoria a unos 22,4 GB. Es una cuantizacion de 4,958 bits/parametro efectivos en el checkpoint completo y 4,797 en el backbone de lenguaje, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: Gated DeltaNet + Qwen Sparse Attention (QSA), Gated Residual streams, encoder de vision, tabla n-gram y cabeza MTP |
| Parametros totales | 56.823.261.843 (checkpoint cuantizado completo: backbone 35,038B + n-gram 20,480B + vision 0,447B + MTP 0,859B) |
| Parametros activos | aproximadamente 3B por token en el modelo base (sufijo A3B); no disponible el desglose exacto de expertos activos en la informacion proporcionada |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e mixta: affine 4-bit grupo 64, affine 6-bit grupo 64, affine 8-bit grupo 64 y 128, BF16 para escalas, sesgos y tensores sin cuantizar; n-gram affine 4-bit grupo 32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx; requiere Trust Remote Code para tokenizer y plantilla de chat |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con dos mecanismos de atencion combinados: Gated DeltaNet, un mecanismo de estado recurrente con compuertas, y Qwen Sparse Attention (QSA), que limita el coste de atencion a un subconjunto de tokens. A esto se suman flujos residuales con compuertas. El checkpoint incorpora ademas un encoder de vision (0,447B de parametros logicos) que habilita la modalidad image-text-to-text, una tabla de embeddings n-gram de 20,480B pensada para decodificacion especulativa basada en n-gramas, y una cabeza MTP de 0,859B que predice varios tokens por paso.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de alineacion (RLHF, DPO u otras) del modelo original en la informacion proporcionada. La innovacion documentada en esta ficha es la cuantizacion: oQ4e mide la sensibilidad de cada capa, asigna bits en consecuencia (la mayor parte del backbone en 4-bit grupo 64, con capas selectas en 6 y 8 bits) y aplica una matriz de importancia de 1024 muestras por 512 tokens con un reajuste de escala y sesgo por minimos cuadrados ponderados. La tabla n-gram se cuantiza con su propia politica, nunca por debajo de 4 bits y fuera del presupuesto de bits de los pesos residentes.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline declarado es image-text-to-text, con encoder de vision incluido en el checkpoint.
- Procesamiento de imagenes junto a texto en una sola conversacion, segun la modalidad del modelo base.
- Decodificacion especulativa mediante tabla n-gram y cabeza de prediccion multi-token (MTP), orientada a aumentar el throughput de generacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada; la model card no menciona etiquetas think.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta pensado para MLX y cabe en un Mac con 36 GB o mas de memoria unificada; con la opcion SSD N-gram Offload baja a unos 22,4 GB, lo que lo hace viable en equipos de 24-32 GB.
- Prototipado de asistentes multimodales: al incluir encoder de vision, permite construir demos que reciben una imagen y una pregunta de texto y generan una respuesta descriptiva o analitica en local, sin depender de APIs externas.
- Evaluacion de decodificacion especulativa: la tabla n-gram y la cabeza MTP permiten medir en produccion la ganancia de throughput frente a decodificacion autoregresiva estandar en el mismo hardware.
- Investigacion sobre cuantizacion mixta: el checkpoint documenta la distribucion exacta de bits por capa y el presupuesto efectivo (4,958 bits/parametro), lo que sirve para comparar politicas de cuantizacion sobre un mismo modelo base.
- Procesamiento por lotes de documentos con imagen: pipelines de extraccion de informacion de capturas, formularios escaneados o graficos, ejecutados en local por motivos de privacidad.
- Desarrollo y pruebas offline: al requerir Trust Remote Code y pesos locales, encaja en entornos aislados donde no se permite enviar datos a servicios en la nube.
- Fine-tuning o adaptacion posterior: el checkpoint en safetensors y licencia Apache 2.0 permite partir de el para ajustes con LoRA u otras tecnicas, siempre que el hardware lo soporte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas de almacenamiento y precision efectiva: 4,797 bits/parametro en el backbone de lenguaje, 4,958 en el checkpoint completo, 32,797 GiB de almacenamiento total y 35,2 GB de tamano de repositorio.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 35,2 GB con la tabla n-gram en memoria (32,8 GiB); 22,4 GB (20,9 GiB) con SSD N-gram Offload activado; a estas cifras hay que sumar la cache KV y los buffers de ejecucion.
- GPU recomendadas: no disponible para CUDA; el checkpoint es de la libreria MLX y esta orientado a Apple Silicon (familias M-series con memoria unificada suficiente).
- Cabe en GPU de consumo: no hay datos para GPUs NVIDIA consumer en la informacion proporcionada; en Apple Silicon requiere al menos 24 GB de memoria unificada con offload y 36 GB o mas sin el.
- Opciones de despliegue: oMLX (v0.8.5 o superior, con ajuste SSD N-gram Offload) y el ecosistema MLX; requiere activar Trust Remote Code porque el tokenizer y la plantilla de chat ejecutan codigo Python incluido en el repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pitcany/Qwen4-35B-A3B-oQ4e-mtp | 56,823B en checkpoint (35B backbone, ~3B activos) | no disponible | oQ4e mixta, 4,958 bits/parametro | Apache 2.0 | Hugging Face, formato MLX |
| Qwen/Qwen4-35B-A3B (base) | 35B backbone, ~3B activos | no disponible | pesos originales en BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base | mismo backbone | no disponible | no disponible | Apache 2.0 | no disponible en la informacion proporcionada |

No se dispone de datos de rendimiento ni de modelos alternativos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere Trust Remote Code: el tokenizer y la plantilla de chat ejecutan codigo Python del repositorio, lo que implica revisar y confiar en el contenido antes de cargar el modelo.
- Cuantizacion agresiva: 4,958 bits/parametro efectivos implican una perdida de calidad frente al modelo base en BF16 que no esta cuantificada en la model card; conviene validar en la tarea concreta antes de produccion.
- El tamano real de memoria es mayor que el del repositorio: hay que sumar cache KV y buffers de ejecucion a los 35,2 GB o 22,4 GB indicados.
- La tabla n-gram de 20,480B representa el 36% del checkpoint; si el offload a SSD no esta disponible, el consumo de memoria crece de forma notable.
- Solo se documenta soporte MLX: no hay evidencia de funcionamiento en CUDA, ROCm ni CPU en la informacion proporcionada.
- Sesgos conocidos, riesgo de alucinacion y limitaciones de contexto o idioma: no disponible en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base; verificar la model card original de Qwen/Qwen4-35B-A3B.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad sobre esta cuantizacion concreta.

## Enlaces

- Hugging Face: https://huggingface.co/pitcany/Qwen4-35B-A3B-oQ4e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de oQ/oMLX: https://github.com/jundot/omlx
- Pull request de oQe: https://github.com/jundot/omlx/pull/4930
- Pull request de refinamiento de redondeo oQe: https://github.com/jundot/omlx/pull/5292
