# seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit-FP16

## Resumen

Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit-FP16 es una conversión experimental publicada por el usuario seudonym en Hugging Face. No es un modelo generativo completo, sino un *draft model* (modelo borrador) de 1,87 GB en un único shard, diseñado para decodificación especulativa DFlash/DFlash2 sobre el modelo objetivo Muse-Glimmer-1.5-30B (familia Qwen3, con soporte VLM según los tags `mlx-vlm` y `omlx`). Se deriva de forma determinista de `seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit`, con los 36 tensores de pesos QAT de 4 bits intactos byte a byte y los 117 tensores restantes (escalas, sesgos, normas, convoluciones dinámicas y `candidate_selector`) convertidos de `bfloat16` a `float16`.

La razón de ser del build es permitir decodificación especulativa en Apple Silicon M1 y M2, que carecen de ALU nativas para BF16. Es una pieza complementaria: debe emparejarse con el modelo objetivo `QAD-INT4-MLX-4bit` o `oQ6e-MLX-6bit`, y nunca usarse de forma aislada. El autor advierte que todavía no ha medido este build directamente en hardware M1/M2; en M3/M4/M5 recomienda el build BF16 estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador para decodificación especulativa DFlash/DFlash2, basado en la familia Qwen3 (tags: `qwen3`, `mlx`, `mlx-vlm`); no disponible el detalle interno |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado y no debe inferirse del tamaño de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos QAT INT4 empaquetados en `uint32` (`group_size=64`, `bits=4`, `mode="affine"`); 117 tensores en `float16` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0, sujeta al `USAGE_POLICY.md` de Meta aguas arriba |
| Formato de pesos | `safetensors`, un único shard (`model.safetensors`, 1.870.223.894 bytes), librería `mlx` |

## Arquitectura y entrenamiento

El artefacto es un borrador de especulación de tipo DFlash/DFlash2 con cabeza de selección de candidatos (`candidate_selector`), convoluciones dinámicas y normas, según la lista de tensores descrita en la model card. Los 36 tensores de pesos cuantizados corresponden a pesos QAT de 4 bits en el formato empaquetado de MLX; los 117 tensores de precisión mixta se han casteado a `float16`, con `max|v| = 18.1250`, cero NaN/Inf y 105 desbordes subnormales que se han quedado en cero. El repo incluye `SHA256SUMS` para verificar la integridad de la conversión.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni proceso de post-entrenamiento (RLHF/DPO) de este build. Su trazabilidad se limita a la cadena de modelos base: `meta-models/Muse-Glimmer-1.5-30B-INT4-assistant` (modelo base) y `seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit` (relación `quantized`). El modelo está pensado para `oMLX 0.8.7+`, con `dflash_enabled: true`, `dflash_block_size: 8`, `dflash_verify_mode: "adaptive"` y `dflash_draft_quant_enabled: false` obligatorio en la configuración del modelo objetivo.

## Capacidades

- Decodificación especulativa DFlash/DFlash2 como borrador de un modelo objetivo mayor (no genera texto de forma independiente).
- Verificación adaptativa de candidatos (`dflash_verify_mode: "adaptive"`) con tamaño de bloque configurable (`dflash_block_size: 8` en la configuración recomendada).
- Integración con `mlx-vlm` y `omlx`, lo que sugiere compatibilidad con pipelines multimodales del modelo objetivo.
- Ejecución en Apple Silicon: pensado para M1/M2 sin ALU BF16 nativas, con el build BF16 como alternativa para M3/M4/M5.
- Carga en un único shard de 1,87 GB, lo que reduce el coste de memoria y de E/S del borrador.
- No dispone de capacidades propias de chat, tool calling, agentes, matemáticas o código: esas funciones residen en el modelo objetivo.
- Idiomas soportados: no disponibles.

## Casos de uso

- Aceleración de inferencia en Mac M1/M2: usar el borrador FP16 junto al objetivo `QAD-INT4-MLX-4bit` para aumentar tokens/segundo en tareas de edición de código y generación muestreada, que es el escenario medido en el repositorio.
- Asistentes locales de programación en portátiles Apple Silicon: el borrador añade poca memoria (1,74 GiB) y permite mantener el objetivo cuantizado a 4 bits dentro de la memoria unificada de un MacBook con 16-32 GB.
- Pipelines multimodales con `mlx-vlm`: al compartir ecosistema con el objetivo, el borrador encaja en flujos de visión-lenguaje servidos desde oMLX.
- Servicios de desarrollo con oMLX: configurar `dflash_enabled` y `dflash_verify_mode: "adaptive"` para reducir la latencia percibida en conversaciones interactivas multi-turno del modelo objetivo.
- Experimentación en decodificación especulativa: el repo ofrece una pareja limpia (objetivo cuantizado + borrador FP16) con sumas SHA256 para reproducir experimentos de A/B entre BF16 y FP16.
- Evaluación comparativa en Apple Silicon: el autor mantiene un Space de benchmarks (`apple-silicon-bench`) donde se pueden contrastar configuraciones de borrador y objetivo.
- Despliegue oculto en servidores oMLX: la configuración recomendada marca el borrador con `is_hidden: true`, de modo que no aparece como modelo seleccionable por el usuario final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del borrador en la información disponible. El autor incluye mediciones del build BF16 estándar en un M5 Max con `oMLX 0.8.7` (A/B de una sola ejecución), que se recogen a continuación solo como referencia del comportamiento esperado en hardware con BF16 nativo:

| Escenario (objetivo) | BF16 (tok/s) | FP16 este build (tok/s) |
|---|---|---|
| Edición de código, QAD-INT4 | 107,2 | 93,5 |
| Muestreo, QAD-INT4 | 96,1 | 76,0 |
| Edición de código, oQ6e | 67,9 | 73,6 |
| Muestreo, oQ6e | 57,9 | 59,1 |

El propio autor señala que las diferencias están dentro del ruido de una única ejecución y que no ha medido el build FP16 en M1/M2.

## Requisitos de hardware

- VRAM/memoria del borrador: 1,87 GB en disco (1.870.223.894 bytes, 1,74 GiB) en un solo shard `safetensors`.
- Memoria total necesaria: la del borrador más la del modelo objetivo (`QAD-INT4-MLX-4bit` u `oQ6e-MLX-6bit`); no disponible la cifra exacta del objetivo en la información proporcionada.
- GPU recomendadas: Apple Silicon. M1 y M2 son el público objetivo de este build; M3/M4/M5 deben usar el build BF16.
- Consumo en tarjetas NVIDIA: no disponible; el formato es MLX y no se menciona conversión a CUDA.
- Despliegue: `oMLX 0.8.7+` es el runtime documentado; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Configuración obligatoria: `"dflash_draft_quant_enabled": false`; en el ejemplo, `temperature: 1.0`, `top_p: 0.95`, `top_k: 64`, `dflash_block_size: 8`, `dflash_verify_mode: "adaptive"`, `turboquant_kv_enabled: false`.
- Latencia y throughput: no disponibles para M1/M2; las cifras de M5 Max con el build BF16 figuran en la sección de benchmarks.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit-FP16 (este) | Borrador DFlash2, FP16 | 1,87 GB (1 shard) | no disponible | No medido en M1/M2 | Apache-2.0 + política de uso de Meta | Hugging Face, repo `seudonym/...` |
| Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit | Borrador DFlash2, BF16 | no disponible (repo origen) | no disponible | 93,5-107,2 tok/s en M5 Max (según objetivo) | Apache-2.0 + política de uso de Meta | Hugging Face, repo `seudonym/...` |
| Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit | Modelo objetivo cuantizado | no disponible | no disponible | No disponible | Apache-2.0 + política de uso de Meta | Hugging Face, repo `seudonym/...` |
| Muse-Glimmer-1.5-30B-oQ6e-MLX-6bit | Modelo objetivo cuantizado | no disponible | no disponible | No disponible | Apache-2.0 + política de uso de Meta | Hugging Face, repo `seudonym/...` |

No se dispone en la información proporcionada de borradores especulativos de otros autores con los que comparar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- No es un modelo autónomo: sin un modelo objetivo compatible (`QAD-INT4-MLX-4bit` u `oQ6e-MLX-6bit`) no produce resultados útiles.
- Estado experimental: el autor no ha medido el build en M1/M2, que es precisamente su público objetivo.
- Emparejar un borrador FP16 con un objetivo BF16 introduce conversiones en la frontera, con la consiguiente penalización potencial.
- En M3/M4/M5 el build BF16 es la opción recomendada; las pruebas en M5 Max favorecieron BF16 en QAD-INT4.
- La conversión a FP16 provocó 105 desbordes subnormales a cero; aunque no hay NaN/Inf, la precisión en esos tensores es menor que en el build original.
- Licencia Apache-2.0 condicionada al `USAGE_POLICY.md` de Meta aguas arriba: es necesario revisar esa política antes de uso comercial.
- No hay datos de sesgos, riesgo de alucinación ni cobertura idiomática del borrador; esas propiedades corresponden al modelo objetivo.
- El recuento de parámetros está sin verificar; no se deben inferir parámetros ni requisitos de VRAM del tamaño del repo.
- `dflash_draft_quant_enabled` debe fijarse en `false`; no respetarlo puede degradar o romper la decodificación especulativa.

## Enlaces

- Hugging Face: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit-FP16
- Repo origen BF16: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit
- Modelo objetivo QAD-INT4: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit
- Modelo objetivo oQ6e: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-oQ6e-MLX-6bit
- Colección MLX DFlash 2: https://huggingface.co/collections/seudonym/muse-glimmer-15-30b-mlx-dflash-2-6b25cda7faec90e5a1c9dd13
- Space de benchmarks: https://huggingface.co/spaces/seudonym/apple-silicon-bench
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
