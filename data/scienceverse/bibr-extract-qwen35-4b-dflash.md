# scienceverse/bibr-extract-qwen35-4b-dflash

## Resumen

`bibr-extract-qwen35-4b-dflash` es un modelo borrador (drafter) de decodificación especulativa por difusión de bloques, desarrollado por scienceverse para acelerar la inferencia de sus modelos de extracción estructurada de 4B basados en Qwen3.5. No es un modelo de lenguaje autónomo: se acopla en vLLM (>= 0.35.0) a un verificador BF16 o W4A16 y propone bloques de hasta 15 tokens en paralelo por cada paso de verificación, preservando la distribución de salida del modelo objetivo.

El modelo parte del borrador genérico `z-lab/Qwen3.5-4B-DFlash` y se ha adaptado al dominio de `bibr`, una herramienta de extracción de metadatos y contenido estructurado a partir de PDFs científicos de acceso abierto (PubMed Central). La adaptación se entrenó con 9.306 trayectorias on-policy capturadas del propio pipeline, cubriendo las 11 tareas de extracción de `bibr` y 15 particiones lingüísticas (inglés más alemán, francés, español, portugués, italiano, chino, japonés, coreano, ruso, polaco, neerlandés, turco, ucraniano y checo).

Su relevancia es práctica: en las pruebas del autor sobre 200 peticiones retenidas, eleva la aceptación de tokens especulativos de 7,45 a 10,56 con `k=11` (frente al borrador zero-shot) y multiplica por más de tres el throughput en `c=1` respecto al baseline W4A16 sin especulación, manteniendo un JSON válido en el 100 % de las ejecuciones. La arquitectura es un transformer de 6 capas con atención de ventana deslizante en 5 de ellas y atención completa en la última, con `block_size = 16`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 block-diffusion drafter (6 capas: 5 con sliding-window @ 4096 y 1 con atención completa) |
| Parametros totales | 634.425.856 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explícita; ventana deslizante de 4096 en 5 capas y `block_size = 16`; el verificador se sirve con `--max-model-len 32768` |
| Tipos de cuantizacion | BF16 (pesos publicados); se usa junto a verificadores BF16 o W4A16 |
| Idiomas soportados | no disponible de forma explícita; el entrenamiento cubrió inglés y 14 idiomas adicionales (de, fr, es, pt, it, zh, ja, ko, ru, pl, nl, tr, uk, cs) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (1,27 GB en BF16, formato nativo `vllm-project/speculators`) |

## Arquitectura y entrenamiento

El borrador es un transformer de 6 capas derivado de Qwen3 con decodificación especulativa por difusión de bloques: en lugar de proponer tokens de uno en uno, genera bloques de hasta 16 posiciones (15 tokens especulativos más el token de máscara `248077`) que el verificador valida en paralelo. Cinco capas usan atención de ventana deslizante de 4096 tokens y la sexta usa atención completa. El modelo consume los estados ocultos de 8 capas del verificador (`aux_hidden_state_layer_ids = [2, 6, 10, 14, 18, 22, 26, 30]`) como señal auxiliar, lo que le permite condicionar las propuestas al contexto interno del modelo objetivo.

El entrenamiento partió del borrador genérico `z-lab/Qwen3.5-4B-DFlash` (Apache-2.0, Z-Lab y Modal), convertido al formato nativo de `vllm-project/speculators` con `speculators convert --algorithm dflash`. Se generaron 9.306 trayectorias on-policy únicas (14,0 M tokens de prompt y 2,11 M de completion) capturadas del propio `bibr` en modo `full`, sin thinking, temperatura 0,0 y salida JSON forzada con XGrammar, ejecutando contra el verificador BF16 `tranche3-v2` sobre unos 1.400 PDFs nuevos de PMC (CC-BY/CC0). Se excluyeron estrictamente los 325 papers de `scienceverse/bibr-jats-eval` y el split de evaluación congelado de 44 papers. La receta usó `speculators==0.9.0a0` con estados ocultos BF16 en línea sobre A100-SXM4-40GB: 3 épocas, split 95/5, AdamW con `lr = 8e-5`, `weight_decay = 0.01`, schedule coseno, `gradient_accumulation_steps = 2`, empaquetado de secuencias de 8192 tokens, `max_anchors = 256` y pérdida `fused_linear` (cross-entropy más ponderación D-PACE por posición). La validación convergió de `val/loss` 0,302 a 0,284, con `val/eal = 13,310/16,0` y tasas de aceptación por posición de 99,2 % en `pos_1`, 93,0 % en `pos_7`, 87,9 % en `pos_10` y 72,8 % en `pos_15`.

## Capacidades

- Generación especulativa de tokens en bloques de hasta 15 posiciones por paso de verificación, preservando la distribución del verificador.
- Aceleración de inferencia para extracción estructurada con salida JSON validada por esquema (XGrammar).
- Soporte de las 11 tareas de extracción de `bibr`: `EquationExtractionResult`, `ResearchIntegrityLLM`, `SectionClassificationResult`, `TitleKeywordsLLM`, `AuthorsLLM`, `CitationResolutionResult`, `FrontMatterResult`, `RefAnchors`, `CoreMetadataLLM` y `PaperTypeLabel`.
- Funcionamiento con verificadores BF16 y W4A16 del mismo linaje (`tranche3-v2`).
- Cobertura multilingüe en el entrenamiento: inglés más 14 idiomas europeos y asiáticos.
- Integración con tooling de `vLLM` mediante `--speculative-config` con método `dflash`.
- No soporta tool calling ni razonamiento autónomo por sí mismo: hereda las capacidades del verificador al que se acopla.

## Casos de uso

- Extracción de metadatos de artículos científicos a escala: procesar lotes de PDFs de PMC con `bibr` usando el verificador W4A16 y este borrador con `k=11`, obteniendo 1.858,9 tok/s en `c=16` frente a 1.023,0 tok/s del baseline sin especulación.
- Pipelines de ingestión documental en producción: el borrador mantiene el 100 % de JSON válido en las pruebas retenidas, por lo que encaja en flujos donde la salida estructurada es obligatoria y la latencia importa.
- Servicio interactivo de un solo documento (`c=1`): con `num_speculative_tokens: 15` se optimiza la latencia por paper, alcanzando 672,6 tok/s frente a 201,9 tok/s del baseline W4A16.
- Procesamiento por lotes con alta concurrencia (`c=48`): el borrador escala a 1.822,5 tok/s con `k=7`, útil para reindexar corpus completos de revistas de acceso abierto.
- Extracción multilingüe de literatura científica: el entrenamiento cubrió 15 particiones lingüísticas, lo que permite aplicar el mismo pipeline a papers en alemán, francés, español, chino, japonés, etc.
- Reducción de coste en GPU: al duplicar o triplicar el throughput del verificador, se reduce el número de A100 necesarias para un mismo volumen de extracción.
- Evaluación comparativa de pipelines de extracción: sirve como componente de referencia para medir el impacto de la decodificación especulativa en tareas de extracción estructurada.

## Benchmarks y rendimiento

Aceptación frente al borrador zero-shot `z-lab/Qwen3.5-4B-DFlash` (`c=16`, 200 peticiones retenidas, temperatura 0,0, XGrammar):

| Profundidad | EAL zero-shot `z-lab` | EAL este borrador | Ganancia | Tasa de aceptación del slot más profundo |
|---|---:|---:|---:|---|
| `k=7` (máx. 8,0) | 6,07 (72,5 %) | 7,50 (92,8 %) | +1,43 tok/paso | `pos_6`: 55,6 % → 85,7 % |
| `k=11` (máx. 12,0) | 7,45 (58,7 %) | 10,56 (86,9 %) | +3,11 tok/paso | `pos_10`: 33,7 % → 72,9 % |
| `k=15` (máx. 16,0) | 8,10 (47,3 %) | 12,84 (79,0 %) | +4,74 tok/paso | `pos_14`: 15,8 % → 52,9 % |

Throughput con `--gpu-memory-utilization 0.85` en A100-SXM4-40GB:

| Objetivo y configuración | `c=1` tok/s | `c=16` tok/s | `c=16` wall | `c=48` tok/s | EAL@16 | JSON match vs. baseline |
|---|---:|---:|---:|---:|---:|---:|
| W4A16 baseline (sin especulación) | 201,9 | 1.023,0 | 37,9 s | 1.402,0 | 1,00 | base |
| W4A16 + MTP nativo `k=3` | 325,7 | 1.361,3 | 28,6 s | 1.555,7 | 3,64 | 0,960 |
| W4A16 + `z-lab` zero-shot `k=11` | 537,5 | 1.618,4 | 24,0 s | 1.654,2 | 7,45 | 0,960 |
| W4A16 + este borrador `k=7` | 570,9 | 1.719,8 | 22,6 s | 1.822,5 | 7,47 | 0,955 |
| W4A16 + este borrador `k=11` | 672,6 | 1.858,9 | 20,9 s | no disponible | 10,56 | no disponible |

Validación interna del entrenamiento: `val/loss` 0,302 → 0,285 → 0,284; `val/eal = 13,310/16,0`; aceptación por posición 99,2 % (`pos_1`), 93,0 % (`pos_7`), 87,9 % (`pos_10`) y 72,8 % (`pos_15`).

## Requisitos de hardware

- El borrador en BF16 ocupa 1,27 GB de pesos y se sirve junto al verificador; el conjunto cabe en una A100-SXM4-40GB con `--gpu-memory-utilization 0.85` según las pruebas del autor.
- GPU recomendadas: A100-SXM4-40GB (configuración de referencia de los benchmarks); H100 y L40S son compatibles con vLLM >= 0.35.0, aunque no hay cifras publicadas para ellas.
- En GPU de consumo: no hay datos publicados; el verificador de 4B en W4A16 más el borrador de 1,27 GB podría caber en tarjetas de 24 GB, pero no está verificado por el autor.
- Despliegue: exclusivamente vLLM >= 0.35.0 con `--speculative-config '{"method":"dflash", ...}'`; no es compatible con llama.cpp, Ollama ni TGI según la información disponible.
- Latencia y throughput: 672,6 tok/s en `c=1` y 1.858,9 tok/s en `c=16` con W4A16 y `k=11`; `k=15` para latencia pura en `c=1` y `k=7` cuando se necesita más margen de KV-cache.
- El modelo declara `inference: false` en la model card: no debe cargarse como modelo de lenguaje independiente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | EAL@16 (`k=11`) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `scienceverse/bibr-extract-qwen35-4b-dflash` | 634 M | ventana deslizante 4096, `block_size` 16 | 10,56 | Apache-2.0 | Hugging Face, vLLM >= 0.35.0 |
| `z-lab/Qwen3.5-4B-DFlash` (zero-shot) | no disponible | no disponible | 7,45 | Apache-2.0 | Hugging Face |
| MTP nativo del verificador (`k=3`) | no disponible | no disponible | 3,64 | Apache-2.0 (verificador) | integrado en vLLM |

## Limitaciones y advertencias

- No es un modelo de lenguaje autónomo: requiere un verificador `bibr-extract-qwen35-4b` (BF16 o W4A16) en la revisión `tranche3-v2`; usarlo con otro objetivo invalida las garantías de distribución.
- Solo funciona con vLLM >= 0.35.0 y el método `dflash`; no hay soporte documentado para otros runtimes.
- El entrenamiento se hizo con `enable_thinking=false`, temperatura 0,0 y salida JSON forzada con XGrammar; el rendimiento fuera de ese régimen no está caracterizado.
- El dominio es la extracción estructurada de literatura científica en PMC; el comportamiento en otros dominios o formatos de documento no está evaluado.
- La model card no publica análisis de sesgos, tasas de alucinación ni evaluación de seguridad.
- Los benchmarks se limitan a 200 peticiones retenidas de 44 papers; la varianza en corpus muy distintos puede ser mayor.
- La licencia Apache-2.0 permite uso comercial, pero el verificador y el borrador base tienen sus propias condiciones que conviene revisar.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scienceverse/bibr-extract-qwen35-4b-dflash
- Verificador BF16: https://huggingface.co/scienceverse/bibr-extract-qwen35-4b
- Verificador W4A16: https://huggingface.co/scienceverse/bibr-extract-qwen35-4b-W4A16
- Borrador base: https://huggingface.co/z-lab/Qwen3.5-4B-DFlash
- Repositorio `bibr`: https://github.com/scienceverse/bibr
- Repositorio `speculators`: https://github.com/vllm-project/speculators
- Split de evaluación `bibr-jats-eval`: https://huggingface.co/datasets/scienceverse/bibr-jats-eval
- Paper de referencia: arXiv:2602.06036
