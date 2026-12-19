# Shrijanagain/Speed-2-Decider-Ensemble

## Resumen

Speed-2 Decider Ensemble es un modelo de decisión basado en log-probabilidades de opciones, construido por el usuario Shrijanagain a partir de la arquitectura propia Speed-2, un transformer MoE de aproximadamente 740 millones de parámetros con 12 capas, 32 expertos con enrutamiento top-2, atención GQA con ratio 4/1 y embeddings atados. No es un modelo generativo de instrucciones: su función es puntuar opciones discretas (decisiones tipadas) calculando la suma de log-probabilidades de cada opción y aplicando un softmax sobre las alternativas.

El repositorio empaqueta un ensemble de cuatro modelos (m1, m2, m3 y m4) del que se excluye m2, combinando los pesos de m1, m3 y m4 con coeficientes 0.2, 0.6 y 0.2 respectivamente, seguido de una calibración de temperatura por pares (workflow, pregunta) ajustada con Adam sobre logT. Según la model card, el ensemble final alcanza una precisión de 0.6315, KL de 0.2489 y Brier de 0.1371 sobre un conjunto de prueba oficial de 2000 decisiones, superando a cualquiera de los modelos individuales.

Su relevancia es acotada pero específica: demuestra un patrón de ensemble y calibración para tareas de decisión estructurada con un backbone de menos de 1000 millones de parámetros, publicado bajo licencia Apache 2.0. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se ha encontrado documentación externa, paper ni demo asociados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Speed-2 custom), 12 capas, 32 expertos top-2, GQA 4/1, embeddings atados |
| Parametros totales | ~740M por backbone; 880.507.392 en metadatos del Hub (repo con 3 ficheros de pesos) |
| Parametros activos | No disponible (top-2 sobre 32 expertos; no se detalla el reparto exacto) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, dtype bfloat16 en el ejemplo de uso) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 ficheros: `model.safetensors`, `decider-v3full.safetensors`, `decider-lemon-3ep.safetensors`) |

## Arquitectura y entrenamiento

El backbone es un transformer MoE de 12 capas con 32 expertos y enrutamiento top-2, atención con grouped-query attention de ratio 4/1 y embeddings atados, con aproximadamente 740 millones de parámetros. El repositorio contiene tres ficheros de pesos que corresponden a tres instancias del backbone (m1, m3 y m4); m2 se excluye del ensemble. El tamaño total del repo es de 5.3 GB.

El entrenamiento de cada miembro sigue recetas distintas según la model card. m1 se obtiene mediante decision-SFT sobre el split de entrenamiento de typed-decisions, con una pérdida de KL dist-match más 0.3 de entropía cruzada, partiendo de un warm-start de Speed-2 en una ejecución completa. m3 se entrena primero con LM-CE sobre una mezcla amplia de aproximadamente 730 000 elementos y después con 3 épocas de dist-match a 1e-5 (semilla 400). m4 sigue el mismo esquema de dos fases sobre LemonDecider-Decision-Mix (805 000 elementos, 50 200 pasos) y 3 épocas de dist-match a 1e-5 (semilla 500). Los pesos del ensemble se eligen mediante una búsqueda en rejilla simplex con paso 0.1 que minimiza la KL de entrenamiento, con desempate por máxima precisión de entrenamiento; las temperaturas se ajustan por par (workflow, pregunta) con Adam sobre logT.

La inferencia no usa generación libre: para cada opción se suma el log-prob de sus tokens, se aplica softmax sobre las opciones, se combinan las probabilidades de m1, m3 y m4 con pesos 0.2, 0.6 y 0.2, se normaliza y se aplica la escala de temperatura guardada en `calibration_params.json`, preservando el argmax.

## Capacidades

- Puntuación de decisiones tipadas: calcula probabilidades sobre un conjunto cerrado de opciones mediante suma de log-probabilidades de tokens.
- Ensemble de tres modelos con pesos fijos (0.2 / 0.6 / 0.2) y calibración de temperatura por (workflow, pregunta).
- Calibración de confianza: el ensemble final reporta ECE de 0.0971 y Brier de 0.1371 sobre el conjunto de prueba oficial.
- No es un modelo de instrucciones: no genera respuestas abiertas ni mantiene conversaciones.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Clasificación de decisiones en flujos estructurados: dado un workflow con opciones predefinidas, el modelo puntúa cada opción con log-probabilidades y devuelve la más probable; encaja en pipelines donde la salida debe ser una etiqueta cerrada y calibrada.
- Enrutamiento de tickets o solicitudes: usar la probabilidad calibrada por opción para asignar categorías o colas, aprovechando el ECE de 0.0971 para umbralizar decisiones de baja confianza hacia revisión humana.
- Puntuación de respuestas en evaluación automática: comparar opciones candidatas generadas por otro sistema y seleccionar la de mayor log-probabilidad agregada bajo el ensemble.
- Sistemas de recomendación con catálogo cerrado: puntuar ítems o acciones discretas cuando el conjunto de alternativas es finito y conocido de antemano.
- Detección de incertidumbre en producción: la calibración por (workflow, pregunta) permite derivar probabilidades mejor ajustadas que las de un modelo individual, útil para decidir cuándo escalar a un humano.
- Investigación en ensembles y calibración: el repositorio documenta la receta completa (pesos simplex, ajuste de temperaturas con Adam sobre logT) y puede replicarse sobre otros backbones MoE pequeños.

## Benchmarks y rendimiento

Resultados oficiales de typed-decisions sobre 2000 decisiones, según la model card:

| Configuracion | Acc | KL | Brier | ECE |
|---|---|---|---|---|
| m3 single (bigmix_final + 3ep dist-match @1e-5) | 0.618 | 0.269 | 0.147 | 0.041 |
| m4 single (lemon_final + 3ep dist-match @1e-5) | 0.5705 | 0.3264 | 0.1742 | 0.0299 |
| Ensemble de 4 modelos (raw) | 0.6315 | 0.2602 | 0.1412 | 0.0787 |
| Ensemble de 4 modelos + calibracion de temperatura por pregunta (final) | 0.6315 | 0.2489 | 0.1371 | 0.0971 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~740M parámetros por backbone en bfloat16, cada instancia ocupa aproximadamente 1.5 GB de pesos, y el ensemble de tres instancias cargadas simultáneamente ronda los 4.5 GB, más el tokenizador y buffers.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 6-8 GB de VRAM debería poder cargar las tres instancias en bfloat16.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares; no se han publicado mediciones.
- Opciones de despliegue: el ejemplo de la model card usa `transformers` con `trust_remote_code=True` y `safetensors.torch.load_file`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada. El modelo es un caso muy específico (ensemble de decisión sobre un backbone MoE propio de ~740M), por lo que no hay alternativas documentadas con las que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Backbone único de ~740M parámetros; la capacidad de representación está acotada por ese tamaño.
- La calibración se ajustó sobre el split de entrenamiento de typed-decisions, por lo que puede no generalizar a distribuciones de preguntas o workflows distintos.
- No es un modelo de seguimiento de instrucciones: la puntuación se basa exclusivamente en log-probabilidades de opciones, sin generación libre.
- No se documentan idiomas soportados ni sesgos conocidos.
- Riesgo de alucinación: no aplica en el sentido habitual (no genera texto libre), pero la puntuación puede ser errónea si las opciones no están bien formateadas o si el dominio se aleja del entrenamiento.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; el código personalizado (`custom_code`) debe revisarse antes de desplegar en producción.
- El repositorio tiene 0 descargas y 0 likes, sin documentación externa ni paper asociado; conviene validar el comportamiento en el dominio propio antes de adoptarlo.
- El ejemplo de la model card usa `AutoModelForCausalLM.from_pretrained` tres veces sobre el mismo ID y luego sobrescribe pesos con `load_state_dict`; hay que verificar que la carga de los tres ficheros produce las instancias correctas.

## Enlaces

- Hugging Face: https://huggingface.co/Shrijanagain/Speed-2-Decider-Ensemble
- No se han encontrado otros enlaces relevantes (paper, blog, repositorio o demo) en la búsqueda web proporcionada.
