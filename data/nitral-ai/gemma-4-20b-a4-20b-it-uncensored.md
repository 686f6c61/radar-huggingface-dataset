# Nitral-AI/Gemma-4-20B-A4.20B-it-Uncensored

## Resumen

Gemma-4-20B-A4.20B-it-Uncensored es un modelo multimodal de tipo mixture-of-experts (MoE) derivado de Gemma 4 26B A4B IT, publicado por Nitral-AI. Se construye a partir del checkpoint comunitario llmfan46/gemma-4-26B-A4B-it-ultra-uncensored-heretic, una variante "heretic" del modelo oficial de Google con los mecanismos de rechazo reducidos, y le aplica una poda de expertos mediante la tecnica REAP (Router-weighted Expert Activation Pruning). El resultado conserva 96 de los 128 expertos enrutados por capa, lo que reduce el total de parametros de 25,81B a 20,09B y el peso en disco en BF16 de 51,61 GB a 40,19 GB (un 22,1% menos).

La innovacion principal es la calibracion del enrutamiento antes de la poda: se sube el top-k de 8 a 10 expertos por token y se puntua cada experto sobre 512 muestras de Open PerfectBlend con secuencias de hasta 2.048 tokens. El checkpoint final mantiene ese enrutamiento top-10, de modo que cada token activa unos 4,177B de parametros del backbone de lenguaje (etiqueta comercial A4.20B), excluyendo el codificador de vision. Frente a la variante top-8 del mismo autor, este modelo activa unos 357M de parametros adicionales por token con la misma huella en disco.

El modelo incluye el codificador de vision y las proyecciones multimodales, por lo que soporta entrada de imagen y texto (pipeline image-text-to-text). Esta pensado para desarrolladores que quieren un Gemma 4 MoE mas ligero, sin filtros de contenido y desplegable en infraestructura mas modesta, aunque el autor no ha publicado aun resultados de calidad, rechazo, contexto largo ni vision para esta version.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision encoder (Gemma 4), poda de expertos REAP |
| Parametros totales | 20.093.735.566 (20,09B, incluye vision) |
| Parametros activos | ~4,177B por token de texto (top-10 enrutados + 1 compartido + densos; vision excluida) |
| Longitud de contexto | 262.144 tokens (limite de posicion en config; el contexto practico depende del runtime y la memoria) |
| Tipos de cuantizacion | No disponible (el repo solo publica BF16 safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, un unico fichero, 40,19 GB) |

## Arquitectura y entrenamiento

El backbone de lenguaje tiene 30 capas MoE. Cada capa contiene 96 expertos enrutados (frente a 128 en el modelo original) y un experto compartido, con enrutamiento top-10 por token. El checkpoint parte de la version Heretic de Gemma 4 26B A4B IT, que a su vez es un ajuste del modelo oficial de Google con comportamiento de rechazo atenuado. Sobre esa base, Nitral-AI aplico la implementacion REAP de Unsloth: primero se aplica la plantilla de chat de la release y se eleva el enrutamiento a top-10, despues se puntua la importancia de cada experto con 512 muestras del dataset Open PerfectBlend limitadas a 2.048 tokens, y finalmente se eliminan 32 expertos por capa. La poda retiro 5,71B de parametros de expertos enrutados.

No hay informacion sobre el numero de tokens de preentrenamiento, la composicion del dataset original ni las etapas de RLHF o DPO del modelo base en la informacion proporcionada. Tampoco se documentan innovaciones de decodificacion especulativa, atencion lineal ni tecnicas de inferencia adicionales. El checkpoint conserva los pesos del codificador de vision y de proyeccion en el mismo fichero safetensors, y el limite de posicion de 262.144 tokens se mantiene en la configuracion.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento y respuesta a instrucciones heredados del modelo Gemma 4 IT subyacente.
- Entrada multimodal imagen-texto: el checkpoint incluye el codificador de vision y las proyecciones, por lo que acepta imagenes junto a texto.
- Comportamiento "uncensored": los mecanismos de rechazo del modelo original estan atenuados por la variante Heretic, de modo que responde a peticiones que el modelo oficial rechazaria.
- Capacidad MoE con enrutamiento top-10, lo que activa mas expertos por token que la variante top-8 del mismo autor.
- No hay informacion publicada sobre soporte de tool calling, function calling, agentes, modo thinking explicito, audio ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Investigacion sobre poda de expertos: el modelo sirve como caso de estudio reproducible de REAP sobre un MoE multimodal, comparando la variante top-10 con la top-8 companion para medir el efecto del enrutamiento en calidad y throughput.
- Despliegue de un MoE multimodal en hardware limitado: con 20,09B totales y ~4,18B activos por token, permite servir un modelo con vision en GPUs donde el Gemma 4 26B original no cabe en BF16.
- Generacion creativa sin filtros: escritura de ficcion, guiones o contenido para adultos donde los rechazos del modelo oficial resultan un obstaculo, asumiendo la responsabilidad editorial del operador.
- Analisis de imagenes en pipelines internos: al conservar el codificador de vision, puede describir o extraer informacion de capturas, diagramas o documentos escaneados en flujos de trabajo privados.
- Prototipado de asistentes conversacionales en ingles: su ventana de 262.144 tokens permite mantener historiales largos en un solo contexto, siempre que la memoria del runtime lo permita.
- Evaluacion comparativa de modelos "uncensored": util como referencia para medir como la poda y el ajuste Heretic afectan a la tasa de rechazo, la coherencia y la fidelidad factual frente al modelo base.
- Fine-tuning posterior: al publicarse en BF16 safetensors con licencia Apache 2.0, se puede ajustar con LoRA o QLoRA para dominios concretos sin restricciones de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la calidad comparativa, el comportamiento de rechazo, la precision en contexto largo, la precision de vision y el throughput de esta release estan pendientes de medicion.

## Requisitos de hardware

- VRAM estimada en BF16: unos 40,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 48-80 GB para contexto moderado.
- En cuantizacion de 8 bits: aproximadamente 20-22 GB de pesos; en 4 bits, aproximadamente 11-13 GB, aunque el autor no publica ficheros GGUF ni cuantizados.
- GPU recomendadas: A100 80 GB o H100 80 GB para BF16 con contexto largo; A100 40 GB o L40S 48 GB para BF16 con contexto corto; RTX 4090 (24 GB) solo viable con cuantizacion de 8 o 4 bits.
- Cabe en GPU de consumo (RTX 3090/4090, 24 GB) unicamente con cuantizacion agresiva y contexto reducido.
- Opciones de despliegue: transformers nativo (formato publicado), vLLM o TGI si anaden soporte para la arquitectura Gemma 4 MoE podada; llama.cpp u Ollama requeririan conversion a GGUF, no publicada.
- Latencia y throughput: no disponibles; el autor senala que dependen del runtime y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos por token | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma-4-20B-A4.20B-it-Uncensored | 20,09B | ~4,18B (top-10) | 262.144 | Apache 2.0 | Vision incluida, poda REAP, sin benchmarks publicados |
| Gemma-4-20B-A4B-it-Uncensored (companion top-8) | 20,09B | ~3,82B (top-8) | 262.144 | Apache 2.0 | Misma huella en disco, menos expertos activos por token |
| llmfan46/gemma-4-26B-A4B-it-ultra-uncensored-heretic | 25,81B | no disponible | 262.144 | no disponible | Modelo base sin podar, 128 expertos por capa |
| google/gemma-4-26B-A4B-it | 25,81B | no disponible | 262.144 | Gemma Terms of Use | Modelo oficial con filtros de seguridad |

## Limitaciones y advertencias

- No hay benchmarks publicados: la calidad real tras la poda y el cambio de top-8 a top-10 no esta medida, y el autor advierte que ambos cambios alteran el comportamiento generativo.
- Modelo unicamente en ingles; no se documenta soporte multilingue.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la ausencia de evaluaciones de fidelidad tras la poda.
- El ajuste Heretic y la etiqueta "uncensored" implican que el modelo puede generar contenido que el Gemma oficial rechazaria; el operador asume la responsabilidad legal y editorial del uso.
- El contexto de 262.144 tokens es un limite de configuracion; la longitud practica depende de la memoria disponible y del runtime, y no se ha validado la precision en contexto largo.
- Solo se publican pesos BF16 en safetensors; no hay GGUF, AWQ, GPTQ ni otras cuantizaciones oficiales, lo que limita el despliegue en hardware de consumo.
- Aunque la licencia es Apache 2.0, el modelo deriva de Gemma 4 de Google; conviene revisar las condiciones de los terminos de uso de Gemma antes de un despliegue comercial.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nitral-AI/Gemma-4-20B-A4.20B-it-Uncensored
- Variante companion top-8: https://huggingface.co/Nitral-AI/Gemma-4-20B-A4B-it-Uncensored
- Checkpoint base (Heretic): https://huggingface.co/llmfan46/gemma-4-26B-A4B-it-ultra-uncensored-heretic
- Model card oficial de Google: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de calibracion: https://huggingface.co/datasets/mlabonne/open-perfectblend
