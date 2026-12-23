# xiaotongwang/DashJudge-8B

## Resumen

DashJudge-8B es un adaptador LoRA multimodal desarrollado por Xiaotong Wang y Dazhen Deng (Universidad de Zhejiang) que actúa como juez automático para comparar dashboards analíticos interactivos. Se construye sobre el modelo base Qwen/Qwen3-VL-8B-Instruct y se publica como adaptador PEFT (rank 16, alpha 32, dropout 0.05) bajo licencia Apache 2.0. El modelo recibe un brief de análisis, capturas de pantalla de dos dashboards anónimos y un informe de acciones y cambios observados, y devuelve una preferencia, una justificación y fortalezas y debilidades de cada diseño.

La relevancia del modelo reside en que incorpora evidencia de interacción (replay de acciones) además de las capturas estáticas. Según el autor, en 99 pares con mayoría humana, el acuerdo con personas sube del 71,7% (solo capturas) al 79,8% (capturas más informes de replay). El adaptador se entrenó con 255 comparaciones de 114 tareas, duplicadas invirtiendo el orden de presentación hasta 510 ejemplos. Está asociado al benchmark DashArena y al artículo arXiv:2608.10567 (AAAI 2027).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal Qwen3-VL-8B-Instruct (image-text-to-text) |
| Parametros totales | 8B en el modelo base; el adaptador LoRA ocupa 0,2 GB en el repositorio |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el ejemplo de inferencia usa BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (adaptador); el modelo base se descarga por separado |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

DashJudge-8B no es un modelo entrenado desde cero, sino un adaptador LoRA de rango 16, alpha 32 y dropout 0.05 que se acopla a Qwen3-VL-8B-Instruct mediante PEFT. El pipeline es image-text-to-text: el modelo procesa texto (brief de análisis y descripción de acciones) junto con imágenes (capturas de los dashboards) y genera una respuesta estructurada con preferencia, razonamiento y análisis de fortalezas y debilidades.

El entrenamiento se realizó sobre 255 comparaciones procedentes de 114 tareas del dataset DashArena, invirtiendo el orden de presentación para obtener 510 ejemplos de SFT. Las imágenes se procesaron con resoluciones entre 200.704 y 401.408 píxeles; en inferencia el ejemplo oficial limita cada imagen a 262.144 píxeles para reducir el consumo de VRAM (con `--max-pixels 401408` se recupera la resolución completa de entrenamiento). El autor advierte de que, si una comparación depende de un filtro concreto, el replay debe incluir esa acción y capturar las vistas afectadas, ya que un control no probado deja al juez sin evidencia.

## Capacidades

- Evaluación comparativa de dashboards interactivos: devuelve preferencia entre dos diseños, justificación y fortalezas/debilidades de cada uno.
- Razonamiento multimodal image-text-to-text: combina capturas de pantalla con informes textuales de acciones y cambios observados.
- Interpretación de evidencia de interacción (replay de acciones) más allá de la captura estática.
- Capacidad de calibración: el repositorio incluye registros de calibración que muestran dónde discrepan los jueces.
- Capacidades heredadas del modelo base Qwen3-VL-8B-Instruct (generación de texto, razonamiento, visión); no se detallan en la información disponible.
- Soporte de tool calling, agentes y modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Evaluación automática de dashboards en investigación HCI: usar DashJudge-8B para comparar pares de dashboards generados por distintos sistemas y obtener una preferencia razonada, replicando el protocolo de DashArena con 45 pares de test públicos.
- Benchmarking de generadores de dashboards: integrar el juez en un pipeline de evaluación para puntuar salidas de modelos generativos de visualización analítica sin intervención humana en cada iteración.
- Filtrado de candidatos en producción de BI: descartar diseños de dashboard que, pese a verse bien en captura, no producen cambios observables al aplicar filtros, usando el replay de acciones como evidencia.
- Análisis de regresiones de UI en herramientas de visualización: comparar la versión anterior y la nueva de un dashboard con el mismo brief y detectar qué cambios degradan la interacción.
- Generación de feedback accionable para diseñadores: aprovechar la salida de fortalezas y debilidades para guiar iteraciones de diseño antes de tests con usuarios.
- Auditoría de dashboards en entornos con requisitos de privacidad: al ejecutarse localmente sobre el modelo base de 8B, permite evaluar dashboards con datos sensibles sin enviarlos a APIs externas.
- Investigación sobre llm-as-a-judge multimodal: utilizar los registros de calibración y votos humanos publicados para estudiar sesgos y acuerdo juez-humano en tareas de visual analytics.

## Benchmarks y rendimiento

| Evidencia disponible | Aciertos | Acuerdo |
|---|---|---|
| Solo capturas de pantalla | 71/99 | 71,7% |
| Capturas e informes de replay | 79/99 | 79,8% |

- Subconjunto estricto de 52 pares de tareas no vistas: 76,9% de acuerdo.
- Test de profesor con 45 pares: coincidencia con Claude Opus 4.6 en 40/45 pares.
- Los 100 pares de comparación humana estaban fuera del conjunto de entrenamiento.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el autor indica que limitar cada imagen a 262.144 píxeles reduce el uso de GPU, y el ejemplo requiere un entorno CUDA con soporte BF16.
- Modelo base de 8B parámetros en BF16: aproximadamente 16 GB de pesos, más memoria para activaciones y procesamiento de imágenes; no se confirma la cifra exacta en la información disponible.
- GPU recomendadas: no disponible; el ejemplo oficial asume CUDA con BF16.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: PEFT con el script `open_judge.infer_sft` del repositorio DashArena; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DashJudge-8B | 8B (base) + LoRA | No disponible | 79,8% de acuerdo humano con replay; 40/45 con Claude Opus 4.6 | Apache 2.0 | Hugging Face (adaptador) |
| Claude Opus 4.6 | No disponible | No disponible | 40/45 pares de coincidencia con el profesor | Propietaria | API |
| Qwen3-VL-8B-Instruct | 8B | No disponible | No evaluado como juez en la información disponible | No disponible | Hugging Face |

No se dispone de datos de otros jueces multimodales comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA: requiere descargar por separado el modelo base Qwen3-VL-8B-Instruct y cargarlo con PEFT; no es un modelo autónomo.
- Depende críticamente de la calidad del replay: si una comparación depende de un filtro no incluido en las acciones registradas, el juez carece de evidencia sobre su comportamiento.
- El acuerdo con humanos es del 79,8% en el conjunto evaluado y del 76,9% en tareas no vistas; no es un juez perfecto y puede discrepar en casos límite (el repositorio publica registros de calibración).
- Entrenado con un conjunto pequeño (255 comparaciones, 510 ejemplos); la generalización a dominios o estilos de dashboard muy distintos no está garantizada.
- Resolución de imagen limitada a 262.144 píxeles en el ejemplo de inferencia, inferior a la de entrenamiento (hasta 401.408); puede afectar a dashboards densos.
- Idiomas soportados no disponibles; la model card está en inglés y chino simplificado.
- Riesgo de alucinación y sesgos: no documentado en la información disponible.
- Licencia Apache 2.0 en el adaptador; las condiciones del modelo base deben consultarse en su propia model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xiaotongwang/DashJudge-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Página del proyecto: https://dasharena.github.io/
- Demo en vivo: https://dasharena.github.io/#arena
- Paper: https://github.com/xtitx0327/DashArena/blob/main/paper.pdf
- arXiv: https://arxiv.org/abs/2608.10567
- Código de inferencia: https://github.com/xtitx0327/DashArena/tree/main/open_judge
- Dataset DashArena: https://huggingface.co/datasets/xiaotongwang/DashArena
- Ejemplos de entrenamiento: https://huggingface.co/datasets/xiaotongwang/DashArena/tree/main/judge_sft
- Votos humanos: https://github.com/xtitx0327/DashArena/blob/main/records/votes.jsonl
- Registros de calibración: https://github.com/xtitx0327/DashArena/blob/main/records/calibration.jsonl
- Constructor de prompts: https://github.com/xtitx0327/DashArena/blob/main/dasharena/judge_prompt.py
