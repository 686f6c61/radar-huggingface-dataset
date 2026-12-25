# yunjae-won/CRISP-Qwen3-4B-Negative-4B

## Resumen

CRISP-Qwen3-4B-Negative-4B es un ajuste fino por destilación contrastiva del modelo Qwen3-4B, desarrollado por el autor yunjae-won en el marco del trabajo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (arXiv:2612.15491). El modelo se entrena con una pérdida de destilación contrastiva que compara las respuestas de Qwen3-14B bajo un prompt matemático estándar frente a una política de referencia Qwen3-4B "negativamente dirigida", que se instruye para producir soluciones incorrectas sin reconocer el error.

El objetivo es mejorar el razonamiento matemático del estudiante de 4B parámetros aprovechando un profesor "peor" pero fiable como denominador de la recompensa, en lugar de depender únicamente de un profesor más grande. El modelo tiene 4.022.468.096 parámetros, parte de la familia Qwen3 y se distribuye en formato safetensors bajo la librería transformers, con soporte para text-generation-inference y endpoints compatibles.

Es relevante ahora porque propone una receta de destilación que reduce la dependencia de modelos profesores de gran tamaño, y porque publica checkpoints intermedios (cada 10 pasos, hasta step-50) que permiten estudiar la evolución del ajuste. El checkpoint principal (`main`) apunta a `step-50`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, modelo base Qwen/Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B y se ajusta mediante destilación contrastiva descrita en Won et al. (2026). La recompensa compara Qwen3-14B bajo el prompt matemático estándar (numerador) con una política de referencia Qwen3-4B negativamente dirigida (denominador); el prompt de referencia pide una solución incorrecta sin reconocer el error. Se añade una penalización KL inversa que regulariza al estudiante hacia su política inicial, con coeficiente β = 1.

El entrenamiento se realizó sobre el split de matemáticas de OpenThoughts (`yunjae-won/openthoughts_math_30k_opsd_split`), durante 50 pasos. La evaluación se hizo con el modo de razonamiento desactivado (etiquetas think deshabilitadas), muestreando 12 completions por problema con temperatura 1.0, top-p 1.0, sin corte top-k y un límite de 16.384 tokens nuevos, promediando Accuracy@12 sobre AMC23, AIME24, AIME25, HMMT25 febrero y HMMT25 noviembre.

## Capacidades

- Generación de texto conversacional en el pipeline text-generation.
- Razonamiento matemático: el ajuste se centra en problemas de competición (AMC, AIME, HMMT).
- Destilación de conocimiento desde Qwen3-14B hacia un estudiante de 4B.
- Evaluación con modo de pensamiento desactivado (etiquetas think deshabilitadas en la evaluación).
- Compatible con text-generation-inference y endpoints.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Resolución de problemas matemáticos de competición: el modelo está ajustado específicamente sobre datos de matemáticas y evaluado en AMC23, AIME24/25 y HMMT25, por lo que es adecuado para bancos de problemas de nivel olímpico en entornos de investigación.
- Estudio de métodos de destilación contrastiva: al publicar checkpoints cada 10 pasos (step-10 a step-50), permite analizar la curva de mejora de Accuracy@12 y reproducir la receta del paper.
- Generación de soluciones candidatas con muestreo múltiple: la evaluación usa 12 completions por problema, de modo que el modelo encaja en pipelines de best-of-N o Accuracy@k para seleccionar la respuesta correcta.
- Investigación en evaluación de profesores "peores": sirve como referencia para comparar políticas negativamente dirigidas frente a profesores estándar en experimentos de destilación.
- Integración en servicios de generación de texto: al ser compatible con transformers, text-generation-inference y endpoints, puede desplegarse como endpoint de generación para prototipos.
- Ajuste base para tareas matemáticas específicas: al ser un fine-tune de Qwen3-4B con licencia no disponible, puede usarse como punto de partida en experimentos académicos de ajuste adicional.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Mean Accuracy@12 (step-50) | 26,71 % |
| Conjuntos evaluados | AMC23, AIME24, AIME25, HMMT25 febrero, HMMT25 noviembre |
| Configuracion de evaluacion | Modo think desactivado, 12 completions, temperatura 1.0, top-p 1.0, sin top-k, max 16.384 tokens nuevos |

No se han publicado resultados desglosados por benchmark ni comparativas con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 4.022.468.096 parámetros, la inferencia en fp16 requeriría aproximadamente 8 GB de pesos, aunque no se confirma el dtype de los safetensors.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado; el tamaño del repo es de 40,2 GB, lo que sugiere múltiples checkpoints y pesos en precisión alta.
- Opciones de despliegue: transformers, text-generation-inference y endpoints compatibles (según los tags del Hub).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-Negative-4B | 4.022.468.096 | no disponible | Mean Accuracy@12 26,71 % (step-50) | no disponible | Hugging Face (yunjae-won) |
| Qwen/Qwen3-4B (modelo base) | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face |
| Qwen3-14B (profesor en la recompensa) | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no puede confirmarse el uso comercial ni las restricciones asociadas.
- Idiomas soportados no disponibles: no se garantiza cobertura multilingüe.
- Longitud de contexto no disponible: no puede planificarse el uso en tareas de contexto largo sin verificación.
- Riesgo de alucinación: como modelo de generación de texto ajustado en matemáticas, puede producir soluciones incorrectas; la evaluación usa muestreo múltiple (Accuracy@12), lo que indica variabilidad entre completions.
- El entrenamiento se realizó con solo 50 pasos sobre un split de 30k ejemplos de matemáticas, por lo que la especialización es limitada a ese dominio.
- La evaluación se hizo con el modo de pensamiento desactivado; el comportamiento con etiquetas think activas no está documentado.
- El checkpoint principal apunta a step-50; los checkpoints intermedios pueden tener rendimiento inferior.
- El tamaño del repo (40,2 GB) implica requisitos de almacenamiento considerables para descargar todos los checkpoints.

## Enlaces

- Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Negative-4B
- Checkpoint step-50: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Negative-4B/tree/step-50
- Paper: https://arxiv.org/abs/2612.15491
- Colección de modelos CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
