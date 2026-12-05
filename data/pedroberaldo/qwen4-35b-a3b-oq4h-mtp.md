# pedroberaldo/Qwen4-35B-A3B-oQ4h-mtp

## Resumen

Qwen4-35B-A3B-oQ4h-mtp es un checkpoint cuantizado de Qwen/Qwen4-35B-A3B, un modelo Mixture-of-Experts (MoE) multimodal de la familia Qwen4 desarrollada por Alibaba. La cuantizacion la ha realizado el usuario pedroberaldo utilizando la herramienta oQ (integrada en oMLX) con la receta oQ4h, que combina calibracion mediante matriz de importancia (oQe) con una rotacion Walsh-Hadamard por bloques y escalado por fila en las capas lineales del decodificador, refinada contra la Hessiana de entrada. El objetivo es ofrecer una version de 4 bits del modelo original que quepa en hardware Apple Silicon manteniendo una calidad cercana al modelo en precision completa.

El checkpoint incluye el modelo de lenguaje, el codificador de vision, la tabla de embeddings n-gram y la cabeza de prediccion multi-token (MTP), lo que permite decodificacion especulativa en tiempo de inferencia. El repositorio pesa 35,2 GB repartidos en 8 shards y declara 29.384.309.395 parametros reales en safetensors, frente a los 35B que sugiere el nombre del modelo base (probablemente parametros totales teoricos incluyendo componentes no presentes o redondeo comercial).

Es relevante porque demuestra que un MoE multimodal de gran tamano puede ejecutarse en un Apple M1 Max de 64 GB con cuantizacion mixta agresiva, algo que hasta hace poco requeria GPUs de datacenter. La licencia Apache 2.0 y la disponibilidad de pesos abiertos lo hacen atractivo para experimentacion y despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con atencion lineal, hyper-connections y cabeza MTP |
| Parametros totales | 29.384.309.395 (segun safetensors) |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, dato no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4h: affine 4-bit grupo 64 por defecto; 8-bit grupo 64 en proyecciones sensibles (501 tensores); 8-bit grupo 128 en expertos compartidos (123 tensores); 6-bit grupo 64 en una capa promovida; 4-bit grupo 32 en la tabla n-gram (128 shards); escalas y sesgos en BF16 |
| Idiomas soportados | no disponible (la matriz de calibracion se llama `oqe_code_multilingual`, lo que sugiere cobertura multilingue y de codigo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (8 shards), libreria mlx |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con atencion lineal en parte de sus capas, hyper-connections y un codificador de vision para entrada image-text-to-text. Incluye ademas una cabeza de prediccion multi-token (MTP) que actua como modelo borrador para decodificacion especulativa, y una tabla de embeddings n-gram de gran tamano (12,8 GB) que puede mantenerse en SSD mediante la opcion SSD N-gram Offload de oMLX. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

La innovacion tecnica de este checkpoint concreto reside en la receta de cuantizacion oQ4h: se calibra una matriz de importancia con el dataset `oqe_code_multilingual` (entre 128 y 1024 muestras adaptativas de 512 tokens), se aplica una rotacion Walsh-Hadamard por bloques con signo y una escala por fila en las lineales del decodificador, y se refina contra la Hessiana de entrada. Segun la model card, la cobertura de expertos durante la calibracion alcanzo 31.476 de 31.488 expertos activos (99,96%) y el refinamiento oQh redujo el error Hessiano un 21,7% en 120 tensores. El resultado es un checkpoint de 35,2 GB que preserva en BF16 las escalas, sesgos y pesos no cuantizados.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Generacion de codigo y resolución de problemas de programacion (la calibracion incluye un dataset orientado a codigo multilingue).
- Procesamiento de imagenes y texto combinados (pipeline image-text-to-text) gracias al codificador de vision incluido.
- Decodificacion especulativa mediante la cabeza MTP, con tasas de aceptacion de borradores del 57% al 74% en prompts cortos segun la validacion del autor.
- Soporte multilingue probable, aunque no se detallan los idiomas exactos.
- Capacidad de ejecutarse en Apple Silicon mediante MLX y oMLX.
- No se documenta soporte explicito de tool calling, function calling ni modos de razonamiento extendido (thinking) en la informacion disponible.

## Casos de uso

- Asistente de codigo local en Mac: el modelo puede generar y explicar codigo en un Apple M1 Max de 64 GB sin conexion, aprovechando la calibracion orientada a codigo multilingue y la decodificacion especulativa MTP para reducir latencia.
- Analisis de documentos con imagenes: al ser image-text-to-text, permite extraer informacion de capturas, diagramas o formularios combinando vision y lenguaje en una sola pasada.
- Prototipado de agentes conversacionales en local: la ventana de contexto y la naturaleza MoE permiten mantener conversaciones multi-turno con coste de computo activo reducido, adecuado para entornos de desarrollo sin GPU dedicada.
- Investigacion sobre cuantizacion: el repositorio incluye el informe de calibracion `oq_imatrix_report.json` y un hermano oQ4e sin rotacion Hadamard, lo que facilita estudios comparativos sobre el impacto de la rotacion en la calidad.
- Despliegue en estaciones de trabajo Apple para tareas de resumen y generacion de texto en entornos con requisitos de privacidad, al no requerir servicios en la nube.
- Evaluacion de decodificacion especulativa: la cabeza MTP activa permite medir tasas de aceptacion y throughput en hardware consumer, util para comparar estrategias de aceleracion.
- Educacion e investigacion academica: al ser Apache 2.0 y ejecutable en hardware asequible, sirve para experimentos de NLP multimodal sin presupuesto de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se reclaman numeros de perplejidad ni de benchmarks, y solo documenta una prueba de humo en Apple M1 Max (64 GB) con oMLX, temperatura 1.0, top_p 0.95 y top_k 20, en la que el modelo carga, responde correctamente a prompts factuales y de codigo, y la cabeza MTP alcanza una aceptacion de borradores del 57% al 74% en prompts cortos.

## Requisitos de hardware

- VRAM/unified memory estimada: el checkpoint ocupa 35,2 GB en disco; para inferencia se recomienda al menos 48 GB de memoria unificada o VRAM, y 64 GB para margen con contexto largo y offload de la tabla n-gram.
- GPU recomendadas: Apple M1 Max, M1 Ultra, M2 Max/Ultra, M3 Max y M4 Max con 64 GB o mas; en el lado NVIDIA, GPUs con 48 GB o mas (A6000, L40S, A100 80 GB, H100) mediante runtimes compatibles con MLX no aplican, por lo que el uso en CUDA requeriria conversion de formato.
- Cabe en GPU consumer: si, en Apple Silicon de gama alta con 64 GB unificados; no en RTX 4090 (24 GB) sin offload agresivo o cuantizacion adicional.
- Opciones de despliegue: oMLX (recomendado, con Trust Remote Code activado y opcion SSD N-gram Offload), mlx-lm, mlx-vlm y transformers con `trust_remote_code=True`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se reporta la tasa de aceptacion MTP del 57% al 74% en prompts cortos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4h-mtp (este) | 29,38B reales | no disponible | oQ4h mixta MLX | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen4-35B-A3B (base) | ~35B (nominal) | no disponible | BF16 original | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-oQ4h-fp16-mtp (hermano) | 29,38B reales | no disponible | oQ4h en FP16 | Apache 2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B-oQ4e-mtp (hermano) | 29,38B reales | no disponible | oQ4e sin Hadamard | Apache 2.0 | Hugging Face, MLX |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada; la unica diferencia documentada es la receta de cuantizacion (con o sin rotacion Hadamard y con escalas en BF16 o FP16).

## Limitaciones y advertencias

- Requiere `trust_remote_code=True`: el tokenizer y el renderizado de chat ejecutan codigo Python incluido en el repositorio (`tokenization_qwen4.py`, `encoding_qwen4.py`, `processing_qwen4.py`); hay que revisar esos ficheros antes de cargar el modelo en produccion.
- La cuantizacion a 4 bits puede degradar la calidad respecto al modelo base; no se han publicado metricas de perplejidad ni benchmarks que lo cuantifiquen.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Idiomas soportados no declarados: aunque la calibracion es multilingue, no se garantiza un rendimiento uniforme en castellano u otros idiomas.
- Longitud de contexto no disponible, lo que dificulta planificar despliegues con documentos largos.
- El checkpoint esta disenado para MLX; su uso en CUDA o en otros runtimes requeriria conversion y no esta soportado oficialmente.
- La tabla n-gram de 12,8 GB necesita offload a SSD en equipos con memoria justa, lo que puede aumentar la latencia.
- El autor no reclama resultados de benchmarks; la validacion se limita a una prueba de humo en un unico equipo (M1 Max 64 GB).
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen4-35B-A3B para uso comercial.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/pedroberaldo/Qwen4-35B-A3B-oQ4h-mtp
- Variante FP16 para M1/M2: https://huggingface.co/pedroberaldo/Qwen4-35B-A3B-oQ4h-fp16-mtp
- Variante oQ4e sin rotacion Hadamard: https://huggingface.co/pedroberaldo/Qwen4-35B-A3B-oQ4e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de oQ / oMLX: https://github.com/jundot/omlx
