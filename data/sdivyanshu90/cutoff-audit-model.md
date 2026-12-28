# sdivyanshu90/cutoff-audit-model

## Resumen

ChronosGate (`sdivyanshu90/cutoff-audit-model`) es un adaptador LoRA de clasificación de texto de tres clases —`valid`, `stale` y `unverifiable`— afinado sobre el modelo base `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`, que según la model card corresponde a una arquitectura `Gemma4ForConditionalGeneration` derivada de `google/gemma-4-E4B-it` con torres de texto, visión y audio. Lo publica el usuario `sdivyanshu90` el 25 de diciembre de 2026 y resuelve una tarea muy concreta: auditar si una afirmación sobre el ciclo de vida de un producto (soporte, mantenimiento o retirada) sigue siendo válida estrictamente en una fecha de corte dada, si ha quedado obsoleta o si no se puede verificar con la información disponible.

Su interés radica en que aplica un marco de falsabilidad explícito: el modelo debe descontar fechas de expiración no fundamentadas (`guessed_expiry_date: null`) y distinguir la vigencia límite inclusiva de la caducidad real. El adaptador entrena 34.881.536 parámetros (el 0,4373 % del modelo base de 7,98B) con LoRA `r=16` sobre las proyecciones lineales de la torre de texto, excluyendo visión y audio. El repo ocupa 0,1 GB y la licencia es OpenMDW-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador LoRA (PEFT) sobre `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16` (`Gemma4ForConditionalGeneration`; torres de texto, visión y audio; solo se adapta la torre de texto) |
| Parametros totales | 7,98B en el modelo base; 34.881.536 parámetros entrenables en el adaptador (0,4373 %) |
| Parametros activos | No disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el adaptador se entrena y ejecuta en BF16 sobre el base (los pesos del adaptador son safetensors en BF16 por defecto) |
| Idiomas soportados | No disponibles |
| Licencia | OpenMDW-1.1 (licencia del modelo; scripts de inferencia/verificación Apache-2.0; dataset CC0-1.0) |
| Formato de pesos | Safetensors (adaptador LoRA PEFT; librería `peft`) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre el checkpoint fijado `45cdd367821cb229f1484dfa665954f738f710dc` de `NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`. La configuración LoRA es `r=16`, `lora_alpha=32`, `lora_dropout=0.05`, aplicada a las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` de la torre de texto; las torres de visión y audio quedan excluidas. La optimización usa dos épocas sobre `train.jsonl` (1.440 filas), tamaño de lote efectivo 16 (4 × grad_accum 4), tasa de aprendizaje 2e-4, schedule coseno con calentamiento del 10 %, BF16, gradient checkpointing y `logits_to_keep=1`. La selección del checkpoint se hace por macro-F1 de validación (mejor época: 1, con `loss=0.0749`) y se calibra una temperatura `T=0.3264` ajustada estrictamente sobre NLL de validación. El entrenamiento se ejecutó en Hugging Face Jobs sobre una NVIDIA L40S (`l40sx1`), con 546,7 s de ejecución de script y 17,73 ms por fila a batch 16; semilla 20261225.

La pérdida es una entropía cruzada de tres clases sobre tokens de etiqueta concretos (`A=valid`, `B=stale`, `C=unverifiable`), lo que convierte la auditoría en una clasificación determinista de una letra. El dataset `sdivyanshu90/chronos-gate-data` se etiqueta con CC0-1.0. La model card describe una progresión previa de arquitecturas (cabezas de fusión cláusula-temporal con MiniLM y con granite-embedding-97m-multilingual-r2) que sufrían caídas al pasar del conjunto de validación al test congelado (0,7806 de macro-F1) y desviaciones de calibración (ECE 0,0168–0,0885), lo que motivó migrar a un ajuste LoRA sobre el modelo generativo de Nemotron.

## Capacidades

- Clasificación de afirmaciones de ciclo de vida en tres etiquetas exactas: `valid`, `stale` y `unverifiable`.
- Razonamiento temporal con fechas literales dentro de la cláusula: distingue vigencia límite inclusiva ("runs inclusively through") de expiración real.
- Comprobación de falsabilidad: cuando la clase es `unverifiable`, devuelve `guessed_expiry_date: null` y no inventa fechas de expiración.
- Consistencia ante perturbación de fechas: rotar fechas literales dentro de la cláusula provoca un cambio controlado de etiqueta, lo que demuestra que la decisión es causal respecto a las fechas y no una memorización del dominio.
- Soporte de inferencia determinista mediante logits sobre los tokens `A`, `B`, `C` con softmax calibrada por temperatura (`T=0.3264`).
- Uso mediante API de PEFT sobre el modelo base `AutoModelForImageTextToText`; no se documentan capacidades de generación libre, tool calling, agentes ni razonamiento multi-paso más allá de la tarea de clasificación.
- Multilingüe y visión/audio: no disponibles en la model card (las torres correspondientes no se adaptan).

## Casos de uso

- Auditoría de documentación técnica: dado un documento de producto con fechas de soporte y retirada, el modelo clasifica cada afirmación en `valid`, `stale` o `unverifiable` con la fecha de corte que se fije, lo que permite automatizar revisiones de documentación antes de publicar.
- Gestión de contratos y SLA: revisar cláusulas de mantenimiento y vigencia con un cutoff explícito y detectar promesas obsoletas antes de una auditoría, gracias a la distinción entre vigencia inclusiva y caducidad.
- Control de cumplimiento y lifecycle de APIs: en procesos de deprecación de endpoints o versiones, clasificar solicitudes de cliente como `valid` frente a `stale` en función de la fecha de corte y de las fechas de retirada documentadas.
- Moderación de conocimiento en bases internas: barrer artículos de wiki con fechas de soporte y marcar como `stale` los que ya han caducado, con la ventaja de que el modelo no inventa fechas de expiración (`guessed_expiry_date: null`).
- Verificación de informes regulatorios: clasificar afirmaciones de producto en un dossier como válidas o no verificables según la fecha de corte de presentación, con una salida de etiqueta única que simplifica la revisión humana posterior.
- Pipeline de CI/CD documental: integrar `src/predict_nemotron.py` en un job que recorra los `README` o páginas de producto y falle la build si alguna afirmación resulta `stale` con el cutoff del release.
- Dataset de entrenamiento para evaluadores de temporalidad: usar las salidas etiquetadas del adaptador como señal débil para generar más pares (afirmación, cutoff, etiqueta) en dominios nuevos.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (macro-F1, ECE y exactitud de frontera):

| Split | Base sin ajustar (macro-F1) | Heurística de fechas (macro-F1) | LoRA candidato (macro-F1) | Lift vs. base (IC bootstrap 95 %) | ECE | Exactitud de frontera | Exactitud run-on | Caída con fechas barajadas |
|---|---:|---:|---:|---|---:|---:|---:|---:|
| `validation` (360 filas, 4 dominios no vistos) | 0,4144 | 0,3022 | 1,0000 | +0,5856 ([+0,5363, +0,6301]) | 0,0000 | 1,0000 | 1,0000 | -0,1554 |
| `frozen test` (360 filas, 4 dominios no vistos) | 0,5573 | 0,2976 | 1,0000 | +0,4427 ([+0,3929, +0,4933]) | 0,0000 | 1,0000 | 1,0000 | -0,1778 |
| `independent` (120 casos redactados a mano, 10 dominios separados) | 0,5335 | 0,4905 | 1,0000 | +0,4665 ([+0,3896, +0,5413]) | 0,0000 | 1,0000 | 1,0000 | -0,1496 |

Recall por clase (`valid` / `stale` / `unverifiable`): 1,0000 / 1,0000 / 1,0000 en los tres splits. Consistencia ante perturbación: 1,0000 en `validation` y `frozen test`. Tasa de no adivinación en `unverifiable`: 1,0000 (`guessed_expiry_date: null`). Errores del candidato: 0/360, 0/360 y 0/120. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El modelo base tiene 7,98B parámetros; en BF16 son aproximadamente 16 GB de pesos, más overhead de activaciones y del adaptador (34,9 M de parámetros, unos 67 MB en BF16). Con cuantización de 4 bits (no documentada por el autor) cabría en torno a 5–6 GB de pesos, pero no es un formato publicado por el autor.
- GPU recomendadas para inferencia: NVIDIA L40S es la referencia usada en el entrenamiento (Hugging Face Jobs `l40sx1`). En el mismo rango de 16–24 GB de VRAM (A100, H100, L40S, RTX 4090) el modelo base en BF16 se puede cargar con `device_map="auto"`.
- GPU de consumo: no confirmado; con BF16 se esperaría necesitar al menos una GPU de 24 GB (RTX 4090, RTX 3090) para cargar los pesos completos, y no cabría en GPUs de 8–12 GB sin cuantizar o descargar a CPU.
- Opciones de despliegue: PEFT + `transformers` (`AutoModelForImageTextToText` con `PeftModel`) es la ruta documentada; también se ofrece `src/predict_nemotron.py` con `--adapter-dir`, `--claim` y `--cutoff-date`. Para servidores no hay indicación explícita de vLLM, TGI, llama.cpp u Ollama; el adaptador LoRA en safetensors solo se ha probado con PEFT.
- Latencia y throughput: 17,73 ms por fila con batch 16 en GPU NVIDIA L40S durante el entrenamiento; no se publica throughput de inferencia en producción.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChronosGate (`sdivyanshu90/cutoff-audit-model`, LoRA sobre Nemotron-3.5-Bolt-E4B-BF16) | 34,9 M adaptador; 7,98B base | No disponible | Clasificación temporal 3 clases; macro-F1 1,0000 en validación, test congelado y 120 casos independientes | OpenMDW-1.1 (adaptador) | Hugging Face (PEFT, 28 descargas, 0 likes a 28-12-2026) |
| Head con `all-MiniLM-L6-v2` (progresión previa del autor) | 22–33 M (encoder MiniLM) | No disponible | 0,9189 macro-F1 en validación, ECE 0,0885; `stale=0,80` de recall | No disponible | No distribuido como checkpoint público en la información disponible |
| Head con `ibm-granite/granite-embedding-97m-multilingual-r2` (progresión previa del autor) | 97 M (encoder) | No disponible | 0,9413 macro-F1 en validación, ECE 0,0168; cae a 0,7806 en test congelado | No disponible | No distribuido como checkpoint público en la información disponible |
| Heurística de fechas (línea base simple) | 0 (reglas) | N/A | 0,3022 en validación y 0,4905 en casos independientes | N/A | N/A |

No se han identificado modelos públicos directamente comparables a ChronosGate (auditoría temporal de cláusulas de ciclo de vida); la comparación se limita a las líneas base y progresiones previas documentadas por el propio autor.

## Limitaciones y advertencias

- El 1,0000 en los tres splits refleja la estructura clara de cláusula-fecha del dataset (sintético y redactado por IA); la propia model card advierte de que la prosa real ruidosa, las fechas implícitas ("Q3 del año que viene") y los documentos multi-producto quedan fuera de la cobertura observada.
- El tamaño del dataset de entrenamiento es pequeño (1.440 filas) y la validación/test cubren cuatro dominios no vistos; el sobreajuste al estilo del dataset es un riesgo realista.
- Riesgo de alucinación: el adaptador está entrenado para no emitir `guessed_expiry_date` cuando la clase es `unverifiable`, pero no se ha evaluado la robustez ante afirmaciones sin fechas literales o con fechas mal formadas.
- Multilingüe no evaluado: no se documentan idiomas soportados ni evaluación fuera de inglés.
- Licencia OpenMDW-1.1: es una licencia "otra" (no Apache/MIT) con condiciones propias; conviene revisar sus términos antes de uso comercial en producción y, en particular, los términos del modelo base NVIDIA Nemotron-3.5-Bolt-E4B-BF16.
- El modelo base es multimodal (visión y audio) pero el adaptador solo afecta a la torre de texto: las capacidades de visión y audio no están evaluadas ni se recomienda su uso con el adaptador.
- No se publica información sobre la longitud de contexto del modelo base; tareas que requieran contextos largos (documentos completos) no están validadas.
- El repo tiene 28 descargas y 0 likes en la fecha de consulta, y un tamaño de 0,1 GB: es un artefacto reciente y sin producción contrastada.
- La inferencia exige fijar la revisión del base (`45cdd367821cb229f1484dfa665954f738f710dc`); cargar una revisión distinta puede invalidar los resultados publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sdivyanshu90/cutoff-audit-model
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/sdivyanshu90/chronos-gate-data
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Paper, blog o demo adicionales: no disponibles
