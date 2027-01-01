# yoshitomo-matsubara/t5_base_from_t5_xl-xsum-onpd

## Resumen
t5_base_from_t5_xl-xsum-onpd_token es un modelo T5-base (encoder-decoder, ~250M parámetros) especializado en resumen abstractivo de noticias en inglés sobre el corpus XSum, desarrollado por Yoshitomo Matsubara. Su interés radica en que no se ha entrenado con supervisión clásica sobre resúmenes de referencia, sino mediante destilación de conocimiento *on-policy* con GKD (Generalized Knowledge Distillation, Agarwal et al., ICLR 2024), usando como profesor un T5-XL de ~3B parámetros ya ajustado en XSum.

La diferencia clave frente a la destilación supervisada (off-policy) es que el alumno genera sus propios resúmenes antes de cada paso de entrenamiento y se le optimiza con divergencia KL directa (forward KL) respecto a la distribución del profesor sobre esas secuencias auto-generadas, sin término de entropía cruzada. Esto reduce el sesgo de exposición típico de la destilación clásica, donde el alumno aprende a predecir el siguiente token a partir de prefijos de referencia que nunca verá en inferencia.

El checkpoint está token-normalizado, lo que reproduce la ponderación por token de la pérdida KL del trabajo original. La model card advierte de que las métricas publicadas provienen de una evaluación distribuida que incluía duplicados de padding y que las puntuaciones corregidas están pendientes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | T5 v1.1 encoder-decoder (transformer), 250M parámetros |
| Parámetros totales | 247.577.856 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como ventana única del modelo; entrenamiento con entrada de hasta 1.024 tokens y resumen de hasta 64 tokens. El `model_max_length` del tokenizador es 512 |
| Tipos de cuantización | no disponible en la información proporcionada; pesos publicados en float32 (safetensors) y la model card recomienda bf16 o fp32 (T5 desborda en fp16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32), librería transformers |

## Arquitectura y entrenamiento
Se trata de un T5 v1.1 encoder-decoder derivado de google/t5-base-lm-adapt, inicializado desde el checkpoint yoshitomo-matsubara/t5_base-xsum (ajustado con supervisión sobre XSum). El profesor es yoshitomo-matsubara/t5_xl-xsum (T5-XL, ~3B parámetros, también ajustado con supervisión en XSum), congelado y ejecutado en bf16.

El entrenamiento aplica destilación on-policy con GKD, fracción de datos del alumno λ = 1, divergencia KL directa y sin término de entropía cruzada, implementado con torchdistill. En cada paso, el alumno muestrea su propio resumen para cada documento (temperatura 1, sin top-k ni top-p, hasta 64 tokens nuevos) y ambos modelos puntúan esas secuencias. Los datos provienen de EdinburghNLP/xsum: el primer 99% del split `train` (204.045 ejemplos en total) se usa para destilar, el 1% restante como split de monitorización de perplejidad sobre resúmenes de referencia, y `validation` (11.332) y `test` (11.334) solo para reportar ROUGE. Se conserva el último checkpoint (`ckpt_selection: last`) y el dropout guardado en `config.json` es 0.0 (valor usado en destilación; la model card recomienda restaurar 0.1 para un reajuste posterior). No hubo pin de revisión del dataset.

## Capacidades
- Generación de resúmenes abstractivos de artículos de noticias en inglés, en una o dos frases (hasta 64 tokens nuevos).
- Pipeline `summarization` con prefijo obligatorio `summarize: ` en la entrada.
- Entradas de documento de hasta 1.024 tokens (65.536 posiciones teóricas en T5, pero entrenado solo hasta 1.024).
- Decodificación greedy recomendada (`do_sample=False`, `num_beams=1`, `max_new_tokens=64`).
- Procesamiento por lotes con `padding=True`; al ser encoder-decoder no necesita left padding.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio: no hay funcionalidades de ese tipo en la información disponible.
- Capacidad multilingüe: no, solo inglés.

## Casos de uso
- Resumen automático de titulares y noticias en un CMS: el modelo condensa un artículo de hasta 1.024 tokens en un resumen de 64 tokens con calidad medida en XSum (ROUGE-1 42,61 en test), adecuado para generación de metas y briefs editoriales.
- Destilación de un pipeline de resumen mayor: sirve como alumno de referencia o base para comparar estrategias de destilación (GKD on-policy frente a KD supervisado o KL inversa) en experimentos de compresión de modelos.
- Aplicación desplegada en CPU o GPU de gama media: con 250M parámetros y pesos en safetensors, puede servirse detrás de una API interna de bajo coste para resúmenes de boletines o informes periódicos en inglés.
- Filtrado y enriquecimiento de corpus: generar resúmenes de documentos largos (hasta 1.024 tokens) para indexación full-text o deduplicación en bases documentales en inglés.
- Evaluación de técnicas de conocimiento: comparar en condiciones controladas el comportamiento de variantes off-policy, on-policy con forward KL y on-policy con reverse KL sobre el mismo dataset y profesor.
- Investigación en exposición a errores: por su naturaleza on-policy, es útil para estudiar la brecha entre entrenamiento e inferencia en modelos de generación condicionada, alineando la distribución durante el entrenamiento con la del despliegue.
- Prototipado de sumarización en aplicaciones de lectura: integrarlo en herramientas de lectura rápida para previsualizar artículos en inglés.

## Benchmarks y rendimiento
Resultados declarados por el autor en el model-index de la model card (verificados = false; la model card indica que provienen de una evaluación distribuida con duplicados de padding y que las notas corregidas están pendientes).

| Dataset / split | ROUGE-1 | ROUGE-2 | ROUGE-L |
|---|---|---|---|
| XSum (test) | 42,61 | 19,28 | 34,56 |
| XSum (validation) | 42,58 | 19,25 | 34,63 |

No se han publicado resultados de benchmarks en la información disponible más allá de los ROUGE anteriores; no hay MMLU, HumanEval ni GSM8K porque el modelo es un sumarizador específico de dominio.

## Requisitos de hardware
- VRAM estimada: los pesos en float32 ocupan aproximadamente 1 GB (247.577.856 parámetros × 4 bytes). En bf16, ~0,5 GB, con sobrecoste adicional de activaciones y KV cache del decodificador (contexto de codificación de hasta 1.024 tokens y decodificación de 64 tokens).
- GPU recomendadas: cualquiera con al menos ~2 GB de VRAM para inferencia en bf16, incluida una GTX 1660 o superior; RTX 3060, RTX 4090, A100 y H100 sobran ampliamente.
- Cabe en GPU de consumo (RTX 3080/4090, RTX 3060, incluso GPU integradas con soporte de bf16/fp32; en fp16 falla por desbordamiento en T5).
- Opciones de despliegue: transformers (referencia), text-generation-inference/endpoints compatibles según los tags del Hub, además de servidores de modelos que soporten el pipeline `summarization`. No se ha confirmado compatibilidad con llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput: no disponibles. La model card recomienda greedy decoding y `num_beams=1`, lo que minimiza el coste respecto a búsqueda por haz.

## Comparativa con modelos similares
La información disponible no incluye métricas de los checkpoints hermanos ni de otros modelos comparables en XSum, por lo que se compara solo lo documentado.

| Modelo | Parámetros | Contexto entrenado | ROUGE-1 (XSum test) | Licencia | Año/estado |
|---|---|---|---|---|---|
| t5_base_from_t5_xl-xsum-onpd_token | 247,6M | Entrada 1.024 / resumen 64 | 42,61 | Apache 2.0 | Publicado, última actualización 29/12/2026 |
| t5_base_from_t5_xl-xsum-offpd_token | no disponible | no disponible | no disponible | no disponible | Checkpoint hermano (KD supervisado), no se han publicado métricas aquí |
| t5_base_from_t5_xl-xsum-onpd_reverse_kl_token | no disponible | no disponible | no disponible | no disponible | Checkpoint hermano (on-policy GKD con KL inversa), no se han publicado métricas aquí |
| yoshitomo-matsubara/t5_base-xsum | no disponible | no disponible | no disponible | no disponible | Checkpoint base del alumno (supervisión directa) |
| yoshitomo-matsubara/t5_xl-xsum | ~3B | no disponible | no disponible | no disponible | Profesor destilado (T5-XL), congelado en bf16 durante la destilación |

## Limitaciones y advertencias
- Evaluación sesgada: las métricas reportadas provienen de una evaluación distribuida que incluía duplicados de padding; las puntuaciones corregidas están pendientes (aviso explícito del autor).
- Resultados no verificados (`verified: false` en el model-index).
- Solo inglés: cualquier documento en otro idioma requiere traducción previa; el modelo no está entrenado para multilingüismo.
- Longitud limitada: entrenado con entrada de 1.024 tokens y resumen de 64 tokens; el `model_max_length` del tokenizador es 512, así que hay que configurar explícitamente `max_length=1024` y `max_new_tokens=64`, y ajustar `generation_config.json` porque no fija longitud (por defecto `generate` se detiene a 20 tokens).
- `fp16` desborda en T5: usar bf16 o fp32 en producción; no cuantizar a fp16 sin pruebas.
- Dropout guardado en 0.0: no afecta a inferencia, pero hay que restaurar 0.1 si se reajusta el modelo.
- Sobreajuste al dominio: los datos de entrenamiento son noticias de la BBC de XSum; el modelo puede degradarse con otros géneros textuales.
- Riesgo de alucinación: al estar entrenado solo sobre documentos y sin estimación de cobertura factual en la información disponible, conviene contrastar los resúmenes en aplicaciones sensibles.
- Licencia Apache 2.0: permite uso comercial, pero sin garantía de la precisión ni del comportamiento fuera de dominio.
- Se conserva el último checkpoint y la model card no documenta una selección por validación, lo que puede infravalorar el mejor estado intermedio del entrenamiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/yoshitomo-matsubara/t5_base_from_t5_xl-xsum-onpd_token
- Checkpoint hermano (off-policy, KD supervisado): https://huggingface.co/yoshitomo-matsubara/t5_base_from_t5_xl-xsum-offpd_token
- Checkpoint hermano (on-policy, KL inversa): https://huggingface.co/yoshitomo-matsubara/t5_base_from_t5_xl-xsum-onpd_reverse_kl_token
- Alumno base (supervisión en XSum): https://huggingface.co/yoshitomo-matsubara/t5_base-xsum
- Profesor (T5-XL, XSum): https://huggingface.co/yoshitomo-matsubara/t5_xl-xsum
- Modelo base de arquitectura: https://huggingface.co/google/t5-base-lm-adapt
- Dataset XSum: https://huggingface.co/datasets/EdinburghNLP/xsum
- Paper GKD (arXiv:2306.13649): https://arxiv.org/abs/2306.13649
- Repositorio torchdistill: https://github.com/yoshitomo-matsubara/torchdistill
