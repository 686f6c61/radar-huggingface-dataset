# Xylolabs/medgemma-2-E4B-it-NVFP4

## Resumen
`Xylolabs/medgemma-2-E4B-it-NVFP4` es una cuantización NVFP4 (W4A16, 4 bits de peso con activaciones en BF16) del modelo médico multimodal `google/medgemma-2-E4B-it`, publicada por Xylolabs en diciembre de 2026. El modelo base pertenece a la familia MedGemma de Google, orientada a tareas clínicas y de imagen médica, con pipeline `image-text-to-text` y soporte conversacional.

La aportación de esta variante es reducir el peso de 15,99 GB (BF16) a 10,20 GB aplicando pesos ModelOpt NVFP4 al decodificador de texto y a `per_layer_model_projection`, manteniendo BF16 en el resto de módulos. Según la model card, la perplejidad de chat empeora solo un 4,1% respecto a BF16 (1,220 frente a 1,172), lo que permite servir el modelo en GPUs de 16 GB con vLLM y ventanas de contexto de hasta 32.768 tokens.

Es relevante ahora porque abre el uso en entornos con memoria limitada (por ejemplo, DGX Spark o RTX con 16 GB) de un modelo médico multimodal, con una licencia de salud específica y restricciones de uso marcadas por Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Gemma 4 (pipeline image-text-to-text); cuantización NVFP4 con ModelOpt |
| Parametros totales | no disponible (el recuento de parámetros de Hugging Face no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configuración recomendada en vLLM) |
| Tipos de cuantizacion | NVFP4 (W4A16); BF16 en módulos no cuantizados; existe una variante con activaciones de 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Health AI Developer Foundations Terms of Use (`health-ai-developer-foundations`) |
| Formato de pesos | safetensors (repo de 10,2 GB) |

## Arquitectura y entrenamiento
La cuantización parte de la revisión `394ee9f08c07` de `google/medgemma-2-E4B-it`. Se aplica ModelOpt NVFP4 al decodificador de texto y a la proyección `per_layer_model_projection`, dejando el resto de componentes en BF16. El repo incluye tres shards; según el changelog, el shard 3 se reemplazó el 23 de diciembre de 2026 para unificar escalas en capas que vLLM fusiona.

No se detallan en la información disponible los datos de entrenamiento del modelo base, su composición, ni si se aplicó RLHF o DPO. Los datos medidos por Xylolabs sobre esta cuantización incluyen perplejidad de chat de 1,220 (NVFP4) frente a 1,172 (BF16) sobre 4.233 tokens, y 1,298 con activaciones también en 4 bits. El 28 de diciembre de 2026 se eliminaron las puntuaciones KL de la model card por haberse medido sobre textos de prueba incorrectos.

## Capacidades
- Generación de texto multimodal en formato imagen-texto, con foco en aplicaciones médicas.
- Conversaciones multi-turno con ventana de hasta 32.768 tokens.
- Procesamiento de imágenes médicas junto con texto (pipeline `image-text-to-text`).
- Compatible con `transformers` y con `vllm` mediante `--quantization modelopt_fp4`.
- Endpoints compatibles según las etiquetas del repositorio.
- Idiomas específicos y otras capacidades (tool calling, agentes, modo de razonamiento) no están documentados en la información disponible.

## Casos de uso
- Asistencia clínica en local con GPU de 16 GB: al ocupar 10,2 GB de pesos, permite desplegar el modelo en estaciones de trabajo con RTX de 16 GB para pruebas de interpretación de imágenes médicas sin salir del entorno local.
- Triage de imágenes en entornos hospitalarios sin nube: el modelo acepta imagen y texto y puede clasificar o resumir hallazgos iniciales en un flujo conversacional.
- Evaluación de investigación médica: uso como modelo de referencia cuantizado para comparar calidad frente a BF16 (perplejidad +4,1%) en experimentos reproducibles con vLLM.
- Sistemas de información a personal sanitario: generación de resúmenes de informes largos aprovechando el contexto de 32K tokens.
- Integración en pipelines de documentación médica: transcripción asistida de imágenes o informes con salida en texto estructurado, siempre bajo supervisión humana y cumpliendo las restricciones de licencia.
- Despliegue en hardware pequeño como DGX Spark: la model card valida el servicio con vLLM `0.35.0rc1.dev1031` y `gpu-memory-utilization 0.8`.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Sí se documenta métrica de perplejidad:

| Pesos | Tamaño | Perplejidad en respuestas de chat | Diferencia frente a BF16 |
|---|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 10,20 GB | 1,220 | +4,1% |
| BF16 | 15,99 GB | 1,172 | referencia |
| NVFP4 con activaciones 4 bits | no disponible | 1,298 | no disponible |

Medición realizada en un DGX Spark con vLLM `0.35.0rc1.dev1031` sobre 24 preguntas (4.233 tokens) del modelo BF16.

## Requisitos de hardware
- VRAM: pesos de 10,2 GB y caché de 0,6 GB para un contexto de 32K; con buffers de vLLM se recomienda planificar una GPU de 16 GB.
- GPU recomendadas: DGX Spark (validado en la model card); GPUs con 16 GB o más para servir con vLLM.
- Cabe en GPU de consumo: sí, siempre que tenga al menos 16 GB y soporte NVFP4 con el backend adecuado; la model card no enumera GPUs concretas de consumo.
- Despliegue: vLLM con `--quantization modelopt_fp4`; el repositorio ofrece alternativas GGUF (llama.cpp/Ollama) y MLX en 8, 6, 4 y 3 bits.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/medgemma-2-E4B-it-NVFP4 | no disponible | 32.768 tokens (config. vLLM) | Health AI Developer Foundations | safetensors (NVFP4) | Hugging Face, 10,2 GB |
| google/medgemma-2-E4B-it (BF16) | no disponible | no disponible | Health AI Developer Foundations | safetensors (BF16) | Hugging Face, 15,99 GB |
| Xylolabs/medgemma-2-E4B-it-GGUF | no disponible | no disponible | Health AI Developer Foundations | GGUF | Hugging Face |
| Xylolabs/medgemma-2-E4B-it-MLX (8/6/4/3 bits) | no disponible | no disponible | Health AI Developer Foundations | MLX | Hugging Face |

## Limitaciones y advertencias
- Restricciones de licencia: los pesos están bajo los Health AI Developer Foundations Terms of Use, incluida la Sección 3.2 y la Prohibited Use Policy, aplicables tanto a uso como a redistribución.
- Modelo médico: no sustituye la supervisión clínica; requiere validación antes de cualquier uso en producción sanitaria.
- Cuantización: la perplejidad empeora un 4,1% frente a BF16 con W4A16 y un 10,75% con activaciones de 4 bits; puede afectar a tareas sensibles.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos en la información disponible.
- Idiomas soportados no disponibles.
- Reproducibilidad: el shard 3 se reemplazó el 23 de diciembre de 2026 y las puntuaciones KL se retiraron el 28 de diciembre; conviene descargar la versión actual del repositorio.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc.; Tensix, Blackhole y Wormhole son marcas de Tenstorrent.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-NVFP4
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- GGUF: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-GGUF
- MLX (8, 6, 4 y 3 bits): https://huggingface.co/models?search=Xylolabs/medgemma-2-E4B-it-MLX
- Tenstorrent-Tensix: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-Tenstorrent-Tensix
- Guía de despliegue (Model Zoo): https://modelzoo.xylolabs.com/m/medgemma-2-e4b-it-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Términos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Repositorio Xylolabs (Tensix BFP GPTQ): https://github.com/XylolabsInc/tensix-bfp-gptq
