# zenlm/zen7-35b-a3b

## Resumen

Zen 7 Base 35B-A3B es un modelo de lenguaje de tipo Mezcla de Expertos (MoE) publicado por zenlm, con pesos en BF16 e imágenes/etiquetas orientadas a generación de texto y capacidades de codificación agéntica. Se deriva del modelo base Qwen/Qwen4-35B-A3B y se distribuye bajo licencia Apache-2.0, con soporte declarado para inglés, chino y multilingüe.

La relevancia del modelo reside en su ventana de contexto declarada de 1.048.576 posiciones, aunque la propia model card advierte que el límite de posiciones no garantiza calidad de recuperación sobre tal longitud. El paquete contiene 1.466 tensores distribuidos en 33 shards, con un total aproximado de 113,6 GB de pesos en BF16, lo que lo sitúa en el rango de despliegue con GPU de servidor.

El modelo está destinado a tareas de generación de texto, razonamiento, codificación agéntica y soporte MCP, con especial relevancia para desarrolladores que necesiten un MoE de gran contexto bajo una licencia permisiva. No se acompaña de informe de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4 MoE), 40 capas, 8 expertos enrutados por token de 256 |
| Parametros totales | 56.823.261.843 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 posiciones |
| Tipos de cuantizacion | BF16 (paquete publicado); otras cuantizaciones no disponibles |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (1.466 tensores en 33 shards, 113.646.722.552 bytes) + pesos auxiliares en extras/zen7_loop_weights.safetensors (24.549.824 bytes) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE derivada de Qwen4, con 40 capas y enrutamiento que activa 8 expertos por token sobre un total de 256. La configuración incluye `ple_layer_ids = [2]` y una ventana máxima de 1.048.576 posiciones. Se distribuye en BF16 con safetensors, e incluye un índice de tensores y un manifiesto de empaquetado (`zen7_bf16_manifest.json`) que identifica la release `v20261219-v2g-enso-v2-hardortho-a085` y menciona 92 tensores actualizados.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO u otras etapas de alineamiento. La model card tampoco describe innovaciones técnicas adicionales como decodificación especulativa o atención lineal, más allá del tamaño de contexto declarado. Existe una advertencia explícita del autor: "el límite de posiciones por sí solo no establece la calidad de recuperación sobre esa longitud".

## Capacidades

- Generación de texto conversacional en inglés, chino y multilingüe.
- Razonamiento de múltiples pasos gracias a la ventana de contexto declarada de 1.048.576 posiciones.
- Codificación agéntica (etiquetas `agentic-coding` en el repositorio).
- Soporte de MCP (Model Context Protocol) según las etiquetas de la model card.
- Capacidad declarada de image-text-to-text en las etiquetas del Hub.
- Integración con transformer y safetensors, así como compatibilidad con endpoints.
- Modo "freehand" según las etiquetas del repositorio (naturaleza no detallada).
- No se documentan explícitamente tool calling, function calling ni modo de razonamiento (thinking) más allá de las etiquetas.

## Casos de uso

- Generación de código asistida en IDE con contexto de repositorio completo: la ventana de 1.048.576 posiciones permite incluir múltiples archivos y documentación en el prompt, aunque el autor advierte que no hay garantía de recuperación sobre toda la longitud.
- Agentes autónomos con MCP: el modelo puede actuar como núcleo de razonamiento en sistemas basados en Model Context Protocol, integrando herramientas externas en flujos de trabajo de varias etapas.
- Asistentes multilingües (inglés y chino): el soporte declarado para ambos idiomas lo hace adecuado para productos con usuarios en mercados angloparlantes y sinoparlantes.
- Chat conversacional de contexto largo: diálogos prolongados o análisis de documentos extensos, siempre validando la precisión de la recuperación sobre el contexto real.
- Revisión de código y análisis estático asistido: con el contexto amplio, se puede usar en pipelines de revisión para analizar cambios grandes y múltiples dependencias.
- Exploración de investigación: como modelo base para experimentos con MoE de gran escala bajo licencia Apache-2.0, permitiendo redistribución y modificaciones.
- Procesamiento de documentación técnica combinada con imágenes (por la etiqueta image-text-to-text), por ejemplo, manuales con diagramas, aunque esta capacidad no está detallada en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La propia model card indica: "No benchmark report for this package accompanies the weights."

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: los pesos ocupan aproximadamente 113,6 GB, por lo que se requiere como mínimo el equivalente a una GPU de 140-160 GB de VRAM (por ejemplo, H200 o varias A100/H100 en paralelo).
- GPU recomendadas: múltiples A100 80GB, H100 80GB o H200 para BF16; el modelo no cabe en una sola RTX 4090 (24 GB) en BF16.
- Consumer GPU: no cabe en GPUs de consumo en la cuantización publicada (BF16). No se publican versiones GGUF ni cuantizaciones de menor precisión en este repositorio.
- Opciones de despliegue: formato transformers + safetensors, con ecosistema compatible con vLLM, TGI y llama.cpp si se generan conversiones a otros formatos (no incluidas en el paquete). La etiqueta `endpoints_compatible` sugiere despliegue en infraestructura de endpoints de Hugging Face.
- Latencia y throughput: no disponibles.
- Verificación de integridad: la model card recomienda descargar a un directorio nuevo y comprobar contra `SHA256SUMS`; se puede fijar una revisión concreta mediante `--revision` y el commit ID completo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zen 7 Base 35B-A3B (zenlm) | 56,8 B totales, MoE (8/256 expertos) | 1.048.576 | Apache-2.0 | Hugging Face, safetensors BF16, 34 archivos |
| Qwen/Qwen4-35B-A3B (modelo base) | según Qwen4-35B-A3B; arquitectura MoE | según Qwen4-35B-A3B | según Qwen4; no confirmada en la información | Hugging Face |
| No hay más alternativas comparables en la información disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa documentada es con Qwen/Qwen4-35B-A3B, del que Zen 7 Base deriva. La información proporcionada no incluye otros modelos de la misma categoría para contrastar parámetros, contexto ni rendimiento.

## Limitaciones y advertencias

- No se han publicado benchmarks ni informe de rendimiento que acredite la calidad del modelo frente a su base.
- La model card advierte explícitamente de que la ventana de 1.048.576 posiciones no garantiza la calidad de recuperación sobre toda la longitud.
- "Paired-format certification remains unverified": la certificación de formatos emparejados no está verificada.
- No se especifican datos de entrenamiento, composición del dataset ni etapas de alineamiento (RLHF/DPO), lo que dificulta evaluar sesgos y comportamiento en casos límite.
- Riesgo de alucinación conforme a un modelo de lenguaje sin benchmarks públicos que lo cuantifiquen; requiere evaluación propia.
- Idiomas declarados: inglés, chino y multilingüe genérico; no se detalla la cobertura concreta del resto de idiomas, lo que puede afectar a despliegues en castellano u otros idiomas europeos.
- Licencia Apache-2.0: permite uso comercial, modificación y redistribución con atribución y avisos; es necesario consultar NOTICE y LICENSE en el repositorio.
- El tamaño de pesos (113,6 GB en BF16) implica requisitos de hardware elevados y costes de despliegue citados en GPU de centro de datos; no existe versión cuantizada publicada en este repositorio.
- La naturaleza de la etiqueta "freehand" no está documentada y no debe asumirse como una capacidad verificada.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b
- Sumas de verificación: https://huggingface.co/zenlm/zen7-35b-a3b/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen7-35b-a3b/raw/main/LICENSE
- Atribuciones: https://huggingface.co/zenlm/zen7-35b-a3b/raw/main/NOTICE
- Sitio del autor: https://zenlm.io
- Hanzo AI, Inc.: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
