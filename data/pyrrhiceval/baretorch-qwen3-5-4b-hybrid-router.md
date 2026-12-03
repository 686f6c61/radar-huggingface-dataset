# PyrrhicEval/BareTorch-Qwen3.5-4B-Hybrid-Router

## Resumen

BareTorch-Qwen3.5-4B-Hybrid-Router es un modelo enrutador (router) desarrollado por PyrrhicEval, construido mediante ajuste fino completo del backbone BareTorch-Qwen3.5-4B-Hybrid de Model Rampage. No genera texto ni responde al prompt: su unica funcion es emitir una puntuacion continua de facilidad (easiness) en el rango [0, 1], de modo que un orquestador externo pueda derivar las peticiones sencillas a un modelo barato y las dificiles a uno mas potente. Se publica bajo licencia Apache 2.0 y esta etiquetado como text-classification en Hugging Face.

El modelo se apoya en la arquitectura hibrida de la familia BareTorch (32 capas, d_model=2560, combinacion de CS-LRAD y atencion completa), disenada para ingerir contextos largos con gran rapidez, lo que lo hace adecuado como clasificador previo en pipelines de enrutamiento. El ajuste se realizo en bf16 sobre todas las ponderaciones (sin LoRA), con una cabeza de pooling del ultimo token seguida de dropout, una capa lineal de 2560 a 1 y una sigmoide.

Su relevancia practica es acotada pero concreta: permite reducir costes de inferencia en sistemas multi-modelo al evitar enviar consultas triviales a modelos grandes. El autor advierte que el modelo mide bien la facilidad pero no la dificultad, y que su precision se concentra en el rango aproximado de 0,45 a 1,00.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (CS-LRAD + atencion completa), backbone BareTorch-Qwen3.5-4B-Hybrid, 32 capas, d_model=2560 |
| Parametros totales | no disponible (repo de 16,2 GB en bf16, consistente con un backbone de ~4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1536 tokens (truncado manteniendo inicio y final) |
| Tipos de cuantizacion | no disponible (entrenado y publicado en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere trust_remote_code) |

## Arquitectura y entrenamiento

El modelo parte del backbone BareTorch-Qwen3.5-4B-Hybrid, una arquitectura hibrida de 32 capas con d_model=2560 que combina mecanismos CS-LRAD (sequence mixing sin kernel, compatible con GEMM puro) y capas de atencion completa. Sobre ese backbone se anade una cabeza de clasificacion: pooling del ultimo token, Dropout(0.1), Linear(2560 → 1) y activacion sigmoide, que produce la puntuacion de easiness. El modelo utiliza position_ids explicitos de estilo M-RoPE con forma (3, batch, seq).

El entrenamiento consistio en un ajuste fino de todas las ponderaciones en bf16 (sin LoRA) con funcion de perdida BCEWithLogitsLoss. Los datos provienen de etiquetas oracle de RouterBench y de pseudo-etiquetas generadas por un modelo profesor (ejecucion pseudo-only). El mejor checkpoint se selecciono en el paso 6500, con una precision de easiness del 0,8945 en el top-20 % de RouterArena. La evaluacion se realizo sobre el conjunto completo de RouterArena (8400 ejemplos) usando las puntuaciones de acierto de anthropic/claude-haiku-5.5, deepseek/deepseek-v4-flash y google/gemini-3.7-flash.

## Capacidades

- Estimacion de facilidad: emite un unico escalar continuo en [0, 1] por prompt, donde valores altos indican mayor facilidad.
- Enrutamiento de modelos: pensado para integrarse en orquestadores que deciden entre modelos baratos y modelos potentes.
- Procesamiento rapido de contexto largo: la arquitectura del backbone permite ingerir prompts extensos con baja latencia.
- Entrada unica: acepta un solo prompt de usuario envuelto en la plantilla de chat del modelo.
- Sin generacion de texto: no responde al prompt ni produce contenido; es exclusivamente un clasificador de regresion.
- Sin soporte documentado de tool calling, agentes, vision, audio ni modo thinking.
- Multilingue: no disponible (no se especifican idiomas).

## Casos de uso

- Enrutamiento coste-eficiencia en produccion: un orquestador consulta primero al router; si la puntuacion de easiness supera un umbral (por ejemplo, 0,7), la peticion se envia a un modelo pequeno y barato, reservando el modelo grande para el resto. Reduce el coste medio por consulta en sistemas multi-modelo.
- Clasificacion previa en pipelines de atencion al cliente: las consultas triviales (saludos, FAQ basicas) se derivan a un modelo ligero, mientras que las incidencias complejas van a un modelo con mayor capacidad de razonamiento.
- Filtrado de colas de evaluacion: en plataformas de evaluacion de modelos, el router permite separar rapidamente los ejemplos faciles de los dificiles para priorizar la revision manual o el uso de modelos de referencia solo en los casos complejos.
- Optimizacion de costes en generacion de codigo: las peticiones de autocompletado o snippets simples se enrutan a un modelo compacto, y las tareas de refactorizacion o depuracion compleja a un modelo de mayor tamano.
- Triaje en sistemas de retrieval-augmented generation: antes de lanzar una consulta RAG costosa, el router estima la facilidad de la pregunta y evita recuperacion y generacion extensas en casos que un modelo pequeno puede resolver sin contexto adicional.
- Control de calidad y monitorizacion: registrar la distribucion de puntuaciones de easiness a lo largo del tiempo para detectar cambios en la dificultad del trafico entrante y ajustar umbrales o capacidad de infraestructura.
- Investigacion sobre enrutamiento: servir como componente reproducible en experimentos de RouterArena y RouterBench para comparar estrategias de enrutamiento entre modelos.

## Benchmarks y rendimiento

Los unicos datos numericos publicados en la informacion disponible son los siguientes:

| Metrica | Valor |
|---|---|
| RouterArena top-20 % easiness accuracy (mejor checkpoint, paso 6500) | 0,8945 |
| Conjunto de evaluacion | RouterArena completo (8400 ejemplos) |
| Rango de mayor precision | ~0,45 a 1,00 |

El autor indica que el modelo acierta al empujar los ejemplos faciles hacia la parte alta de la distribucion (buenos resultados en los cortes de 0,9, 0,8 y 0,7) pero falla al agrupar los ejemplos mas dificiles en la parte baja. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, lo cual es esperable al tratarse de un clasificador y no de un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB en bf16 para un backbone de ~4B parametros, mas el overhead de activaciones con secuencias de hasta 1536 tokens; en fp16 seria similar.
- Cuantizacion: no se documentan pesos cuantizados (GGUF, AWQ, GPTQ); el repositorio se distribuye en bf16 con codigo personalizado, lo que limita las opciones de cuantizacion estandar.
- GPU recomendadas: A100 40 GB, H100 o L40S para despliegues de alto throughput; una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente para inferencia en bf16 de una sola instancia.
- GPU de consumo: cabe en GPUs consumer con 12 GB o mas de VRAM en bf16, siempre que se cargue con transformers y trust_remote_code.
- Opciones de despliegue: transformers con AutoModel y trust_remote_code; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y la naturaleza de clasificador con salida personalizada ("easiness") complica su integracion en servidores de inferencia genericos.
- Latencia y throughput: no disponibles; el autor afirma que la arquitectura del backbone permite ingerir contextos largos con gran rapidez, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de enrutamiento en la documentacion proporcionada. A modo de referencia estructural, se puede contrastar con el backbone del que deriva:

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| BareTorch-Qwen3.5-4B-Hybrid-Router | ~4B (no confirmado) | 1536 | Regresion de easiness | Apache 2.0 |
| BareTorch-Qwen3.5-4B-Hybrid (base) | ~4B (no confirmado) | no disponible | Modelo generativo | no disponible |
| Routers basados en clasificadores ligeros (BERT, DeBERTa) | 0,1-0,5B | 512 | Clasificacion de dificultad | variable |

No se han publicado comparativas directas con otros routers en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo generativo: no responde al prompt; usarlo como tal produce resultados invalidos.
- Precision asimetrica: mide bien la facilidad pero falla al estimar la dificultad; por debajo de ~0,45 las puntuaciones no son fiables.
- Ventana de contexto limitada a 1536 tokens, con truncado que conserva inicio y final; prompts mas largos pueden perder informacion intermedia relevante.
- Entrenado con pseudo-etiquetas de un modelo profesor, lo que puede heredar sesgos y errores del profesor.
- Idiomas soportados no documentados; el rendimiento fuera del ingles (si el entrenamiento fue mayoritariamente en ingles) es incierto.
- Requiere trust_remote_code y codigo personalizado, lo que implica riesgos de seguridad y mantenimiento en produccion.
- No se documentan pesos cuantizados ni soporte para servidores de inferencia estandar, lo que dificulta el despliegue a gran escala.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el backbone deben verificarse de forma independiente.
- Riesgo de deriva: los umbrales de enrutamiento calibrados con un conjunto concreto pueden no generalizar a otros dominios o distribuciones de trafico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PyrrhicEval/BareTorch-Qwen3.5-4B-Hybrid-Router
- Modelo base: https://huggingface.co/model-rampage/BareTorch-Qwen3.5-4B-Hybrid
- Web de Model Rampage: https://www.model-rampage.com/
- Repositorio RouterArena: https://github.com/RouteWorks/RouterArena
- Repositorio BareTorch: https://github.com/martin-kbcc/baretorch
- Paper citado (BareTorch, Kovacevic Buvinic, 2026): https://github.com/martin-kbcc/baretorch
