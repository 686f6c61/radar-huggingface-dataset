# sinoziqi/lora-openaudit-table-v1

## Resumen

`lora-openaudit-table-v1` es un adaptador LoRA especializado (rsLoRA) en formato MLX para el modelo base `mlx-community/gemma-4-26b-a4b-it-4bit`, desarrollado por el usuario `sinoziqi`. Su propósito es muy concreto: vincular notas al pie de tablas científicas y marcadores de nota (`*`, `†`, `‡`, `§`, `a`, `b`, `1`, `\tablenotes`, `$^\dagger$`, `<tfoot>`, `<sup>`) a las celdas exactas que referencian en tablas Markdown, LaTeX y HTML. Forma parte del ecosistema `openaudit` y se etiqueta como "Track 11 (`table_footnote_binding`)".

El adaptador pesa aproximadamente 71 MB (`74.393.144` bytes) y se apoya en el modelo base Gemma-4-26B-A4B-it-4bit, que es una arquitectura MoE con 26.000 millones de parámetros totales y unos 4.000 millones activos. El adaptador en sí tiene 18,586 millones de parámetros entrenables sobre 25.233,053 millones totales del modelo (0,074 %). La innovación principal es que el adaptador no emite juicios ni veredictos: produce JSON estructurado con enlaces de notas al pie, y delega la verificación simbólica de 50 dígitos a un kernel externo llamado `truthlens-openaudit`.

Es relevante porque ataca un problema muy específico de la verificación científica automatizada: distinguir modificadores de protocolo matemático legítimos (como `avg@64`, denominadores evaluables `mITT`, SD poblacional con `ddof=0` o errores correlacionados en CFA) de marcadores de significación estadística pura (`*p < 0.05`, Bonferroni), evitando falsos positivos en pipelines de auditoría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador MLX rsLoRA sobre transformer MoE (Gemma-4) |
| Parametros totales | 25.233,053 M (modelo base); 18,586 M entrenables en el adaptador (0,074 %) |
| Parametros activos | 4B (modelo base MoE) |
| Longitud de contexto | 2304 tokens (max_seq_length de entrenamiento); contexto del base no disponible |
| Tipos de cuantizacion | Base en 4 bits (sufijo `-4bit` del modelo base); cuantizaciones del adaptador no disponibles |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`adapters.safetensors`, 74.393.144 bytes / 70,95 MiB) |

## Arquitectura y entrenamiento

El adaptador es un rsLoRA de rango 16 con `alpha = 32.0` y escala efectiva `alpha / sqrt(r) = 8.0`. Se aplica sobre los 30 bloques transformer densos del modelo base, cubriendo 205 módulos lineales LoRA (410 tensores): `self_attn.{q,k,v,o}_proj` y `mlp.{gate,up,down}_proj`. El modelo base, Gemma-4-26B-A4B-it-4bit, es un transformer MoE con 4B de parámetros activos y cuantización de 4 bits.

El entrenamiento se realizó con 244 iteraciones de micro-batch, `grad_accum = 4`, `lr = 2.0e-5`, `max_seq_length = 2304` y `mask_prompt = true`. La pérdida de validación bajó de 1,625 a 0,012 (final 0,013). No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

Como innovación destacable, el autor documenta un análisis espectral de Frobenius entre este adaptador y su compañero `lora-openaudit-slot-v6`, con un coseno delta medio de 0,006906, lo que justifica mantener ambos adaptadores de 71 MB coexistiendo en lugar de fusionarlos en un único rango 16, ya que la fusión SVD retiene solo el 88,42 % de la energía espectral media y degrada la precisión de Track 11 de 32/32 a 30/32.

## Capacidades

- Vinculación estructurada de notas al pie y marcadores a celdas exactas en tablas Markdown, LaTeX y HTML.
- Clasificación de cuatro clases de modificadores de protocolo: `avg_at_r`, `evaluable_n_override`, `population_sd_or_sem` y `sem_correlated_errors`.
- Emisión de JSON estructurado con el esquema `{"task_type":"table_footnote_binding","footnote_bindings":[...]}`.
- Rechazo explícito de marcadores de significación estadística pura (`*p < 0.05`, Bonferroni) como modificadores de protocolo.
- Precisión multi-marcador: cada marcador se vincula a su celda exacta sin sangrado entre filas adyacentes.
- No emite campos `verdict` ni juicios normativos o subjetivos (autoridad adjudicativa neuronal cero).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: modo de verificación simbólica delegada a `truthlens-openaudit`; integración con el puente `openaudit-local` v1.5.3.

## Casos de uso

- Auditoría de tablas científicas en pipelines de revisión: el adaptador extrae los enlaces de notas al pie de tablas en artículos Markdown, LaTeX o HTML y los pasa al kernel simbólico `truthlens-openaudit` para verificar puntuaciones reportadas con precisión de 50 dígitos, eliminando falsos positivos de scripts convencionales (de 30,00 % a 0,00 % de FPR según el autor).
- Detección de modificadores de protocolo en benchmarks de IA: identifica notas como `avg@64`, `maj@32` o `cons@16` y las vincula a la puntuación reportada, permitiendo comparar resultados de forma homogénea entre publicaciones.
- Validación de denominadores evaluables en ensayos clínicos: cuando una nota indica un denominador distinto al `N` de cabecera (`mITT`, por protocolo, subconjunto completo), el adaptador captura `header_n`, `footnote_n`, `reported_score` y opcionalmente `ci_low`/`ci_high`.
- Revisión de tablas de estadística descriptiva: extrae notas que declaran SD poblacional (`ddof=0`), SEM o granularidad de escala multi-ítem (`items_per_scale`), junto con media y dispersión.
- Auditoría de modelos de ecuaciones estructurales (CFA/SEM): captura notas que revelan errores residuales correlacionados libremente estimados, con cargas, `reported_cr` y `reported_ave`.
- Filtrado de ruido en tablas con significación estadística: descarta marcadores como `*p < 0.05` o `**p < 0.01` para que no se confundan con modificadores de protocolo, reduciendo falsos positivos en la cadena de verificación.
- Integración en pipelines de publicación científica: combinado con `lora-openaudit-slot-v6` mediante el puente `openaudit-local`, sirve tanto la extracción de slots estadísticos (Core 10) como la vinculación de notas al pie (Track 11) con 0,00 % de FPR y 1,991 s por ítem en Apple Silicon.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Track 11 (table_footnote_binding), solo `table-v1` | 32/32 (100,0 %) |
| Track 11, fusión SVD rango 16 (`merged-v1`) | 30/32 (93,75 %, -6,25 pp) |
| Core 10, solo `table-v1` | FPR 1,67 % (1/60); latencia 3,559 s/item |
| Core 10, dual `slot-v6` + `table-v1` (Bridge v1.5.3) | 86/88 (97,73 %); FPR 0,00 % (0/60); 1,991 s/item; 14,411 GB memoria unificada pico |
| Energía espectral retenida en fusión SVD | 88,42 % media (mín. 72,47 %); error de truncamiento Frobenius relativo medio 32,93 % |
| Coseno delta espectral entre `slot-v6` y `table-v1` | 0,006906 medio (mín. -0,012425, máx. 0,268694) |

El autor indica que la evaluación se realizó por un examinador independiente sobre conjuntos de retención descontaminados (0 fugas exactas, 0 fugas de 14-gramas), sin reproducir texto de prompts ni cifras de referencia en la model card.

## Requisitos de hardware

- VRAM/memoria unificada: el adaptador pesa 71 MB; el modelo base Gemma-4-26B-A4B-it-4bit en 4 bits requiere aproximadamente 14,4 GB de memoria unificada en Apple Silicon según la medición del autor (14,411 GB pico en el modo dual).
- GPU recomendadas: no disponible de forma explícita; el adaptador es MLX, orientado a Apple Silicon (etiqueta `apple-silicon`). Para el modelo base de 26B en 4 bits se requiere hardware con al menos ~15 GB de memoria, lo que excluye la mayoría de GPUs de consumo de gama media.
- Cabe en GPU de consumo: no disponible; el formato MLX está pensado para Apple Silicon (M-series con memoria unificada suficiente), no para GPUs NVIDIA de consumo.
- Opciones de despliegue: MLX (librería nativa del adaptador); el puente `openaudit-local` v1.5.3 para coexistencia con `lora-openaudit-slot-v6`. vLLM, llama.cpp, Ollama y TGI no están soportados de forma nativa por ser un adaptador MLX.
- Latencia y throughput: 1,991 s por ítem en modo dual en Apple Silicon; 3,559 s por ítem con solo `table-v1` sirviendo Core 10.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lora-openaudit-table-v1` (este) | 18,586 M entrenables sobre base 26B MoE (4B activos) | 2304 (entrenamiento) | Track 11: 32/32 (100 %) | MIT | Hugging Face |
| `lora-openaudit-slot-v6` (compañero) | no disponible | no disponible | Core 10: 86/88 (97,73 %) en modo dual | no disponible | Hugging Face |
| `merged-v1` (fusión SVD rango 16) | no disponible | no disponible | Track 11: 30/32 (93,75 %) | no disponible | no disponible |

No se dispone de otros adaptadores comparables de la misma categoría (vinculación de notas al pie en tablas científicas) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; el adaptador está diseñado para emitir JSON estructurado sin juicios, pero no se documentan tasas de alucinación.
- Limitaciones de contexto o idioma: solo inglés; longitud de contexto de entrenamiento limitada a 2304 tokens.
- Restricciones de licencia: MIT, permite uso comercial con atribución.
- Caveats para producción: el adaptador es específico de MLX y Apple Silicon; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI. Requiere el modelo base `mlx-community/gemma-4-26b-a4b-it-4bit` y, para el modo dual, el puente `openaudit-local` v1.5.3 y el adaptador `lora-openaudit-slot-v6`. La fusión SVD con el adaptador compañero degrada la precisión de Track 11, por lo que se recomienda la coexistencia dual. El adaptador no emite veredictos; la verificación depende del kernel externo `truthlens-openaudit`. No se han publicado resultados de benchmarks independientes fuera del autor.

## Enlaces

- Hugging Face: https://huggingface.co/sinoziqi/lora-openaudit-table-v1
- Modelo base: https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-4bit
- Adaptador compañero: https://huggingface.co/sinoziqi/lora-openaudit-slot-v6
- Kernel simbólico: https://github.com/Ziqi/truthlens-openaudit
