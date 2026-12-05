# pedroberaldo/Qwen4-35B-A3B-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-oQ4e-mtp es un checkpoint cuantizado en formato MLX del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario pedroberaldo. Se trata de una cuantizacion mixta de precision realizada con la herramienta oQ dentro de oMLX, empleando la receta oQ4e, que asigna el numero de bits por capa segun la sensibilidad medida de cada una y refina cada grupo con una matriz de importancia y un reajuste por minimos cuadrados ponderados de escalas y sesgos. El resultado es un artefacto listo para ejecutarse en hardware Apple Silicon mediante la libreria MLX.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales (image-text-to-text), ya que el checkpoint incluye el modelo de lenguaje, la tabla de embeddings n-gram, el codificador de vision y la cabeza de prediccion multi-token (MTP). El repositorio declara 56.823.261.843 parametros totales en safetensors y un tamano de 35,2 GB repartido en 7 shards.

Su relevancia actual es practica: permite ejecutar un modelo MoE multimodal de gran tamano en equipos Apple con memoria unificada, manteniendo escalas y pesos no cuantizados en BF16 y ofreciendo decodificacion especulativa mediante la cabeza MTP. La licencia es Apache 2.0, heredada del modelo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con atencion lineal, hiper-conexiones y cabeza MTP; empaquetado MLX |
| Parametros totales | 56.823.261.843 (segunsafetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmacion en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 4-bit grupo 64 por defecto; 8-bit grupo 64 en proyecciones sensibles (501 tensores); 8-bit grupo 128 en expertos compartidos (123 tensores); 6-bit grupo 64 en una capa promovida; 4-bit grupo 32 en la tabla de embeddings n-gram (128 shards) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), escalas y sesgos en BF16, 629 pesos sin cuantizar en BF16 y 3 en int64 |

## Arquitectura y entrenamiento

El checkpoint no entrena el modelo desde cero: es una cuantizacion del Qwen4-35B-A3B original. La arquitectura subyacente es un transformer de mezcla de expertos con modulos de atencion lineal e hiper-conexiones, ademas de un codificador de vision para la entrada de imagenes y una cabeza de prediccion multi-token (MTP) que habilita decodificacion especulativa. El repositorio incluye tambien una tabla de embeddings n-gram de 12,8 GB, que puede mantenerse en SSD mediante la opcion SSD N-gram Offload de oMLX.

El proceso de cuantizacion oQ4e asigna bits por sensibilidad medida de cada capa y refina cada grupo con una matriz de importancia y un reajuste de escalas y sesgos por minimos cuadrados ponderados. La calibracion uso la matriz `oqe_code_multilingual` con entre 128 y 1024 muestras adaptativas de 512 tokens, cubriendo 31.476 de 31.488 expertos (99,96% de cobertura). Se reajustaron 722 tensores, reduciendo el error Hessiano un 8,7%. El informe completo se distribuye como `oq_imatrix_report.json`. No se detallan datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con codificador de vision incluido.
- Generacion de codigo: la calibracion se realizo con una matriz orientada a codigo multilingue.
- Decodificacion especulativa mediante la cabeza MTP, con aceptacion de borradores del 56% al 80% en prompts cortos segun la validacion del autor.
- Soporte de tool calling / function calling: no disponible en la model card.
- Soporte de agentes y razonamiento multi-paso: no disponible en la model card.
- Capacidades multilingues: no disponible (la matriz de calibracion es multilingue, pero no se enumeran idiomas).
- Requiere `trust_remote_code=True` para cargar el tokenizer y el renderizado de chat (ficheros `tokenization_qwen4.py`, `encoding_qwen4.py`, `processing_qwen4.py`).

## Casos de uso

- Inferencia local en Apple Silicon: ejecutar un MoE multimodal de gran tamano en un Mac con memoria unificada (validado en M1 Max de 64 GB), usando oMLX con Trust Remote Code activado.
- Asistentes de codigo en escritorio: la calibracion orientada a codigo multilingue y la decodificacion especulativa MTP reducen la latencia en tareas de autocompletado y generacion de funciones.
- Analisis de imagenes y documentos: al incluir codificador de vision, permite responder preguntas sobre capturas, diagramas o documentos escaneados en local.
- Prototipado de pipelines multimodales: sirve para validar flujos image-text-to-text antes de desplegar la version completa en servidores.
- Experimentacion con decodificacion especulativa: la cabeza MTP incluida permite medir tasas de aceptacion y ajustar parametros de sampling (temperatura 1.0, top_p 0.95, top_k 20 en la validacion).
- Despliegue con offload de embeddings: la tabla n-gram de 12,8 GB puede residir en SSD, liberando memoria unificada para el resto del modelo en equipos con RAM limitada.
- Evaluacion de recetas de cuantizacion: util para comparar oQ4e frente a la variante oQ4h (con rotacion de Hadamard) o la version FP16 en M1/M2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no reclama numeros de perplejidad ni de benchmarks, solo una prueba de humo en Apple M1 Max (64 GB) con oMLX: el modelo carga, responde correctamente a prompts factuales y de codigo, y la cabeza MTP esta activa con una aceptacion de borradores del 56% al 80% en prompts cortos.

## Requisitos de hardware

- VRAM/memoria unificada: el checkpoint ocupa 35,2 GB en disco (7 shards); se ha validado en un Apple M1 Max con 64 GB de memoria unificada.
- La tabla de embeddings n-gram de 12,8 GB puede mantenerse en SSD con la opcion SSD N-gram Offload de oMLX, reduciendo la presion sobre memoria.
- GPU recomendadas: hardware Apple Silicon (M1/M2/M3/M4) con memoria unificada suficiente; para M1/M2, que carecen de aritmetica BF16 nativa, existe la variante FP16 (oQ4e-fp16-mtp).
- GPU consumer NVIDIA: no disponible; el formato es MLX, no GGUF ni safetensors estandar de transformers.
- Opciones de despliegue: oMLX (recomendado, con Trust Remote Code), mlx-lm, mlx-vlm y transformers con `trust_remote_code=True`.
- Latencia y throughput: no disponibles; solo se reporta la tasa de aceptacion del borrador MTP (56%-80%).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4e-mtp (este) | 56,8B totales | no disponible | MLX safetensors 4-bit mixto | Apache 2.0 | Incluye vision y MTP; BF16 en escalas |
| Qwen4-35B-A3B-oQ4e-fp16-mtp | 56,8B totales | no disponible | MLX safetensors FP16 | Apache 2.0 | Misma receta, para M1/M2 sin BF16 nativo |
| Qwen4-35B-A3B-oQ4h-mtp | 56,8B totales | no disponible | MLX safetensors 4-bit mixto | Apache 2.0 | Igual calibracion mas rotacion de Hadamard en lineales del decoder |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales | no disponible | safetensors sin cuantizar | Apache 2.0 | Modelo original sin cuantizar |

## Limitaciones y advertencias

- Requiere ejecutar codigo remoto (`trust_remote_code=True`); conviene revisar `tokenization_qwen4.py`, `encoding_qwen4.py` y `processing_qwen4.py` antes de cargarlo.
- Es una cuantizacion de 4 bits mixta: puede degradar la calidad frente al modelo base, especialmente en tareas de razonamiento largo o matematicas, aunque el autor no aporta metricas de perplejidad.
- Solo es compatible con el ecosistema MLX (Apple Silicon); no es utilizable directamente en vLLM, TGI, llama.cpp u Ollama.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni auditoria externa.
- No se documentan sesgos conocidos, riesgo de alucinacion, idiomas soportados ni longitud de contexto; estos datos deben obtenerse de la model card del modelo base.
- La validacion es una prueba de humo en un unico equipo (M1 Max 64 GB); no hay datos de produccion ni de cargas concurrentes.
- Licencia Apache 2.0: permite uso comercial, pero al derivar del modelo base conviene verificar las condiciones del Qwen4-35B-A3B original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pedroberaldo/Qwen4-35B-A3B-oQ4e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante FP16: https://huggingface.co/pedroberaldo/Qwen4-35B-A3B-oQ4e-fp16-mtp
- Variante oQ4h: https://huggingface.co/pedroberaldo/Qwen4-35B-A3B-oQ4h-mtp
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
