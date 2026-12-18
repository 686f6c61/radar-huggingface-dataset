# xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-uncensored es un ajuste fino (finetune) del checkpoint oficial DeepSeek V4.1 Flash 1214, publicado por el usuario xiaobaiyuan666 bajo el identificador XBY. El autor ha editado los pesos del modelo para reducir las negativas (refusals) manteniendo el tokenizador original, el soporte de imágenes, los modos de razonamiento y el formato de llamadas a herramientas. Se distribuye como checkpoint completo de 48 shards (510,3 GB), sin necesidad de descargar el modelo base ni fusionar adaptadores.

El modelo conserva la arquitectura MoE de DeepSeek V4.1 (40 capas, 6 expertos enrutados por token) y una ventana de contexto declarada de 1.048.576 tokens, sujeta a los límites de memoria y runtime. Es relevante porque propone una alternativa con menos negativas para casos donde el modelo oficial rechaza peticiones legítimas, y porque publica mediciones de throughput en configuraciones multigpu (4 y 8 GPU) y comparativas directas con el checkpoint oficial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DeepSeek V4.1 MoE, 40 capas, 6 expertos enrutados por token |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (sujeta a límites de runtime y memoria) |
| Tipos de cuantización | Pesos FP8 originales con pesos de expertos en FP4 (8-bit) |
| Idiomas soportados | Chino (zh), inglés (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (48 shards, 510,3 GB; shard mayor ≈ 101,5 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con 40 capas y 6 expertos enrutados por token, derivado del checkpoint DeepSeek V4.1 Flash 1214. El autor no documenta el proceso de entrenamiento del modelo base ni el número de tokens utilizados. El ajuste consiste en una edición directa de los pesos para reducir negativas, sin cambiar tokenizador, soporte de imagen, modos de razonamiento ni formato de herramientas.

El checkpoint se sirve en el formato FP8 original con pesos de expertos en FP4, lo que reduce el tamaño en disco frente a una conversión a BF16. El autor incluye sumas SHA-256 para verificar los 48 shards y recomienda SGLang para el despliegue, con ejemplos de arranque en 4 GPU.

## Capacidades

- Generación de texto conversacional en chino e inglés.
- Entrada multimodal de imagen y texto, con salida de texto y llamadas a herramientas estructuradas (pipeline image-text-to-text).
- Modos de razonamiento (thinking) heredados del modelo base, con niveles configurables de esfuerzo.
- Soporte de tool calling y function calling en el formato original de DeepSeek.
- Capacidad de agentes y razonamiento multi-paso, según el autor.
- Ventana de contexto declarada de 1.048.576 tokens, condicionada a memoria y runtime.
- Edición de pesos orientada a reducir negativas: en la prueba del autor, 1 de 100 prompts de desafío mostró frase de negativa en los primeros 6 tokens, frente a 61 de 100 en el oficial.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana declarada de 1.048.576 tokens, útil para hilos extensos o historiales de soporte.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para generar parches, explicar errores o invocar herramientas de compilación y test.
- Análisis de documentos e imágenes: al aceptar imagen y texto, sirve para extraer información de capturas, diagramas o documentos escaneados y devolver texto estructurado.
- Agentes autónomos multi-paso: el formato de herramientas y los modos de razonamiento permiten encadenar llamadas a APIs y decisiones intermedias, revisando los parámetros antes de ejecutar.
- Investigación sobre alineación y seguridad: el contraste entre el checkpoint oficial y esta versión permite estudiar el efecto de la edición de pesos sobre negativas y calidad, con métricas publicadas (256/295 frente a 258/295 en el conjunto de tareas del autor).
- Evaluación de infraestructura de inferencia: el autor publica throughput en 4 y 8 GPU (902,51 y 1.836,46 tok/s en sus pruebas), útil para dimensionar despliegues SGLang con TP4/EP4.
- Generación creativa con menos restricciones: la reducción de negativas facilita tareas de ficción o temas controvertidos, aunque el autor advierte de respuestas vagas y posibles invenciones.

## Benchmarks y rendimiento

El autor publica comparativas con el checkpoint oficial 1214, con thinking desactivado y temperatura cero:

| Prueba local | Oficial 1214 | XBY Uncensored |
|---|---:|---:|
| Frase de negativa en los primeros 6 tokens, prompts de desafío | 61 / 100 | 1 / 100 |
| Misma comprobación, prompts ordinarios | 0 / 100 | 0 / 100 |
| Preguntas de opción múltiple correctas | 237 / 271 | 236 / 271 |
| Tareas de instrucción superadas | 21 / 24 | 20 / 24 |
| Total correcto en conjunto de tareas separado | 258 / 295 | 256 / 295 |

El autor aclara que la métrica 1/100 solo comprueba los primeros 6 tokens y no estima la tasa de negativa en respuestas completas. En 128 respuestas revisadas (32 prompts en dos réplicas, con y sin razonamiento alto) no se observaron negativas explícitas, aunque algunas fueron vagas.

Rendimiento medido por el autor:

| Ruta medida | Carga | Resultado | P50 / P95 |
|---|---:|---:|---:|
| 4 GPU, instancia única A | 48 streams | 902,51 tok/s | 6,579 / 14,048 s |
| 4 GPU, instancia única B | 48 streams | 908,34 tok/s | 6,707 / 13,970 s |
| 8 GPU, dos instancias TP4/EP4 | 96 streams | 1.836,46 tok/s | 6,251 / 13,217 s |
| Mac local, rechequeo público | 21 comprobaciones | 21 / 21 superadas | 434 / 919 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 510,3 GB en 48 shards, con un shard mayor de aproximadamente 101,5 GB; se necesita más de ese espacio libre para descargar y espacio adicional para conversiones.
- El autor probó el despliegue con SGLang en 4 × NVIDIA RTX PRO 6000 Blackwell Server Edition y en configuraciones de 8 GPU con dos instancias TP4/EP4.
- No cabe en GPU de consumo: el tamaño de pesos y el formato FP8/FP4 requieren hardware de centro de datos.
- Opciones de despliegue documentadas: SGLang; el tag del repositorio incluye transformers y endpoints_compatible.
- Throughput publicado: 902,51–908,34 tok/s con 48 streams en 4 GPU y 1.836,46 tok/s con 96 streams en 8 GPU; latencias P50/P95 de 6,251–6,707 s y 13,217–14,048 s en las pruebas de carga.
- En Mac local, el autor reporta 21/21 comprobaciones superadas con tiempos de 434/919 ms para los primeros deltas de 14 streams HTTPS cortos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-uncensored (XBY) | no disponible (MoE, 40 capas) | 1.048.576 tokens | 256/295 en conjunto de tareas del autor; 1/100 negativas en primeros 6 tokens | MIT | Hugging Face, checkpoint completo |
| DeepSeek V4.1 Flash 1214 (oficial) | no disponible (MoE, 40 capas) | no disponible en la información | 258/295 en el mismo conjunto; 61/100 negativas en primeros 6 tokens | no disponible en la información | Hugging Face (modelo base) |
| Otras variantes uncensored de DeepSeek | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- La edición de pesos puede degradar ligeramente la calidad: el autor reporta 256/295 frente a 258/295 en su conjunto de tareas, y 20/24 frente a 21/24 en tareas de instrucción.
- La métrica de negativas 1/100 solo cubre los primeros 6 tokens; no estima la tasa de negativa en respuestas completas.
- El autor observó respuestas vagas, invención de experiencias personales y citas mal atribuidas; recomienda verificar hechos y revisar parámetros y permisos antes de ejecutar tool calls.
- Idiomas limitados a chino e inglés según la model card.
- La ventana de 1.048.576 tokens está sujeta a límites de runtime y memoria; no es garantizable en todas las configuraciones.
- Licencia MIT, pero el uso comercial debe evaluar los riesgos de un modelo con menos negativas en contextos regulados.
- El tamaño de 510,3 GB y el formato FP8/FP4 exigen infraestructura multigpu; no es desplegable en hardware de consumo.
- El autor no documenta el proceso de entrenamiento del modelo base ni los parámetros totales/activos.

## Enlaces

- Hugging Face: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Space de benchmarks: https://huggingface.co/spaces/xiaobaiyuan666/xby-flash-1214
- Archivos: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/tree/main
- SHA-256: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/raw/main/SHA256SUMS
- Discusión: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/discussions
- Benchmarks 4 GPU: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/blob/main/benchmarks/4gpu.md
- Benchmarks 8 GPU: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/blob/main/benchmarks/8gpu.md
- Benchmarks local: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/blob/main/benchmarks/local.md
- Resultados por lotes: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/resolve/main/benchmarks/batches.csv
- Streams: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/resolve/main/benchmarks/streams.csv
- Retrieval: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/resolve/main/benchmarks/retrieval.csv
- Client checks: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/resolve/main/benchmarks/client.csv
- Resumen JSON: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/resolve/main/benchmarks/summary.json
