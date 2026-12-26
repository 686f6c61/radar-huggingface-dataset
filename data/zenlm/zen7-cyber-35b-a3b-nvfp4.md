# zenlm/zen7-cyber-35b-a3b-nvfp4

## Resumen

Zen 7 Cyber 35B-A3B NVFP4 es una variante especializada en ciberseguridad ofensiva y defensiva del modelo multimodal de mezcla de expertos dispersa Zen 7 (35B parámetros totales, aproximadamente 3B activos por token), desarrollado por Zen LM en colaboración con Hanzo AI y Zoo Labs Foundation. Se deriva de la línea base canónica `v2g-hardortho-a085` (`zenlm/zen7-35b-a3b-nvfp4`) y mantiene la licencia Apache 2.0.

El modelo emplea una columna vertebral híbrida de 40 capas que combina 30 capas Gated DeltaNet con 10 capas de atención dispersa por consultas (QSA), 256 expertos enrutados con top-8 activos más un experto compartido, y una ventana de contexto nativa de 1.048.576 tokens. Su propuesta diferencial es una especialización de ciberseguridad fusionada en BF16 sobre tensores densos concretos (57 tensores especialistas en capas L24..35 y 64 ortogonalizaciones de escritura residual en L8..39), manteniendo bit-exactos los 122.882 tensores NVFP4 de expertos enrutados.

La cuantización ModelOpt NVFP4 (W4A4 en expertos) más FP8 en el embedding PLE reduce el coste de despliegue de un modelo de 35B y 1M de contexto. El estado de publicación es pre-release pendiente de certificación independiente `hanzo-gate`, por lo que las métricas de rendimiento deben tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido disperso MoE: 40 capas (30 Gated DeltaNet + 10 Query-Sparse Attention), 256 expertos enrutados top-8 + 1 experto compartido, clase `Zen7MoeForConditionalGeneration` multimodal image-text-to-text |
| Parametros totales | 35B |
| Parametros activos | ~3B por token generado |
| Longitud de contexto | 1.048.576 tokens nativos (`max_position_embeddings`) |
| Tipos de cuantizacion | ModelOpt NVFP4 (W4A4 en expertos), FP8 en PLE; etiqueta 8-bit |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (7 shards contiguos, 46.861.194.748 bytes indexados), complemento opcional `extras/zen7_loop_weights.safetensors` |

## Arquitectura y entrenamiento

La arquitectura combina dos mecanismos de secuencia en una misma columna vertebral: 30 capas Gated DeltaNet, propias de modelos de estado recurrente, y 10 capas de QSA (Query-Sparse Attention), un mecanismo de atención dispersa por consultas. El bloque MoE dispone de 256 expertos enrutados, de los que se activan los 8 principales por token, más un experto compartido. El embedding N-Gram PLE emplea 128 shards FP8 y se superpone con un overlay OSS PLE de 863 repositorios (7.098 buckets dispersos, `clipped = 0`). Existe un sidecar opcional `zen7_loop` que permite aplicar de 1 a 9 veces recurrencia en el núcleo.

La especialización en ciberseguridad se fusionó en BF16 sobre los shards 7..10 de la línea base, modificando 97 tensores densos únicos respecto a Base: 57 tensores densos especialistas en ciberseguridad en capas L24..35 y 64 ortogonalizaciones de escritura residual en L8..39 con `alpha = 1.3` (ortogonalización de rechazo por capa mediante `hanzoai/align` para flujos autorizados de ciberseguridad). Los 122.882 tensores NVFP4 de expertos enrutados permanecen bit-idénticos a la base canónica. No se han publicado detalles sobre volumen de tokens de entrenamiento, composición del dataset ni procesos de RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto y conversación multimodal: el pipeline es `image-text-to-text`, por lo que acepta texto e imágenes como entrada.
- Especialización en ciberseguridad ofensiva y defensiva: análisis y trabajo con flujos autorizados de seguridad como dominio principal.
- Razonamiento multi-paso y uso de herramientas en escenarios de seguridad, sujeto a la verificación independiente pendiente.
- Contexto largo de 1M tokens nativos, aplicable a análisis de logs, trazas y documentación extensa.
- Soporte de cuantización NVFP4 (W4A4) y FP8 en PLE para despliegue en hardware con aceleración FP4/FP8.
- Recurrencia opcional `zen7_loop` (1–9×) mediante sidecar de pesos.
- Capacidad multilingüe limitada: el modelo declara exclusivamente inglés.
- Compatibilidad sin parches con `basalt`, `vllm` y `hanzo-engine` según el manifiesto de empaquetado.

## Casos de uso

- Análisis de trazas y logs de seguridad: con 1M de contexto nativo se pueden ingerir días de eventos de varios sistemas y solicitar correlación de indicadores, cronologías de intrusión y resúmenes operativos.
- Asistencia en respuesta a incidentes: el modelo puede sostener conversaciones multi-turno largas sobre el estado de una intrusión, con la especialización en ciberseguridad alineada al dominio defensivo autorizado.
- Revisión de configuración y endurecimiento (hardening): uso como copiloto que analiza archivos de configuración y sugiere cambios, validando aparte cada propuesta en un entorno controlado.
- Análisis de código orientado a seguridad: revisión de fragmentos para detectar patrones conocidos de vulnerabilidad, siempre con revisión humana posterior por el riesgo de alucinación.
- Apoyo a pruebas de penetración autorizadas: generación de hipótesis de ataque y planes de validación en entornos con autorización explícita, apoyándose en la ortogonalización de rechazo aplicada en L8..39.
- Procesamiento de documentación extensa de seguridad y marcos normativos con contexto de 1M tokens para resúmenes y comparativas entre controles.
- Despliegue en entornos con GPU de nueva generación que soporten NVFP4 para reducir el coste de memoria frente a un BF16 de 35B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que solo se reportan métricas medidas y respaldadas por recibos (`eval_receipts/*.json`) y que la certificación independiente `hanzo-gate` está pendiente (estado pre-release). No se sustituyen puntuaciones no medidas entre formatos, por lo que no hay cifras que presentar.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio ocupa 227,8 GB y los pesos indexados suman 46,86 GB; el modelo declara cuantización NVFP4 (W4A4 en expertos) más FP8 en PLE, lo que reduce el peso en memoria frente a BF16, pero la model card no publica cifras de VRAM por configuración.
- GPU recomendadas: no indicadas en la información disponible; el requisito de NVFP4/FP8 implica hardware con soporte de cuantización de bajo bit, no especificado por el autor.
- Cabe en GPU de consumo: no disponible; debe comprobarse en el entorno de destino antes de asumirlo.
- Opciones de despliegue: `hanzo-engine serve` (documentado en la model card con ejemplo `--max-model-len 131072`), vLLM (`vllm_compatible = true`) y `basalt` (`basalt_compatible = true`). No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota: el parámetro `--max-model-len 131072` del ejemplo de la model card es una configuración de servicio, no el límite nativo; el máximo nativo es 1.048.576.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Estado |
|---|---|---|---|---|---|
| Zen 7 Cyber 35B-A3B NVFP4 | 35B totales / ~3B activos | 1.048.576 | Ciberseguridad autorizada | Apache 2.0 | Pre-release, pendiente `hanzo-gate` |
| Zen 7 35B-A3B NVFP4 (`zenlm/zen7-35b-a3b-nvfp4`) | 35B totales / ~3B activos | 1.048.576 (según línea base) | Base general | Apache 2.0 | Disponible |
| Zen 7 Coder NVFP4 | no disponible | no disponible | Código | no disponible | Disponible (referenciado en la model card) |
| Otras alternativas del mismo tamaño o tarea | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparativa directa documentada es con el modelo base `zenlm/zen7-35b-a3b-nvfp4`, del que esta variante se diferencia en los 97 tensores densos modificados y el overlay PLE; los tensores de expertos NVFP4 son bit-exactos a Base.

## Limitaciones y advertencias

- Estado pre-release: la certificación independiente `hanzo-gate` (12/12 recibos) está pendiente, por lo que no hay evidencia pública de rendimiento contrastada.
- Idiomas: declarado solo inglés; no hay garantías de calidad en castellano ni en otros idiomas.
- Riesgo de alucinación: el modelo está orientado a un dominio sensible (ciberseguridad), donde respuestas erróneas pueden causar daños graves; requiere revisión humana y validación en entorno controlado.
- Sesgos: no hay información disponible sobre sesgos conocidos.
- Uso responsable: la ortogonalización de rechazo se aplica para flujos autorizados de ciberseguridad; este modelo no debe usarse para actividades sin autorización explícita.
- Licencia: Apache 2.0, permite uso comercial y modificación con atribución; las atribuciones upstream se conservan en `NOTICE`.
- Huella en memoria: a pesar de la cuantización, el tamaño del repositorio (227,8 GB) implica un manejo de disco y despliegue considerable; conviene verificar el soporte NVFP4 del hardware antes de desplegar.
- Dependencia de ecosistema: la compatibilidad verificada es con `hanzo-engine`, `basalt` y `vllm`; no se documenta soporte de llama.cpp, Ollama ni TGI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- LinkedIn CEO Antje Worring: https://www.linkedin.com/in/antje-worring/
- LinkedIn CTO fundador Zach Kelling: https://www.linkedin.com/in/zeekay/
- Licencia Apache 2.0: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4/blob/main/LICENSE
- Atribuciones y avisos: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4/blob/main/NOTICE
