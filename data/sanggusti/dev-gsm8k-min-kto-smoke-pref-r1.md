# sanggusti/dev-gsm8k-min-kto-smoke-pref-r1

## Resumen

`dev-gsm8k-min-kto-smoke-pref-r1` es un adaptador LoRA de ajuste fino por preferencias (KTO) sobre el modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` dentro de un estudio de *native preference tuning* para lenguas de bajos recursos. El checkpoint está etiquetado para el idioma `min` (minangkabau, Indonesia) y se presenta como una ejecución de desarrollo ("smoke run") fuera del registro oficial del estudio, sin datos de entrenamiento ni evaluaciones registradas en el repositorio.

El modelo no introduce arquitectura nueva: hereda la de `Qwen/Qwen3.5-2B` (familia Qwen 3.5, módulo de texto, 2 mil millones de parámetros según el identificador) y añade un adaptador LoRA con rango 16 y alpha 32 sobre doce módulos lineales, incluyendo las proyecciones de estado del bloque SSM/atención lineal (`in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`). Su relevancia es metodológica: documenta un pipeline reproducible de KTO (Kahneman-Tversky Optimisation) para idiomas de bajos recursos, con hiperparámetros y trazabilidad de linaje, aunque el propio autor advierte de que es un artefacto de investigación sin evaluar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador LoRA sobre `Qwen/Qwen3.5-2B` (incluye módulos de proyección de estado SSM/atención lineal) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no debe inferirse del tamaño de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el repo no publica variantes cuantizadas) |
| Idiomas soportados | `min` (minangkabau) como idioma de entrenamiento declarado; el resto no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA (no un modelo completo) montado sobre `Qwen/Qwen3.5-2B`. La configuración del adaptador registrada en la model card es: `lora_r = 16`, `lora_alpha = 32`, `lora_dropout = 0.05`, con `target_modules` que cubren las proyecciones estándar de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) más cuatro proyecciones específicas del bloque recurrente/lineal (`in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`), lo que indica que el ajuste toca también los parámetros de estado del mecanismo de atención lineal del modelo base.

El método de ajuste es KTO (preference tuning sin pares emparejados explícitos), aplicado a un conjunto de datos de GSM8K en minangkabau según el nombre del checkpoint. La model card declara explícitamente que los datos de entrenamiento no están registrados en el repositorio y que no hay exportaciones de evaluación que referencien este checkpoint. Se trata, por tanto, de una ejecución piloto ("smoke run") fuera del registro del estudio, sin validación publicada de su efecto sobre el modelo base.

## Capacidades

- Generación de texto en el idioma de entrenamiento declarado (`min`, minangkabau) y, por herencia del modelo base, en los idiomas que soporte `Qwen/Qwen3.5-2B` (no documentados en el repo).
- Razonamiento matemático de tipo GSM8K, presumiblemente como objetivo del ajuste, aunque sin evaluación publicada que lo confirme.
- Capacidades heredadas del modelo base Qwen 3.5 (código, tool calling, agentes, modo de razonamiento) no verificadas para este adaptador concreto.
- No hay evidencia en el repositorio de soporte de visión, audio ni de etiquetas think específicas para este checkpoint.

## Casos de uso

- Investigación en ajuste fino por preferencias para lenguas de bajos recursos: sirve como referencia reproducible de configuración LoRA + KTO (r=16, alpha=32, dropout=0.05) sobre un modelo de 2B, útil para replicar o comparar pipelines en minangkabau.
- Punto de partida para experimentos de ablación: al ser un smoke run con hiperparámetros documentados, permite contrastar el efecto de KTO frente a SFT o DPO en el mismo modelo base antes de escalar a runs completos.
- Evaluación de adaptadores sobre módulos SSM/atención lineal: al incluir `in_proj_qkv`, `in_proj_z`, `in_proj_b` e `in_proj_a` en `target_modules`, es un caso de estudio para medir si el ajuste de preferencias debe tocar las proyecciones de estado además de las lineales clásicas.
- Generación de respuestas en minangkabau para prototipos lingüísticos: puede integrarse en demos de chat o generación de texto en ese idioma, siempre que se valide cualitativamente antes de cualquier uso real.
- Base para construir un conjunto de evaluación: al no existir evaluaciones registradas, el checkpoint puede usarse para generar candidatos y comparar contra el modelo base en GSM8K traducido a `min`.
- Docencia y formación en fine-tuning eficiente: el tamaño del adaptador y la simplicidad del repo lo hacen adecuado para demostrar el flujo completo de carga con `transformers` y `peft` en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que el checkpoint está sin evaluar ("Unevaluated: no sweep exports reference this checkpoint") y que no existen exportaciones en `logs/` que lo referencien.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en el repositorio. Como referencia orientativa del modelo base (2B parámetros) en FP16 serían aproximadamente 4-5 GB de pesos más overhead de contexto y KV cache; en cuantización de 4 bits, del orden de 1,5-2 GB. Estas cifras son estimaciones generales para un modelo de 2B y no están verificadas para este checkpoint.
- GPU recomendadas: no disponibles en la información proporcionada. Un modelo de 2B en FP16 cabe en GPUs consumer como RTX 3060 12 GB, RTX 4070, RTX 4090; en cuantización 4 bits cabría en GPUs de 6-8 GB.
- Cabe en GPU consumer: sí, previsiblemente, por el tamaño del modelo base (2B), aunque no hay datos verificados en el repo.
- Opciones de despliegue: `transformers` (librería declarada) con `peft` para cargar el adaptador LoRA; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Método | Licencia | Estado |
|---|---|---|---|---|---|
| `sanggusti/dev-gsm8k-min-kto-smoke-pref-r1` | No disponible (adaptador sobre base 2B) | No disponible | LoRA + KTO (smoke run) | MIT | Sin evaluar |
| `Qwen/Qwen3.5-2B` (modelo base) | 2B (según identificador) | No disponible | Preentrenamiento + post-entrenamiento del autor original | No disponible en esta ficha | Publicado por Qwen |
| Adaptadores KTO/DPO equivalentes para lenguas de bajos recursos | No disponible | No disponible | KTO / DPO | Variable | No disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas concretas; la única referencia directa es el modelo base `Qwen/Qwen3.5-2B`, del que este checkpoint es un adaptador.

## Limitaciones y advertencias

- Checkpoint de desarrollo ("pilot/smoke run"): los hiperparámetros más allá de la configuración del adaptador no están registrados en el repositorio.
- Sin evaluar: no hay exportaciones de evaluación que referencien este checkpoint, por lo que no existe evidencia publicada de mejora sobre el modelo base.
- Datos de entrenamiento no registrados: la model card declara explícitamente que el dataset no está documentado en el repo, lo que impide auditar composición, tamaño o posibles sesgos.
- Riesgo de alucinación: no evaluado; al ser un ajuste por preferencias sobre un modelo de 2B, el riesgo es el propio del modelo base más el posible desplazamiento introducido por KTO sin validación.
- Cobertura lingüística limitada: el único idioma de entrenamiento declarado es `min` (minangkabau); el comportamiento en castellano u otros idiomas no está documentado.
- Licencia MIT: permisiva para uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` tiene su propia licencia que debe verificarse por separado antes de cualquier despliegue.
- No apto para producción sin validación previa: la ausencia de benchmarks, de datos de entrenamiento y de documentación de contexto desaconseja su uso fuera de entornos de investigación.
- Tamaño del repo (3,9 GB) coherente con pesos del modelo base más el adaptador; no debe inferirse el número de parámetros a partir de este dato.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-kto-smoke-pref-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
