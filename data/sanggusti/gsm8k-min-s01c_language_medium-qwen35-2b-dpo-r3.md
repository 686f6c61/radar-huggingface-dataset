# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r3

## Resumen

Checkpoint de ajuste fino por preferencias (DPO con pérdida sigmoide) sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario sanggusti como parte de un estudio denominado "native-preference-tuning" (configuración `s01c_language_medium`, semilla 33). El objetivo concreto es mejorar el comportamiento matemático del modelo base en minangkabau (`min`), un idioma de Indonesia con recursos escasos, usando pares de preferencia derivados del conjunto `sanggusti/gsm8k-min-rft-pairs` (329 filas).

Se trata de un artefacto de investigación, no de un modelo generalista de producción: el ajuste se hizo con LoRA (r=16, alpha=32, todos los módulos lineales) y una tasa de aprendizaje de 5e-6 durante 3 épocas con longitud máxima de 3072 tokens. Su relevancia radica en que documenta una mejora medible de +4,40 puntos porcentuales en exactitud sobre el base en la evaluación `min` (0,3215 frente a 0,2775) con una regresión prácticamente nula en inglés (+0,61 puntos, 0,7968 frente a 0,7908), lo que lo convierte en una referencia útil para quienes trabajan en adaptación de modelos pequeños a lenguas de bajos recursos.

El repositorio ocupa 3,9 GB y se distribuye bajo licencia MIT en formato safetensors compatible con `transformers`. No hay datos publicados sobre arquitectura interna del base, parámetros totales verificados ni ventana de contexto distinta de la inferida de `max_length` durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen/Qwen3.5-2B, tipo `qwen3_5_text`); adaptación mediante LoRA sobre módulos lineales |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no debe inferirse del tamaño de pesos) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible de forma explícita; el entrenamiento usó `max_length` = 3072 tokens |
| Tipos de cuantizacion | No disponible (no se publican pesos GGUF/AWQ/GPTQ; solo safetensors) |
| Idiomas soportados | `min` (minangkabau) declarado en la model card; el modelo base cubre multilingüe pero no se detalla |
| Licencia | MIT |
| Formato de pesos | safetensors (compatible con `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B, un modelo de texto de la familia Qwen 3.5 orientado a generación conversacional. Sobre él se aplicó un ajuste LoRA con `lora_r` = 16, `lora_alpha` = 32, `lora_dropout` = 0,05 y módulos objetivo `all-linear` (entre ellos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`). La presencia de `in_proj_*` sugiere componentes de atención lineal o híbrida en la arquitectura del base, aunque la model card no lo detalla.

El entrenamiento empleó DPO con función de pérdida sigmoide (`loss_types: ['sigmoid']`), `beta` = 0,1, tasa de aprendizaje 5e-6 con scheduler coseno (0,5 ciclos, `warmup_ratio` 0,03), `weight_decay` = 0,0, `max_grad_norm` = 1,0, batch efectivo de 4 (batch por dispositivo 1, acumulación 4) y 3 épocas. Se entrenó sobre las entradas (`train_on_inputs` = True) con truncado `keep_end`. El conjunto de preferencias `sanggusti/gsm8k-min-rft-pairs` (revisión `1294e188107fd28a43e02ba1e38356f1cab8009e`) tiene 329 filas y cobertura 0,329 sobre el split de evaluación.

## Capacidades

- Generación de texto conversacional en minangkabau y, por herencia del base, en inglés y otros idiomas del modelo Qwen.
- Razonamiento matemático de tipo GSM8K en minangkabau, evaluado con el scorer `numeric_match_locale` (temperatura 0,0, 2048 tokens máximos).
- Resolución de problemas aritméticos de varios pasos, con énfasis en la producción de la respuesta numérica final correcta.
- Capacidad conversacional multi-turno heredada del base (etiqueta `conversational`), sin garantías específicas tras el ajuste DPO.
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio en este checkpoint.
- No se documenta modo de razonamiento explícito ni etiquetas think en la model card proporcionada.

## Casos de uso

- Evaluación de investigación en adaptación a lenguas de bajos recursos: el checkpoint sirve como referencia reproducible (semilla 33, datos fijados por revisión) para comparar estrategias de preference tuning en minangkabau frente al base sin ajustar.
- Línea base para experimentos DPO en modelos de 2B: permite contrastar la pérdida sigmoide frente a otras variantes (IPO, ORPO, KTO) con las mismas recetas de LoRA y el mismo conjunto de 329 pares.
- Prototipado de tutores aritméticos en minangkabau: para entornos educativos experimentales donde se quiera medir la brecha de idioma frente al inglés (0,3215 vs 0,7968 de exactitud) y decidir si hace falta más datos nativos.
- Estudio de regresión multilingüe: el par de evaluaciones en/`min` permite observar cómo el ajuste en un idioma de bajos recursos apenas degrada la competencia en inglés del base.
- Generación de datos sintéticos de preferencia: el checkpoint puede usarse para muestrear respuestas candidatas en minangkabau que luego se filtren numéricamente y se incorporen a nuevos conjuntos de pares.
- Análisis de calibración y truncado: el uso de `max_length` 3072 y `truncation_mode: keep_end` sobre problemas GSM8K lo hace adecuado para estudiar cómo el corte de secuencias largas afecta al razonamiento numérico.
- Referencia académica citable en artículos sobre alineamiento en idiomas de Indonesia, al estar bajo licencia MIT y con artefactos de linaje (ledger de experimentos, pines de revisión).

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura 0,0, 2048 tokens máximos e intervalos Wilson al 95 %:

| Eval | Condición | Exactitud | n | Base | Delta (pp) | Datos |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DPO | 0,7968 [0,774; 0,818] | 1319 | 0,7908 | +0,61 | `sanggusti/gsm8k-en@675872dd` |
| min | Checkpoint DPO-sigmoid nativo | 0,3215 [0,297; 0,347] | 1319 | 0,2775 | +4,40 | `sanggusti/gsm8k-min@d468efb6` |

No se han publicado resultados de MMLU, HumanEval, GSM8K en inglés estándar u otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño de pesos no está verificado y la model card no publica requisitos; el repo ocupa 3,9 GB, pero no debe usarse ese dato para inferir el tamaño del modelo.
- GPU recomendadas: no disponible en la documentación. Por el nombre del base (2B) cabría esperar ejecución en GPU consumer de gama media-alta, pero es una inferencia no verificada.
- ¿Cabe en GPU consumer?: no disponible de forma explícita.
- Opciones de despliegue: `transformers` (tag `endpoints_compatible`), con el adaptador LoRA aplicado; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en min | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r3 (este) | no disponible | no disponible (entrenado a 3072) | 0,3215 GSM8K-min | MIT | Hugging Face (124 descargas) |
| Qwen/Qwen3.5-2B (base de referencia) | no disponible en la info proporcionada | no disponible | 0,2775 GSM8K-min | no disponible | Hugging Face |
| Otros checkpoints de la misma serie s01c | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay en la información proporcionada otros modelos comparables de adaptación a minangkabau con medidas de GSM8K publicadas.

## Limitaciones y advertencias

- Artefacto de investigación: el propio autor indica que es un "research artifact" y remite a los informes del estudio para el alcance; no está validado para producción.
- Rendimiento bajo en el idioma objetivo: 0,3215 de exactitud en GSM8K-min con un intervalo de confianza de [0,297; 0,347]; lejos del nivel de inglés (0,7968).
- Riesgo de alucinación y errores aritméticos: es un modelo de 2B ajustado por DPO sobre 329 pares; la mejora en preferencia no garantiza veracidad ni cálculo correcto fuera del reparto GSM8K.
- Regresión no significativa pero posible fuera del conjunto evaluado: el delta en inglés (+0,61 pp) tiene intervalos amplios y proviene de un único split.
- Sin datos de cuantización ni de contexto máximo del base: cualquier uso de ventanas superiores a las probadas en entrenamiento (3072) queda sin garantía.
- Licencia MIT: permite uso comercial según los términos del repo, pero el modelo base Qwen tiene su propia licencia, no detallada aquí; deben comprobarse ambas antes de reutilizarlo comercialmente.
- Cobertura de datos limitada: cobertura de 0,329 sobre el split de evaluación y 329 filas de entrenamiento, lo que reduce la generalización.
- Idiomas: la model card declara únicamente `min`; el multilingüismo del base no se ha evaluado ni documentado más allá del par en/`min`.
- Sesgos: no se documentan evaluaciones de sesgo, toxicidad ni seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r3
- Dataset de pares de preferencia: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Evaluación GSM8K-min: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Evaluación GSM8K-en: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
