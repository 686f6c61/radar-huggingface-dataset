# Xylolabs/Qwen4-35B-A3B-MLX-3bit

## Resumen

Qwen4-35B-A3B-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo Qwen/Qwen4-35B-A3B, publicada por Xylolabs para ejecución local en Apple Silicon. El modelo base es un transformer híbrido de atención lineal y atención dispersa (sparse attention) con arquitectura MoE, desarrollado por el equipo Qwen (Alibaba), orientado a cargas agénticas de largo horizonte y a un contexto nativo de hasta 1.000.000 de tokens. La versión de Xylolabs elimina el codificador de visión y el módulo MTP del modelo original, por lo que es estrictamente texto.

El interés de esta ficha está en que permite ejecutar un MoE de gran tamaño en un Mac con memoria unificada moderada: el archivo pesa 27,8 GB y, según la model card, encaja en equipos de 48 GB o más con ventanas de contexto de 32K a 256K según la máquina. El precio a pagar es una pérdida de fidelidad respecto al BF16 medible en divergencia KL, con una concordancia top-1 del 86,54% en WikiText-2 y del 86,83% en el conjunto held-out, claramente inferior a las variantes de 4, 6 y 8 bits del mismo autor.

La licencia Apache 2.0 y el formato safetensors MLX lo hacen apto para uso comercial, aunque la calidad degradada en 3 bits obliga a validar tareas sensibles antes de llevarlo a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención lineal + atención dispersa y n-gram embeddings (Qwen4) |
| Parametros totales | 55.518.000.128 (según safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (según denominación A3B del modelo base) |
| Longitud de contexto | 1.000.000 de tokens nativo en el modelo base; en esta cuantización la model card indica 32K, 128K o 256K según la memoria del equipo |
| Tipos de cuantizacion | 3 bits (MLX); el autor publica además variantes de 4, 6 y 8 bits |
| Idiomas soportados | no disponible (la model card no detalla la lista; el conjunto de evaluación held-out incluye coreano, código y prosa) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería mlx |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea la arquitectura Qwen4, que combina atención lineal con atención dispersa para reducir el coste de caché y acelerar la inferencia en secuencias largas, e incorpora n-gram embeddings para mejorar la calidad sin incrementar el coste computacional ni la memoria del acelerador. Es un MoE con aproximadamente 3B de parámetros activos sobre un total de 55,5B almacenados, lo que explica la relación entre tamaño en disco y velocidad de decodificación. El contexto nativo alcanza 1.000.000 de tokens. La model card del modelo base menciona post-entrenamiento, pero no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO.

La contribución de Xylolabs es exclusivamente de cuantización: convirtió los pesos de texto a MLX y los cuantizó a 3 bits, omitiendo el codificador de visión y el módulo MTP. La evaluación de fidelidad se realizó en mlx-lm contra la referencia BF16 sobre WikiText-2 (80 chunks), un conjunto de chat (40 chunks) y un held-out de coreano, código y prosa (40 chunks), reportando divergencia KL y concordancia top-1.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento con niveles de esfuerzo de pensamiento (la model card del base menciona "thinking" más conciso y niveles mejor separados); las etiquetas think se gestionan en el prompt del modelo base.
- Generación de código, incluido código para entregables visuales y creativos (frontend, modelado 3D, desarrollo de juegos con herramientas profesionales) según el modelo base.
- Capacidades agénticas de largo horizonte y razonamiento multi-paso.
- Soporte de tool calling y function calling heredado del modelo base (compatible con Transformers, vLLM, SGLang y TokenSpeed en su formato original).
- Capacidades multilingües: no detalladas en la información disponible; el held-out de evaluación incluye coreano.
- Sin visión ni audio: esta cuantización omite explícitamente el codificador de visión.

## Casos de uso

- Asistencia de código en local sobre Mac: el modelo puede autocompletar y refactorizar en un Mac Studio o MacBook Pro con 48 GB o más, aprovechando los 3B de parámetros activos para una decodificación ágil sin depender de la nube.
- Agentes de automatización de tareas largas: con ventanas de 128K o 256K en equipos de 128-256 GB, puede mantener el estado de un flujo agéntico de varios pasos con tool calling, adecuado para pipelines de CI/CD o gestión de incidencias.
- Procesamiento de documentación extensa: análisis y resumen de contratos, informes o bases de código que quepan en 32K-256K tokens, con la ventaja de que los datos no salen del equipo.
- Prototipado y evaluación de arquitecturas MoE: investigadores que necesiten probar el comportamiento de un MoE de 55B con 3B activos en hardware de consumo pueden usar esta cuantización como banco de pruebas barato.
- Generación de texto creativo y prose en local: adecuado para borradores y variaciones donde la fidelidad exacta al BF16 no es crítica, dado el top-1 del 86,83% en el held-out.
- Chat de soporte interno con contexto medio: conversaciones multi-turno de hasta 32K tokens en un Mac mini o MacBook Pro de 48 GB, con la salvedad de validar respuestas en dominios regulados.
- Desarrollo de frontend y prototipos de juego: el modelo base destaca en entregables visuales y creativos; en esta cuantización se puede usar para generar esbozos de código de interfaz antes de revisarlos en un entorno con el modelo completo.

## Benchmarks y rendimiento

Datos de fidelidad de cuantización publicados por el autor (mlx-lm frente a BF16):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 | 7-Q check |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX-8bit | 59,35 GB | 0,026875 | 93,37% | 0,012320 | 0,027814 | 94,05% | 7/7 |
| MLX-6bit | 46,17 GB | 0,029675 | 93,21% | 0,015203 | 0,033112 | 93,65% | 7/7 |
| MLX-4bit | 34,81 GB | 0,053613 | 90,36% | 0,031849 | 0,063852 | 91,72% | 6/7 |
| MLX-3bit | 27,76 GB | 0,116015 | 86,54% | 0,066542 | 0,156930 | 86,83% | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: el archivo ocupa 27,8 GB; se recomienda al menos 48 GB de memoria unificada para dejar margen a la caché KV y al sistema.
- Equipos según la model card: MacBook Pro o Mac mini M4/M5 Max con 48 GB (contexto 32K); MacBook Pro o Mac Studio M4/M5 Max con 64 GB (32K); Mac Studio M5 Max con 128 GB (128K); Mac Studio M5 Ultra con 256 GB (256K).
- GPU dedicadas: no aplica, es un formato MLX para Apple Silicon; no se ejecuta en CUDA sin reconversión.
- Despliegue: mlx-lm (requiere mlx >= 0.32.5 y soporte Qwen4, PR #2140). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen4-35B-A3B-MLX-3bit | 55,5B totales, 3B activos | 32K-256K según equipo (1M nativo en el base) | MLX safetensors, Apple Silicon | Apache 2.0 | Hugging Face, 1083 descargas |
| Xylolabs Qwen4-35B-A3B-MLX-4bit | 55,5B totales, 3B activos | no disponible | MLX safetensors, Apple Silicon | Apache 2.0 | Hugging Face, 34,81 GB |
| Qwen/Qwen4-35B-A3B (BF16) | 55,5B totales, 3B activos | 1.000.000 tokens | Transformers, vLLM, SGLang, TokenSpeed | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo porque no se dispone de datos de benchmarks que permitan contrastarlo con otros MoE de tamaño similar.

## Limitaciones y advertencias

- La cuantización a 3 bits degrada la fidelidad de forma notable: KL de 0,116 en WikiText-2 frente a 0,027 en 8 bits, y top-1 del 86,54% frente al 93,37%.
- El "7-Q check" cae a 6/7, lo que indica que al menos una de las siete preguntas de control no se responde correctamente.
- El modelo es solo texto: se ha eliminado el codificador de visión, por lo que no admite entradas de imagen.
- Se ha omitido el módulo MTP, lo que puede afectar a técnicas de decodificación especulativa del modelo original.
- No se detalla la lista de idiomas soportados; el rendimiento fuera de inglés, chino y coreano no está verificado.
- Riesgo de alucinación inherente a los modelos generativos, agravado por la pérdida de precisión de la cuantización.
- No hay datos publicados de benchmarks de tareas, sesgos ni evaluaciones de seguridad para esta variante.
- Requiere mlx-lm con soporte Qwen4 (PR #2140 aún no fusionado en la información disponible), lo que implica instalar desde una rama de desarrollo.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene validar el comportamiento en dominios regulados antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Pull request de soporte Qwen4 en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud para el modelo base: https://www.qwencloud.com/models/qwen4-35b-a3b
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-3bit/blob/main/BENCHMARKS.md
- CSV de precisión por tamaño: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-3bit/blob/main/accuracy-by-size.csv
