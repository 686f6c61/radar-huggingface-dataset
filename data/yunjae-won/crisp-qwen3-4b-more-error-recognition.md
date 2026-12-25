# yunjae-won/CRISP-Qwen3-4B-More-Error-Recognition

## Resumen

CRISP-Qwen3-4B-More-Error-Recognition es un ajuste fino (finetune) del modelo Qwen3-4B de Alibaba, desarrollado por el investigador yunjae-won. El modelo se obtiene mediante destilación contrastiva de conocimiento desde un profesor Qwen3-14B, siguiendo el método propuesto en el artículo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (Won et al., 2026; arXiv:2612.15491), que aparece referenciado como aceptado en ICLR 2027.

El objetivo del ajuste es mejorar la capacidad del estudiante (4B parámetros) de reconocer errores en su propio razonamiento matemático, aprovechando una política de referencia "peor" (un Qwen3-14B con un prompt de dirección negativa que le instruye a identificar explícitamente sus errores) como señal de recompensa contrastiva. La motivación es obtener un modelo de 4B con un razonamiento matemático más fiable y autocorregible, utilizable en entornos donde un modelo de 14B resulta demasiado costoso en cómputo o memoria.

Se trata de un modelo de propósito específico orientado a matemáticas y razonamiento, con arquitectura transformer de 4.022 millones de parámetros, publicado con el checkpoint `step-50` como versión principal y checkpoints intermedios cada 10 pasos (de `step-10` a `step-50`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B, ajuste fino) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors; librería transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer denso de 4.022 millones de parámetros. El ajuste se realiza mediante destilación contrastiva de conocimiento: la señal de recompensa compara un profesor Qwen3-14B en su prompt matemático estándar con una política de referencia negativamente dirigida (un Qwen3-14B al que se le instruye a identificar explícitamente sus errores). El estudiante se regulariza hacia su política inicial mediante una penalización de divergencia KL inversa con coeficiente β = 0,05. El entrenamiento consta de 50 pasos sobre el conjunto de datos `yunjae-won/openthoughts_math_30k_opsd_split`, derivado de OpenThoughts (split de matemáticas de 30k ejemplos). No se informa del número de tokens totales ni de si hubo RLHF o DPO adicionales.

La innovación técnica principal es el uso de un "profesor malo fiable" (reliable worse teacher) como señal de recompensa contrastiva: en lugar de requerir un profesor mejor que el estudiante, se aprovecha una política peor pero bien caracterizada para desalentar comportamientos erróneos. La evaluación se realiza con el modo de razonamiento (thinking) deshabilitado, muestreando 12 completaciones por problema con temperatura 1,0, top-p 1,0, sin corte top-k y un límite de 16.384 tokens nuevos, promediando Accuracy@12 sobre AMC23, AIME24, AIME25, HMMT25 de febrero y HMMT25 de noviembre.

## Capacidades

- Generación de texto y razonamiento matemático (foco principal del ajuste).
- Reconocimiento y detección de errores en el propio razonamiento (capacidad objeto del ajuste, "More error recognition").
- Resolución de problemas de competición matemática (AMC, AIME, HMMT en la evaluación indicada).
- Generación en modo conversacional (tag `conversational`).
- Compatibilidad con text-generation-inference y endpoints compatibles.
- Capacidades multilingües: no disponibles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking: la evaluación reportada se realizó con el thinking deshabilitado.

## Casos de uso

- Resolución de problemas de matemáticas de competición: el modelo puede generar completaciones de hasta 16.384 tokens nuevos, adecuado para problemas de AMC, AIME y HMMT donde se requiere un razonamiento extenso; su Accuracy@12 medio de 32,99% sobre estos conjuntos lo hace válido como generador de candidatos en un esquema de ensayo múltiple.
- Auto-verificación de soluciones matemáticas: el ajuste mejora el reconocimiento de errores propios, por lo que puede utilizarse en pipelines donde el modelo revisa su propio razonamiento y señala pasos erróneos antes de dar una respuesta final.
- Generación de datos de entrenamiento con filtrado de calidad: puede producir múltiples intentos por problema y marcar cuáles contienen errores reconocidos, útil para curar datasets matemáticos o de razonamiento.
- Evaluación de razonamiento en entornos académicos: como modelo de referencia de 4B para estudios sobre destilación contrastiva y señal de recompensa, comparable con el Qwen3-4B base.
- Despliegue en entornos con recursos limitados: al ser un modelo de 4B, resulta adecuado para servidores con GPU de gama media o consumer, donde un Qwen3-14B no cabría con un contexto tan largo.
- Componente en un sistema de enrutamiento de consultas matemáticas: puede utilizarse como primer eslabón que resuelve problemas sencillos o intermedios y deriva a un modelo mayor solo cuando detecta un error o incertidumbre en su razonamiento.
- Investigación sobre aprendizaje por recompensa contraste con políticas peores: caso de estudio reproducible con los checkpoints intermedios `step-10` a `step-50` para analizar la dinámica de entrenamiento.

## Benchmarks y rendimiento

| Conjunto de evaluación | Métrica | Valor |
|---|---|---|
| AMC23, AIME24, AIME25, HMMT25 Feb, HMMT25 Nov (media) | Accuracy@12 | 32,99% (step-50) |

Evaluación con thinking deshabilitado, 12 muestras por problema, temperatura 1,0, top-p 1,0, sin top-k, 16.384 tokens nuevos máximos. No se han publicado resultados desglosados por benchmark ni comparativas con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporcionan cifras concretas; con 4.022 millones de parámetros y formato safetensors, una cuantización en fp16/bf16 round a ~8 GB de pesos, más memoria para la caché KV.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, un modelo de 4B en fp16 cabe en GPUs de gama media tipo RTX 4090 (24 GB) con margen, y en A100/H100 con holgura.
- Cabe en GPU consumer: sí, presumiblemente en GPUs con 8-16 GB o más según cuantización, aunque no se especifican cuantizaciones publicadas.
- Opciones de despliegue: transformers y text-generation-inference (endpoints compatibles); otras opciones no informadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-More-Error-Recognition | 4.022M (4B) | no disponible | Accuracy@12 media 32,99% | no disponible | Hugging Face (94 descargas) |
| Qwen/Qwen3-4B (base) | 4B | no disponible aquí | no disponible aquí | no disponible | Hugging Face |
| Qwen3-14B (profesor) | 14B | no disponible aquí | no disponible | no disponible | Hugging Face |

La información proporcionada no incluye benchmarks del modelo base Qwen3-4B ni de alternativas de 4B, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Licencia no disponible: no se especifican los términos de uso, comerciales o de redistribución; debe consultarse la licencia del modelo base Qwen3-4B antes de uso en producción.
- Idiomas soportados no disponibles: no hay confirmación de capacidades multilingües más allá del inglés implícito en los datasets.
- Riesgo de alucinación habitual en modelos de razonamiento de 4B; el ajuste busca reducir errores, pero no elimina la posibilidad de razonamientos incorrectos.
- El checkpoint principal corresponde a `step-50`; el modelo se entrenó con solo 50 pasos, por lo que los efectos del ajuste son acotados y pueden no generalizar fuera del dominio matemático.
- La evaluación se realizó únicamente con thinking deshabilitado y con muestreo a temperatura 1,0; no hay datos con thinking habilitado ni con decodificación greedy.
- Ventana de contexto no confirmada: aunque la evaluación genera hasta 16.384 tokens, no se especifica la longitud de contexto máxima del modelo.
- El modelo no informa de soporte para tool calling, agentes ni multimodalidad; su uso recomendado se circunscribe a texto y matemáticas.
- La licencia y procedencia de los datos OpenThoughts y del dataset derivado deben verificarse antes de reutilizar el modelo en producción.
- Los resultados de búsqueda web asociados a esta consulta tratan sobre marketing en Pinterest y no aportan información técnica relevante sobre el modelo; se descartan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-More-Error-Recognition
- Checkpoint principal (step-50): https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-More-Error-Recognition/tree/step-50
- Colección CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Dataset de entrenamiento: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Artículo: https://arxiv.org/abs/2612.15491 (ICLR 2027)
