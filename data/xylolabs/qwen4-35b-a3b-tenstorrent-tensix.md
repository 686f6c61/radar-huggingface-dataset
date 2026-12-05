# Xylolabs/Qwen4-35B-A3B-Tenstorrent-Tensix

## Resumen

Qwen4-35B-A3B-Tenstorrent-Tensix es una cuantización de los pesos del modelo Qwen4-35B-A3B de Alibaba Qwen, adaptada específicamente a la rejilla de coma flotante por bloques (block-floating-point) de los aceleradores Tenstorrent Tensix. La ha publicado Xylolabs y cubre el modelo de lenguaje completo, el codificador de visión (`model.visual.*`) y el módulo base de predicción multi-token (`mtp.*`). El objetivo es que TT-NN pueda empaquetar los pesos sin pérdida adicional de redondeo, de modo que el modelo se ejecute de forma nativa sobre hardware Tenstorrent.

El modelo base Qwen4-35B-A3B es un transformer híbrido de tipo mixture-of-experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos, construido sobre la arquitectura Qwen4, que combina atención lineal (Gated DeltaNet) con atención densa. Esta versión cuantizada reduce el modelo de lenguaje a 31,33 GiB empaquetados, frente a los 54,00 GiB del backbone en BF16, manteniendo una divergencia KL de 0,100983 en WikiText-2 y un top-1 del 88,16%.

La relevancia actual es doble: por un lado, demuestra que la cuantización calibrada (OBS más descenso por coordenadas) sobre rejillas bfloat4_b/bfloat8_b preserva la calidad casi intacta; por otro, es una de las primeras distribuciones públicas de pesos Qwen4 optimizados para el ecosistema tt-metal/ttnn, lo que abre la puerta al despliegue de modelos frontera en aceleradores Tenstorrent.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con MoE; atención lineal (Gated DeltaNet) más atención densa, con módulo de predicción multi-token (MTP) y codificador de visión |
| Parámetros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parámetros activos | 3B (MoE, modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bfloat4_b y bfloat8_b (block-floating-point de Tensix), con tensores de control en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `bfp4/`), empaquetables por TT-NN |

## Arquitectura y entrenamiento

La arquitectura del modelo base Qwen4-35B-A3B es un transformer híbrido que combina capas de atención lineal del tipo Gated DeltaNet con capas de atención densa, y un diseño MoE con expertos enrutados y expertos compartidos. Incluye además un codificador de visión (ViT con 27 bloques, hasta `blocks.26`) y un módulo de predicción multi-token (MTP) con 256 expertos enrutados. El modelo base fue post-entrenado por Qwen; la model card no detalla el volumen de tokens de entrenamiento ni la composición del dataset.

La aportación de esta ficha es la cuantización: Xylolabs aplica cuantización calibrada mediante OBS (Optimal Brain Surgeon) más descenso por coordenadas sobre la rejilla block-floating-point de Tensix. Los expertos MoE enrutados se cuantizan a bfloat4_b, mientras que la atención densa, Gated DeltaNet, los expertos compartidos y `lm_head` van a bfloat8_b; los tensores de control (normas, router, `embed_tokens`, `in_proj_a/b`, `ple_*`, `indexer`, `hc_*`) se mantienen en bf16. La tabla PLE n-gram también se cuantiza a bfloat4_b. El resultado son pesos BF16 cuyos valores caen de forma bit-exacta sobre la rejilla ttnn, de modo que el empaquetado no introduce redondeo extra.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento de imágenes mediante el codificador de visión incluido (109 proyecciones ViT en bfloat8_b).
- Predicción multi-token (MTP) para decodificación especulativa y aceleración de la generación.
- Capacidades multilingües: no disponibles en la información proporcionada (los idiomas del modelo base no se detallan en la model card).
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Modo de razonamiento extendido (thinking): no confirmado en la información disponible.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: cargar la carpeta `bfp4/` con TT-NN mediante tensix-bfp-gptq y tensix-runner para servir el modelo en hardware Tensix con pesos ya alineados a la rejilla nativa, evitando el redondeo en tiempo de carga.
- Inferencia local autoalojada con MoE eficiente: al tener solo 3B parámetros activos por token, el modelo ofrece un coste de cómputo por token bajo, adecuado para entornos con recursos limitados que necesitan calidad de un modelo de 35B.
- Generación de código y asistencia en IDE: el modelo base está orientado a texto y código; la versión cuantizada permite integrarlo en servidores de desarrollo con presupuesto de memoria reducido (31,33 GiB para el LM).
- Procesamiento de documentos con imagen: el codificador de visión incluido permite tareas de comprensión de documentos escaneados, capturas o gráficos, con una fidelidad media PCC de 0,997678 frente a BF16.
- Decodificación especulativa con MTP: el módulo MTP cuantizado (KL de 0,010341 en WikiText-2) puede usarse para acelerar la generación aceptando tokens candidatos, con una tasa de acierto top-1 del 95,06%.
- Investigación en cuantización: sirve como referencia reproducible para estudiar el impacto de bfloat4_b/bfloat8_b calibrado frente a RTN en un modelo MoE de 35B, con métricas KL y top-1 publicadas.
- Servicio de chat multi-turno: el modelo base admite conversación; esta versión permite desplegarlo en infraestructura Tenstorrent o en GPUs con transformers, reduciendo el espacio de pesos a la mitad aproximadamente.

## Benchmarks y rendimiento

Datos de fidelidad de la cuantización frente a los pesos PyTorch BF16 de referencia (modelo de lenguaje):

| Precisión PLE n-gram | Tamaño LM empaquetado | WikiText-2 KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|
| bf16 (diagnóstico backbone) | 54,00 GiB | 0,098822 | 88,20% | 0,101157 | 85,31% |
| bfloat4_b (enviado en `bfp4/`) | 31,33 GiB | 0,100983 | 88,16% | 0,108900 | 84,80% |
| bfloat2_b | 26,56 GiB | 0,151740 | 85,95% | 0,182976 | 81,07% |

Codificador de visión y MTP base:

| Módulo | Precisión | Tamaño empaquetado | Métrica vs BF16 | Calibrado (`bfp4/`) | Baseline RTN |
|---|---|---:|---|---:|---:|
| Codificador de visión | 109 lineales bfloat8_b + `blocks.26.mlp.linear_fc2` bf16 | 0,45 GiB | PCC media / L2 relativa media | 0,997678 / 0,05672 (-24,8% L2) | 0,996080 / 0,07540 |
| MTP base | 256 expertos bfloat4_b + 9 densas bfloat8_b + control bf16 | 0,46 GiB | WikiText-2 KL / top-1 | 0,010341 / 95,06% (-41,0% KL) | 0,017542 / 92,45% |
| MTP base | 256 expertos bfloat4_b + 9 densas bfloat8_b + control bf16 | 0,46 GiB | Held-out KL / top-1 | 0,018209 / 92,36% (-62,8% KL) | 0,048924 / 87,62% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 31,33 GiB solo para el modelo de lenguaje en `bfp4/`; añadir 0,45 GiB del codificador de visión y 0,46 GiB del MTP si se usan, más el overhead de activaciones y caché KV.
- GPU recomendadas: A100 80 GB, H100 80 GB o similares para carga completa en BF16/bfp4 con margen; en GPUs de 48 GB (L40S, RTX 6000 Ada) puede caber el LM solo con gestión cuidadosa.
- GPU de consumo: no cabe en GPUs de 24 GB (RTX 4090) en esta precisión; requeriría cuantizaciones adicionales no incluidas en este repositorio.
- Hardware objetivo principal: aceleradores Tenstorrent Tensix, mediante TT-NN (ttnn.bfloat4_b / ttnn.bfloat8_b) y las herramientas tensix-bfp-gptq y tensix-runner.
- Opciones de despliegue: transformers (`trust_remote_code=False`) para la carpeta `bfp4/`; TT-NN para hardware Tensix. El modelo base es compatible con vLLM, SGLang y TokenSpeed, aunque esta cuantización concreta está pensada para Tensix.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Tenstorrent-Tensix (esta ficha) | 35B | 3B | no disponible | Apache 2.0 | Hugging Face, pesos bfp4/bfp8 para Tensix |
| Qwen4-35B-A3B (base, BF16) | 35B | 3B | no disponible | Apache 2.0 | Hugging Face, compatible con transformers/vLLM/SGLang |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Servicio Qwen Cloud / blog Qwen |

Las alternativas de la misma categoría (MoE de ~35B con ~3B activos) no están detalladas en la información disponible; la comparación cuantitativa de rendimiento entre esta versión y el modelo base se limita a las métricas KL y top-1 de la sección de benchmarks.

## Limitaciones y advertencias

- La cuantización introduce una degradación medible: KL de 0,100983 frente a 0,098822 en BF16 y top-1 del 88,16% frente a 88,20% en WikiText-2; en held-out, top-1 baja de 85,31% a 84,80%.
- Los pesos están alineados a la rejilla block-floating-point de Tensix; su uso fuera de TT-NN o de transformers puede no aprovechar el empaquetado nativo y requerir conversión.
- El repositorio ocupa 113,7 GB, muy por encima del tamaño empaquetado del LM, por lo que la descarga y el almacenamiento son costosos.
- No se detallan los idiomas soportados ni el contexto máximo en la model card; no se debe asumir un contexto largo sin verificar la configuración del modelo base.
- Riesgo de alucinación inherente al modelo base; la cuantización no lo mitiga y puede amplificarlo ligeramente en dominios sensibles.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B y de las herramientas tensix-bfp-gptq/tensix-runner.
- El modelo se publicó el 2026-12-04 y se actualizó el 2026-12-05 (calibración de visión y MTP); es un artefacto reciente con 0 descargas y 0 likes, sin validación comunitaria todavía.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud, modelo qwen4-35b-a3b: https://www.qwencloud.com/models/qwen4-35b-a3b
- Imagen de precisión KL: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Tenstorrent-Tensix/resolve/main/accuracy-mean-kl-dark.png
- Imagen de top-1: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Tenstorrent-Tensix/resolve/main/accuracy-top1-dark.png
