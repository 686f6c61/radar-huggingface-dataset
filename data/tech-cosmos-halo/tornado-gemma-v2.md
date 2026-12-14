# tech-cosmos-halo/tornado-gemma-v2

## Resumen

Tornado-gemma-v2 es un adaptador LoRA entrenado sobre el modelo multimodal `google/gemma-4-26B-A4B-it` para una tarea muy concreta: determinar, a partir de una imagen renderizada de radar meteorológico TorNet, si una tormenta contiene un tornado. Lo desarrolla el usuario tech-cosmos-halo y se publica como adaptador PEFT (no como modelo completo), con licencia Apache 2.0 heredada del modelo base.

El problema que aborda es la detección de tornados sobre datos de radar polarimétrico de resolución completa, un caso de clasificación binaria con fuerte desbalance de clases (1.991 tornados sobre 31.467 muestras en el split de test). El adaptador se entrena con 96.000 muestras del split de entrenamiento de TorNet, cada una con una imagen de radar renderizada, y se evalúa mediante ROC AUC y CSI sobre el split de test completo.

Su relevancia es metodológica: demuestra que un adaptador LoRA de solo 11,49 millones de parámetros sobre un modelo de lenguaje multimodal puede elevar el ROC AUC de 0,62558 (base) a 0,86668 (adaptador) en la tarea, acercándose al rendimiento de la CNN de referencia del paper de TorNet (0,8742), aunque sin superarla en CSI ni en el subconjunto de tormentas con aviso. El repositorio solo contiene el adaptador, no los pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal `google/gemma-4-26B-A4B-it` (MoE, según nomenclatura A4B del modelo base) |
| Parametros totales | 11.489.280 parámetros del adaptador; pesos del modelo base no incluidos en el repo |
| Parametros activos | no disponible (depende del modelo base) |
| Longitud de contexto | no disponible (longitud máxima de entrenamiento: 1.024 tokens) |
| Tipos de cuantizacion | no disponible (adaptador en bf16; cuantización del base no especificada) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`), configuración PEFT (`adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32, con dropout 0,05, aplicado exclusivamente a las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` del modelo de lenguaje del base (no a la torre visual). El entrenamiento se realizó con el script SFT propio de Halo (commit `696dbebd71a64dc26d4f4416a58fc3a115f66e9f`, rama `ft/tornado-gemma`, receta `competition/tornado/sft-lora.yaml`), en una sola H200 durante 5.716 segundos: 3.000 pasos de 32 filas, learning rate 1e-4 con coseno, 20 pasos de warm-up, precisión bf16, longitud máxima 1.024 y semilla 0.

El dataset de entrenamiento son 96.000 muestras del split de train de TorNet (`tech-cosmos-halo/tornado-gemma-sft`, carpeta `v2/`), compuestas por todas las muestras de tornado utilizables (11.348), tormentas con aviso (28.370) y tormentas aleatorias (56.282), manteniendo la proporción del pool original. Cada muestra es una imagen de radar renderizada (último escaneo, barrido más bajo, reflectividad y velocidad radial lado a lado). No se incluyó ningún episodio de tormenta del split de test. La tarea se formula como una respuesta JSON `{"tornado": true|false}` y la métrica principal es la probabilidad asignada a `true`.

## Capacidades

- Clasificación binaria de presencia de tornado en imágenes de radar TorNet, con salida en formato JSON `{"tornado": true|false}`.
- Lectura de imágenes de radar renderizadas con dos paneles (reflectividad y velocidad radial).
- Razonamiento multimodal heredado del modelo base Gemma 4 26B-A4B-it (visión y lenguaje), aunque el adaptador solo modifica las capas de atención del LM.
- Generación de texto y respuesta a instrucciones del modelo base, preservada según el guard de regresión (GSM8K, MMLU, IFEval, BFCL sin degradación significativa).
- Soporte de tool calling del modelo base (BFCL +0,0231 en el guard de regresión).
- Capacidades multilingües: no disponible (no se documentan idiomas en la model card).

## Casos de uso

- Investigación en nowcasting meteorológico: usar el adaptador como componente de un pipeline de evaluación sobre datos TorNet para comparar arquitecturas multimodales frente a CNN especializadas en detección de tornados.
- Prototipado de clasificadores con modelos fundacionales: servir como ejemplo reproducible de cómo un LoRA de 11,5 M de parámetros puede adaptar un modelo multimodal a una tarea de visión científica concreta.
- Docencia y divulgación: ilustrar el flujo completo (renderizado de radar, formulación de prompt, SFT con LoRA, evaluación con AUC y CSI) sobre un dataset público con licencia CC BY 4.0.
- Benchmarking de adaptadores PEFT: comparar recetas (v1 con 24.000 filas y 750 pasos frente a v2 con 96.000 filas y 3.000 pasos) y medir el efecto en AUC con intervalos de confianza pareados.
- Análisis de subgrupos de tormentas: evaluar el rendimiento diferencial entre tormentas con aviso y tormentas aleatorias, útil para estudiar sesgos del modelo en escenarios operativos.
- Reproducción de experimentos: el repositorio incluye comandos de descarga, entrenamiento y evaluación, lo que permite replicar los resultados en una sola GPU H200 en aproximadamente 69 minutos por lectura.
- Guard de regresión de capacidades generales: usar el adaptador como caso de estudio de cómo verificar que el fine-tuning no degrada GSM8K, MMLU, IFEval o BFCL.

## Benchmarks y rendimiento

Resultados sobre el split de test completo de TorNet (31.467 muestras, 1.991 tornados), lectura en H200 con la forma de prompt de entrenamiento:

| Vista | Base ROC AUC | Adaptador ROC AUC | CNN del paper TorNet |
|---|---|---|---|
| Todas las muestras | 0,62558 | 0,86668 | 0,8742 |
| Tornado vs tormentas con aviso | 0,58189 | 0,75964 | 0,7928 |
| Tornado vs tormentas aleatorias | 0,65049 | 0,92770 | 0,9206 |

Diferencia adaptador menos base en todas las muestras: +0,24110 (intervalo del 95 %: +0,22085 a +0,26050, bootstrap pareado sobre episodios de tormenta). CSI con umbral elegido en 200 filas de validación: 0,2584 (intervalo 0,2154 a 0,3023) para el adaptador, 0,0737 para el base y 0,338 para la CNN del paper.

Guard de regresión (adaptador menos base, intervalos pareados del 95 %):

| Benchmark | Muestras | Diferencia | Intervalo |
|---|---|---|---|
| GSM8K | 300 | +0,0067 | [-0,0067, +0,0200] |
| MMLU | 400 | +0,0025 | [-0,0175, +0,0250] |
| IFEval | 446 | +0,0090 | [-0,0067, +0,0269] |
| BFCL | 260 | +0,0231 | [0,0000, +0,0462] |
| MMLU agrupado | 1.900 | 0,0000 | [-0,0105, +0,0100] |

Comparación con la versión anterior: v1 (24.000 filas, 750 pasos, 33 % de filas de tornado) obtuvo 0,83916 en todas las muestras; v2 es +0,02751 superior (intervalo +0,02114 a +0,03465).

## Requisitos de hardware

- El adaptador por sí solo ocupa unos pocos megabytes (11,49 M de parámetros en bf16), pero requiere cargar el modelo base `google/gemma-4-26B-A4B-it` para inferencia.
- VRAM estimada: no disponible con precisión; depende del modelo base y de la cuantización elegida. El entrenamiento se realizó en una H200 (141 GB de VRAM) con bf16 y longitud máxima 1.024.
- GPU recomendadas: H200 (usada en entrenamiento y evaluación), A100 80 GB, H100 80 GB. Para GPUs de consumo (RTX 4090 24 GB) sería necesario cuantizar el modelo base, lo que no se ha validado en la model card.
- Opciones de despliegue: PEFT con Transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: la evaluación completa de 31.467 muestras con batch 16 tarda aproximadamente 69 minutos en una H200 (base y adaptador combinados).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | ROC AUC (todas) | CSI | Licencia |
|---|---|---|---|---|---|---|
| tornado-gemma-v2 | LoRA sobre Gemma 4 26B-A4B | 11,49 M (adaptador) | no disponible | 0,86668 | 0,2584 | Apache 2.0 |
| CNN del paper TorNet | CNN especializada | no disponible | no disponible | 0,8742 | 0,338 | MIT (código) |
| tornado-gemma-v1 | LoRA sobre Gemma 4 26B-A4B | no disponible | no disponible | 0,83916 | no disponible | Apache 2.0 |

La CNN del paper TorNet se entrena con tensores completos de radar, mientras que el adaptador consume una única imagen renderizada de una vista de radar, por lo que la model card no reclama paridad ni victoria.

## Limitaciones y advertencias

- Rendimiento inferior a la CNN del paper TorNet en CSI y en el subconjunto de tormentas con aviso; no supera a la CNN en ninguna vista.
- Entrenado con una sola semilla: no se ha medido la variabilidad entre semillas de entrenamiento.
- La métrica reclamada es de ranking (AUC); no se reclama calibración de la probabilidad.
- Los resultados solo son válidos para el split de test de TorNet y para el renderizador concreto usado en entrenamiento (último escaneo, barrido más bajo, reflectividad y velocidad radial).
- No apto para avisos operativos: la model card lo indica explícitamente.
- El repositorio contiene solo el adaptador; es necesario descargar el modelo base por separado.
- Idiomas soportados no documentados; el comportamiento multilingüe depende del modelo base.
- Licencia Apache 2.0, heredada del modelo base; el dataset TorNet es CC BY 4.0 y el código de TorNet es MIT.
- Riesgo de alucinación inherente al modelo base no evaluado en esta tarea; la salida está restringida a un JSON binario.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/tech-cosmos-halo/tornado-gemma-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/tech-cosmos-halo/tornado-gemma-sft
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Mirror parquet de TorNet: https://huggingface.co/datasets/jakeryderv/tornet
- Paper de TorNet (DOI): https://doi.org/10.1175/AIES-D-24-0006.1
- Datos TorNet en Zenodo: https://doi.org/10.5281/zenodo.12636522
- Código de TorNet: https://github.com/mit-ll/tornet
