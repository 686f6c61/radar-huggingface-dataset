# yunjae-won/CRISP-Qwen3-4B-Negative-32B

## Resumen

CRISP-Qwen3-4B-Negative-32B es un modelo derivado por ajuste fino (knowledge distillation) de Qwen/Qwen3-4B, publicado por el autor Yunjae Won dentro de la colección CRISP (Contrastive Rewards from Instruction-Steered Policies). El modelo se especializa en razonamiento matemático y se obtiene mediante una destilación contrastiva que compara las salidas de un profesor positivo (Qwen3-14B con prompt matemático estándar) frente a un profesor negativo, una política de referencia Qwen3-32B condicionada mediante prompt a producir soluciones incorrectas.

La propuesta técnica es usar un "peor profesor fiable" como señal de contraste, en lugar de solo recompensar respuestas correctas. El estudiante mantiene la arquitectura y el tamaño de Qwen3-4B (4.022.468.096 parámetros según metadatos del Hub) y añade una penalización KL inversa hacia la política inicial con coeficiente β = 0.05 durante 50 pasos de entrenamiento sobre el split matemático de OpenThoughts (30.000 ejemplos).

Es relevante porque demuestra que un modelo de 4B puede mejorar su precisión matemática mediante preferencias contrastivas generadas por modelos mucho mayores sin necesidad de nuevos datos anotados a mano. El resultado reportado por el autor es una Accuracy@12 media del 43,76% a 12 muestreos por problema en step-50, evaluada sobre AMC23, AIME24, AIME25 y los conjuntos HMMT25 (febrero y noviembre).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B, base de la familia Qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

Otros datos del Hub: pipeline `text-generation`, librería `transformers`, tamaño del repositorio 40,2 GB, 86 descargas y 0 likes en el momento de consulta. El modelo base es Qwen/Qwen3-4B (finetune) y dispone de checkpoints etiquetados cada 10 pasos (`step-10` a `step-50`); la rama `main` apunta a `step-50`.

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso de 4.022.468.096 parámetros con soporte para generación de texto y un modo de razonamiento (thinking) configurable. El autor desactiva este modo durante la evaluación, lo que indica que el modelo puede invocarse en modo no-thinking para tareas de respuesta directa.

El ajuste se realiza con la pérdida de destilación contrastiva de Won et al. (2026), descrita en el paper *Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers* (arXiv:2612.15491, ICLR 2027). La señal de recompensa compara dos políticas:

| Elemento | Descripción |
|---|---|
| Estudiante | Qwen/Qwen3-4B |
| Política positiva (numerador) | Qwen3-14B con prompt matemático estándar |
| Política negativa (denominador) | Qwen3-32B con prompt que pide una solución incorrecta sin reconocer el error |
| Método | Negative (32B) |
| Datos de entrenamiento | `yunjae-won/openthoughts_math_30k_opsd_split` |
| Coeficiente KL (β) | 0.05 (penalización KL inversa hacia la política inicial) |
| Pasos de entrenamiento | 50 |
| Checkpoint por defecto | `step-50` |
| Accuracy@12 media en step-50 | 43,76% |

La innovación principal es el uso de un profesor negativo mayor (32B) que genera trazas incorrectas de forma deliberada. El estudiante aprende a distinguir el estilo de razonamiento correcto frente al incorrecto, y la penalización KL inversa evita que la política del estudiante se aleje demasiado de su versión inicial. El entrenamiento es corto (50 pasos), lo que sugiere una eficiencia alta en la señal de preferencia.

## Capacidades

- Generación de texto en modo conversacional (el tag `conversational` está presente en los metadatos).
- Razonamiento matemático orientado a problemas tipo concurso (AMC23, AIME, HMMT25).
- Destilación de estilo de resolución paso a paso a partir de profesores de 14B y 32B.
- Modo de razonamiento configurable (thinking activable/desactivable, aunque el autor lo desactiva en evaluación).
- Inferencia mediante `text-generation-inference` y endpoints compatibles según los tags del Hub.
- Capacidades de tool calling y function calling: no documentadas en la información disponible.
- Capacidades multilingües: no disponibles.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- **Tutores matemáticos para problemas de concurso**: el modelo está entrenado específicamente sobre problemas matemáticos de nivel AMC/AIME/HMMT. Puede usarse como generador de soluciones candidatas con 12 muestreos por problema y selección por mayoría, tal como propone la evaluación del autor.
- **Generación de datos de entrenamiento honestos**: el modelo aprende a evitar soluciones incorrectas con confianza excesiva gracias al contraste con el profesor negativo; útil para filtrar trazas de razonamiento en un pipeline de anotación automática.
- **Evaluación rápida de modelos matemáticos**: su tamaño 4B permite integrarlo en un arnés de evaluación local para generar candidatos y comparar con modelos base.
- **Aplicaciones de cálculo simbólico asistido**: el modelo puede servir como paso previo a un verificador externo (SymPy, Wolfram) en entornos donde el 4B se ejecuta en hardware modesto.
- **Investigación en destilación contrastiva**: el modelo es útil como referencia para reproducir el método CRISP con otros profesores (14B, 32B) y otras bases (Qwen3-4B, variantes).
- **Inferencia en GPU de consumo**: al tratarse de un 4B, se puede desplegar en una RTX 4090 o 4080 con cuantización adecuada (aunque el autor no publica cifras de cuantización específicas).

## Benchmarks y rendimiento

El autor publica un único indicador agregado:

| Métrica | Valor |
|---|---|
| Accuracy@12 media (AMC23, AIME24, AIME25, HMMT25 feb, HMMT25 nov) | 43,76% en step-50 |

Condiciones de evaluación: thinking desactivado, 12 muestreos por problema con temperatura 1.0 y top-p 1.0, sin top-k, límite de 16.384 tokens nuevos por generación.

No se han publicado resultados desglosados por benchmark (MMLU, HumanEval, GSM8K) en la información disponible. Tampoco hay comparaciones tabuladas con Qwen3-4B base o con Qwen3-8B/14B.

## Requisitos de hardware

- **VRAM estimada**: no disponible en la información del autor. Como referencia, un modelo denso de ~4B parámetros en FP16 requiere aproximadamente 8 GB de pesos más el estado KV; en cuantización 4 bits se reduce a ~2,5–3 GB. No obstante, el autor no publica cifras validadas.
- **GPU recomendadas**: no disponibles. Un 4B puede ejecutarse en RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100, pero el autor no da recomendaciones explícitas.
- **Consumer GPU**: cabe en GPUs de consumo con ≥8 GB de VRAM en FP16 (no confirmado por el autor).
- **Despliegue**: tags del Hub compatibles con `transformers` y con endpoints `text-generation-inference`. Otras opciones (vLLM, llama.cpp, Ollama) no están documentadas en la ficha.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-Negative-32B | 4,02B | no disponible | 43,76% Accuracy@12 media matemática | no disponible | Hub, 86 descargas, safetensors |
| Qwen3-4B (base) | ~4B | no disponible | no disponible en esta ficha | no disponible | Hub oficial Qwen |
| Qwen3-14B | ~14B | no disponible | no disponible en esta ficha | no disponible | Hub oficial Qwen |
| Qwen3-32B | ~32B | no disponible | no disponible en esta ficha | no disponible | Hub oficial Qwen |

Los tres modelos comparables (Qwen3-4B, 14B y 32B) aparecen mencionados en la ficha como base y profesores, pero no hay resultados numéricos comparativos publicados en la información disponible. No se dispone de alternativas publicadas con las mismas métricas.

## Limitaciones y advertencias

- **Licencia no disponible**: el Hub no publica el campo `license`, por lo que debe obtenerse del autor antes de cualquier uso comercial.
- **Idiomas no documentados**: el modelo no declara idiomas soportados; las evaluaciones solo cubren matemáticas en inglés (AMC, AIME, HMMT).
- **Contexto no documentado**: no se indica la longitud de contexto más allá de la base Qwen3-4B, y la evaluación usa 16.384 tokens nuevos.
- **Riesgo de alucinación**: sin verificación simbólica, las soluciones pueden ser plausibles pero incorrectas; la Accuracy@12 del 43,76% indica que más de la mitad de las soluciones candidatas fallan en la tarea de concurso.
- **Sesgos**: no hay análisis de sesgos publicado.
- **Poca adopción**: 86 descargas y 0 likes; el modelo es muy reciente (creado el 22 de diciembre de 2026) y no se han publicado validaciones externas.
- **Reproducibilidad**: solo se reporta un número agregado de Accuracy@12; no hay detalle por benchmark ni varianza entre pasos.
- **Posible sobreajuste al conjunto de matemáticas de concurso**: el entrenamiento usa 30.000 ejemplos de OpenThoughts; la generalización a otras tareas matemáticas no está medida.
- **Caveat para producción**: el método implica un profesor negativo de 32B con prompt adversario; cualquier reutilización del checkpoint debe considerar que su comportamiento está orientado a matemáticas y no a tareas generales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Negative-32B
- Checkpoints por paso: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Negative-32B/tree/step-50
- Colección CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Paper (arXiv:2612.15491): https://arxiv.org/abs/2612.15491
