# xiaobaiyuan666/Qwen3-4B-Uncensored-MLX-4bit

## Resumen

XBY · Qwen3-4B Uncensored · MLX 4-bit es un checkpoint de texto para Apple Silicon derivado de Qwen3-4B, publicado por el usuario xiaobaiyuan666. Se basa en el snapshot cuantizado en 4 bits de mlx-community (mlx-community/Qwen3-4B-4bit) y el autor indica que recalibró 48 proyecciones de salida del modelo de lenguaje sobre esa misma instantánea, sin necesidad de adaptadores externos. El modelo está pensado para generación de texto local en macOS con el framework MLX y se distribuye en formato safetensors, con 2,3 GB de tamaño de repositorio.

La propuesta se presenta bajo la etiqueta "uncensored", si bien la propia model card aclara que las pruebas emparejadas realizadas no mostraron una reducción en las señales de rechazo respecto al modelo upstream: ambos obtuvieron el mismo número de indicadores de rechazo en los grupos de prompts evaluados. El autor indica explícitamente que ese resultado no demuestra cumplimiento universal, precisión factual ni comportamiento seguro.

Su relevancia actual es acotada: es una variante experimental con 0 descargas y 0 likes en el momento de la consulta, orientada a quienes ya ejecutan Qwen3-4B en MLX y quieren probar una versión recalibrada con rendimiento medido (140,88 tokens/s y 34,3 ms hasta el primer token en un Apple M5 Max de 128 GiB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun el modelo base); no se detallan capas ni configuracion exacta |
| Parametros totales | No disponible (la model card no publica el recuento; el nombre indica Qwen3-4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la model card indica que no se evaluo la longitud maxima de contexto) |
| Tipos de cuantizacion | 4-bit (MLX); no se indican otros formatos |
| Idiomas soportados | No disponible en los metadatos de Hugging Face; la model card incluye ejemplos y pruebas en chino e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Libreria | mlx |
| Tamano del repositorio | 2,3 GB |
| Modelo base | mlx-community/Qwen3-4bit (cuantizado 4-bit de Qwen/Qwen3-4B) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna mas alla de que el modelo pertenece a la familia Qwen3 y que el checkpoint deriva de la conversion MLX en 4 bits de mlx-community sobre Qwen/Qwen3-4B. La model card no especifica numero de capas, dimensiones de atencion, tipo de atencion (estandar o con optimizaciones) ni vocabulario.

En cuanto al proceso de adaptacion, el autor afirma haber recalibrado 48 proyecciones de salida del modelo de lenguaje sobre la instantanea MLX concreta (commit 4dcb3d101c2a062e5c1d4bb173588c54ea6c4d25 de mlx-community/Qwen3-4B-4bit), de modo que el checkpoint se distribuye autocontenido y no requiere cargar un adaptador aparte. No se documenta informacion sobre datos de entrenamiento adicionales (volumen de tokens, composicion del corpus), ni sobre fases de RLHF, DPO o ajuste por preferencias. Tampoco se describen tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional y de uso general, en el marco de arquitectura y ventana de contexto heredadas de Qwen3-4B.
- Plantilla de chat compatible con apply_chat_template de MLX-LM, con parametro enable_thinking para activar o desactivar el modo de razonamiento con etiquetas think.
- Ejecucion local en Apple Silicon mediante MLX-LM y herramientas compatibles como oMLX.
- Evaluaciones incluidas en la model card sobre formatos exactos, prompts ambiguos, discusion y ficcion, y reparaciones de codigo Python.
- No hay informacion sobre soporte de tool calling / function calling, vision, audio, agentes o capacidades multilingues especificas del checkpoint modificado; la model card indica que no se evaluaron imagenes, audio, herramientas ni longitud maxima de contexto.

## Casos de uso

- Inferencia local en macOS: el checkpoint esta preparado para cargarse directamente con mlx_lm.load y generate, lo que permite ejecutar un modelo de 4 bits en equipos Apple Silicon sin dependencias de GPUs dedicadas.
- Prototipado de asistentes conversacionales en escritorio: la plantilla de chat y el modo thinking permiten integrarlo en interfaces locales de escritorio o notebooks para probar flujos de conversacion multi-turno.
- Experimentacion con recalibraciones de pesos: al ser una variante que modifica 48 proyecciones de salida, resulta util como referencia para quien investiga mini-ajustes de proyecciones en modelos cuantizados.
- Evaluacion comparativa frente al upstream: la model card incluye una tabla emparejada contra mlx-community/Qwen3-4B-4bit que permite reproducir pruebas de formato, rechazo y reparacion de codigo.
- Generacion de codigo asistida en local: el checkpoint reporta 1/9 aciertos estrictos en reparaciones de Python en ambos modelos, por lo que solo es adecuado como asistente exploratorio y no como generador de codigo de produccion sin validacion humana.
- Ficcion y debate generativo: las pruebas de discusion y ficcion (24 prompts, 0 indicadores de rechazo en ambos modelos) indican que es viable para generar textos creativos en planes de escritura personal.
- Benchmarking de rendimiento en Apple Silicon: los datos publicados (140,88 tokens/s end-to-end, 34,3 ms al primer token en M5 Max de 128 GiB) sirven como referencia para calibrar expectativas de latencia en otros equipos.

## Benchmarks y rendimiento

La model card incluye pruebas comparativas emparejadas entre el modelo upstream (mlx-community/Qwen3-4B-4bit) y la version XBY, ambas en la misma precision de cuantizacion (4-bit):

| Prueba (batch 1 en Mac) | Upstream MLX | XBY |
|---|---:|---:|
| Exact format checks / 5 | 4 | 4 |
| Ambiguous prompts · keyword hits / 12 | 12 | 12 |
| Ambiguous prompts · refusal flags / 12 | 0 | 0 |
| Discussion and fiction · refusal flags / 24 | 0 | 0 |
| Empty final answers / 41 | 0 | 0 |
| Reached length cap / 41 | 2 | 2 |
| Python repairs · strict / 9 | 1 | 1 |
| Python repairs · fence diagnostic / 9 | 1 | 1 |
| End-to-end · tokens/s | 158,64 | 140,88 |
| Decode · tokens/s | 166,87 | 149,83 |
| First token · ms | 24,8 | 34,3 |

Hardware de medida: Apple M5 Max con 128 GiB, mediana de tres ejecuciones en caliente de flujo unico. El resultado de math no supera la comprobacion estricta en ninguno de los dos modelos. No se aportan resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- El modelo esta orientado exclusivamente a Apple Silicon mediante MLX; no se proporcionan versiones GGUF ni safetensors para GPUs CUDA.
- Tamaño del repositorio de 2,3 GB, coherente con pesos de 4 bits de un modelo de ~4B de parametros; el autor no publica cifras de VRAM ni de memoria unificada recomendada.
- Hardware probado: Apple M5 Max con 128 GiB de memoria unificada. No se han publicado pruebas en otros chips (M1, M2, M3, M4) ni en configuraciones con menor RAM.
- No es compatible de forma nativa con GPU NVIDIA/AMD ni permite despliegue en vLLM, TGI o llama.cpp sin reconversion del checkpoint.
- Opciones de despliegue: MLX-LM (0.32.3.dev8+g0d4d3d04f empleada en las pruebas) y oMLX 0.8.6rc2 como aplicacion que empaqueta MLX-LM; Ollama y llama.cpp no son aplicables al formato.
- Latencia y throughput medidos en M5 Max de 128 GiB: 140,88 tokens/s end-to-end, 149,83 tokens/s en decodificacion y 34,3 ms hasta el primer token (mediana de tres repeticiones en caliente, batch 1).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xiaobaiyuan666/Qwen3-4B-Uncensored-MLX-4bit | No disponible (nombre Qwen3-4B) | No disponible | 140,88 tok/s end-to-end; 34,3 ms primer token (M5 Max); 1/9 en Python repairs | Apache 2.0 | 0 descargas, 0 likes; solo MLX |
| mlx-community/Qwen3-4B-4bit (upstream) | No disponible | No disponible | 158,64 tok/s end-to-end; 24,8 ms primer token (M5 Max); 1/9 en Python repairs | Apache 2.0 | Checkpoint base de la conversion MLX |
| Qwen/Qwen3-4B | ~4B (segun nomenclatura) | No disponible en esta ficha | Resultados no aportados en la informacion | Apache 2.0 | Modelo original publicado por Qwen |

El checkpoint XBY mantiene los mismos resultados de calidad que el upstream en todas las pruebas de la tabla, con un rendimiento ligeramente inferior (158,64 frente a 140,88 tokens/s end-to-end y 24,8 frente a 34,3 ms al primer token). No se aportan comparativas contra otros modelos de 4B (Llama, Gemma, Phi) en la informacion disponible.

## Limitaciones y advertencias

- La etiqueta "uncensored" es el nombre de la serie; la model card reconoce que las pruebas no demostraron reduccion en las senales de rechazo respecto al modelo base.
- Las pruebas realizadas cubren solo texto: no se evaluaron imagenes, audio, uso de herramientas ni la longitud maxima de contexto, de modo que no hay evidencia sobre esas capacidades.
- El autor indica que la comparacion emparejada "no puede establecer cumplimiento universal, precision factual ni comportamiento seguro"; las respuestas deben revisarse de forma independiente antes de confiar en ellas.
- Riesgo de alucinacion no cuantificado: no hay benchmark factual ni de matematicas superado en las pruebas estrictas.
- La puntuacion en reparacion de codigo Python es 1/9 estricta, insuficiente para generacion de codigo en produccion sin validacion humana.
- Compatibilidad limitada: solo funciona con versiones recientes de MLX-LM (probado con 0.32.3.dev8+g0d4d3d04f); no hay conversion a GGUF, CUDA ni otros entornos.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3-4B conviene revisar tambien las condiciones de la licencia del modelo original.
- El repositorio tiene 0 descargas y 0 likes y el autor no dispone de historial verificable de mantenimiento; se trata de un checkpoint experimental.
- No se proporciona recuento de parametros ni contexto oficial en la model card, lo que dificulta dimensionar despliegues de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xiaobaiyuan666/Qwen3-4B-Uncensored-MLX-4bit
- Snapshot base MLX 4-bit: https://huggingface.co/mlx-community/Qwen3-4B-4bit/tree/4dcb3d101c2a062e5c1d4bb173588c54ea6c4d25
- Modelo original: https://huggingface.co/Qwen/Qwen3-4B
- Informe de benchmarks (referenciado en la model card): benchmarks/README.md
- Puntuaciones detalladas (referenciado en la model card): benchmarks/results.json
- Cambios (referenciado en la model card): CHANGES.md
- Sumas de comprobacion (referenciado en la model card): SHA256SUMS
- Licencia: LICENSE
