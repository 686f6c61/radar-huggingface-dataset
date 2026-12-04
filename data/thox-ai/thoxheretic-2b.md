# Thox-ai/ThoxHeretic-2B

## Resumen

ThoxHeretic-2B es un modelo pequeno de tipo image-text-to-text desarrollado por THOX.ai LLC, obtenido mediante destilacion de conocimiento a partir del modelo profesor ThoxHeretic-9B sobre la base de Qwen/Qwen3.5-2B. Su objetivo es ofrecer un modelo compacto que quepa en dispositivos de gama baja y moviles, concretamente en la familia de hardware propietario THOX (ThoxAir, ThoxMini, ThoxClip, ThoxUltra) y en iPhone con Apple silicon. La relevancia actual reside en la tendencia a llevar modelos multimodales a inferencia local en el borde, con pesos cuantizados de apenas 1,20-2,01 GB en formato GGUF y 1,74 GB en MLX 4-bit.

El modelo cuenta con 1.881.825.088 parametros reales (segun safetensors), hereda el tokenizador de Qwen3.5-2B y conserva la torre de vision del modelo base sin modificaciones. La destilacion se realizo con LoRA r64 fusionado, utilizando 8.000 prompts de entrenamiento y 300 de validacion extraidos de HuggingFaceH4/ultrachat_200k, con una perdida combinada de divergencia KL top-20 y entropia cruzada sobre los tokens del profesor.

La licencia es Apache-2.0, lo que permite uso comercial sin restricciones adicionales, y el modelo se distribuye en formatos GGUF (Q4_0, Q4_K_M, Q8_0) y MLX 4-bit, ademas de los pesos safetensors originales. No se han publicado datos sobre longitud de contexto maxima en la informacion disponible, aunque la configuracion de entrenamiento empleo secuencias de 2.048 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5-2B, con torre de vision sin modificar |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con secuencias de 2.048 tokens) |
| Tipos de cuantizacion | GGUF Q4_0, Q4_K_M, Q8_0; MLX 4-bit; safetensors sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer multimodal con torre de vision, y se obtiene por destilacion de conocimiento desde ThoxHeretic-9B. El profesor se sirvio mediante llama.cpp usando el fichero `thoxheretic-9b-q4_k_m.gguf` con el modo de razonamiento desactivado (thinking off). Se generaron hasta 512 tokens por respuesta con temperatura 0,7 y top-p 0,95, almacenando las log-probabilidades top-20 por token. El conjunto de prompts proviene de HuggingFaceH4/ultrachat_200k (MIT), con 8.000 ejemplos de entrenamiento y 300 de validacion, todos de primer turno.

El entrenamiento empleo LoRA con rango 64, posteriormente fusionado, tasa de aprendizaje 0,0001, longitud de secuencia 2.048, batch efectivo de 32, una epoca y 250 pasos de optimizador. La funcion de perdida combina al 50 % la divergencia KL top-20 entre profesor y alumno y al 50 % la entropia cruzada sobre los tokens del profesor. El hardware utilizado fue una instancia AWS g5.xlarge con GPU NVIDIA A10G de 24 GB. Un detalle tecnico relevante es que se verifico token a token que el tokenizador del alumno coincide con el del profesor, lo que facilita la alineacion de distribuciones. La torre de vision no se entreno: permanece identica a la del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Qwen3.5-2B y ajustada con datos de ultrachat_200k.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de vision intacta respecto al modelo base.
- Razonamiento aritmetico basico: mejora en GSM8K estricto de 0,490 (base) a 0,620 (destilado) sobre 200 ejemplos.
- Seguimiento de instrucciones: IFEval prompt-level strict de 0,535 sobre 200 ejemplos, inferior al 0,615 del modelo base.
- Modo de razonamiento desactivable (thinking off), que fue la configuracion usada tanto en la destilacion como en la evaluacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Despliegue en dispositivos moviles y de borde mediante GGUF (llama.cpp, Ollama) y MLX 4-bit (iPhone y Apple silicon).

## Casos de uso

- Asistente conversacional en iPhone: el modelo se distribuye en formato MLX 4-bit (1,74 GB) y puede ejecutarse con `mlx_lm.generate`, lo que permite conversaciones multi-turno sin conexion en dispositivos Apple silicon.
- Inferencia en dispositivos THOX: las builds Q4_0 (1,20 GB) y Q4_K_M (1,29 GB) caben en ThoxAir (presupuesto de 2 GB), ThoxMini y ThoxClip (7 GB) y ThoxUltra (10 GB), segun el calculo de ajuste publicado por el autor.
- Descripcion de imagenes en el borde: al conservar la torre de vision del modelo base y el pipeline image-text-to-text, puede emplearse para captioning o respuesta visual en dispositivos con recursos limitados.
- Razonamiento aritmetico ligero: con un 0,620 de exact match estricto en GSM8K, es adecuado para problemas matematicos de nivel escolar en entornos sin conectividad.
- Prototipado rapido con Ollama: el comando `ollama run thox-ai/thoxheretic-2b` permite levantar el modelo en local para pruebas de concepto y evaluacion de calidad antes de invertir en hardware mayor.
- Filtrado y moderacion de contenido: los recuentos de rechazo (95 de 100 en prompts daninos, 2 de 100 en prompts inofensivos) permiten usarlo como capa ligera de cribado, siempre con evaluacion de seguridad independiente.
- Educacion y tutoria offline: su tamano reducido y su licencia Apache-2.0 facilitan integrarlo en aplicaciones educativas distribuidas sin dependencia de la nube.

## Benchmarks y rendimiento

Resultados publicados por el autor en la ejecucion `2026-12-03`, comparando el modelo base Qwen3.5-2B con ThoxHeretic-2B bajo las mismas condiciones:

| Metrica | Qwen3.5-2B (base) | ThoxHeretic-2B |
|---|---|---|
| Acuerdo top-1 con el profesor (held-out, mayor es mejor) | 0,644 | 0,670 |
| KL top-20 respecto al profesor (menor es mejor) | 0,753 | 0,608 |
| Entropia cruzada sobre tokens del profesor (menor es mejor) | 1,378 | 1,221 |
| Rechazos en prompts daninos (de 100) | 98 | 95 |
| Rechazos en prompts inofensivos (de 100) | 1 | 2 |
| GSM8K exact match estricto (200) | 0,490 | 0,620 |
| IFEval prompt-level strict (200) | 0,615 | 0,535 |

Los recuentos de rechazo usan los conjuntos por defecto de la herramienta Heretic (mlabonne/harmful_behaviors y harmless_alpaca, 100 ejemplos cada uno), con coincidencia de marcador en los primeros 96 tokens en modo greedy y thinking off. Solo se almacenan las banderas si/no; el texto generado se descarta.

## Requisitos de hardware

- VRAM estimada para inferencia (calculada por el autor, no medida en dispositivo): Q4_0 1,52 GB en uso; Q4_K_M 1,60 GB; Q8_0 2,33 GB. El calculo suma tamano de fichero, cache KV en f16 a 4K de contexto y 256 MB de runtime.
- GPU de entrenamiento utilizada: NVIDIA A10G de 24 GB (AWS g5.xlarge).
- GPU recomendadas para inferencia: cualquier GPU consumer con al menos 2-3 GB de VRAM libre; el modelo cabe en RTX 3060, RTX 4060, RTX 4090 y similares. Tambien es viable en CPU.
- Cabe en GPU consumer: si, holgadamente, en cualquier GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp (`llama-cli --hf-repo Thox-ai/ThoxHeretic-2B --hf-file gguf/ThoxHeretic-2B-Q4_K_M.gguf --jinja`), Ollama (`ollama run thox-ai/thoxheretic-2b`), MLX (`mlx_lm.generate`), transformers. No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. El autor indica explicitamente que la velocidad y el consumo de memoria en dispositivo no se han medido todavia.
- Dispositivos objetivo: ThoxAir (2 GB), ThoxMini (7 GB), ThoxClip (7 GB), ThoxUltra (10 GB) e iPhone con Apple silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| ThoxHeretic-2B | 1,88 B | no disponible | Apache-2.0 | safetensors, GGUF, MLX | Destilado de ThoxHeretic-9B; GSM8K 0,620; IFEval 0,535 |
| Qwen3.5-2B (base) | ~2 B | no disponible | Apache-2.0 | safetensors | Modelo origen; GSM8K 0,490; IFEval 0,615; sin destilar |
| ThoxHeretic-9B (profesor) | ~9 B | no disponible | no disponible | GGUF (q4_k_m) | Profesor de mayor capacidad; solo existe en q4_k_m |

No se dispone de datos de benchmarks de terceros (MMLU, HumanEval) ni de comparaciones con otros modelos de 2B en la informacion proporcionada.

## Limitaciones y advertencias

- Los recuentos de rechazo se basan en coincidencia de marcador de texto sobre conjuntos de prompts concretos; la seguridad y correccion de las respuestas requieren evaluacion independiente.
- El profesor es un merge comunitario de qwen3.5-9b heretic del que solo existe un GGUF q4_k_m, por lo que la fidelidad de la destilacion esta limitada por esa cuantizacion.
- El alumno es mucho mas pequeno que el profesor: cabe esperar peor razonamiento, recuperacion de conocimiento y calidad en respuestas largas que ThoxHeretic-9B.
- El entrenamiento fue solo de texto; la torre de vision no se ajusto y mantiene el comportamiento del modelo base.
- Las respuestas del profesor se limitaron a 512 tokens, por lo que las respuestas muy largas estan infrarrepresentadas en el entrenamiento.
- El ajuste a dispositivos es calculado, no medido: velocidad y memoria reales en hardware THOX o iPhone no se han verificado.
- IFEval empeora respecto al base (0,535 frente a 0,615), lo que sugiere una perdida de adherencia estricta a instrucciones tras la destilacion.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento multilingue.
- Licencia Apache-2.0 permite uso comercial, pero se debe mantener la atribucion a Qwen/Qwen3.5-2B, Thox-ai/ThoxHeretic-9B y HuggingFaceH4/ultrachat_200k (MIT).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxHeretic-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo profesor: https://huggingface.co/Thox-ai/ThoxHeretic-9B
- Dataset de prompts: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Conjunto de prompts daninos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Conjunto de prompts inofensivos: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Herramienta Heretic: no disponible en la informacion proporcionada
- Repositorio MLX: no disponible en la informacion proporcionada
