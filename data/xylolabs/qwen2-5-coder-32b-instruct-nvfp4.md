# Xylolabs/Qwen2.5-Coder-32B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen2.5-Coder-32B-Instruct-NVFP4 es una cuantización en formato NVFP4 (W4A16, generada con ModelOpt) del modelo Qwen2.5-Coder-32B-Instruct de Qwen. Mantiene en BF16 las capas `embed_tokens`, `lm_head` y las normalizaciones de capa, mientras que el resto de matrices se almacenan en FP4 con escalas de peso. El resultado ocupa 20,67 GB repartidos en 5 shards, lo que permite servir un modelo de 32B en hardware con memoria limitada, como una NVIDIA DGX Spark.

La relevancia de esta versión es la combinación de tamaño reducido con una degradación de precisión medida y documentada: KL media de 0,01297 frente a BF16 en 159 ventanas de 512 tokens (80 de WikiText-2, 39 de chat y 40 held-out), con un 95,07 % de acuerdo top-1. El autor publica además la perplexity servida en vLLM (10,3 en WikiText-2 frente a 10,0 en BF16).

El modelo base es un transformer denso de 32B parámetros orientado a generación de código e instrucciones, con licencia Apache 2.0 y soporte de `text-generation-inference` y `endpoints_compatible`. La model card no detalla la longitud de contexto nativa del base, aunque el ejemplo de servicio en vLLM usa `--max-model-len 32768`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-Coder) con cuantización NVFP4 W4A16 sobre el modelo base |
| Parametros totales | 32B (modelo base Qwen/Qwen2.5-Coder-32B-Instruct); repo de 20,67 GB en 5 shards |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; el ejemplo de vLLM usa 32768 tokens |
| Tipos de cuantizacion | NVFP4 W4A16 (ModelOpt); `embed_tokens`, `lm_head` y layer norms en BF16 |
| Idiomas soportados | No disponibles en la model card de esta versión |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards), etiqueta 8-bit en los tags del repo |

## Arquitectura y entrenamiento

Esta ficha describe una cuantización, no un entrenamiento nuevo. El modelo base es Qwen2.5-Coder-32B-Instruct, un transformer denso de la familia Qwen2.5-Coder orientado a código e instrucciones. La versión publicada por Xylolabs aplica cuantización post-entrenamiento en formato NVFP4 con el esquema W4A16 de ModelOpt: los pesos se almacenan en FP4 (4 bits) y se multiplican contra activaciones en 16 bits. Las capas `embed_tokens`, `lm_head` y las normalizaciones de capa se conservan en BF16 para evitar pérdida de precisión en los puntos más sensibles.

La model card no documenta datos de entrenamiento, número de tokens, composición del dataset ni si el base pasó por RLHF o DPO; esa información corresponde a la ficha de Qwen/Qwen2.5-Coder-32B-Instruct. El autor sí documenta la metodología de evaluación de la cuantización: 80 ventanas de WikiText-2, 39 de chat y 40 held-out de 512 tokens, usando las escalas de peso que aplica vLLM. La revisión del 2026-12-23 reemplazó los pesos para que las capas que vLLM fusiona compartan una única escala.

## Capacidades

- Generación de texto y código a partir de instrucciones, heredada del Qwen2.5-Coder-32B-Instruct.
- Razonamiento y matemáticas propias de la familia Coder-Instruct.
- Conversación multi-turno (tag `conversational`).
- Compatible con `text-generation-inference` y `endpoints_compatible`.
- Soporte de tool calling y uso en agentes: no verificable para esta cuantización en la model card; corresponde a la del base.
- Capacidades multilingües: no disponibles en esta ficha; consultar el base.
- Modo thinking/etiquetas think: no documentado en la model card.

## Casos de uso

- Servicio de autocompletado y generación de código en IDE o editor: el modelo ocupa 20,67 GB, por lo que puede servirse en una DGX Spark o en una GPU con 24-32 GB de VRAM usando vLLM con `--quantization modelopt_fp4`.
- Asistente de revisión de código en pipelines de CI: con tool calling heredado del base puede integrarse en flujos que consulten el repositorio y propongan parches; la precisión medida (95,07 % top-1 frente a BF16) lo hace viable para tareas asistidas por revisión humana.
- Generación de tests unitarios a partir de firmas de funciones, con ventanas de hasta 32768 tokens según el ejemplo de servicio.
- Documentación técnica automática: explicar módulos y funciones de repositorios completos dentro de la ventana de contexto.
- Chat técnico sobre código en soporte a desarrolladores internos, aprovechando el tag `conversational` y el acuerdo KL de 0,01440 medido específicamente en ventanas de chat.
- Evaluación comparativa de cuantizaciones: el repo incluye `BENCHMARKS.md` y `accuracy-by-size.csv` con las cifras KL y top-1, útil como referencia reproducible para equipos que comparan FP4 frente a otras cuantizaciones.
- Traducción de código entre lenguajes y migraciones de APIs, limitado por el contexto máximo que configure el servidor vLLM.

## Benchmarks y rendimiento

Los datos publicados por el autor miden fidelidad de la cuantización frente a BF16, no benchmarks de tarea como MMLU o HumanEval:

| Cuantizacion | Tamano | KL WikiText-2 | KL chat | KL held-out | KL media | Top-1 | Respuestas correctas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 20,67 GB | 0,01277 | 0,01440 | 0,01174 | 0,01297 | 95,07 % | 7/7 (BF16: 7/7) |

| Servido en vLLM | Redondeo | Perplexity WikiText-2 | Perplexity held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 10,3 | 13,3 |
| BF16, NVIDIA DGX Spark | no aplica | 10,0 | 13,3 |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la información disponible para esta cuantización; dichos resultados deben consultarse en la model card del modelo base.

## Requisitos de hardware

- VRAM estimada: 20,67 GB solo para los pesos; con overhead de KV cache y activaciones, planificar al menos 24-32 GB para contextos moderados y más si se usa `--max-model-len 32768`.
- GPU recomendadas: NVIDIA DGX Spark (configuración validada por el autor con vLLM 0.35.0rc1.dev1031), GPUs Blackwell con soporte nativo FP4 (B200, RTX 50 Series) y GPUs Ampere/Ada que soporten la ruta de emulación de vLLM.
- Consumer GPU: cabe en RTX 4090 (24 GB) y RTX 5090 (32 GB) con margen ajustado; en tarjetas de 16 GB no cabe sin ampliar memoria.
- Despliegue: vLLM con `--quantization modelopt_fp4`; también compatible con `text-generation-inference` y `endpoints_compatible`. Para llama.cpp u Ollama con GGUF no se indica soporte de NVFP4 en la información disponible.
- Latencia y throughput: no disponibles. Únicamente se cita que el servicio arranca correctamente en una DGX Spark, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | Contexto | Licencia | Notas |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-Coder-32B-Instruct-NVFP4 | 32B denso | NVFP4 W4A16 | 20,67 GB | No disponible (ejemplo 32768) | Apache 2.0 | KL media 0,01297, top-1 95,07 % frente a BF16 |
| Qwen/Qwen2.5-Coder-32B-Instruct | 32B denso | BF16 | ~64-65 GB estimado | 32768 | Apache 2.0 | Referencia de precisión; requiere el doble de VRAM |
| Otras cuantizaciones FP8/INT4 del mismo base | 32B denso | No disponible | Variable | Variable | Apache 2.0 | El repo publica `accuracy-by-size.csv` para comparar, pero no se listan nombres concretos |

## Limitaciones y advertencias

- Alucinación: como cualquier modelo de código de 32B, puede inventar APIs, imports o comportamientos; la KL media de 0,01297 implica una pequeña deriva respecto a BF16, apreciable en tareas de generación larga.
- Sesgos: no documentados para esta cuantización; heredados del modelo base.
- Idiomas: la model card no lista idiomas soportados; el rendimiento fuera de inglés y chino debe validarse.
- Restricciones de licencia: Apache 2.0, con reutilización comercial permitida siempre que se conserve LICENSE y NOTICE, y se indiquen los cambios.
- Dependencia de hardware: NVFP4 depende de kernels concretos; requiere una versión de vLLM que implemente `modelopt_fp4`. En versiones antiguas o en backends sin FP4, el modelo no cargará o caerá a rutas más lentas.
- La model card advierte de que el recuento de parámetros no está verificado y que el tamaño de los pesos no debe inferirse de él; los datos de tamaño provienen de la descripción del repo (20,67 GB, 5 shards).
- Contexto: la longitud nativa del base no se cita en esta ficha; el ejemplo de vLLM usa 32768 tokens.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-Coder-32B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-32B-Instruct
- Guía de ejecución del autor: https://modelzoo.xylolabs.com/m/qwen2.5-coder-32b-instruct-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repo de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repo: BENCHMARKS.md y accuracy-by-size.csv (en el mismo repositorio de Hugging Face)
