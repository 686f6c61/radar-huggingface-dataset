# Xylolabs/Qwen4-35B-A3B-GGUF

## Resumen
Qwen4-35B-A3B es un modelo de lenguaje multimodal (texto e imagen) de tipo MoE disperso, desarrollado por el equipo Qwen y publicado con el identificador Qwen/Qwen4-35B-A3B. La ficha analizada corresponde a la cuantización GGUF de Xylolabs, denominada Xylolabs/Qwen4-35B-A3B-GGUF, pensada para su ejecución con llama.cpp y con el cabezal MTP incorporado en cada archivo principal.

El modelo utiliza la arquitectura Qwen4, que combina atención lineal con atención dispersa y embeddings n-gram, lo que reduce la huella de caché y permite una ventana de contexto nativa de 1.000.000 de tokens. Está orientado a tareas agénticas de largo horizonte, razonamiento multimodal y despliegue local autoalojado.

La relevancia de esta publicación radica en que una versión cuantizada de un modelo de 35B con 3B de parámetros activos puede ejecutarse en GPUs de consumo y profesionales (desde 24 GB con cuantizaciones IQ4_XS y contexto de 32K), lo que facilita el despliegue en infraestructura propia con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso híbrido con atención lineal y atención dispersa; embeddings n-gram; multimodal (image-text-to-text) |
| Parametros totales | 20.480.458.752 (pesos del Hub; nomenclatura del modelo "35B-A3B") |
| Parametros activos | 3B (según nomenclatura del modelo) |
| Longitud de contexto | Hasta 1.000.000 de tokens (nativa) |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S; variantes VRAM-FULL (32GB, 24GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Cabezal de decodificación especulativa | MTP incluido en todos los archivos |
| Tamaño del repositorio | 899.4 GB |
| Descargas | 314.516 |
| Likes | 3 |

## Arquitectura y entrenamiento
Qwen4-35B-A3B está construido sobre la arquitectura Qwen4, que combina atención lineal y atención dispersa. Este diseño híbrido reduce la huella de memoria de la caché KV y permite una ventana de contexto nativa de 1.000.000 de tokens sin un aumento proporcional en el coste computacional. Además, la arquitectura incorpora embeddings n-gram, que mejoran la calidad del modelo sin incrementar el cómputo ni la memoria del acelerador.

El modelo activa 3B parámetros de sus más de 20.000 millones totales por token (MoE disperso), lo que persigue una inferencia más eficiente en despliegues de largo horizonte agéntico, como indica la documentación oficial de Qwen. El autor del modelo base menciona que fue sometido a un proceso de post-training; sin embargo, no se han publicado en la información disponible datos sobre volumen de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO. La versión cuantizada incorpora en todos los archivos el cabezal MTP (multi-token prediction) para decodificación especulativa con llama.cpp (`--spec-type draft-mtp`).

## Capacidades
- Generación de texto y razonamiento multimodal (image-text-to-text): el pipeline declarado es image-text-to-text, por lo que acepta imágenes y texto como entrada.
- Longitud de contexto de hasta 1.000.000 de tokens, apta para documentos extensos y conversaciones de largo alcance.
- Capaz de operar en flujos agénticos de largo horizonte para tareas de conocimiento general.
- Soporte de inferencia con decodificación especulativa mediante el cabezal MTP incluido en cada archivo GGUF.
- Capacidades multilingües no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento explícito ("thinking"): no disponible en la información proporcionada.
- Soporte de entrada de audio o vídeo: no disponible en la información proporcionada.

## Casos de uso
- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1.000.000 de tokens, lo que permite mantener historiales extensos sin truncamiento.
- Búsqueda y análisis documental: con su ventana nativa de 1M de tokens, puede procesar contratos, manuales o informes largos de forma íntegra, evitando estrategias de recuperación de trozos para casos de alta densidad de contexto.
- Despliegue local en estaciones de trabajo: con cuantizaciones IQ4_XS que caben en 24 GB y contexto de 32K, es viable ejecutar el modelo en una RTX 4090 o GPU profesional de 24 GB con llama.cpp.
- Asistentes de código en pipelines de CI/CD: mediante llama-server y decodificación especulativa MTP, se puede integrar en entornos locales de desarrollo para tareas de generación y finalización de código, siempre que se evalúe la degradación en Python en cuantizaciones bajas.
- Procesamiento multimodal en producción: su pipeline image-text-to-text permite construir servicios de extracción de información de capturas, formularios o diagramas sin depender de APIs externas.
- Prototipado de agentes autónomos autoalojados: la combinación de MoE disperso y contexto largo lo hace adecuado para experimentar con flujos multi-paso en los que la latencia y el coste de servicio sean críticos.

## Benchmarks y rendimiento
La model card de Xylolabs publica métricas de fidelidad respecto a BF16 en WikiText-2, chat y texto reservado (mean KL, menor es mejor) y top-1 en texto reservado:

| Cuantización | Tamaño | VRAM (-ngl 99, 4.096 tokens) | Mean KL | Top-1 |
|---|---:|---:|---:|---:|
| Q8_0 | 60,82 GB | 35,6 GiB | 0,0242 | 94,05% |
| Q6_K | 52,68 GB | 28,4 GiB | 0,0259 | 93,73% |
| Q5_K_M | 42,96 GB | 25,7 GiB | 0,0302 | 93,39% |
| Q4_K_M | 35,76 GB | 22,7 GiB | 0,0423 | 91,85% |
| Q4_K_S | 34,59 GB | 21,7 GiB | 0,0464 | 91,49% |
| IQ4_NL | 33,55 GB | 20,7 GiB | 0,0484 | 91,07% |
| IQ4_XS | 32,54 GB | 19,7 GiB | 0,0552 | 91,17% |
| Q3_K_M | 31,44 GB | 18,8 GiB | 0,0605 | 90,22% |
| IQ3_S | 30,36 GB | 17,7 GiB | 0,0711 | 89,48% |
| 32GB-VRAM-FULL | 29,91 GB | 17,1 GiB | 0,0864 | 88,30% |
| IQ3_XXS | 29,28 GB | 16,7 GiB | 0,0824 | 89,01% |
| Q2_K | 28,24 GB | 15,8 GiB | 0,1031 | 87,29% |
| IQ2_M | 27,17 GB | 14,8 GiB | 0,1200 | 86,28% |
| IQ2_S | 26,10 GB | 13,8 GiB | 0,1406 | 85,14% |
| IQ2_XS | 24,47 GB | 17,4 GiB | 0,1323 | 85,55% |
| IQ2_XXS | 23,39 GB | 16,4 GiB | 0,1519 | 84,25% |
| IQ1_M | 22,34 GB | 15,4 GiB | 0,1691 | 83,84% |
| 24GB-VRAM-FULL | 22,01 GB | 15,1 GiB | 0,1796 | 83,26% |
| IQ1_S | 21,27 GB | 14,4 GiB | 0,1938 | 82,55% |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware
- VRAM para inferencia: desde 14,4 GiB (IQ1_S) hasta 35,6 GiB (Q8_0) con `-ngl 99` y 4.096 tokens de contexto, según la tabla de la model card.
- Combinación mínima recomendada con proyector de imagen: IQ4_XS en 24 GB con 32K de contexto; Q5_K_M en 32 GB con 64K; Q8_0 en 48 GB con 256K.
- GPUs recomendadas: RTX 4090/A6000 (24 GB) para IQ4_XS y cuantizaciones similares; A6000 48 GB o A100 40/80 GB para Q8_0; configuraciones de 32 GB con Q5_K_M.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB con cuantizaciones IQ4_XS o inferiores, y en GPUs de 16 GB con cuantizaciones IQ3_XXS o menores (con degradación de KL y de calidad en código Python).
- Opciones de despliegue: llama.cpp (`llama-server`, versión b12969 o posterior), GGUF compatible con el ecosistema llama.cpp; el modelo base admite Transformers, vLLM, SGLang y TokenSpeed.
- Decodificación especulativa: `--spec-type draft-mtp --spec-draft-n-max 3` con el cabezal MTP incluido.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares
No se dispone de datos suficientes en la información proporcionada para comparar con alternativas concretas de forma cuantitativa. La model card solo menciona, como referencias del mismo ecosistema, Qwen4-Max (el modelo insignia de la serie, diseñado para aplicaciones agénticas de largo horizonte) y Qwen3.8-Flash-Next, pero sin ofrecer cifras comparativas.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (GGUF Xylolabs) | 20.480.458.752 totales; 3B activos (nomenclatura) | Hasta 1.000.000 tokens | Apache-2.0 | Hugging Face (GGUF); base en Hugging Face |
| Qwen4-Max | No disponible | No disponible | No disponible | No disponible |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Las cuantizaciones pequeñas (IQ2_S e inferiores) son débiles en código Python; el autor recomienda tomar IQ2_S o superiores.
- Las cuantizaciones de menor tamaño requieren más VRAM que algunas cuantizaciones mayores (por ejemplo, IQ2_XS usa 17,4 GiB frente a los 13,8 GiB de IQ2_S), debido a la gestión de la tabla n-gram.
- La salida con decodificación greedy puede diferir de la decodificación simple porque los logits del objetivo cambian con el tamaño del lote.
- El repositorio con todas las cuantizaciones ocupa 899,4 GB; hay que descargar solo el archivo necesario.
- Requiere llama.cpp b12969 o posterior para el uso de MTP y las funcionalidades documentadas.
- No hay datos publicados sobre sesgos, idiomas soportados ni tasas de alucinación.
- La licencia Apache-2.0 permite uso comercial, pero la ficha no incluye restricciones adicionales del autor del modelo base.
- No hay información sobre el proceso de alineación (RLHF/DPO), por lo que no se puede evaluar su comportamiento en dominios sensibles.
- La información de benchmarks estándar (MMLU, HumanEval, GSM8K) no está disponible.

## Enlaces
- Hugging Face (cuantización GGUF): https://huggingface.co/Xylolabs/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/qwen4-35b-a3b-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Qwen4-Max (blog): https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
