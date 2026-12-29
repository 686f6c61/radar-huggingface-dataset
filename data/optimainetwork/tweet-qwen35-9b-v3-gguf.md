# optimainetwork/tweet-qwen35-9b-v3-GGUF

## Resumen
Tweet writer v3 es un ajuste fino (fine-tune) de Qwen/Qwen3.5-9B desarrollado por optimainetwork, distribuido unicamente en formato GGUF y orientado a la generacion de publicaciones para X (antes Twitter) con estilo humano. Convierte una idea breve y tosca (un "spark") en un post natural, abarcando tonos cotidianos, humoristicos o tristes, posts largos de 120 a 200 palabras e hilos numerados de cuatro partes (1/4 a 4/4).

El modelo parte del checkpoint Qwen3.5-9B (9.197.093.888 parametros segun los metadatos del Hub) y ha sido entrenado con QLoRA SFT seguido de DPO, fusionando limpiamente las 248 capas LoRA (248/248). El objetivo es resolver un problema concreto de estilo: los textos generados por LLM suelen resultar genericos y detectables como artificiales, por lo que este fine-tune se optimiza de forma explicita frente a detectores humano-vs-IA.

Su relevancia practica es acotada: se publico el 29 de diciembre de 2026, cuenta con 0 descargas y 0 likes, y esta pensado para los proveedores comunitarios de OptimAI Router que lo ejecutan en Ollama. El repo ocupa 5,8 GB y solo incluye una cuantizacion Q4_K_M (5.780.090.368 bytes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-9B (fine-tune QLoRA + DPO); arquitectura interna no disponible mas alla de la del modelo base |
| Parametros totales | 9.197.093.888 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo es un fine-tune del checkpoint Qwen/Qwen3.5-9B (`c2r2`) mediante QLoRA SFT seguido de DPO, con las 248 capas LoRA fusionadas (248/248) y posterior conversion a GGUF en cuantizacion Q4_K_M. El runtime declarado corresponde al renderer y parser `qwen3.5` de Ollama o llama.cpp con soporte para Qwen3.5.

Los datos de entrenamiento combinan publicaciones publicas curadas (Bluesky, con un holdout de evaluacion de X publica mantenido estrictamente separado) y pares de preferencia humano-vs-IA para la fase DPO. Se indica que Qwen/Qwen3.8-27B se uso unicamente como juez de calidad offline y extractor de ideas durante la preparacion del dataset. La evaluacion se realizo sobre 71 sparks reservados (`eval_71`) frente a posts humanos reales, con un ensemble detector `v1` de tres modelos (ModernBERT + DeBERTa v3 Large + RoBERTa) y DualDet-v3-9B de EcoGPT; puntuaciones mas altas significan mayor parecido a texto humano.

## Capacidades
- Generacion de texto en ingles con estilo de publicacion en X: tonos cotidianos, humoristicos, tristes y posts largos de 120 a 200 palabras.
- Generacion de hilos numerados de cuatro partes (1/4 a 4/4).
- Control de tono, longitud y formato mediante instruccion del usuario y un system prompt propio.
- Fidelidad a los hechos de la idea original (sin inventar cifras, fechas, URLs ni @handles, segun el prompt del autor).
- Conversacional (`conversational` en los tags) con compatibilidad con endpoints.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento; la model card instruye a desactivar elthinking.

## Casos de uso
- Redaccion automatizada de borradores de posts para X: a partir de una idea breve, el modelo produce un texto entre 120 y 200 palabras con un tono natural, reduciendo el trabajo de reescritura por parte del creador.
- Creacion de hilos estructurados: genera hilos numerados 1/4 a 4/4 listos para publicar, con la coherencia entre partes que se evaluo en el conjunto `eval_71` (83,3 % de acierto en hilo).
- Gestion comunitaria de cuentas: produce variantes con distinto tono (cotidiano, humoristico, triste) para cuentas con multiples publicaciones diarias y necesidad de evitar repetir una misma plantilla.
- Integracion en proveedores de OptimAI Router: pensado para corredores comunitarios que sirven el modelo con Ollama a traves de la configuracion Modelfile del autor.
- Prototipado de flujos de copywriting: util como generador de borradores previos a revision humana en equipos que quieren evaluar la naturalidad frente a detectores de texto IA.
- Experimentacion con tecnicas de deteccion y anti-deteccion: sirve como caso de estudio controlado para comparar estilos humanos y generados usando el propio pipeline de evaluacion publicado (`v1` y DualDet).

## Benchmarks y rendimiento

| Modelo | `v1` overall | DualDet gz5 | DualDet pg41 | DualDet human % | DualDet raw AI % | long all-pass (facts) | thread all-pass |
|---|---:|---:|---:|---:|---:|---:|---:|
| Tweets humanos reales | 59,5 % | 93,4 % | 94,8 % | 57,5 % | 2,1 % | no disponible | no disponible |
| OptimAI Tweet v2 (4B) | 53,8 % | 94,0 % | 95,4 % | 54,8 % | 3,4 % | no disponible | no disponible |
| OptimAI Tweet v3 (9B, este modelo) | 68,9 % | 96,8 % | 97,3 % | 62,9 % | 2,3 % | 83,3 % (100,0 %) | 83,3 % |

Datos extraidos de la model card sobre 71 sparks reservados (`eval_71`). No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) para este modelo.

## Requisitos de hardware
- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 5.780.090.368 bytes (5,78 GB en disco), por lo que se necesita del orden de 6-8 GB de VRAM o memoria unificada para cargarlo con margen de contexto.
- GPU recomendadas: no se indican en la model card. Por tamano de cuantizacion, cabria en GPUs consumer de gama media-alta (12-16 GB o superiores) y en GPUs de datacenter A100, H100 o similares; no se aportan mediciones.
- Cabe en GPU consumer: si, dado el tamano del archivo (5,8 GB); no se especifican modelos concretos probados por el autor.
- Opciones de despliegue: Ollama 0.40.21 o posterior (probado en 0.40.21) con renderer y parser `qwen3.5`, o llama.cpp con soporte de Qwen3.5.
- Latencia y throughput estimados: no disponible.
- Parametros de generacion recomendados: `temperature 0.72`, `top_k 40`, `top_p 0.95`, `min_p 0.05`, `repeat_penalty 1.08`, `num_predict 1024`, stop `<|im_end|>`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (`v1` overall) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OptimAI Tweet v3 (9B, este modelo) | 9.197.093.888 | no disponible | 68,9 % | apache-2.0 | GGUF Q4_K_M (Ollama/llama.cpp) |
| OptimAI Tweet v2 (4B) | no disponible (etiquetado 4B) | no disponible | 53,8 % | no disponible | no disponible en esta ficha (referenciado como preferible en tono formal) |
| Tweets humanos reales (referencia) | n/a | n/a | 59,5 % | n/a | n/a |
| Qwen/Qwen3.5-9B (modelo base) | no disponible en esta ficha | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de generacion de posts para redes sociales en la informacion proporcionada.

## Limitaciones y advertencias
- Tono formal: el modo `formal` de este checkpoint 9B sigue dependiendo de ejemplos sinteticos antiguos (97,2 % raw AI en DualDet `origin`, 47,9 % en `v1`). Para posts formales o corporativos el autor recomienda `optimai-tweet-v2:4b-q4_k_m`.
- Veracidad: como escritor creativo, puede inventar lineas extra o invertir un detalle en prompts largos; hay que revisar los borradores antes de publicar.
- Lenguaje: la card advierte de que una pequena parte del entrenamiento contiene palabrotas casuales leves, por lo que tonos fuertes pueden incluir tacos en ingles.
- Bucles de repeticion: con `repeat_penalty 1.0` pueden producirse bucles de repeticion de una sola palabra en prompts largos; es necesario fijar `repeat_penalty 1.08`.
- Idioma: el modelo esta declarado solo para ingles (`en`); el rendimiento en castellano no esta evaluado ni soportado oficialmente.
- Restricciones de uso: licencia Apache 2.0 (permite uso comercial), pero el autor prohibe explicitamente usar el modelo para enganar, suplantar a personas reales o gestionar cuentas falsas.
- Dependencia del system prompt: el modelo espera su propio system prompt; en Ollama, un system message del llamador reemplaza el del Modelfile, lo que puede degradar el estilo.
- Estado del repo: 0 descargas y 0 likes, con publicacion reciente (29 de diciembre de 2026); no hay garantia de mantenimiento ni validacion independiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/optimainetwork/tweet-qwen35-9b-v3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Detector de evaluacion (DualDet-v3-9B, solo evaluacion): https://huggingface.co/ecogpt/dualdet-v3-9b
- Sitio del proveedor del detector: https://ecogpt.com
