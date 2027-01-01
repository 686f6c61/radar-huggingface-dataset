# zeekay/zen7-35b-a3b

## Resumen

Zen 7 Base 35B-A3B (BF16) es un checkpoint de mezcla de expertos (MoE) de tipo híbrido derivado del modelo canónico `zenlm/zen7-35b-a3b`, publicado por Zach Kelling (zeekay) como edición personal de investigación y desarrollado originalmente por Hanzo AI, Inc. y Zoo Labs Foundation. El modelo se distribuye en precisión completa BF16 con el objetivo de servir como base para ajuste fino primario, investigación y cuantización posterior a partir de los pesos originales.

Con 35B parámetros totales y 3B parámetros activos por token, el modelo busca ofrecer la calidad de un modelo de gran tamaño con el coste computacional de inferencia de uno de 3B, lo que lo hace relevante para despliegues de agentes y codificación agéntica (el autor lo etiqueta como *agentic-coding* y menciona soporte de *mcp* y *freehand*). Su contexto máximo declarado en la configuración es de 1.048.576 posiciones, y está orientado a tareas de generación de texto conversacional en inglés, chino y multilingüe.

La ficha corresponde a una réplica del maestro canónico con pesos verificados mediante sumas SHA-256 y un archivo complementario de pesos de recurrencia, lo que facilita la reproducibilidad de la descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida (transformer con capa de recurrencia; `qwen4_moe` en los tags del Hub) |
| Parametros totales | 35B (el Hub reporta 56.823.261.843 parámetros en los metadatos de pesos completos) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 posiciones máximas (`config.json`) |
| Tipos de cuantizacion | BF16 (checkpoint principal); el autor enlaza ediciones NVFP4, MLX 4-bit y GGUF ternario |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1.466 tensores en 33 shards, 113.646.722.552 bytes) + `extras/zen7_loop_weights.safetensors` (24.549.824 bytes) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida de mezcla de expertos con 40 capas, 256 expertos enrutados y 8 expertos activos por token, además de una capa de recurrencia identificada en la configuración con `ple_layer_ids = [2]`. Los pesos principales ocupan 1.466 tensores repartidos en 33 shards `safetensors`, con un total de 113.646.722.552 bytes, más un archivo complementario de pesos de recurrencia (`extras/zen7_loop_weights.safetensors`). La inclusión de pesos de recurrencia sugiere un mecanismo de bucle o iteración sobre las representaciones que acompaña al bloque MoE estándar.

El checkpoint se distribuye en BF16 y se deriva del modelo base `zenlm/zen7-35b-a3b` mediante un ajuste fino (relación `finetune` declarada en los metadatos). La model card no detalla el número de tokens de entrenamiento, la composición del corpus, ni si se aplicaron etapas de RLHF o DPO; estos datos figuran como no disponibles. El autor remite a una página de benchmarks propios (HIP-0311 SEI v1.0 y RSI Bench) para las métricas de evaluación, sin publicar resultados numéricos en la model card.

## Capacidades

- Generación de texto conversacional y de propósito general en inglés, chino y multilingüe.
- Codificación agéntica (*agentic-coding*) según los tags del modelo.
- Soporte declarado de MCP (*Model Context Protocol*) y *freehand* entre las etiquetas del autor.
- Integración con el motor Hanzo Engine y con vLLM mediante `--trust-remote-code`.
- Contexto largo de hasta 1.048.576 posiciones, adecuado para tareas que requieren ventanas extensas.
- Compatibilidad con endpoints estándar (`endpoints_compatible`) y pipeline `text-generation`.
- Capacidad de visión declarada en los tags del Hub (`image-text-to-text`), aunque la model card no detalla la implementación.

## Casos de uso

- Atención al cliente automatizada: el modelo puede mantener conversaciones multiturno con contexto muy largo gracias a su ventana de 1.048.576 posiciones, lo que permite incorporar historial extenso y documentación de referencia sin truncar.
- Generación de código en pipelines de CI/CD: con el etiquetado *agentic-coding* y soporte de MCP, puede integrarse como agente que invoca herramientas y ejecuta tareas de desarrollo multi-paso.
- Asistentes de investigación y ajuste fino: al publicarse en BF16 completo, es la base recomendada para fine-tuning primario y posterior cuantización a formatos ligeros (NVFP4, MLX 4-bit, GGUF ternario).
- Análisis de documentos largos en inglés y chino: el contexto de un millón de posiciones permite procesar informes o repositorios completos sin troceado.
- Despliegue multilingüe en producción: con soporte declarado de inglés, chino y multilingüe, cubre casos de atención bilingüe y localización de contenido.
- Agentes de automatización con tool calling vía MCP: el modelo puede orquestar llamadas a herramientas externas en flujos de trabajo de varios pasos.
- Evaluación comparativa interna: la disponibilidad de pesos verificados con SHA-256 y ediciones cuantizadas permite reproducir experimentos de investigación y comparar contra los modelos alternativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. El autor enlaza a `zenlm.io/benchmarks` (HIP-0311 SEI v1.0 y RSI Bench) y a `zenlm.io/witness`, pero los resultados no se incluyen en la model card.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 2 bytes por parámetro, con 56.823.261.843 parámetros de pesos completos → en torno a 113,6 GB solo para pesos, más overhead de activaciones y caché KV.
- VRAM estimada en cuantizaciones disponibles: NVFP4 (≈ 1 byte/parámetro en torno a 28-35 GB), MLX 4-bit (≈ 18-25 GB) y GGUF ternario (muy inferior, orientado a consumo).
- GPU recomendadas para BF16: NVIDIA H100 80 GB en configuración de dos muestras o A100 80 GB para un único nodo; la ejecución en una sola GPU de 80 GB está al límite y suele requerir sharding o cuantización.
- GPUs de consumo: no cabe en RTX 4090 (24 GB) en BF16; sí es viable en cuantizaciones NVFP4/MLX 4-bit o ternarias según el motor de inferencia.
- Opciones de despliegue: vLLM (`vllm serve zeekay/zen7-35b-a3b --dtype bfloat16 --trust-remote-code`), Hanzo Engine (`hanzo-engine serve -m zeekay/zen7-35b-a3b --port 36900`) y las ediciones cuantizadas publicadas para NVFP4, MLX 4-bit y GGUF ternario.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zeekay/zen7-35b-a3b | 35B (56,8B en metadatos de pesos) | 3B | 1.048.576 | Apache 2.0 | Hub (HuGging Face) |
| zenlm/zen7-35b-a3b | 35B | 3B | 1.048.576 | Apache 2.0 | Hub |
| zenlm/zen7-35b-a3b-nvfp4 | 35B | 3B | no disponible | Apache 2.0 | Hub |
| zenlm/zen7-mini-35b-a3b-GGUF | 35B | 3B | no disponible | Apache 2.0 | Hub |

No se dispone de datos de benchmarks cuantitativos para comparar el rendimiento frente a los modelos canónicos de la familia ni frente a otras alternativas de la misma categoría; la comparativa se limita a los parámetros, contexto, licencia y disponibilidad publicados.

## Limitaciones y advertencias

- Sesgos conocidos: no se ha publicado información sobre sesgos en la model card; no disponible.
- Riesgo de alucinación: no se han publicado métricas de fidelidad; al ser un modelo conversacional, existe el riesgo habitual de generación plausible pero incorrecta.
- Limitaciones de contexto e idioma: aunque el contexto configurado es de 1.048.576 posiciones, no se documenta el rendimiento efectivo en ventanas tan grandes; los idiomas garantizados son inglés, chino y multilingüe, sin desglose por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el NOTICE incluye atribuciones de terceros que deben revisarse antes de producción.
- Caveat de distribución: el checkpoint es una réplica derivada por un autor individual (zeekay) del maestro canónico; para producción se recomienda verificar las sumas SHA-256 y usar el modelo canónico si se requiere la versión oficial.
- El contexto declarado en la configuración puede exceder la ventana realmente soportada por el motor de inferencia (vLLM o Hanzo Engine); no se especifica el límite efectivo de contexto en la información disponible.
- La capacidad `image-text-to-text` figura en los tags del Hub pero no se detalla en la model card; conviene validarla empíricamente.

## Enlaces

- Hugging Face: https://huggingface.co/zeekay/zen7-35b-a3b
- Modelo canónico: https://huggingface.co/zenlm/zen7-35b-a3b
- Edición NVFP4: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- Edición MLX 4-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Edición GGUF ternaria: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF
- Benchmarks: https://zenlm.io/benchmarks
- Satori Witness Explorer: https://zenlm.io/witness
- Pruebas formales: https://proofs.hanzo.ai
- Blog del autor: https://blog.zeekay.io
- Sitio del autor: https://zeekay.io
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- SHA256SUMS: https://huggingface.co/zenlm/zen7-35b-a3b/raw/main/SHA256SUMS
- LICENSE: https://huggingface.co/zenlm/zen7-35b-a3b/raw/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen7-35b-a3b/raw/main/NOTICE
