# yunjae-won/CRISP-Qwen3-4B-OPD2

## Resumen

CRISP-Qwen3-4B-OPD2 es un ajuste fino por destilación de conocimiento del modelo base Qwen/Qwen3-4B, publicado por el usuario yunjae-won (colección CRISP, «Contrastive Rewards from Instruction-Steered Policies»). El modelo se especializa en razonamiento matemático mediante una variante de destilación on-policy denominada OPD², descrita en el artículo «Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers» (Won et al., 2026), que combina la pérdida de destilación on-policy delta de Heo et al. (2026) con una señal contrastiva obtenida de dos políticas de recompensa.

La innovación principal es el uso de un «peor profesor fiable»: se contrastan Qwen3-14B (numerador) y Qwen3-14B-Base (denominador), se centran ambas ventajas y solo se aplica la ventaja contrastiva cuando su signo coincide con la ventaja OPD. El estudiante es Qwen3-4B, entrenado durante 100 pasos con el split de matemáticas de OpenThoughts (30 000 ejemplos), sin penalización KL y con escala de recompensa 1.

Es relevante para la comunidad porque documenta un protocolo de destilación reproducible con checkpoints intermedios cada 10 pasos y evaluación estandarizada sobre cinco benchmarks de competición matemática (AMC23, AIME24, AIME25 y dos ediciones de HMMT25), con una métrica Accuracy@12 media del 32,07 % en el paso 80. El modelo tiene 4.022.468.096 parámetros y se distribuye en formato safetensors para la librería transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-4B); detalles de capas y atención no disponibles |
| Parametros totales | 4.022.468.096 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (la evaluación limita a 16.384 tokens nuevos por generación) |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |

Otros datos de distribución: pipeline text-generation, librería transformers, compatibilidad con endpoints y text-generation-inference, tamaño del repositorio 80,5 GB, 98 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Qwen3-4B (4.022 millones de parámetros, atención basada en transformer decoder con mecanismo de razonamiento tipo «thinking» que en esta variante se desactiva durante la evaluación). No se proporcionan detalles adicionales sobre número de capas, dimensión oculta, cabezas de atención ni datos preentrenamiento, que deben consultarse en la model card de Qwen3-4B.

El entrenamiento es un ajuste fino por destilación on-policy en 100 pasos sobre el split de matemáticas de OpenThoughts (dataset `yunjae-won/openthoughts_math_30k_opsd_split`, 30 000 ejemplos). La pérdida es la delta distillation loss on-policy de Heo et al. (2026), reformulada en Won et al. (2026) como OPD²: se calculan ventajas contrastivas entre Qwen3-14B y Qwen3-14B-Base, se centran y se aplican únicamente cuando el signo coincide con la ventaja OPD. No se utiliza penalización KL y la escala de recompensa es 1. Se publican etiquetas (tags) cada 10 pasos desde step-10 hasta step-100, y la rama `main` apunta a step-80. El protocolo experimental se describe en el preprint arXiv:2612.15491 (ICLR 2027).

## Capacidades

- Generación de texto conversacional (etiqueta `conversational`).
- Razonamiento matemático de competición: la evaluación se centra en AMC23, AIME24, AIME25 y dos ediciones de HMMT25.
- Generación de cadenas de razonamiento (reasoning), aunque la evaluación se realizó con el modo «thinking» desactivado.
- Muestreo múltiple con decodificación por temperatura (temperatura 1,0, top-p 1,0, sin corte top-k) y hasta 16.384 tokens nuevos por generación.
- Capacidad de destilación de conocimiento implícita por el proceso de entrenamiento (no es una capacidad de inferencia, sino del método).
- No hay evidencia en la información disponible de soporte de tool calling, function calling, uso de agentes, visión, audio ni capacidades multilingües.
- No se documenta el formato de etiquetas think en la model card; el autor indica que la evaluación se hizo con thinking desactivado.

## Casos de uso

- Generación y verificación de soluciones a problemas de matemática de competición: el modelo está ajustado específicamente con el split de OpenThoughts math y evaluado en AMC, AIME y HMMT, por lo que es adecuado para generar candidatos en pipelines de búsqueda de respuesta con muestreo múltiple (Accuracy@12).
- Sistemas de tutoría matemática con feedback paso a paso: el modelo produce cadenas de razonamiento y puede servir para explicar la resolución de problemas, dado su entrenamiento en cadenas de pensamiento de OpenThoughts.
- Generación de datos sintéticos de razonamiento matemático: al estar ajustado sobre 30 000 ejemplos de OpenThoughts, puede emplearse para ampliar conjuntos de Distillation/DPO con soluciones candidatas y filtrado por verificación.
- Investigación en destilación de conocimiento: como implementación de referencia de OPD² con checkpoints intermedios cada 10 pasos, permite reproducir la curva de aprendizaje y comparar métodos de destilación contrastiva.
- Benchmarking de métodos de destilación: el modelo y sus checkpoints permiten aislar el efecto de la señal contrastiva frente a la destilación OPD estándar sobre el mismo estudiante y base.
- Evaluación reproducible de Accuracy@12: el pipeline de evaluación documentado (thinking desactivado, temperatura 1,0, top-p 1,0, 16.384 tokens) sirve para comparar quantizaciones del propio modelo sin alterar el protocolo.

## Benchmarks y rendimiento

El autor solo publica un resultado agregado en la model card: Accuracy@12 media del 32,07 % en el paso 80, promediada sobre AMC23, AIME24, AIME25, HMMT25 Febrero y HMMT25 Noviembre, con thinking desactivado, temperatura 1,0, top-p 1,0, sin top-k y límite de 16.384 tokens nuevos por generación.

| Conjunto | Métrica | Resultado | Notas |
|---|---|---|---|
| AMC23, AIME24, AIME25, HMMT25 Feb, HMMT25 Nov (media) | Accuracy@12 | 32,07 % | step-80; thinking desactivado; T=1,0; top-p=1,0; 16.384 tokens |

No se han publicado resultados desglosados por benchmark, ni comparativas numéricas con otros modelos, ni cifras de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (FP32): en torno a 16 GB solo de pesos, más la memoria del contexto y del runtime; no se publican requisitos oficiales, por lo que la cifra es una estimación basada en los 4.022 millones de parámetros.
- VRAM estimada en BF16/FP16: aproximadamente 8-9 GB de pesos, con margen adicional para KV cache según la longitud de contexto; no disponible de forma oficial.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, cabría en GPU de consumo como RTX 4090 (24 GB) o RTX 3090 (24 GB) en BF16, y en A100/H100 sin problema.
- Cabe en GPU de consumo sí, según la estimación de tamaño; no hay confirmación oficial del autor.
- Opciones de despliegue: transformers (librería indicada), text-generation-inference (tag) y endpoints compatibles. No se publican instrucciones para vLLM, llama.cpp, Ollama ni cuantizaciones GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Observaciones |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-OPD2 | 4,02 B | No disponible | No disponible | Hub, safetensors (98 descargas) | Ajuste matemático por OPD² sobre Qwen3-4B |
| Qwen/Qwen3-4B (base) | 4,02 B | No disponible en esta ficha | No disponible en esta ficha | Hub | Modelo base del que deriva |
| Qwen3-14B / Qwen3-14B-Base | 14 B | No disponible en esta ficha | No disponible en esta ficha | Hub | Usados como políticas de recompensa (profesores) en OPD² |

No se dispone de datos numéricos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica la licencia del modelo, lo que impide confirmar si el uso comercial está permitido. Debe consultarse la ficha del autor y, por herencia, la licencia de Qwen/Qwen3-4B.
- Idiomas no declarados: no hay información sobre cobertura multilingüe; debe asumirse un comportamiento incierto fuera del inglés y del dominio matemático.
- Sesgos conocidos: no se documentan sesgos en la información disponible.
- Riesgo de alucinación: no se documenta una evaluación de alucinación; el entrenamiento centrado en matemáticas puede reducir la generalidad fuera de ese dominio.
- Contexto: no se especifica la longitud máxima de contexto del modelo; la evaluación se limita a 16.384 tokens nuevos, lo que no equivale al contexto total soportado.
- Entrenamiento breve: 100 pasos en un único split de 30 000 ejemplos; el ajuste está muy especializado en matemáticas y puede degradar capacidades generales del modelo base.
- Evaluación con thinking desactivado: los resultados publicados no cubren el modo de razonamiento extendido, por lo que no se conoce el rendimiento con thinking activado.
- Repositorio de gran tamaño (80,5 GB): incluye múltiples checkpoints (step-10 a step-100); la descarga completa puede ser costosa en almacenamiento y ancho de banda.
- Uso en producción: no hay datos de latencia, throughput ni cuantizaciones probadas, y el número de descargas (98) indica una validación comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-OPD2
- Checkpoint step-80: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-OPD2/tree/step-80
- Colección CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Dataset: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Artículo OPD² (arXiv:2612.15491): https://arxiv.org/abs/2612.15491
- Artículo de la pérdida OPD (arXiv:2607.15161): https://arxiv.org/abs/2607.15161
