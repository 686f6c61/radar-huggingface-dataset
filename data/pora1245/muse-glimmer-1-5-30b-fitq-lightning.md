# pora1245/Muse-Glimmer-1.5-30B-FITQ-Lightning

## Resumen

Muse-Glimmer-1.5-30B-FITQ-Lightning es un checkpoint cuantizado de forma mixta del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B` (y su variante assistant), publicado por el usuario `pora1245`. El objetivo es comprimir un modelo en BF16 de aproximadamente 60 GB hasta presupuestos de VRAM de 8, 12, 16 y 24 GB o más, mediante tres niveles de precisión (`t4`, `t3`, `t2`) del formato propietario FITQ 1.0, manteniendo la fidelidad de modelado de lenguaje respecto al original.

El paquete incluye además borradores (drafters) `DFlash-2` re-destilados con corpus equilibrado en coreano e inglés para decodificación especulativa (aceleraciones declaradas de 2,3× a 3,1×), y un codificador visual cuantizado compartido (`vision_t4`) entre los tres niveles. Todo está orientado al runtime propio de autor, HDFLab Lightning v0.93.0, que viene empaquetado en el repositorio.

Es relevante ahora porque propone una vía para ejecutar un modelo de 30 000 millones de parámetros con capacidades de visión y soporte coreano/inglés en GPU de consumo, algo que el checkpoint BF16 original (60 GB) no permite. La licencia Apache 2.0 facilita su uso comercial, aunque la infraestructura de inferencia es de código propio y requiere compilación local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 52 capas (39 capas de atención deslizante y 13 de atención completa); 416 matrices del decodificador más `lm_head`; arquitectura base no detallada en la información disponible |
| Parametros totales | 30B (según nombre del modelo y base `Muse-Glimmer-1.5-30B`); desglose exacto no disponible |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K (mencionado en pruebas de concurrencia "32K"); máximo oficial no disponible |
| Tipos de cuantizacion | FITQ 1.0 con asignación de bits no uniforme: formatos trellis `t2`, `t3`, `t3p5`, `t4`, `t5` y `plain8`; pesos críticos (`embed_tokens` de 2,505 GiB y layer norms) en BF16 exacto; codificador visual `vision_t4` (967 MB / 923 MiB) |
| Idiomas soportados | Inglés, coreano y multilingüe (según tags); conjunto completo de idiomas no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | FITQ 1.0 (formatos trellis) para los pesos cuantizados; BF16 para embeddings y layer norms; codificador visual en formato `.fitq`; pesos en safetensors no disponibles |

Tamaños de los niveles de pesos GPU activos (`W`):

| Nivel | GPU `W` | Ratio vs. BF16 | Composición |
|---|---:|---:|---|
| `t4` | 12,65 GiB | ~1/5 | `t4:269 + t5:148` + `plain8` en `lm_head` |
| `t3` | 9,30 GiB | ~1/6 | `t3:306 + t3p5:7 + t4:104` + `t4` en `lm_head` |
| `t2` | 5,60 GiB | ~1/10 | `t2:312 + t4:104` |

El repositorio ocupa 41,2 GB e incluye el motor `engine/` (3,29 MB) con soporte FITQ 1.0, DFlash-2 y visión.

## Arquitectura y entrenamiento

La información disponible no detalla el entrenamiento del modelo base (número de tokens, composición del dataset ni uso de RLHF/DPO). Lo que sí se describe es el proceso de cuantización y destilación aplicado para generar este checkpoint:

- **Asignación de bits sensible a la sensibilidad:** de las 416 matrices del decodificador (52 capas: 39 de atención deslizante y 13 de atención completa) más `lm_head`, las proyecciones sensibles y las cabezas de salida reciben formatos trellis de mayor precisión (`t3p5`, `t4`, `t5`, `plain8`) en lugar de compresión uniforme. En `t4`, la tasa de flips de alta confianza se reduce un 55% frente a `t4` uniforme heredado (0,040%); en `t3`, un 67% frente a `t3` uniforme (0,136%). `embed_tokens` (2,505 GiB) y las layer norms se mantienen en BF16 exacto dentro de cada checkpoint para evitar degradación de tokens de entrada; en GPU de 20 GiB o menos, HDFLab Lightning mantiene `embed_tokens` en RAM del host.
- **Decodificación especulativa DFlash-2:** dos borradores (3 capas `3l-kor` y 5 capas `5l-kor`) re-destilados sobre corpus balanceados coreano+inglés, cuantizados en `t2` (+310 MiB y +718 MiB respectivamente) y separados por distribución de destino (`t2-only-*` para el nivel `t2`, frente a los compartidos por `t3`/`t4`). Se verifican con árbol de draft (`3l-kor` → `draft_max_k = 11`, `draft_tree = "7,2,1,1"`; `5l-kor` → `draft_max_k = 15`, `draft_tree = "11,2,1,1"`), con aceleración declarada de 2,3×–3,1×.
- **Visión compartida:** un único `vision_t4` se reutiliza en los tres niveles. En modo streaming del runtime usa 0 MiB de pesos GPU permanentes, ocupando aproximadamente una ranura de contexto solo durante la codificación de imagen.

## Capacidades

- Generación de texto y modelado de lenguaje multimodal (entrada de imagen y texto, pipeline `image-text-to-text`).
- Comprensión de imagen mediante el codificador visual `vision_t4`.
- Soporte multilingüe con especial atención a inglés y coreano (tags `en`, `ko`, `multilingual`).
- Inferencia acelerada por decodificación especulativa con borradores DFlash-2 y verificación por árbol.
- Ejecución en modo streaming de pesos desde host RAM, lo que permite presupuestos de VRAM reducidos.
- Servicio concurrente de múltiples peticiones de contexto largo (hasta 32K por petición).
- Capacidades de tool calling, function calling, agentes, matemáticas o razonamiento extendido: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue de un LLM de 30B en GPU de consumo: con el nivel `t2` (5,60 GiB de pesos GPU) o `t3` (9,30 GiB), el modelo cabe en una RTX 3060 o en una GPU de 8–12 GB con el modo streaming de embeddings, permitiendo prototipado y uso personal sin infraestructura de centro de datos.
- Atención al cliente multilingüe coreano-inglés: los borradores re-destilados sobre corpus KO+EN y la retención de fidelidad del 97,5% en `KO16` con `t3` lo hacen adecuado para conversaciones con usuarios coreanos con soporte de imagen, aunque el límite contextual (32K) y la concurrencia dependerán de la GPU.
- Extracción de información documental con imagen: el pipeline `image-text-to-text` con `vision_t4` permite describir capturas, extraer datos de formularios o resumir figuras en flujos de análisis documental.
- Servidor de inferencia de bajo presupuesto en producción interna: `t3` + `5l-kor` reporta hasta 13 peticiones concurrentes de 32K en una RTX 5080 (54,9 tok/s por usuario, 712 tok/s agregados), útil para equipos con un solo nodo GPU.
- Evaluación comparativa de cuantización: las métricas de retención PPL, KL y flips permiten usar el paquete como referencia para estudiar el impacto de cuantización mixta en modelos multimodales de 30B.
- Automatización de pruebas de calidad de inferencia (evaluación de PPL y KL): `fitq eval` con conjuntos `STD24` y `KO16` permite reproducir la evaluación de fidelidad frente a BF16 en cada nivel.
- Generación de contenido asistida por imagen para sitios web o redes en idioma coreano e inglés, ejecutada localmente sin enviar datos a servicios externos.

## Benchmarks y rendimiento

Evaluación de fidelidad de modelado de lenguaje frente al BF16 original (`fitq eval`, simulación de servicio `A8`). `STD24`: 24 documentos × 2 048 tokens en 6 dominios (23 893 tokens evaluados); `KO16`: 16 documentos coreanos × 2 048 tokens (21 728 tokens evaluados). Retención = PPL BF16 ÷ PPL cuantizado.

| Checkpoint | GPU `W` activo | Retención BF16 (STD24 / KO16) | Top-1 / Top-5 Match | STD24 PPL · KL | KO16 PPL · KL | Flips alta confianza (p≥0,90) |
|---|---:|---:|---:|---:|---:|---:|
| BF16 original | ~60 GiB | 100,0% / 100,0% | 100% / 100% | 3,245 · 0,000 | 5,130 · 0,000 | 0,000% |
| `t4` | 12,65 GiB | 99,6% / 99,2% | 96,2% / 99,7% | 3,258 · 0,025 | 5,170 · 0,037 | 0,040% (-55%) |
| `t3` | 9,30 GiB | 97,3% / 97,5% | 93,1% / 99,3% | 3,334 · no disponible | no disponible | 0,136% (-67%) |
| `t2` | 5,60 GiB | 89,9% / 86,0% | no disponible | no disponible | no disponible | no disponible |

Rendimiento de inferencia declarado (HDFLab Lightning, Windows 11 como base de referencia, `T=0,6`, 0% de caché de prefijo):

| Configuración | VRAM objetivo | Velocidad de decodificación | Prefill | Concurrencia 32K |
|---|---|---:|---:|---:|
| `t3` + `5l-kor` | 16 GB | RTX 5080: 216 tok/s (202 tok/s a 32K) | 4 004 → 2 850 tok/s | 13× 32K (54,9 tok/s por usuario, 712 tok/s agregados) |
| `t3` + `3l-kor` | 12 GB | RTX 3060: 65 tok/s; RTX 5080 (cap simulado 12 GB): 165 tok/s | no disponible | 2× 32K en RTX 3060 (50,0 tok/s por usuario); 3× 32K en RTX 5080 (106,7 tok/s por usuario) |
| `t2` + `3l-kor` | 8 GB | RTX 3060: 97 tok/s; RTX 5080: 223 tok/s | no disponible | 3× 32K (49,3 y 110,0 tok/s por usuario) |
| `t4` + `5l-kor` | 16 GB+ nativo | RTX 5080: 167 tok/s (194 tok/s con `T=0,0`) | no disponible | 2× 32K (123 tok/s por usuario) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni similares) en la información disponible.

## Requisitos de hardware

- VRAM estimada: `t4` con 12,65 GiB de pesos GPU (perfil de 16 GB+); `t3` con 9,30 GiB (perfil de 12–16 GB); `t2` con 5,60 GiB (perfil de 8 GB). A esto se suman KV cache de contexto y el codificador visual (0 MiB permanentes en modo streaming, unas 923 MiB si se carga).
- GPU recomendadas: RTX 5080 (datos de rendimiento nativos), RTX 3060 (evaluación de 12 GB y cap simulado de 8 GB). En el nivel `t4` se indica 16 GB+ nativo. Para GPUs de 20 GiB o menos, `embed_tokens` se mantiene automáticamente en RAM del host.
- Cabe en GPU de consumo: sí, en RTX 3060 y RTX 5080 con los niveles `t2`/`t3`; `t4` y contextos largos concurrentes requieren al menos 16 GB.
- Despliegue: el paquete está diseñado para HDFLab Lightning v0.93.0, con una carpeta `engine/` descomprimida y compilable localmente con `engine/tools/build.py`. El repositorio de motor en GitHub permite compilaciones reducidas (`--no-vision`, `--drafter off`) y soporte multimodelo. No se mencionan vLLM, llama.cpp, Ollama ni TGI como opciones compatibles.
- Latencia y throughput: los valores de prefill y decodificación se detallan en la tabla de benchmarks; la latencia por token se puede derivar de las cifras de tok/s indicadas.

## Comparativa con modelos similares

No se han encontrado alternativas comparables en la información proporcionada. La tabla siguiente recoge únicamente los niveles dentro del propio paquete, que comparten arquitectura y difieren en cuantización, presupuesto de memoria y fidelidad.

| Variante | GPU `W` activo | Retención BF16 (STD24/KO16) | VRAM objetivo | Velocidad RTX 5080 (tok/s) |
|---|---:|---:|---|---:|
| `t4` + `5l-kor` | 12,65 GiB | 99,6% / 99,2% | 16 GB+ | 167 (194 con T=0,0) |
| `t3` + `5l-kor` | 9,30 GiB | 97,3% / 97,5% | 16 GB | 216 (202 a 32K) |
| `t3` + `3l-kor` | 9,30 GiB | 97,3% / 97,5% | 12 GB | 165 (cap simulado) |
| `t2` + `3l-kor` | 5,60 GiB | 89,9% / 86,0% | 8 GB | 223 |

## Limitaciones y advertencias

- El modelo base es de terceros (`meta-models`); la ficha no describe sesgos ni riesgos de alucinación específicos del modelo original, por lo que el uso en producción debe asumir los riesgos habituales de un LLM de 30B.
- La degradación en el nivel `t2` es notable (retención del 89,9% en inglés y 86,0% en coreano), lo que puede reducir la calidad en tareas sensibles; `t4` es el perfil casi sin pérdida (KL 0,025).
- La evaluación de fidelidad cubre únicamente modelado de lenguaje sobre 6 dominios (`STD24`) y coreano (`KO16`); no hay datos de rendimiento en tareas de razonamiento, código, matemáticas ni visión.
- El runtime es propio (HDFLab Lightning v0.93.0), no estándar y vinculado a Windows en las pruebas base; la portabilidad a otros motores no está garantizada por la información disponible.
- Los borradores DFlash-2 y la verificación por árbol son específicos de la implementación; usar los parámetros recomendados (`draft_max_k`, `draft_tree`) y la pareja correcta de drafter y nivel (`t2-only-*` frente a `t3`/`t4`) es necesario para mantener el rendimiento y la distribución de salida.
- La licencia Apache 2.0 permite uso comercial, pero la de los checkpoints base no se detalla en la información proporcionada y debe verificarse.
- El contexto mencionado en pruebas es de 32K; el máximo oficial del modelo base no está disponible.
- El modo streaming ocupa aproximadamente una ranura de contexto mientras codifica imágenes, lo que puede reducir la concurrencia efectiva en servidores ajustados.

## Enlaces

- Hugging Face: https://huggingface.co/pora1245/Muse-Glimmer-1.5-30B-FITQ-Lightning
- README en coreano: https://huggingface.co/pora1245/Muse-Glimmer-1.5-30B-FITQ-Lightning/blob/main/README_KO.md
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante assistant: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Motor de inferencia HDFLab Lightning: https://github.com/pora1245/hdlab-Lightning
- Documentación interna del motor (AGENTS.md): https://github.com/pora1245/hdlab-Lightning/blob/main/AGENTS.md
