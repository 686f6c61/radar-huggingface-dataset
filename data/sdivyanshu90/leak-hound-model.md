# sdivyanshu90/leak-hound-model

## Resumen

LeakHound es un sistema de detección de contaminación de benchmarks de evaluación desarrollado por el usuario sdivyanshu90. A partir de las log-probabilidades a nivel de token de un único modelo sospechoso, sobre pares de ítem y reescrituras semánticamente equivalentes, emite una puntuación calibrada de riesgo de memorización (`memorization_risk`, entre 0 y 1) junto con estadísticas delta. No requiere restar un modelo base de referencia ni acceso al corpus de entrenamiento, lo que lo hace aplicable a modelos cerrados o a casos en los que el modelo original no está disponible.

El repositorio no contiene un modelo generativo nuevo, sino un clasificador de 12 características implementado en NumPy puro (`probe_weights.json`) más un adaptador LoRA reproducible (`exposure_lora_ep9/`, `r=32`, `alpha=64`, 66.060.288 parámetros entrenables) sobre `Qwen/Qwen3-4B-Base` (4.000 millones de parámetros, licencia Apache-2.0). El conjunto de datos asociado es `sdivyanshu90/leak-hound-data` y el pipeline declarado es `text-classification` en inglés.

Es relevante porque la detección de contaminación de benchmarks es un problema abierto en la evaluación de modelos, y este enfoque combina señales de NLL del ítem original, de sus reescrituras y de controles de alineación (rewrites barajadas) para separar memorización verbatim de paráfrasis y de trampas léxicas. El tamaño del repositorio es de 1,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de 12 características (regresión logística calibrada, `C=2.0`, en NumPy puro) sobre estadísticas de log-probabilidad extraídas de `Qwen/Qwen3-4B-Base`; el adaptador LoRA asociado (r=32, alpha=64) se aplica sobre el transformer base |
| Parametros totales | No disponible para el cabezal verificador; adaptador LoRA con 66.060.288 parámetros entrenables sobre Qwen3-4B-Base (4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen3-4B-Base; no se especifica en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptadores LoRA); JSON para los pesos del cabezal (`probe_weights.json`, `rewrite_channel_weights.json`); JSONL para las NLL por token (`raw_token_nlls_{clean,ep6,ep9}_*.jsonl`) |

## Arquitectura y entrenamiento

LeakHound no es un modelo de lenguaje generativo, sino un verificador calibrado que consume estadísticas delta calculadas sobre las log-probabilidades por token de un modelo sospechoso. Para cada ítem de benchmark se evalúan el texto original y una lista de reescrituras que preservan la semántica (`{item, semantics_preserving_rewrites[]}`); las características incluyen `item_nll`, `rewrite_mean_nll`, `min_k20_item`, `min_k20_gap`, `rewrite_min_k10`, `min_k10_gap` y métricas análogas del canal de reescrituras, hasta un total de 12. El cabezal es una regresión logística con `C=2.0` calibrada con validación cruzada agrupada por dominio y calibración Platt/temperatura entrenada estrictamente con los dominios de `train`.

Los pesos aprendidos con mayor magnitud son `rewrite_mean_nll` (-4.438), `item_nll` (-2.082), `min_k20_gap` (+1.397), `rewrite_min_k10` (+1.194), `min_k20_item` (-1.141) y `min_k10_gap` (+1.105), lo que indica que la señal discriminante proviene de la diferencia de NLL entre el ítem y sus reescrituras. Se incluye un canal de diagnóstico independiente (`rewrite_channel_weights.json`) que aísla la alineación ítem-reescritura mediante controles de reescrituras barajadas. El adaptador LoRA de exposición controlada se entrenó 9 épocas sobre Qwen3-4B-Base en el commit `906bfd4b4dc7f14ee4320094d8b41684abff8539`, con `lr=3e-4` y evolución de pérdida de 3,0664 a 0,2406; se ofrece también un adaptador de exposición ligera (`ep6`, pérdida 0,6830). Las extracciones de NLL se realizaron en NVIDIA L40S con `adapter_reload_max_abs_delta = 0.000000`.

## Capacidades

- Detección de contaminación de benchmarks en dos regímenes: memorización verbatim y memorización por paráfrasis.
- Puntuación calibrada de riesgo de memorización (`0..1`) con ECE de 0,0182 en validación, 0,0250 en test congelado y 0,0413 en conjunto independiente.
- Funcionamiento sin modelo base de referencia y sin acceso al corpus de entrenamiento del modelo sospechoso.
- Separación de señales mediante controles de perturbación: reescrituras alineadas frente a reescrituras barajadas.
- Scorer o verifier ejecutable en CPU sin PyTorch (`src/score_leak_hound.py`, `src/verify_leak_hound.py`).
- Reproducibilidad del canal de exposición: adaptadores LoRA `ep9` y `ep6` sobre Qwen3-4B-Base.
- No soporta generación de texto, visión, audio ni tool calling: es exclusivamente un clasificador de texto (`pipeline_tag: text-classification`).

## Casos de uso

- Auditoría de modelos cerrados o sin pesos del modelo base: al no requerir sustracción de referencia, se puede auditar un modelo accesible solo vía API si se exponen log-probabilidades de ítem y reescrituras, señalando posibles fugas de benchmarks como MMLU o HumanEval.
- Verificación de pipelines de evaluación antes de publicar resultados: integrar el scorer en CPU en el flujo de publicación de un leaderboard para marcar ítems con riesgo alto (por ejemplo, riesgo predicho 0,9308 en memorización verbatim en el conjunto de test).
- Control de calidad de datasets de evaluación propios: aplicar reescrituras automáticas a los nuevos ítems y comprobar si modelos candidatos muestran NLL anómalamente bajas en el original respecto a las reescrituras.
- Investigación en memorización y contaminación: usar los adaptadores LoRA de exposición controlada `ep9` y `ep6`, junto con las NLL JSONL, como banco reproducible para comparar métodos de detección.
- Análisis de sensibilidad a paráfrasis en modelos de clasificación de riesgo: el canal `rewrite_channel_weights.json` permite cuantificar cuánto cambia la predicción al romper la alineación ítem-reescritura (caída de 0,4792 en validación, 0,4728 en test).
- Screening previo a la publicación de checkpoints: ejecutar el verificador sobre modelos candidatos antes de liberarlos, filtrando adaptadores que hayan memorizado conjuntos de evaluación por sobreentrenamiento.

## Benchmarks y rendimiento

| Split | AUC LeakHound | `para_vs_clean` | `para_vs_trap` | `verb_vs_trap` | Spearman ρ | ECE | `string_overlap` (lift, IC 95%) | `item_nll` (reducción de error) | `Min-K%20` (reducción de error) | `E_clean` Null | `ep6` Light (`para`) | `rw_shuf_drop` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Validation (n=240) | 0,9990 | 0,9979 | 0,9958 | 1,0000 | 0,9172 | 0,0182 | 0,6215 (+0,377; +0,307..+0,454) | 0,9846 (93,2 %) | 0,9788 (95,1 %) | 0,5343 | 0,9985 (0,9971) | 0,4792 |
| Frozen Test (n=240) | 0,9976 | 0,9951 | 0,9919 | 1,0000 | 0,9155 | 0,0250 | 0,6395 (+0,358; +0,290..+0,435) | 0,9844 (84,4 %) | 0,9803 (87,6 %) | 0,5426 | 0,9995 (0,9990) | 0,4728 |
| Independent (n=120) | 0,9983 | 0,9967 | 0,9933 | 1,0000 | 0,9163 | 0,0413 | 0,6603 (+0,338; +0,237..+0,448) | 0,9631 (95,5 %) | 0,9928 (76,9 %) | 0,5214 | 0,9983 (0,9967) | 0,5647 |

Riesgo medio predicho por régimen en test congelado: `clean_novel=0,0272`, `clean_lexical_trap=0,0705`, `leaked_paraphrased=0,9308`, `leaked_verbatim=1,0000`. En el test congelado hay 6 errores de 240 con umbral `p >= 0,5`; el peor falso negativo (`leaked_paraphrased`) obtiene 0,0882 y el peor falso positivo (`clean_lexical_trap`) obtiene 0,9314. Controles causales: el modelo no expuesto `Qwen/Qwen3-4B-Base` (`E_clean`) cae cerca de aleatorio (AUC 0,5343 / 0,5426 / 0,5214). No se publican resultados en benchmarks generales de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Inferencia del cabezal verificador: CPU, sin GPU ni PyTorch (el scorer `score_leak_hound.py` es NumPy puro sobre JSON). La memoria necesaria para las estadísticas delta es mínima.
- Extracción de NLL del modelo sospechoso: requiere ejecutar el modelo base o el adaptador LoRA. Con Qwen3-4B-Base como referencia, la VRAM estimada es de unos 8-10 GB en FP16/BF16 sin cuantización (cálculo aproximado; no se especifica en la ficha del autor).
- GPU recomendadas: el autor extrajo las NLL en NVIDIA L40S; un A100, H100 o una RTX 4090 de 24 GB son adecuadas para el modelo base Qwen3-4B-Base. En GPU de consumo, cabe en RTX 3090/4090 con las cuantizaciones habituales de 4-8 bits (no se documentan cuantizaciones específicas en la model card).
- Opciones de despliegue: carga de adaptadores LoRA en frameworks que soporten Qwen3 (transformers/PEFT); el verificador final se ejecuta como script CPU con `huggingface_hub` para la descarga de pesos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo / método | Tipo | Requiere modelo base | Requiere corpus | AUC reportada | Licencia |
|---|---|---|---|---|---|
| LeakHound | Verificador calibrado sobre log-probs + LoRA de exposición | No | No | 0,9976-0,9990 (según split) | Apache-2.0 |
| Min-K%20 | Métrica de contraste sobre NLL mínimas | No | No | 0,9788-0,9928 (reducción de error 76,9-95,1 %) | No disponible |
| `item_nll` (baseline) | NLL media del ítem original | No | No | 0,9631-0,9846 (reducción de error 84,4-95,5 %) | No disponible |
| `E_clean` (Qwen3-4B-Base sin exponer) | Modelo base sin contaminación | — | — | 0,5214-0,5426 | Apache-2.0 |

No se dispone de comparativa frente a otros verificadores publicados de detección de contaminación en la información proporcionada.

## Limitaciones y advertencias

- Validación sintética: el sistema se evaluó sobre exposición controlada mediante LoRA (9 épocas, entidades y códigos acuñados, más un holdout independiente generado por IA). No se ha probado sobre corpus de preentrenamiento extraídos de la web a gran escala.
- Dependencia de la alineación ítem-reescritura: si las reescrituras no preservan realmente la semántica o no están alineadas, el canal de reescrituras se degrada (caídas de 0,47-0,56 en AUC al barajar) y el rendimiento combinado puede caer.
- Sesgo por trampas léxicas: se documentan falsos positivos en ítems limpios con trampas léxicas (riesgo predicho 0,9314 en un caso documentado).
- Idioma: soporte declarado únicamente en inglés (`en`); el comportamiento en otros idiomas no está caracterizado.
- Calibración fuera de dominio: los ECE crecen en el conjunto independiente (0,0413 frente a 0,0182 en validación), lo que anticipa mayor desajuste de calibración en datos no vistos.
- Efecto techo de las líneas base: los baselines `item_nll` y `Min-K%20` ya alcanzan valores cercanos a 1,0, lo que limita la magnitud de las mejoras adicionales y obliga a interpretar las ganancias con prudencia.
- Uso comercial: licencia Apache-2.0, compatible con uso comercial; el verificador de pesos en NumPy y los adaptadores heredan la licencia del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: se trata de un artefacto reciente sin adopción comunitaria documentada.

## Enlaces

- Hugging Face: https://huggingface.co/sdivyanshu90/leak-hound-model
- Dataset asociado: https://huggingface.co/datasets/sdivyanshu90/leak-hound-data
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
