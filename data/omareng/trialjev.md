# omareng/TrialJev

## Resumen

TrialJev es un adaptador LoRA de investigación para el emparejamiento automático de pacientes con ensayos clínicos. Lo desarrolla el usuario independiente omareng y se publica como vista previa de investigación, sin afiliación con TypeSafe AI ni con el proyecto Jev original. El modelo no genera texto: puntúa dos opciones de respuesta en una sola pasada hacia adelante y devuelve la probabilidad de que un paciente sea elegible para un ensayo clínico concreto.

La arquitectura combina un backbone Qwen congelado (Qwen3.5-0.8B-Base, Qwen3.5-9B-Base, Qwen3.5-27B o Qwen3.8-27B, según el checkpoint) con un adaptador LoRA de rango 16 y una cabeza bilineal de tipo pointer de dimensión 256. La cabeza compara el estado oculto en un token de decisión con el estado oculto al final de cada opción y aplica un softmax sobre las dos puntuaciones. El repositorio incluye once checkpoints seleccionados por mínima pérdida de desarrollo.

El modelo se entrenó sobre TREC Clinical Trials 2021 y se evaluó sobre 6.975 pares elegible-o-excluido de 50 pacientes no vistos de TREC 2022. Su relevancia es metodológica: demuestra que un clasificador de decisión tipada con backbone pequeño puede superar de forma clara a la línea base trivial (56,47% de acierto prediciendo siempre "elegible") y acercarse a los modelos de 27B cuando se inicializa con pesos clínicos de MedJev.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen) congelado + adaptador LoRA rango 16 + cabeza bilineal pointer de dimension 256 |
| Parametros totales | Depende del backbone: 0,8B, 9B, 27B o 27B (Qwen3.8); el adaptador LoRA y la cabeza suman una fraccion pequena no especificada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como valor nominal; en la serializacion de ejemplo se usan `max_state=512` y `max_branch=4096` tokens |
| Tipos de cuantizacion | No disponible (los pesos se publican como adaptador PEFT en safetensors; el backbone se carga aparte) |
| Idiomas soportados | No disponible (las notas clinicas y los criterios de TREC estan en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA + cabeza); el backbone se descarga de su propio repositorio en Hugging Face |

## Arquitectura y entrenamiento

El diseno sigue el esquema de decisión tipada de las publicaciones abiertas MedJev y kev. La nota del paciente, la pregunta con el texto del ensayo y las dos opciones de respuesta en lenguaje natural se serializan una sola vez. Un backbone Qwen congelado con un adaptador LoRA de rango 16 codifica la secuencia; una cabeza bilineal de dimensión 256 compara el estado oculto en un token de decisión con el estado oculto al final de cada opción, y un softmax sobre las dos puntuaciones produce P(elegible). No se genera texto en ningún momento, lo que elimina el coste de decodificación y el riesgo de respuestas no parseables.

El entrenamiento usa TREC Clinical Trials 2021 como conjunto de desarrollo y evalúa sobre 6.975 pares de 50 pacientes no vistos de TREC 2022. Se exploraron dos estrategias de inicialización en el backbone de 0,8B: inicialización desde cero y inicialización con pesos clínicos de MedJev. La segunda mejora de forma sustancial los resultados (por ejemplo, 73,48% de acierto y AUROC 0,797 en el seed 0 frente a 54,27% y 0,601 con inicialización desde cero). Los checkpoints de 9B y 27B se entrenaron entre 400 y 1.000 pasos y se seleccionó el de menor pérdida de desarrollo en cada configuración. No se documenta el volumen de tokens de entrenamiento ni si hubo RLHF o DPO; el paradigma es de clasificación supervisada, no de generación.

## Capacidades

- Puntuación binaria de elegibilidad: devuelve P(elegible) para un par paciente-ensayo sin generar texto.
- Comparación de dos opciones en lenguaje natural mediante cabeza pointer bilineal.
- Screening de criterios de elegibilidad a partir de notas clínicas y texto del ensayo.
- Manejo de secuencias largas dentro de los límites configurados (`max_state=512`, `max_branch=4096` en el ejemplo de uso).
- Evaluación calibrada: el repositorio reporta Brier score y ECE de 10 bins además de AUROC.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene modo thinking, visión ni audio.
- Capacidades multilingües: no documentadas; el entrenamiento y la evaluación son en inglés.

## Casos de uso

- Preselección de candidatos en reclutamiento de ensayos clínicos: el modelo puntúa pares paciente-ensayo y permite priorizar qué notas clínicas revisar manualmente, reduciendo el volumen de cribado inicial antes de la validación por un investigador.
- Investigación en procesamiento de lenguaje clínico: sirve como línea base reproducible para comparar estrategias de inicialización (desde cero frente a pesos clínicos) en tareas de decisión tipada.
- Auditoría de criterios de elegibilidad: al devolver una probabilidad calibrable (con Brier y ECE reportados), permite fijar umbrales sobre datos de desarrollo y analizar la sensibilidad del cribado.
- Filtrado previo en pipelines de datos de ensayos: integrado como etapa de scoring barata (sin decodificación) antes de un modelo generativo más costoso que redacte justificaciones.
- Estudio de calibración y incertidumbre: los checkpoints con ECE bajo (0,012 en el 0,8B con inicialización MedJev, seed 2) son útiles para experimentos sobre calibración de clasificadores clínicos.
- Evaluación comparativa de backbones: los once checkpoints permiten analizar el efecto del tamaño (0,8B, 9B, 27B) y del seed sobre el rendimiento en la misma tarea.
- Docencia y reproducción de experimentos: el repositorio incluye `training_config.json`, `training_metrics.json`, log de entrenamiento y `SHA256SUMS.txt` para reproducir el pipeline con el código de GitHub.

## Benchmarks y rendimiento

Resultados sobre 6.975 pares elegible-o-excluido de 50 pacientes no vistos de TREC 2022. La línea base trivial (predecir siempre "elegible") obtiene 56,47% de acierto.

| Checkpoint | Backbone | Paso | Accuracy | Macro-F1 | AUROC | Brier | ECE |
|---|---|---:|---:|---:|---:|---:|---:|
| qwen3.5-0.8b-fresh-seed0 | 0.8B, init desde cero | 1000 | 54,27% | 53,9% | 0,601 | 0,251 | 0,088 |
| qwen3.5-0.8b-fresh-seed1 | 0.8B, init desde cero | 100 | 55,23% | 47,8% | 0,549 | 0,245 | 0,015 |
| qwen3.5-0.8b-fresh-seed2 | 0.8B, init desde cero | 500 | 53,32% | 51,9% | 0,596 | 0,266 | 0,128 |
| qwen3.5-0.8b-medjev-init-seed0 | 0.8B, init MedJev | 400 | 73,48% | 73,0% | 0,797 | 0,190 | 0,085 |
| qwen3.5-0.8b-medjev-init-seed1 | 0.8B, init MedJev | 500 | 68,22% | 68,2% | 0,787 | 0,207 | 0,034 |
| qwen3.5-0.8b-medjev-init-seed2 | 0.8B, init MedJev | 500 | 70,44% | 70,1% | 0,776 | 0,190 | 0,012 |
| qwen3.5-9b-seed0 | 9B | 400 | 78,52% | 78,4% | 0,860 | 0,161 | 0,078 |
| qwen3.5-9b-seed1 | 9B | 400 | 77,65% | 77,3% | 0,849 | 0,159 | 0,059 |
| qwen3.5-9b-seed2 | 9B | 1000 | 78,65% | 78,6% | 0,875 | 0,153 | 0,051 |
| qwen3.5-27b | 27B | 400 | 80,97% | 80,7% | 0,885 | 0,145 | 0,089 |
| qwen3.8-27b | 27B (Qwen3.8) | 400 | 81,84% | 81,7% | 0,888 | 0,145 | 0,098 |

Los intervalos de confianza al 95% son de aproximadamente más o menos 3 puntos porque las 50 notas de paciente son las unidades independientes. Los checkpoints de 27B y Qwen3.8-27B son de una sola semilla.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del backbone elegido. Para el checkpoint de 0,8B en bfloat16, unos 2 GB de pesos más el adaptador y la cabeza; para 9B, en torno a 18 GB en bfloat16; para 27B, en torno a 54 GB en bfloat16 o unos 27 GB en cuantización de 8 bits (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: el checkpoint de 0,8B cabe en cualquier GPU consumer con 4 GB o más (RTX 3050, RTX 4060, etc.); el de 9B requiere una GPU de 24 GB (RTX 3090, RTX 4090) en bfloat16; los de 27B requieren A100 80 GB, H100 o varias GPU consumer en paralelo.
- Cabe en GPU consumer: sí, los checkpoints de 0,8B y, con cuantización, el de 9B; los de 27B requieren cuantización agresiva o hardware profesional.
- Opciones de despliegue: el código de referencia es `trialmatch` (GitHub del autor) con PyTorch y `huggingface_hub`; el backbone se carga desde su repositorio con `load(path, "cuda", dtype=torch.bfloat16, merge=False)`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no generar texto estos motores no son directamente aplicables.
- Latencia y throughput: no disponibles. Al no haber decodificación, la latencia se limita a una pasada de codificación más el cálculo de la cabeza; el autor no publica medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TrialJev (este) | 0,8B / 9B / 27B segun checkpoint | No disponible (limites de serializacion 512/4096) | Clasificador de decision tipada con cabeza pointer, sin generacion | Apache-2.0 | Hugging Face (adaptador PEFT) + GitHub |
| MedJev | No disponible | No disponible | Diseno de decision tipada, pesos abiertos | Apache-2.0 | Referenciado como origen del diseno |
| kev | No disponible | No disponible | Diseno de decision tipada, pesos abiertos | Apache-2.0 | Referenciado como origen del diseno |
| LLM generativo fine-tuneado (linea base del manuscrito) | No disponible | No disponible | Veredicto escrito en texto; respuesta no parseable cuenta como error | No disponible | No disponible |

La comparación cuantitativa con las líneas base generativas no se detalla en la información disponible más allá de la nota de que el AUROC de estas proviene del score de dos vías sobre el primer token y de que no se reportan Brier ni ECE porque un veredicto escrito no lleva probabilidad asociada.

## Limitaciones y advertencias

- Vista previa de investigación: no debe usarse para decisiones clínicas, inscripción en ensayos ni atención al paciente, según el propio autor.
- No está afiliado ni respaldado por TypeSafe AI, desarrolladora de Jev.
- El rendimiento es moderado en términos absolutos: el mejor checkpoint alcanza 81,84% de acierto y AUROC 0,888, con intervalos de confianza de más o menos 3 puntos sobre solo 50 pacientes de test.
- Los checkpoints de 27B y Qwen3.8-27B son de una sola semilla, lo que limita la estimación de varianza.
- La inicialización desde cero en el backbone de 0,8B rinde cerca o por debajo de la línea base trivial (54,27% frente a 56,47% de acierto), lo que indica que el adaptador por sí solo no basta sin pesos clínicos previos.
- Mayor AUROC no implica mejor calibración: el autor advierte que una ECE más alta (como en TrialJev frente al control de logits A/B) obliga a elegir el umbral sobre datos de desarrollo.
- Las revisiones del backbone no se registraron en el momento del entrenamiento para los checkpoints seed-0 de 9B y 27B; se usa la única instantánea disponible en la caché.
- El backbone no se incluye en el repositorio: debe descargarse por separado en la revisión indicada.
- Idiomas no documentados; el entrenamiento y la evaluación son en inglés, con posible degradación en notas clínicas en castellano.
- Riesgo de sesgo y alucinación no evaluado en la información disponible; al ser un clasificador, el riesgo se manifiesta como falsos positivos o negativos en el cribado.
- Licencia Apache-2.0 permite uso comercial, pero el aviso de "no para uso clínico" debe respetarse en cualquier despliegue en producción.

## Enlaces

- Repositorio del modelo: https://huggingface.co/omareng/TrialJev
- Código de referencia: https://github.com/oibrahi1/TrialJev
- Modelo base principal: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Modelo base 9B: https://huggingface.co/Qwen/Qwen3.5-9B-Base (revision `68c46c4b3498877f3ef123c856ecfde50c39f404`)
- Modelo base 27B: https://huggingface.co/Qwen/Qwen3.5-27B (revision `fc05daec18b0a78c049392ed2e771dde82bdf654`)
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B (revision `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`)
- Referencia del manuscrito: arXiv:2611.10145
