# WUrbane/twohop-300m

## Resumen

TwoHop 300M es un conjunto de cuatro puntos de control de 300M de parámetros de la arquitectura Llama, publicados por WUrbane como parte del benchmark RebindEval, un estudio que compara los optimizadores AdamW y Muon bajo el lema "mismo ajuste, distintos vínculos" (*Same Fit, Different Bindings*). El objetivo del experimento es determinar si un modelo ajustado con problemas de razonamiento generados por reglas ejecuta de verdad el cálculo aprendido o si depende de la memorización: para ello se evalúa con números nuevos (condición *Seen*) y con nombres entrenados trasladados a roles que nunca ocuparon (condición *Rebind*).

Los cuatro modelos parten de dos checkpoints preentrenados por la organización OptimizerStudy con 24.000 millones de tokens —uno optimizado con AdamW y otro con Muon— y se ajustan durante una época sobre la tarea de control TwoHop, que exige recuperar una relación almacenada, un atributo almacenado y su composición. Cada combinación de origen (AdamW o Muon) y optimizador de ajuste fino (AdamW o Muon) ocupa una subcarpeta del repositorio.

Su relevancia es metodológica más que de aplicación directa: el repositorio aisla el efecto del optimizador sobre la vinculación de variables en un modelo pequeño y reproducible, con hiperparámetros documentados por modelo en `EXPORT.json`. No es un modelo generalista: su dominio es una tarea sintética en inglés, sin datos publicados de rendimiento conversacional, código ni multilingüe.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama: 32 capas, dimensión oculta 768, MLP de 3.072, 12 cabezas de atención |
| Parametros totales | 499,0 M |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens en entrenamiento (indicación ≤ 1.024, objetivo ≤ 768) |
| Tipos de cuantizacion | No disponible; el autor publica y evalua en FP32 con productos matriciales en TF32 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `other` / `base-model-terms` (términos heredados del modelo base) |
| Formato de pesos | Safetensors (`transformers`), con `config.json`, tokenizador, model card y `EXPORT.json` por subcarpeta |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Llama estándar con 302,0 M de parámetros sin contar los embeddings y 499,0 M totales. Los checkpoints base (`OptimizerStudy/adamw_300m_4` en el commit `bbaf9e556f0b` y `OptimizerStudy/muon_300m_4` en `d876956fc69e`) se preentrenaron con 24.000 millones de tokens, uno con AdamW y otro con Muon.

El ajuste fino se realizó durante 682 pasos (una época de 43.648 problemas de TwoHop), con 64 secuencias por paso. Bajo comparación, el optimizador variable actualiza las matrices ocultas de los bloques de atención y MLP; los embeddings, la capa de salida y las normalizaciones se actualizan siempre con AdamW (η = 3e-5) en los cuatro modelos. Muon usa momento 0,95 con actualizaciones Nesterov, 5 iteraciones de Newton–Schulz y escalado de la actualización de una matriz m × n por √max(1, m/n). AdamW usa β = (0,9, 0,95) y ε = 1e-8. No hay atenuación de pesos ni recorte de gradiente (norma 1); el learning rate sigue un calentamiento lineal de 48 pasos y un decrecimiento coseno hasta 0,1 veces el máximo. La pérdida es entropía cruzada sobre los tokens objetivo y el token de fin de secuencia, sin pérdida en el prompt y sin token de inicio de secuencia. La precisión de entrenamiento fue FP32 para parámetros y estados del optimizador con matrices en TF32, sobre H100, H200, A100 y A800.

Las tasas de aprendizaje elegidas en el conjunto de validación son 3e-4 (AdamW) y 3e-3 (Muon) para el origen AdamW, y 1e-4 (AdamW) y 3e-4 (Muon) para el origen Muon. No se documenta en la información disponible el uso de RLHF, DPO ni ajuste por preferencias.

## Capacidades

- Generación de texto sobre tareas de razonamiento relacional sintéticas: recuperación de relaciones y atributos almacenados y composición de dos saltos (*TwoHop*).
- Evaluación de vinculación de variables (*rebind*): responder correctamente cuando nombres entrenados aparecen en roles nuevos.
- Inferencia autoregresiva con decodificación voraz, regimen usado en entrenamiento y evaluación.
- Formato de indicaciones específico de la tarea, definido en el apéndice *Control Tasks* del artículo.
- Capacidad multilingüe limitada: solo inglés.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Investigación sobre optimizadores: reproducir el efecto de AdamW frente a Muon en un entorno controlado, comparando los cuatro checkpoints con la misma arquitectura y datos.
- Estudios de memorización frente a ejecución de reglas: usar la tarea TwoHop y sus condiciones *Seen* y *Rebind* para medir si el modelo generaliza con números nuevos o depende de memorizar el conjunto de entrenamiento.
- Replicación de experimentos de vinculación de variables: cada subcarpeta incluye `EXPORT.json` con tasas de aprendizaje, matrices actualizadas por Muon, potencia espectral y hash del planificador, lo que permite reconstruir exactamente cada ajuste.
- Banco de pruebas para evaluaciones de razonamiento composicional: el modelo permite construir protocolos de evaluación con prompting y puntuación por *teacher forcing* en plantillas cloze.
- Análisis de sensibilidad a la aleatoriedad: el autor advierte de que kernels de GPU no deterministas pueden mover varios puntos la precisión de un modelo individual, lo que convierte a estos checkpoints en un caso de estudio sobre variabilidad de entrenamiento.
- Validación de pipelines propios de ajuste fino: al publicar hiperparámetros, tamaños de lote y longitudes máximas, la configuración sirve de referencia para ajustar modelos Llama de 300M en tareas sintéticas con pérdida enmascarada en el prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card remite al artículo (*Why the Deficit Arises*, párrafo *Fact memorization does not follow the gap*, y apéndice *Control Tasks*) para los resultados comparativos; el repositorio complementario `WUrbane/rebindeval-results` recoge los registros de evaluación. La puntuación de la tarea se describe cualitativamente: la recuperación de BioFacts se evalúa por *teacher forcing* en indicaciones cloze con la redacción de entrenamiento, y la composición TwoHop sobre la respuesta voraz completa.

## Requisitos de hardware

- VRAM estimada: unos 2 GB en FP32 para los 499,0 M de parámetros (2 bytes por parámetro con soporte bfloat16/float16, aunque el autor recomienda FP32; no se publican cuantizaciones GGUF).
- GPU recomendadas: H100, H200, A100 y A800 son las usadas en entrenamiento; para inferencia, cualquier GPU con al menos 2–4 GB de VRAM es suficiente.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores; también en CPU por el tamaño reducido.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `AutoTokenizer`, indicando `subfolder`; el repositorio está marcado como compatible con endpoints de Hugging Face. No se documenta configuración para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor solo especifica decodificación voraz sin token de inicio de secuencia.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (checkpoints de 300M para estudios de optimizadores en tareas sintéticas de vinculación de variables). Como referencia interna, los cuatro puntos de control del propio repositorio se diferencian así:

| Subcarpeta | Origen preentrenado | Optimizador de ajuste | Learning rate |
|---|---|---|---|
| `rrth-300m-A-adamw-lr3e-4-k1-o22` | AdamW (-A) | AdamW | 3e-4 |
| `rrth-300m-A-muon-lr3e-3-k1-o22` | AdamW (-A) | Muon | 3e-3 |
| `rrth-300m-M-adamw-lr1e-4-k1-o22` | Muon (-M) | AdamW | 1e-4 |
| `rrth-300m-M-muon-lr3e-4-k1-o22` | Muon (-M) | Muon | 3e-4 |

## Limitaciones y advertencias

- El modelo está especializado en una tarea sintética concreta (TwoHop) y no debe usarse como generador de texto general ni como asistente.
- Lengua única: inglés; no hay datos de soporte multilingüe.
- La licencia es `other` con nombre `base-model-terms`, heredada de los modelos base; las condiciones de uso comercial no se detallan en la información disponible y deben consultarse en los términos del modelo base antes de cualquier despliegue.
- Riesgo alto de alucinación fuera de la distribución de entrenamiento: el diseño del estudio mide precisamente la diferencia entre ejecutar la regla y memorizar, y la condición *Rebind* puede degradar la precisión del modelo.
- El entrenamiento usó kernels de GPU no deterministas, por lo que reentrenar una configuración puede variar varios puntos la precisión de un modelo individual.
- Cada checkpoint representa un solo bloque del diseño experimental; no deben extrapolarse resultados de un punto de control al conjunto sin la comparación estadística del artículo.
- La tarea exige un formato de indicación específico (sin token de inicio de secuencia y con decodificación voraz), de modo que desviarse de él invalida la evaluación.
- No se han publicado tipos de cuantización ni pasos de conversión a GGUF, por lo que el despliegue en entornos cuantizados requeriría trabajo adicional no documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WUrbane/twohop-300m
- Modelo base con origen AdamW: https://huggingface.co/OptimizerStudy/adamw_300m_4
- Modelo base con origen Muon: https://huggingface.co/OptimizerStudy/muon_300m_4
- Página del proyecto RebindEval: https://wenbinwang12.github.io/RebindEval/
- Código en GitHub: https://github.com/WenbinWang12/RebindEval
- Colección de modelos RebindEval: https://huggingface.co/collections/WUrbane/rebindeval-models-6b02e99f64daa99e5a95a36a
- Registros de evaluación: https://huggingface.co/datasets/WUrbane/rebindeval-results
