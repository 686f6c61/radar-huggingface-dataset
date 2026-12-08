# Xylolabs/Qwen3.8-27B-Uncensored-MLX-8bit

## Resumen

Qwen3.8-27B-Uncensored-MLX-8bit es una version modificada y cuantizada del modelo Qwen/Qwen3.8-27B, publicada por el usuario Xylolabs (la model card referencia internamente la cuenta hletrd). Se trata de un finetune del modelo base de Qwen al que se le ha aplicado una tecnica de "abliteration": la direccion de rechazo (refusal direction) se ha eliminado directamente de los pesos, de modo que el modelo deja de rehusar peticiones que el modelo original rechazaria. Ademas, los pesos se han convertido al formato MLX y cuantizado a 8 bits para su ejecucion en hardware Apple Silicon mediante la libreria mlx-lm.

El modelo es exclusivamente de texto: la torre de vision y la capa MTP (multi-token prediction) del modelo base se han eliminado en la conversion. Cuenta con 26.895.993.856 parametros (aproximadamente 27B) y un tamano de repositorio de 28,6 GB en safetensors. La arquitectura declarada en los tags es qwen3_5, lo que sugiere una variante de la familia Qwen3.5, aunque no se detalla la composicion interna en la informacion disponible.

Su relevancia es doble: por un lado, ofrece una via para ejecutar un modelo de ~27B en equipos Apple Silicon con memoria unificada, gracias a la cuantizacion 8-bit y a la integracion con MLX; por otro, el caracter "uncensored" lo hace atractivo para casos de investigacion sobre alineamiento y seguridad, aunque conlleva riesgos evidentes de uso irresponsable. La licencia es Apache 2.0 y el modelo se publico el 26 de noviembre de 2026, con una actualizacion el 6 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tag qwen3_5); sin torre de vision ni capa MTP en esta conversion |
| Parametros totales | 26.895.993.856 (~27B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 256K segun hardware (80K con 48 GB, 121K con 4-bit en 36 GB) |
| Tipos de cuantizacion | 8-bit (MLX); existe variante 4-bit publicada por el mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (repo de 28,6 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla del tag qwen3_5 y de la referencia al modelo base Qwen/Qwen3.8-27B. Se sabe que el modelo original es un transformer de aproximadamente 27B parametros con capacidades multimodales (torre de vision) y una capa de multi-token prediction (MTP), ambas eliminadas en esta conversion para dejar unicamente el modelo de texto.

El proceso de creacion combina tres pasos: (1) eliminacion de la direccion de rechazo de los pesos (abliteration), (2) conversion al formato MLX para mlx-lm y (3) cuantizacion a 8 bits. No se especifican en la informacion proporcionada los datos de entrenamiento originales del modelo base, el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO. Tampoco se documenta el metodo exacto de abliteration empleado (por ejemplo, extraccion de la direccion de rechazo mediante diferencias de activaciones entre prompts daninos y benignos).

La model card reporta metricas de fidelidad de la cuantizacion frente a los pesos BF16 del propio modelo: KL de 0,000354 en WikiText-2, 0,000327 en Chat y 0,000250 en held-out, con top-1 de 99,26%, 99,31% y 99,06% respectivamente. En la prueba de 7 preguntas, el modelo 8-bit acierta 7/7, igual que el BF16.

## Capacidades

- Generacion de texto conversacional y de proposito general, heredada del modelo base Qwen3.8-27B.
- Modo de razonamiento (thinking) activado por defecto; puede desactivarse con la opcion de plantilla de chat enable_thinking: false.
- Capacidad multilingue: no documentada explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible (el modelo base Qwen suele soportarlo, pero no se verifica aqui).
- Capacidades de agente y razonamiento multi-paso: no documentadas en la informacion disponible.
- Vision: no soportada (torre de vision eliminada en la conversion).
- Respuestas sin rechazo por sesgo de seguridad: el modelo ha sido abliterated, por lo que no aplica el filtro de rechazo del modelo original.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar el comportamiento de un LLM sin la direccion de rechazo, comparando respuestas con el modelo base para analizar que tipos de peticiones se aceptan y como varia la calidad. Es adecuado por su caracter abliterated y su fidelidad de cuantizacion documentada.
- Despliegue local en Apple Silicon: con 28,58 GB en 8-bit, cabe en un Mac Studio con 48 GB o mas de memoria unificada y permite ejecutar un modelo de ~27B sin GPU dedicada, usando mlx-lm. Ideal para desarrolladores que trabajan en macOS y quieren inferencia local de calidad.
- Generacion de texto creativo sin restricciones: escritura de ficcion, guiones o contenido que el modelo base rechazaria por politicas de seguridad. Adecuado por el caracter uncensored, aunque requiere revision humana.
- Procesamiento de documentos largos: con hasta 256K tokens de contexto en configuraciones de 64 GB o mas, permite resumir o extraer informacion de contratos, informes o libros completos en una sola pasada.
- Prototipado de asistentes conversacionales: la plantilla de chat y el modo thinking permiten construir dialogos multi-turno con razonamiento explicito, util para demos y pruebas de concepto en local.
- Analisis de contenido sensible en entornos controlados: investigacion en ciberseguridad, moderacion o analisis de discurso que requiera que el modelo no bloquee temas delicados, siempre con supervision y dentro de un marco etico y legal.
- Evaluacion de tecnicas de cuantizacion: las metricas KL y top-1 publicadas lo convierten en un caso de referencia para comparar perdida de calidad entre 4-bit y 8-bit en MLX.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion frente a los pesos BF16 del propio modelo, no benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.).

| Metrica | WikiText-2 | Chat | Held-out | Prueba 7 preguntas |
|---|---:|---:|---:|---:|
| KL divergence | 0,000354 | 0,000327 | 0,000250 | - |
| Top-1 agreement | 99,26% | 99,31% | 99,06% | 7/7 (BF16: 7/7) |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 28,58 GB para la variante 8-bit; 16,81 GB para la variante 4-bit del mismo autor.
- Hardware recomendado segun la model card: Mac Studio M5 Max (40 nucleos GPU) con 48, 64 o 128 GB de memoria unificada; Mac Studio M5 Ultra con 96, 256 o 512 GB.
- Contexto alcanzable segun memoria: 80K con 48 GB, 121K con 4-bit en 36 GB, 256K con 64 GB o mas.
- Cabe en GPU consumer: no en el sentido tradicional (NVIDIA/AMD); esta pensado para Apple Silicon con memoria unificada. No se documenta soporte para CUDA.
- Opciones de despliegue: mlx-lm (version 0.32.2 segun la model card), con comandos mlx_lm.generate y mlx_lm.chat. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.8-27B-Uncensored-MLX-8bit | ~27B | hasta 256K | MLX 8-bit | Apache 2.0 | Abliterated, solo texto, Apple Silicon |
| hletrd/Qwen3.8-27B-Uncensored-MLX-4bit | ~27B | hasta 121K (36 GB) | MLX 4-bit | Apache 2.0 | Misma familia, menor huella (16,81 GB) |
| Qwen/Qwen3.8-27B (base) | ~27B | no disponible | safetensors BF16 | Apache 2.0 | Modelo original con vision y MTP, con filtros de rechazo |

No se dispone de datos de benchmarks de capacidad para comparar el rendimiento real frente a alternativas de otros fabricantes; la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- El modelo ha sido abliterated: no aplica filtros de rechazo, por lo que puede generar contenido danino, ilegal o eticamente cuestionable. No es apto para produccion sin moderacion adicional.
- Riesgo elevado de alucinacion, comun en modelos de esta escala y agravado por la falta de benchmarks de capacidad publicados.
- Solo texto: no procesa imagenes ni audio (torre de vision eliminada).
- Idiomas soportados no documentados; el rendimiento fuera del ingles y el chino (idiomas habituales de Qwen) es incierto.
- La cuantizacion 8-bit introduce una perdida minima pero medible (KL ~0,0003, top-1 ~99%), aceptable para la mayoria de usos pero no identica al BF16.
- Requiere hardware Apple Silicon; no hay soporte documentado para CUDA, lo que limita su uso en servidores tradicionales.
- El contexto maximo depende de la memoria disponible: en configuraciones de 48 GB se reduce a 80K tokens.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin filtros de seguridad puede acarrear responsabilidades legales segun la jurisdiccion; se recomienda revision legal.
- El autor del repo (Xylolabs) y la cuenta referenciada en la model card (hletrd) no coinciden, lo que conviene verificar antes de confiar en la procedencia de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
- Benchmarks del autor: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- Variante 4-bit: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit
