# ZeeoRe/jev-multimodal-qwen3.5-4b

## Resumen

JEV Multimodal Qwen3.5-4B es un modelo multimodal derivado de Qwen/Qwen3.5-4B mediante fine-tuning, publicado por el usuario ZeeoRe. A diferencia de un modelo generativo al uso, está especializado en toma de decisiones y grounding: recibe texto, imágenes y fotogramas de vídeo y devuelve directamente respuestas estructuradas (`choice`, `noul`, `score` y `box`) sin generar tokens de respuesta. El checkpoint nativo en Safetensors fusiona el LoRA de lenguaje en el backbone e incluye un merger visual entrenado, una cabeza de scoring de candidatos, una cabeza de localización de caja única y el procesador asociado.

El modelo se apoya en la arquitectura Qwen3.5 de 4B parámetros y añade componentes específicos para tareas de decisión y localización visual. Su propuesta técnica es interesante porque elimina la decodificación autoregresiva en la salida, lo que reduce la latencia y evita errores de formato en tareas cerradas como clasificación, verificación de afirmaciones o detección de objetos con una sola caja. Requiere el runtime Laya Multimodal incluido en el repositorio para cargarse.

La relevancia actual radica en su enfoque de "system-one" para agentes multimodales: en lugar de razonar paso a paso generando texto, el modelo emite una decisión directa, algo útil en pipelines de producción donde se necesita baja latencia y salidas deterministas. La evaluación nativa reportada cubre 156.377 registros en 27 suites, con un 85,96 % de precisión en decisiones y un 76,43 % de Acc@IoU ≥ 0,5 en localización de caja única.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-4B) con merger visual, cabeza de scoring de candidatos y cabeza de localización de caja única |
| Parametros totales | 4.541.396.997 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en este repositorio; existe una versión GGUF con cuantizaciones enlazada en la model card |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint nativo); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de 4B parámetros, y se adapta mediante fine-tuning con LoRA de lenguaje fusionado en el backbone. Sobre esa base se añaden tres componentes entrenados: un merger visual que proyecta las representaciones de imagen y vídeo al espacio del modelo de lenguaje, una cabeza de scoring de candidatos para tareas de elección y una cabeza de localización de caja única que devuelve coordenadas normalizadas en `[0, 1]` junto con una confianza de localización. La salida no se genera token a token: el modelo produce directamente las respuestas estructuradas, lo que elimina la decodificación autoregresiva en la fase de respuesta.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de alineación como RLHF o DPO. Sí se indica que la verificación de la fusión del LoRA cubrió texto en inglés y chino, localización de imágenes y vídeo. El pipeline declarado en el Hub es "other", coherente con el uso de un runtime propio (Laya Multimodal) en lugar de las interfaces estándar de transformers.

## Capacidades

- Toma de decisiones cerradas: devuelve `choice` (elección única entre candidatos), `noul` (juicio sí/no) y `score` (puntuación ordenada) sin generar tokens de respuesta.
- Grounding visual: devuelve una caja única (`box`) con coordenadas normalizadas en `[0, 1]` y una confianza de localización.
- Entrada multimodal: acepta texto, imágenes y fotogramas de vídeo.
- Multilingüe limitado a inglés y chino, tanto en texto como en las tareas de verificación de fusión.
- Integración con agentes mediante el runtime Laya Multimodal (`MultimodalAgent`), con soporte de instrucciones por tarea en el diccionario de entrada.
- Inferencia en GPU (`device='cuda:0'`) o CPU (`device='cpu'`).
- No se documenta soporte de tool calling, function calling ni modo de razonamiento extendido (thinking) en la información disponible.

## Casos de uso

- Clasificación de tickets de soporte: el modelo recibe el texto del mensaje y devuelve una etiqueta `choice` o un juicio `noul` sobre si concierne a una categoría concreta (por ejemplo, disputa de facturación), como muestra el ejemplo de la model card. Es adecuado porque la salida estructurada evita post-procesado y errores de formato.
- Moderación de contenido con verificación de afirmaciones: dada una imagen y una afirmación, el modelo emite un `noul` indicando si la afirmación es consistente con la imagen, útil en pipelines de revisión automática donde se necesita baja latencia.
- Localización de objetos en imágenes de producto: la cabeza `box` devuelve una caja normalizada con confianza, aplicable a recortes automáticos, verificación de catálogo o control de calidad visual en una sola pasada.
- Enrutamiento de consultas en agentes multimodales: el modelo decide a qué herramienta o flujo enviar una petición (`choice`) sin generar texto intermedio, lo que reduce el coste por decisión en arquitecturas de agentes.
- Análisis de fotogramas de vídeo para detección de eventos: al aceptar fotogramas como entrada, puede puntuar (`score`) o clasificar (`noul`) escenas concretas en tareas de vigilancia o revisión de contenido.
- Evaluación de calidad de respuestas en pipelines de RLHF: el modelo puede actuar como scorer (`score`) de pares respuesta-contexto, aprovechando su salida directa y su soporte bilingüe inglés/chino.
- Sistemas de atención al cliente bilingües (en/zh): clasificación y enrutamiento de mensajes en los dos idiomas soportados con un único checkpoint.

## Benchmarks y rendimiento

| Metrica | Resultado | Conjunto |
|---|---|---|
| Precisión en decisiones | 85,96 % | 1.624 decisiones en splits de desarrollo |
| Acc@IoU ≥ 0,5 en caja única | 76,43 % | 19.965 cajas anotadas |
| Cobertura de evaluación nativa | 156.377 registros en 27 suites | Evaluación nativa v8.2 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card enlaza a una tabla comparativa de cuantizaciones GGUF con precisión y tamaño de descarga, pero los valores concretos no están incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 4.541.396.997 parámetros en safetensors, la inferencia en fp16 requeriría del orden de 9-10 GB solo para pesos, más el overhead del merger visual y las cabezas; el tamaño del repositorio es de 18,3 GB, lo que sugiere pesos en precisión superior a fp16 o componentes adicionales.
- GPU recomendadas: no disponible en la documentación. Por tamaño, cabría en GPUs consumer de gama alta (RTX 4090 de 24 GB) en fp16 o cuantizado; en GPUs de datacenter como A100 o H100 el margen sería amplio.
- Cabe en GPU consumer: previsiblemente sí en RTX 4090 o superiores en fp16; en GPUs de 12-16 GB requeriría cuantización (existe versión GGUF).
- Opciones de despliegue: runtime Laya Multimodal incluido en el repositorio (`python -m pip install './jev-multimodal-qwen3.5-4b/runtime[multimodal]'`); soporte de CPU y CUDA. No se documenta compatibilidad con vLLM, TGI, llama.cpp u Ollama en la información disponible; la versión GGUF podría habilitar llama.cpp, pero no se confirma.
- Latencia y throughput estimados: no disponible. La ausencia de generación de tokens de respuesta sugiere latencia inferior a la de un modelo generativo equivalente, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JEV Multimodal Qwen3.5-4B | 4,54 B | no disponible | Multimodal de decisión y grounding sin generación de tokens | Apache 2.0 | Hugging Face (ZeeoRe) |
| Qwen/Qwen3.5-4B (base) | ~4 B | no disponible | LLM generativo multimodal | no disponible en la informacion | Hugging Face (Qwen) |
| Versión GGUF de JEV Multimodal Qwen3.5-4B | 4,54 B | no disponible | Mismo modelo cuantizado | Apache 2.0 | Hugging Face (ZeeoRe) |

No se dispone de datos de benchmarks comparativos frente a alternativas de la misma categoría (modelos multimodales de decisión o grounding de ~4B). La comparativa con Qwen3.5-4B base es estructural: el modelo JEV sustituye la generación autoregresiva por cabezas de decisión y localización, a costa de perder capacidades generativas abiertas.

## Limitaciones y advertencias

- El modelo no genera texto libre: solo produce `choice`, `noul`, `score` y `box`. No es adecuado para tareas de generación, resumen o diálogo abierto.
- Idiomas limitados a inglés y chino; no hay soporte documentado para castellano ni otros idiomas.
- La localización visual se restringe a una única caja por imagen (`box`), por lo que no cubre detección de múltiples objetos.
- La longitud de contexto no está documentada, lo que dificulta planificar despliegues con entradas largas.
- Requiere el runtime Laya Multimodal propietario del repositorio; no se confirma compatibilidad con ecosistemas estándar (transformers, vLLM, TGI).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor no es el desarrollador original de Qwen3.5; conviene validar el comportamiento en el dominio propio antes de usarlo en producción.
- Riesgo de alucinación en las decisiones: no hay documentación sobre calibración de las puntuaciones de confianza ni sobre tasas de error por clase.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B puede tener condiciones adicionales que no se detallan en la información disponible; conviene revisar la licencia del modelo base.
- Los datos de evaluación provienen del propio autor y no se han verificado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZeeoRe/jev-multimodal-qwen3.5-4b
- Versión GGUF y tabla de cuantizaciones: https://huggingface.co/ZeeoRe/jev-multimodal-qwen3.5-4b-GGUF#accuracy-and-download-size
- Evaluación nativa (referenciada en la model card): evaluation/native-v8.2.json
- Verificación de fusión (referenciada en la model card): merge-verification.json
- Modelo base: Qwen/Qwen3.5-4B (Hugging Face)
