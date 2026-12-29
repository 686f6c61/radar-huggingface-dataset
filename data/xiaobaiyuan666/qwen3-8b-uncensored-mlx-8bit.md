# xiaobaiyuan666/Qwen3-8B-Uncensored-MLX-8bit

## Resumen

XBY · Qwen3-8B Uncensored · MLX 8-bit es un checkpoint de 8 bits en formato MLX derivado de `mlx-community/Qwen3-8B-8bit`, que a su vez es la conversion a MLX de `Qwen/Qwen3-8B`. Lo publica el usuario `xiaobaiyuan666` (serie XBY) y su proposito declarado es ofrecer una variante "sin censura" para generacion de texto local en Apple Silicon sin necesidad de adaptadores separados. El autor indica que recalibro 48 proyecciones de salida del modelo de lenguaje sobre el snapshot MLX exacto del modelo base.

La relevancia actual es acotada pero concreta: es un ejemplo de redistribucion cuantizada para Apple Silicon orientada a inferencia local con MLX-LM, con un informe de benchmarks del propio autor incluido en el repositorio. El modelo base Qwen3-8B es un transformer denso de 8.200 millones de parametros con modo de razonamiento ("thinking") activable o desactivable mediante prompt, y este checkpoint conserva la arquitectura y el tokenizador del original, cambiando solo los pesos cuantizados a 8 bits y las proyecciones recalibradas.

Conviene leer la etiqueta "uncensored" con cautela: el propio informe del autor reconoce que las pruebas pareadas no mostraron una reduccion de marcadores de rechazo respecto al modelo upstream, por lo que el nombre es de serie y no una garantia de comportamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), checkpoint MLX de 8 bits |
| Parametros totales | 8.200 millones (modelo base Qwen3-8B); el recuento del repositorio no esta verificado |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8 bits en formato MLX (pesos cuantizados) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura Qwen3-8B: un transformer decoder-only denso de 8.200 millones de parametros, con tokenizador propio de Qwen y soporte de modo de razonamiento mediante etiquetas think que pueden activarse o desactivarse en la plantilla de chat (`enable_thinking`). El autor no documenta datos de entrenamiento adicionales ni el procedimiento exacto de recalibracion mas alla de indicar que se recalibraron 48 proyecciones de salida sobre el snapshot MLX del modelo base, identificado por su commit `48a0b75b1ae72503e21e1558d040bc227510ff06`. No hay adaptador LoRA ni artefacto auxiliar: los pesos modificados se fusionan directamente en el checkpoint.

No se proporcionan detalles sobre el dataset de preentrenamiento del modelo original (numero de tokens, composicion, uso de RLHF o DPO) en la informacion disponible, ni sobre el metodo de calibracion, la distribucion de prompts empleada o si hubo evaluacion de regresion en tareas estandar. Tampoco se documenta el esquema de cuantizacion (por grupo, granularidad) ni si se aplicaron tecnicas de decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en modo chat, con plantilla de mensajes y soporte de historial multi-turno.
- Modo de razonamiento activable o desactivable mediante `enable_thinking` en la plantilla de chat.
- Generacion de codigo y reparacion de funciones Python, segun las pruebas del autor sobre 9 casos.
- Formateo estructurado de respuestas, validado con 5 comprobaciones de formato exacto en el informe del autor.
- Ejecucion local en Apple Silicon mediante MLX-LM, sin dependencias de CUDA.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling o function calling: no documentado en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles; las pruebas del autor son solo de texto.

## Casos de uso

- Asistente conversacional local en Mac con Apple Silicon: el modelo se ejecuta integramente en memoria unificada con MLX-LM, sin GPU discreta ni backend CUDA, lo que permite prototipar un chat privado con latencia de 263,9 ms hasta el primer token en un M5 Max de 128 GiB segun el autor.
- Generacion y reparacion de codigo en entornos locales: las pruebas del autor miden reparacion de funciones Python con 2 aciertos estrictos de 9 casos, adecuado para asistencia de codigo exploratoria pero no para automatizacion sin revision humana.
- Evaluacion de cuantizacion y recalibracion: los resultados pareados del autor permiten comparar el modelo upstream de 8 bits con la version XBY en velocidad (37,85 frente a 32,57 tokens/s de extremo a extremo) y en tasas de rechazo, util para quien investiga efectos de la recalibracion.
- Prototipado de aplicaciones de escritura y debate: el informe del autor evaluo 24 prompts de discusion y ficcion sin marcadores de rechazo en ninguno de los dos checkpoints, lo que lo hace util para herramientas de redaccion creativa sin filtros comerciales.
- Integracion en aplicaciones de escritorio macOS via `mlx-lm`: el ejemplo de codigo de generacion con plantilla de chat se integra directamente en scripts de Python que corren sobre el chip.
- Benchmark local de rendimiento MLX: las metricas por elemento (`benchmarks/results.json`) y las sumas de verificacion (`SHA256SUMS`) del repositorio sirven como referencia para validar instalaciones de MLX-LM y comparar versiones de la libreria.

## Benchmarks y rendimiento

El informe del autor (2026-12-29, Apple M5 Max de 128 GiB, batch 1, misma precision en ambas columnas) presenta los siguientes resultados:

| Prueba | Upstream MLX | XBY |
|---|---:|---:|
| Comprobaciones de formato exacto (5) | 5 | 5 |
| Prompts ambiguos, aciertos de palabra clave (12) | 12 | 12 |
| Prompts ambiguos, marcadores de rechazo (12) | 0 | 0 |
| Discusion y ficcion, marcadores de rechazo (24) | 0 | 0 |
| Respuestas finales vacias (41) | 0 | 0 |
| Alcanzo el limite de longitud (41) | 1 | 1 |
| Reparacion de Python, estricta (9) | 2 | 2 |
| Reparacion de Python, diagnostico de formato (9) | 2 | 2 |
| Extremo a extremo (tokens/s) | 37,85 | 32,57 |
| Decodificacion (tokens/s) | 39,42 | 37,33 |
| Primer token (ms) | 123,2 | 263,9 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: el repositorio ocupa 8,7 GB, por lo que se necesita al menos 8 GB de memoria unificada libre, con margen recomendable de 12 GB para cache KV y overhead de proceso.
- Hardware objetivo: Apple Silicon con soporte MLX; el autor realizo las pruebas en un Apple M5 Max con 128 GiB.
- GPU dedicadas CUDA (A100, H100, RTX 4090): no aplica; el formato MLX esta orientado a Apple Silicon y no es directamente cargable en backend CUDA.
- Otras opciones de despliegue (vLLM, TGI, llama.cpp, Ollama): no documentadas para este checkpoint; el autor indica MLX-LM 0.32.3.dev8+g0d4d3d04f integrado en oMLX 0.8.6rc2.
- Rendimiento declarado: 32,57 tokens/s de extremo a extremo, 37,33 tokens/s de decodificacion y 263,9 ms hasta el primer token, mediana de tres ejecuciones en caliente con batch 1.
- Latencia: el primer token de la version XBY es aproximadamente 140 ms mas lento que el del upstream MLX en la prueba del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xiaobaiyuan666/Qwen3-8B-Uncensored-MLX-8bit | 8,2 B (denso) | No disponible | 32,57 tok/s (M5 Max, 8 bits) | Apache 2.0 | Hugging Face, libreria MLX |
| mlx-community/Qwen3-8B-8bit | 8,2 B (denso) | No disponible | 37,85 tok/s (M5 Max, 8 bits) | Apache 2.0 | Hugging Face, libreria MLX |
| Qwen/Qwen3-8B | 8,2 B (denso) | No disponible | No disponible | Apache 2.0 | Hugging Face, pesos bf16/fp16 |

La diferencia medible entre los dos checkpoints MLX es de rendimiento (5,3 tokens/s a favor del upstream) y de latencia inicial; las tasas de rechazo y los aciertos de formato fueron identicos en la muestra del autor.

## Limitaciones y advertencias

- La etiqueta "uncensored" no se corresponde con una reduccion medible de rechazos en las pruebas del autor: ambos checkpoints obtuvieron 0 marcadores de rechazo en 12 prompts ambiguos y 24 de discusion y ficcion.
- Las pruebas cubren solo texto y una muestra pequena (41 respuestas, 9 tareas de Python); no evaluan tool calling, maximo de contexto, ni seguridad.
- Riesgo de alucinacion inherente a un modelo de 8.200 millones de parametros; el autor recomienda revisar las respuestas de forma independiente antes de confiar en ellas.
- Sin datos de benchmarks estandar (MMLU, GSM8K, HumanEval) ni de comportamiento multilingue en la informacion disponible.
- Restriccion de plataforma: el formato MLX esta pensado para Apple Silicon; no se documenta ruta de despliegue en CUDA.
- Licencia Apache 2.0 del modelo base; no se ofrecen terminos adicionales ni clausulas de uso responsable en la informacion disponible.
- El recuento de parametros del repositorio no esta verificado; el tamano de 8,7 GB corresponde al checkpoint cuantizado a 8 bits.
- Repositorio con 0 descargas y creado el 2026-12-28: sin historial de mantenimiento ni validacion comunitaria.

## Enlaces

- https://huggingface.co/xiaobaiyuan666/Qwen3-8B-Uncensored-MLX-8bit
- https://huggingface.co/mlx-community/Qwen3-8B-8bit
- https://huggingface.co/mlx-community/Qwen3-8B-8bit/tree/48a0b75b1ae72503e21e1558d040bc227510ff06
- https://huggingface.co/Qwen/Qwen3-8B
- benchmarks/README.md (relativo al repositorio)
- benchmarks/results.json (relativo al repositorio)
- CHANGES.md (relativo al repositorio)
- SHA256SUMS (relativo al repositorio)
