# Xylolabs/Ling-3.2-air-MLX-3bit

## Resumen

Ling-3.2-air-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo Ling-3.2-air, desarrollado originalmente por inclusionAI (equipo vinculado a Ant Group) y convertido por Xylolabs para su ejecución en Apple Silicon mediante la librería mlx-lm. El modelo base es un MoE híbrido de 124B parámetros totales con solo 5,5B activos por token, lo que lo sitúa en una categoría de eficiencia computacional interesante para despliegues con memoria limitada. Esta versión concreta reduce el peso a 57,6 GB, lo que la hace viable en equipos con memoria unificada de gama alta.

El modelo original está orientado a automatización de flujos de trabajo, razonamiento sobre documentos profesionales, análisis cuantitativo y tareas legales, con mejoras notables respecto a su predecesor en benchmarks como AutomationBench-AA (del 15,7% al 61%) o Terminal-Bench 4.0 (del 0% al 27%). La versión MLX 3-bit es una conversión solo texto: se omiten los pesos de visión y de decodificación especulativa MTP presentes en el modelo original.

La relevancia de esta ficha radica en que permite ejecutar un MoE de 124B en hardware Apple con un presupuesto de memoria contenido, a costa de una degradación medible en fidelidad de salida (KL medio de 0,103 frente a BF16, con una tasa de acierto top-1 del 85-91% según el conjunto de evaluación).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida linear (bailing_hybrid): 35 capas KDA + 7 capas Gated MLA (proporción 5:1), 2 capas densas |
| Parametros totales | 124.414.211.552 (124B) |
| Parametros activos | 5,5B |
| Longitud de contexto | 256K (receta recomendada en SGLang para el modelo base) |
| Tipos de cuantizacion | 3 bits MLX (3,71 bits por peso efectivos) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 57,642 GB |

## Arquitectura y entrenamiento

El modelo base Ling-3.2-air emplea una arquitectura MoE híbrida con 35 capas de atención linear KDA y 7 capas de Gated MLA en proporción 5:1, más 2 capas densas. Cuenta con 512 expertos enrutados, 1 experto compartido y 8 expertos activados por token, 32 cabezas de atención, tamaño oculto de 2560, tamaño intermedio de experto de 768, tamaño intermedio denso de 6144 y vocabulario de 157.184 tokens. Comparte arquitectura multimodal nativa con Ling-3.0-flash-VL.

Esta conversión concreta de Xylolabs aplica cuantización de 3 bits sobre los pesos del modelo base (commit `d2c0f18ceafe`), omitiendo los pesos de visión y de MTP. Requiere `mlx-lm` 0.32.2 o superior y el flag `--trust-remote-code` para cargar `bailing_moe_v3_clamped.py`, que aplica los clamps SwiGLU definidos en `config.json` sobre las capas 34 a 41. No se dispone de información sobre el proceso de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Generación de texto conversacional y razonamiento sobre documentos profesionales.
- Automatización de flujos de trabajo (workflow automation), con mejora sustancial en AutomationBench-AA respecto al predecesor.
- Análisis cuantitativo de datos y tareas legales (evaluado en Harvey LAB-AA v1.1 con 87,7% de criterios superados).
- Ejecución de tareas en terminal (Terminal-Bench 4.0 con 27% de tasa de éxito en el modelo base).
- Razonamiento multi-paso y agentes, implícito en las evaluaciones de automatización y terminal.
- Capacidades multimodales (visión) presentes en el modelo base, pero **omitidas en esta conversión MLX**.
- Decodificación especulativa MTP presente en el modelo base, **omitida en esta conversión MLX**.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Automatización de flujos de trabajo administrativos: el modelo base destaca en AutomationBench-AA (61%), por lo que esta cuantización puede orquestar tareas multi-paso sobre documentos y APIs en entornos con memoria limitada.
- Análisis de documentos legales: el 87,7% de criterios superados en Harvey LAB-AA v1.1 lo hace adecuado para revisión de contratos y extracción de cláusulas, aunque con la advertencia de la tasa de alucinación material (0,8% tras el filtro).
- Análisis cuantitativo de datos: útil para resumir tablas, interpretar resultados estadísticos y generar informes a partir de datasets estructurados.
- Ejecución de tareas en terminal y scripting: el 27% de éxito en Terminal-Bench 4.0 permite usarlo como agente de automatización de shell en pipelines de CI/CD, con supervisión humana.
- Procesamiento de documentos largos: la ventana de 256K tokens del modelo base permite resumir informes extensos o contratos completos en una sola pasada.
- Despliegue local en Apple Silicon: al ocupar 57,6 GB, cabe en Mac Studio con memoria unificada de 64 GB o superior, permitiendo inferencia privada sin conexión a servicios en la nube.
- Prototipado e investigación en entornos sin GPU NVIDIA: la pila MLX permite experimentar con un MoE de 124B en hardware Apple, algo inviable con cuantizaciones de mayor precisión.

## Benchmarks y rendimiento

Resultados de fidelidad de la cuantización frente a BF16, medidos en NVIDIA H200 con backend MLX CUDA (mlx 0.32.5, mlx-lm 0.32.3.dev27):

| Cuantización | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | KL medio | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| MLX 3-bit | 57,642 GB | 0,158470 | 85,41% | 0,069223 | 91,07% | 0,081186 | 88,94% | 0,102960 | 40/40 |
| MLX 4-bit | 72,742 GB | 0,060078 | 91,42% | 0,028995 | 94,41% | 0,034585 | 93,30% | 0,041219 | 40/40 |
| MLX 6-bit | 102,941 GB | 0,018666 | 95,15% | 0,012296 | 96,45% | 0,017765 | 95,75% | 0,016242 | 40/40 |
| MLX 8-bit | 131,001 GB | 0,014297 | 96,11% | 0,010946 | 96,73% | 0,015656 | 95,75% | 0,013633 | 40/40 |

Resultados del modelo base Ling-3.2-air (no de esta cuantización):

| Benchmark | Resultado |
|---|---|
| AutomationBench-AA | 61% (predecesor: 15,7%) |
| GDP.pdf all-pass | 16% (predecesor: 8,4%) |
| AA-Briefcase v1.1 (Elo) | 1340 (predecesor: 987) |
| Terminal-Bench 4.0 | 27% (predecesor: 0%) |
| Artificial Analysis Intelligence Index v5.0.1 | 23 |
| Harvey LAB-AA v1.1 (criterios) | 87,7% |
| Harvey LAB-AA v1.1 (all-pass) | 8,3% antes del filtro de alucinación, 0,8% después |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 57,6 GB solo para pesos; se recomienda al menos 64 GB de memoria unificada en Apple Silicon para dejar margen a la KV cache y al contexto.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o superior (M2 Ultra, M3 Ultra, M4 Max con 64/128 GB). Para la medición de referencia se usó NVIDIA H200 con backend MLX CUDA.
- Cabe en GPU de consumo: no en GPUs NVIDIA de consumo (24 GB o menos); sí en configuraciones Apple de gama alta.
- Opciones de despliegue: mlx-lm 0.32.2 o superior con `--trust-remote-code`; el modelo base admite SGLang con decodificación especulativa MTP (no incluida en esta conversión).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Ling-3.2-air-MLX-3bit | 124B | 5,5B | 256K | MIT | MLX safetensors 3-bit |
| Ling-3.2-air-MLX-4bit | 124B | 5,5B | 256K | MIT | MLX safetensors 4-bit |
| Ling-3.2-air (BF16 original) | 124B | 5,5B | 256K | MIT | safetensors BF16 |

Frente a la versión de 4 bits, la de 3 bits sacrifica fidelidad (KL medio 0,103 frente a 0,041; top-1 85,41% frente a 91,42% en WikiText-2) a cambio de 15 GB menos de memoria. Frente al modelo BF16 original, ambas cuantizaciones omiten visión y MTP. No se dispone de comparación con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Degradación medible de fidelidad: KL medio de 0,103 y top-1 del 85,41% en WikiText-2, lo que implica divergencias notables respecto a BF16, especialmente en generación libre.
- Pérdida de capacidades del modelo base: no incluye pesos de visión ni de decodificación especulativa MTP.
- Riesgo de alucinación material: el modelo base baja del 8,3% al 0,8% de all-pass en Harvey LAB-AA tras el filtro de alucinación, lo que indica que sin verificación externa la tasa de errores factuales es alta.
- Idiomas soportados no documentados en esta conversión.
- Contexto efectivo limitado por la memoria disponible: aunque el modelo base soporta 256K, en Apple Silicon con 64 GB el contexto práctico será mucho menor.
- Requiere `mlx-lm` 0.32.2 o superior y `--trust-remote-code`, lo que implica ejecutar código del repositorio.
- Licencia MIT permite uso comercial, pero conviene revisar el archivo NOTICE por atribuciones del modelo base.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso en producción ni validación comunitaria.
- Fecha de creación futura (2026-12-13) en los metadatos: verificar la integridad del repositorio antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-3bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Cuantización 4-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-4bit
- Cuantización 6-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-6bit
- Cuantización 8-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-8bit
- Benchmarks completos: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-3bit/blob/main/BENCHMARKS.md
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- ModelScope del modelo base: https://www.modelscope.cn/models/inclusionAI/Ling-3.2-air
- Ling-3.0-flash-VL (arquitectura relacionada): https://huggingface.co/inclusionAI/Ling-3.0-flash-VL
