# RaspizdAI/petuh-2.1

## Resumen

petuh-2.1 es un modelo de lenguaje causal de tipo Llama, desarrollado por RaspizdAI, con aproximadamente 108,9 millones de parámetros (dato real de los safetensors). Se trata de un ajuste fino completo (SFT) del modelo RaspizdAI/petuh-2.0, cuyo objetivo principal es corregir el colapso de razonamiento que sufría la versión base: esta generaba bucles interminables de etiquetas think en inglés y alucinaciones burocráticas ante cualquier prompt. La versión 2.1 elimina por completo ese comportamiento y restaura un diálogo directo en ruso.

El modelo está diseñado exclusivamente para ruso y para inferencia ultraligera en local, experimentación en el borde y como banco de pruebas educativo para modelos pequeños. Su arquitectura es un transformer LlamaForCausalLM de 14 capas, con 12 cabezas de consulta y 4 de clave-valor (GQA), SwiGLU y RMSNorm, con un vocabulario de 16.384 tokens mediante un tokenizador BPE personalizado. La longitud de contexto es de 1.536 tokens.

Es relevante ahora porque demuestra que un ajuste fino de apenas 6 minutos en una única T4 puede recuperar un modelo de ~100M que había colapsado, y porque corrige además la estructura de pesos y el config.json para que funcione directamente con transformers y llama.cpp. Publicado bajo licencia Apache 2.0, con variantes GGUF oficiales, está pensado para escenarios de recursos muy limitados más que para cargas de producción reales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (14 capas, 12 cabezas Q / 4 KV con GQA, SwiGLU, RMSNorm) |
| Parámetros totales | 108.943.104 (~109M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.536 tokens (max_position_embeddings) |
| Tipos de cuantización | FP16 (safetensors), F16 y Q8_0 (GGUF) |
| Idiomas soportados | Ruso (ru) únicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only de la familia Llama, con 14 capas, 12 cabezas de atención para consulta y 4 para clave-valor (atención con consultas agrupadas, GQA), activación SwiGLU y normalización RMSNorm. El vocabulario es de 16.384 tokens con un tokenizador BPE personalizado. La longitud máxima de posición es de 1.536 tokens. Se partió de los pesos del modelo base petuh-2.0, normalizando las claves añadiendo el prefijo estándar `model.` y parcheando el config.json con `model_type: "llama"` y `architectures: ["LlamaForCausalLM"]` para garantizar compatibilidad directa con transformers y llama.cpp.

El ajuste fino fue completo (SFT) con enmascaramiento de pérdida solo en la completación (los tokens del prompt del usuario se marcan con -100), de modo que los gradientes solo actualizan las respuestas del asistente. Se usaron dos conjuntos de datos: OpenAssistant/oasst1 filtrado estrictamente a `lang == "ru"` (pares humano-asistente escritos por personas) y d0rj/alpaca-cleaned-ru filtrado para excluir bloques de código, listas markdown y salidas largas. Los hiperparámetros fueron: tasa de aprendizaje 3e-5 con programación coseno y 50 pasos de calentamiento, 3 épocas, tamaño de lote efectivo 32 (16 × 2 de acumulación de gradiente), precisión mixta FP16 con pesos maestros en FP32, decaimiento de peso 0,01 y longitud máxima de secuencia de 350 tokens durante el SFT. El entrenamiento se realizó en una única NVIDIA Tesla T4 (16 GB) en Google Colab, con un tiempo aproximado de 6 minutos y un coste inferior a 0,10 USD.

## Capacidades

- Generación de texto conversacional breve y directo en ruso, orientado a respuestas cortas.
- Seguimiento básico de instrucciones y pregunta-respuesta simple.
- Plantilla de chat ChatML (etiquetas `im_start` / `im_end`).
- Inferencia ultrarrápida en CPU y dispositivos de borde gracias a su tamaño de ~109M de parámetros.
- Compatibilidad nativa con transformers mediante `AutoModelForCausalLM`.
- Compatibilidad con llama.cpp, Ollama y LM Studio a través de los GGUF oficiales (F16 y Q8_0).
- Soporte de diálogo multiturno limitado, según declara el propio autor.
- No soporta persona, memoria persistente, tool calling, function calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Experimentación educativa con modelos pequeños: sirve para estudiar cómo un SFT de apenas 6 minutos corrige un colapso de razonamiento en un modelo de ~100M, comparando la versión base 2.0 con la 2.1.
- Chat local en hardware de bajos recursos: con ~208 MB en FP16 y unos 350-500 MB de RAM/VRAM, puede ejecutarse en una Raspberry Pi o en un portátil antiguo para conversaciones cortas en ruso.
- Pruebas de integración de pipelines de transformers: al tener el config.json y las claves de pesos corregidos, permite validar flujos de carga, plantillas de chat y generación con `apply_chat_template` sin parcheos adicionales.
- Benchmarking de recuperación tras colapso: útil como caso de referencia para medir la eficacia de técnicas de filtrado de datos y enmascaramiento de pérdida en modelos pequeños.
- Prototipado de asistentes de dominio muy acotado en ruso: para respuestas breves y directas en demostraciones o pruebas de concepto, sin exigir conocimiento factual.
- Evaluación de cuantización GGUF en llama.cpp: los ficheros F16 y Q8_0 permiten comparar calidad y velocidad en CPU y en GPUs de gama baja.
- Docencia sobre tokenizadores BPE personalizados: su vocabulario de 16k tokens y la nota sobre el pre-tokenizador por defecto en llama.cpp sirven para ilustrar problemas de conversión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El campo model-index de la model card está vacío.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~350-500 MB en FP16; el fichero en disco ocupa ~208 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el entrenamiento se hizo en una NVIDIA Tesla T4 (16 GB), pero la inferencia cabe en GPUs mucho menores.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (por ejemplo, GTX 1050, RTX 2060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), llama.cpp, Ollama, LM Studio y text-generation-inference (etiqueta presente en el repo).
- Muestreo recomendado por el autor: temperature 0,2-0,3, top_p 0,9, repetition_penalty 1,15, token de parada `im_end`.
- Latencia y throughput: no disponibles de forma medida; por el tamaño del modelo se espera inferencia en CPU en el orden de decenas de tokens por segundo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| RaspizdAI/petuh-2.1 | ~109M | 1.536 | Ruso | Apache 2.0 | Ajuste fino de petuh-2.0; sin benchmarks publicados |
| RaspizdAI/petuh-2.0 | ~100M (según model card) | No disponible | Ruso | Apache 2.0 | Modelo base; sufre colapso de razonamiento con bucles think en inglés |
| Alternativas de ~100M (por ejemplo, variantes TinyLlama o Qwen pequeños) | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Solo admite ruso; el inglés y otros idiomas quedan fuera de alcance.
- Con ~109M de parámetros es físicamente incapaz de conocimiento factual fiable, lógica compleja, matemáticas de varios pasos o programación.
- Riesgo alto de alucinación en consultas enciclopédicas o de conocimiento del mundo.
- Diálogo multiturno, seguimiento de instrucciones y consciencia de contexto limitados según el propio autor; sin soporte de persona ni memoria persistente.
- Longitud de contexto reducida (1.536 tokens) y entrenamiento con secuencias de solo 350 tokens, lo que limita conversaciones largas.
- No apto para cargas de asistente en producción.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no ofrece garantías de calidad para tales fines.
- El tokenizador BPE personalizado de 16k puede comportarse de forma distinta en llama.cpp al usar el pre-tokenizador BPE por defecto.
- El repositorio registra 0 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria prácticamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RaspizdAI/petuh-2.1
- Variante GGUF oficial: https://huggingface.co/RaspizdAI/petuh-2.1-gguf
- Modelo base: https://huggingface.co/RaspizdAI/petuh-2.0
- Dataset OpenAssistant/oasst1: https://huggingface.co/datasets/OpenAssistant/oasst1
- Dataset d0rj/alpaca-cleaned-ru: https://huggingface.co/datasets/d0rj/alpaca-cleaned-ru
